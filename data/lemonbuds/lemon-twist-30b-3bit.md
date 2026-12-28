# Lemonbuds/Lemon-Twist-30B-3bit

## Resumen

Lemon Twist 30B 3-bit es una cuantizacion personalizada a 3 bits del modelo meta-models/Muse-Glimmer-1.5-30B de Meta, publicada por Lemonbuds el 28 de diciembre de 2026. No es un modelo nuevo ni ha sido entrenado adicionalmente: se trata de una re-rounding de los pesos originales en formato BF16 pensada para inferencia de texto rapida en procesadores de servidor x86 sin tarjeta grafica, con un tamano en disco de 13,9 GB y 12,32 GB de matrices en memoria (12,30 GB en Lemon Zest y 14,21 GB en la version INT4 de Meta).

Su rasgo diferencial frente a paquetes similares del mismo autor es que el objetivo del redondeo son los tokens que el modelo original produce de forma natural, por lo que en ingles y sobre todo en codigo queda mas cerca del original que Lemon Zest o Meta INT4. Mantiene la longitud de contexto de 131.072 tokens y una velocidad medida de 16,2 tokens/s con cuatro nucleos virtuales Xeon con AMX y un usuario. Utiliza un formato propio que solo lee el motor CPU-LLMs del autor y es incompatible con llama.cpp y transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en la informacion proporcionada (herencia de Muse-Glimmer-1.5-30B) |
| Parametros totales | 30B (segun nombre del modelo base Muse-Glimmer-1.5-30B) |
| Parametros activos | No disponible |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | 3 bits y 4 bits en trellis codes; pesos cuantizados a 3-bit |
| Idiomas soportados | Ingles declarado (en); el resto de idiomas solo aparecen en la evaluacion de distancia |
| Licencia | apache-2.0 |
| Formato de pesos | Formato propio del motor CPU-LLMs de Lemonbuds; no compatible con GGUF ni safetensors/transformers |
| Modelo base | meta-models/Muse-Glimmer-1.5-30B |
| Tamano del repo | 13,9 GB |
| Modalidad | Solo texto; la parte de imagen del original no se incluye |
| Requisitos de motor | Linux x86, g++ 13 o superior, Python 3, CPU con AMX (Sapphire Rapids+) o AVX-512 VBMI |
| Memoria en inferencia | 12,32 GB de matrices con el drafter |
| Velocidad medida | 16,2 tokens/s (4 nucleos virtuales Xeon con AMX, 1 usuario, contexto de 131.072 tokens) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura y el entrenamiento de Muse-Glimmer-1.5-30B de Meta; Lemon Twist no ha sido entrenado ni ajustado. La cuantizacion se realizo capa por capa desde los pesos BF16 originales mediante algebra lineal y busqueda sobre trellis codes de 3 y 4 bits, igual que Lemon Zest, sin ningun paso de gradiente.

La innovacion respecto a Lemon Zest, inspirada en el metodo NariQ (arXiv:2611.26157), consiste en contar el error de redondeo sobre 538.000 tokens, mas de la mitad de ellos respuestas generadas por el propio original procedentes del dataset publico brian920128/Muse-Glimmer-1.5-30B-QAD-SelfOutputs; los demas textos cuentan la mitad. La mitad de las estadisticas de entrada de cada matriz proviene de 2,3 millones de tokens medidos en hobeee/Muse-Glimmer-1.5-30B-Radiance-Calib. La asignacion del cuarto bit se decidio por cuanto afecta el error de cada matriz a las palabras del propio original.

Las capas 17 a 52 y la matriz de salida se recalcularon para Lemon Twist; las capas 1 a 16 y el drafter (para decodificacion especulativa) se reutilizan de Lemon Zest porque versiones propias de esas capas aumentaban 0,12 GB sin mejora apreciable (63,4 frente a 64,1).

## Capacidades

- Generacion de texto en ingles con soporte de contextos muy largos (hasta 131.072 tokens).
- Generacion de codigo cercana al modelo BF16 original (KL de 26,6 frente a 36,1 de Lemon Zest).
- Razonamiento paso a paso (KL de 7,6, la mejor distancia por tipo de conversacion).
- Uso de herramientas / tool calling (KL de 16,3).
- Conversacion en ingles (KL de 72,2).
- Capacidad de procesar documentos largos en una ventana de 131.072 tokens: respondio 28 de 28 preguntas sobre un documento en la evaluacion del autor.
- Decodificacion especulativa mediante drafter (heredado de Lemon Zest) para acelerar la inferencia en CPU.
- No soporta vision: la parte de imagen del modelo base no se ha incluido.
- No soporta otros idiomas segun la model card; el propio autor recomienda Lemon Zest para conversacion en idiomas distintos del ingles.

## Casos de uso

- Analisis de documentacion tecnica larga en servidores: con 131.072 tokens de contexto, el modelo puede ingerir manuales o repos completos y responder preguntas dentro de la misma ventana, sin GPU y desde un x86 con AMX.
- Generacion de codigo en entornos sin GPU: el autor lo disena para servidores con cuatro nucleos virtuales; en un Xeon Sapphire Rapids se obtienen 16,2 tokens/s, aprovechando servidores que ya estan en produccion.
- Automatizacion de revisiones de codigo: el KL mas bajo en codigo (26,6) respecto a Lemon Zest y Meta INT4 lo hace adecuado para tareas en las que el modelo original ya generaba codigo correcto, sin degradar demasiado la salida.
- Razonamiento paso a paso en entornos con limitaciones de hardware: la distancia KL mas baja en tareas de razonamiento (7,6) permite usarlo como motor de razonamiento en nodos sin GPU.
- Ejecucion de agentes con tool calling en despliegues por lotes: la distancia en uso de herramientas (16,3) y el contexto largo permiten mantener estado de herramientas en aplicaciones multi-paso.
- Rutas de procesamiento en segundo plano en pipelines de datos en ingles: la CPU como backend hace posible ejecutar generacion masiva sobre documentos en paralelo con otras cargas en el mismo servidor.
- Procesamiento de codigo en tareas tipo SWE: en la evaluacion con documentos largos de 131.072 tokens, el autor obtuvo 23 de 24 programas superados en tres intentos, con test ocultos, frente a 19 de 24 de Lemon Zest.

## Benchmarks y rendimiento

Distancia KL del siguiente token frente al original BF16 de Meta, multiplicada por 1.000, sobre las palabras del asistente en 60 conversaciones de basalt-quality-v2 (menor es mejor):

| Tarea | Conversaciones | Lemon Twist | Lemon Zest | Meta INT4 | Lemon Drop |
|---|---:|---:|---:|---:|---:|
| Codigo | 12 | 26,6 | 36,1 | 32,9 | 48,6 |
| Chat en ingles | 21 | 72,2 | 78,7 | 81,6 | 112,0 |
| Razonamiento paso a paso | 9 | 7,6 | 10,7 | 12,1 | 18,4 |
| Uso de herramientas | 7 | 16,3 | 21,5 | 18,8 | 33,3 |
| Chat en otros idiomas | 10 | 105,3 | 99,0 | 105,2 | 124,3 |
| Documento largo | 1 | 43,2 | 57,0 | 56,4 | 69,6 |
| Media ponderada (417 conversaciones totales) | 60 | 64,1 | 68,9 | 71,0 | 94,8 |
| Palabra mas probable identica a la del original | 60 | 92,8% | 92,0% | 91,7% | 90,7% |

Diferencias frente a competidores: 4,8 puntos mejor que Lemon Zest (rango 95%: 2,3-7,5) y 6,9 puntos mejor que Meta INT4 (2,5-11,2); mejor en 46 y 48 de las 60 conversaciones respectivamente. La desventaja en otros idiomas se apoya en solo 10 conversaciones.

Pruebas con contexto de 131.072 tokens, unico usuario, documento leido por el modelo en 22 minutos:

| Metrica | Lemon Twist | Lemon Zest |
|---|---:|---:|
| Preguntas correctas sobre el documento (de 28) | 28 | 28 |
| Programas con tests ocultos superados en 3 intentos (de 24) | 23 | 19 |
| Tokens/s (4 tareas, 3 ejecuciones) | 16,2 (13,9-17,5) | 15,8 (13,6-18,4) |

El propio autor indica que no hay ganancia real de velocidad, porque las variaciones entre ejecuciones del mismo conjunto son mayores que la diferencia entre ambos, y que 23 frente a 19 en tests con tests ocultos encaja con la menor distancia pero no la demuestra.

## Requisitos de hardware

- CPU: Linux x86 con AMX (Xeon Sapphire Rapids o posterior) o AVX-512 VBMI (Intel desde Ice Lake, AMD desde Zen 4); 16 GB de RAM recomendados.
- Memoria en inferencia: 12,32 GB de matrices con el drafter (aproximadamente 12,30 GB en Lemon Zest y 14,21 GB en Meta INT4).
- Compilador y entorno: g++ 13 o superior, Python 3, y una copia de CPU-llms actualizada despues del 25 de diciembre de 2026.
- No se plantea ejecucion en GPU: el formato es de CPU y el motor no usa GPU; no funciona en llama.cpp ni en transformers.
- Throughput estimado: 16,2 tokens/s con cuatro nucleos virtuales de un Xeon con AMX y un usuario, con 131.072 tokens en contexto.
- Alternativas segun procesador: en AVX-512 sin VBMI, solo AVX2 o Mac con Apple Silicon, el autor recomienda Lemon Drop o, con 24 GB o mas, los pesos INT4 de Meta.
- La carga de un contexto completo de 131.072 tokens tarda aproximadamente 22 minutos.
- El programa reduce la longitud de contexto si no hay memoria libre y lo advierte.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Distancia KL media vs BF16 | Licencia | Motor/compatibilidad |
|---|---|---|---|---|---|
| Lemon Twist 30B 3-bit | 30B | 131.072 | 64,1 | apache-2.0 | CPU-LLMs propio (no llama.cpp ni transformers) |
| Lemon Zest 30B 3bit | 30B | 131.072 | 68,9 | apache-2.0 (por declaracion del autor) | CPU-LLMs propio |
| Lemon Drop 30B 3bit | 30B | no disponible | 94,8 | apache-2.0 (por declaracion del autor) | CPU-LLMs propio |
| Muse-Glimmer-1.5-30B-INT4-CPU-LLMs | 30B | 131.072 | 71,0 | apache-2.0 | CPU-LLMs propio |
| Muse-Glimmer-1.5-30B (BF16, Meta) | 30B | 131.072 | referencia | apache-2.0 con usage policy adicional | Segun Meta |

Frente a llama.cpp/GGUF no hay comparativa publicada en la informacion disponible.

## Limitaciones y advertencias

- No es un modelo entrenado por Meta: el autor declara que Meta no lo ha fabricado ni aprobado, y que el formato solo lo lee CPU-LLMs.
- Requiere un formato no estandar: no funciona con llama.cpp ni con transformers, lo que limita su portabilidad a un trabajo adicional de conversion (no disponible).
- El contexto maximo practico depende de la RAM; el motor reduce el contexto solicitado si no cabe y avisa.
- En idiomas distintos del ingles la distancia es peor que en Lemon Zest (105,3 frente a 99,0); la propia model card recomienda Lemon Zest en esos casos.
- La evaluacion de idiomas no ingleses solo cubre 10 conversaciones, por lo que la conclusion tiene poco poder estadistico.
- El modelo base trae sesgos, riesgos y limitaciones de Meta que hereda integramente; la usage policy de Meta aplica sobre el.
- Riesgo de alucinacion propio de un modelo de lenguaje de 30B cuantizado a 3 bits: la cuantizacion aleja al modelo del original (KL medio de 64,1 x 1000), y en tareas fuera del ingles la distancia aumenta.
- No hay vision; la modalidad es solo texto.
- No se ha demostrado mediante pruebas con test ocultos la mejora cualitativa de codigo (23 frente a 19 sobre 24), solo el indicador de distancia.
- No hay informacion publica sobre throughput con mas de un usuario concurrente o con GPU.
- La licencia apache-2.0 se declara para el repositorio de cuantizacion; el uso esta condicionado por la politica de uso del modelo base de Meta.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Lemonbuds/Lemon-Twist-30B-3bit
- Modelo base Muse-Glimmer-1.5-30B: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Politica de uso del modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/blob/main/USAGE_POLICY.md
- Lemon Zest 30B 3bit: https://huggingface.co/Lemonbuds/Lemon-Zest-30B-3bit
- Lemon Drop 30B 3bit: https://huggingface.co/Lemonbuds/Lemon-Drop-30B-3bit
- Muse-Glimmer-1.5-30B INT4: https://huggingface.co/Lemonbuds/Muse-Glimmer-1.5-30B-INT4-CPU-LLMs
- Repositorio CPU-LLMs: https://github.com/Lemonbuds/CPU-llms
- Motor glimmer: https://github.com/Lemonbuds/CPU-llms/tree/main/engines/glimmer
- Paper NariQ: https://arxiv.org/abs/2611.26157
- Dataset basalt-quality-v2: https://huggingface.co/datasets/jesdga/basalt-quality-v2
- Dataset de autoconsultas: https://huggingface.co/datasets/brian920128/Muse-Glimmer-1.5-30B-QAD-SelfOutputs
- Dataset de calibracion: https://huggingface.co/datasets/hobeee/Muse-Glimmer-1.5-30B-Radiance-Calib
