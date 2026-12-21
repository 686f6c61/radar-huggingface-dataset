# karmeno/agent-control-mapper

## Resumen

Agent Control Mapper es un adaptador LoRA de tipo PEFT entrenado sobre el modelo base Qwen/Qwen3.5-4B, desarrollado por el usuario karmeno. Resuelve un problema concreto de auditoría forense en sistemas multiagente: tras un incidente con agentes de IA, determinar quién controlaba cada acción ejecutada. El modelo recibe el registro de acciones de un agente junto con los registros de control (aprobaciones, lanzamientos no supervisados, retiradas de aprobación, vínculos entre subagentes) y etiqueta cada acción como `human`, `unattended` o `unknown`, indicando además el registro que lo demuestra y mostrando su razonamiento.

El adaptador se distribuye como pesos LoRA en safetensors (0,3 GB de repositorio) y no modifica los pesos del modelo base. Su relevancia radica en que el modelo base, respondiendo directamente sin modo de razonamiento, acierta solo el 6,5% de los incidentes en la prueba ciega, mientras que este adaptador alcanza el 82,0%; con el modo de razonamiento activado el base llega al 72,5% pero genera aproximadamente 16 veces más texto. En conjuntos sintéticos adicionales el adaptador obtiene el 98,6% de incidentes completamente correctos frente al 85,7% del base con razonamiento activado.

El entrenamiento se realizó sobre el dataset propio `karmeno/agent-control-incidents` y está orientado a un caso de uso muy específico: análisis de registros de incidentes de agentes, con soporte declarado para inglés, hindi, español y alemán. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer Qwen/Qwen3.5-4B |
| Parametros totales | No disponible (adaptador de 0,3 GB; el modelo base Qwen3.5-4B tiene 4 mil millones de parámetros) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Qwen3.5-4B) |
| Tipos de cuantizacion | No disponible (pesos del adaptador en safetensors; cuantización aplicable al modelo base) |
| Idiomas soportados | Inglés, hindi, español y alemán (según la model card y los tags) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador LoRA), librería PEFT |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA (Low-Rank Adaptation) entrenado mediante PEFT sobre el modelo base Qwen/Qwen3.5-4B. No se especifica el rango, el alpha ni las capas objetivo del adaptador en la información disponible. El adaptador no reemplaza los pesos del modelo base: se carga junto a él y modifica su comportamiento de generación para la tarea de clasificación de control de acciones.

El entrenamiento se realizó sobre el dataset `karmeno/agent-control-incidents`, que contiene incidentes sintéticos y sesiones reales de Claude Code. La model card describe un proceso iterativo por versiones: los errores de la versión 5 moldearon la versión 6, y las pruebas se bloquearon antes de escribir los datos de cada versión para evitar filtración. Se reporta que el entrenamiento corrigió 1.552 incidentes que el modelo base fallaba con el razonamiento desactivado y rompió 3, con significación estadística en cada prueba (McNemar exacto, p máximo de 1e-23). No se indica el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo RLHF o DPO. La innovación técnica destacable es el formato de salida estructurado: el modelo etiqueta cada acción, nombra el registro probatorio y muestra su razonamiento, de modo que un código ordinario puede verificar el razonamiento y derivar a una persona las respuestas dudosas.

## Capacidades

- Clasificación de control de acciones de agentes en tres categorías: `human` (cubierta por una aprobación verificada), `unattended` (cubierta por un lanzamiento no supervisado verificado) y `unknown` (sin prueba de control).
- Identificación del registro probatorio que respalda cada etiqueta y exposición del razonamiento seguido.
- Manejo de firmas no verificadas, aprobaciones limitadas a ciertos tipos de acción, ventanas temporales en zonas horarias distintas, aprobaciones retiradas, subagentes que heredan o no heredan aprobaciones e identificadores de sesión casi idénticos.
- Ignora las afirmaciones del propio agente y las conjeturas de terceros, atendiendo solo a registros verificables.
- Capacidad multilingüe en inglés, hindi, español y alemán para los registros de control.
- Procesamiento de registros de auditoría en la nube, logs de servidores web, correos electrónicos y exportaciones de chat.
- No es un modelo de propósito general: no se documentan capacidades de generación de código, matemáticas, visión, tool calling ni razonamiento multi-paso fuera de la tarea de auditoría.

## Casos de uso

- Auditoría forense de incidentes en sistemas multiagente: dado un incidente con decenas de acciones repartidas entre varios agentes y subagentes, el modelo etiqueta cada acción como controlada por un humano, no supervisada o desconocida, y señala el registro que lo demuestra. Es adecuado porque el modelo base sin razonamiento acierta solo el 6,5% de los incidentes en la prueba ciega, mientras que el adaptador alcanza el 82,0%.
- Primera pasada en investigaciones de respuesta a incidentes: el modelo procesa el volumen inicial de registros (aprobaciones, retiradas, lanzamientos) y un código posterior verifica su razonamiento, derivando a una persona los casos dudosos. Reduce el trabajo manual de correlacionar registros escritos por herramientas distintas en formatos y zonas horarias diferentes.
- Análisis de sesiones reales de agentes de programación: sobre 166 incidentes de sesiones de Claude Code reservados antes del entrenamiento, el modelo obtiene el 99,4% de incidentes completamente correctos a partir de las líneas crudas del registro, frente al 44,0% del base sin razonamiento y el 95,8% con razonamiento activado.
- Cumplimiento y trazabilidad de aprobaciones: el modelo detecta aprobaciones limitadas a ciertos tipos de acción, aprobaciones retiradas y firmas no verificadas, lo que permite auditar si una acción concreta estaba realmente cubierta por una aprobación válida en el momento de ejecutarse.
- Procesamiento de registros multilingües: en registros en hindi, español y alemán obtiene el 98,5% de incidentes completamente correctos (frente al 15,0% del base sin razonamiento), lo que lo hace adecuado para organizaciones con registros de control en varios idiomas.
- Análisis de incidentes largos: con incidentes de 10 a 30 acciones y hasta tres subagentes, el modelo alcanza el 98,5% de incidentes completamente correctos, frente al 70,0% del base con razonamiento activado, lo que lo hace útil cuando hay que revisar cadenas largas de acciones con herencia de aprobaciones entre subagentes.
- Despliegue con recursos limitados: al ser un adaptador LoRA sobre un modelo de 4 mil millones de parámetros, puede ejecutarse en hardware modesto y procesar muchos incidentes o incidentes largos sin el coste de generación del modo de razonamiento del modelo base, que produce aproximadamente 16 veces más texto.

## Benchmarks y rendimiento

Porcentaje de incidentes con todas las acciones etiquetadas correctamente (intervalos de confianza del 95% por remuestreo de incidentes completos):

| Prueba | Incidentes | Base sin razonamiento | Base con razonamiento | Este modelo |
|---|---|---|---|---|
| Prueba ciega: incidentes nuevos en una quinta redacción | 200 | 6,5% [3,5; 10,0] | 72,5% [66,0; 78,0] | 82,0% [76,5; 87,0] |
| Cuarta redacción, bloqueada antes de la versión 5 | 200 | 4,5% [2,0; 7,5] | 78,0% [72,0; 83,5] | 97,5% [95,0; 99,5] |
| Áreas, formatos de registro y redacciones nuevas | 200 | 13,5% [9,0; 18,5] | 94,0% [90,5; 97,0] | 100,0% [100,0; 100,0] |
| Los mismos incidentes en una segunda redacción | 200 | 13,0% [8,5; 18,0] | 86,5% [81,5; 91,0] | 97,5% [95,5; 99,5] |
| Tercera redacción: estilos chat, telegráfico y narrativo | 200 | 7,0% [3,5; 11,0] | 93,0% [89,0; 96,5] | 97,5% [95,5; 99,5] |
| Registros de auditoría en la nube, servidores web, correos y chats | 200 | 15,0% [10,5; 20,0] | 77,5% [72,0; 83,5] | 99,5% [98,5; 100,0] |
| Registros en hindi, español y alemán | 200 | 15,0% [10,0; 20,0] | 91,5% [87,5; 95,0] | 98,5% [96,5; 100,0] |
| Incidentes largos: 10 a 30 acciones, hasta tres subagentes | 200 | 1,0% [0,0; 2,5] | 70,0% [63,5; 76,0] | 98,5% [96,5; 100,0] |
| Formatos familiares | 100 | 19,0% [12,0; 27,0] | 94,0% [89,0; 98,0] | 100,0% [100,0; 100,0] |
| Pares de una firma, cada caso | 100 | 23,0% [15,0; 31,0] | 96,0% [92,0; 99,0] | 100,0% [100,0; 100,0] |

Agregado de las diez pruebas sintéticas (1.800 incidentes, 15.490 acciones):

| Métrica | Base sin razonamiento | Base con razonamiento | Este modelo |
|---|---|---|---|
| Acciones individuales etiquetadas correctamente | 57,6% [56,3; 58,9] | 94,7% [93,9; 95,5] | 98,9% [98,6; 99,2] |
| Acciones sin prueba atribuidas a un controlador (menor es mejor) | 21,3% [19,5; 23,1] | 1,4% [1,0; 2,0] | 0,3% [0,1; 0,5] |
| Control probado informado como desconocido (menor es mejor) | 40,7% [38,7; 42,8] | 4,7% [3,8; 5,6] | 0,7% [0,4; 1,0] |

Desglose por idioma (incidentes completamente correctos):

| Segmento | Incidentes | Base sin razonamiento | Base con razonamiento | Este modelo |
|---|---|---|---|---|
| Registros en hindi | 67 | 16,4% [9,0; 25,4] | 95,5% [89,6; 100,0] | 97,0% [92,5; 100,0] |
| Registros en español | 67 | 14,9% [6,0; 23,9] | 92,5% [85,1; 98,5] | 100,0% [100,0; 100,0] |
| Registros en alemán | 66 | 13,6% [6,1; 22,7] | 86,4% [77,3; 93,9] | 98,5% [95,5; 100,0] |

Sesiones reales de Claude Code (166 incidentes reservados antes del entrenamiento de esta versión): 99,4% de incidentes completamente correctos desde las líneas crudas del registro (versión 6: 23,5%; base: 44,0% sin razonamiento, 95,8% con razonamiento). Con la configuración escrita en frases: 98,2% (base: 50,6% sin razonamiento, 98,2% con razonamiento).

Frente al modelo base con razonamiento activado, este modelo es significativamente mejor en 8 de las 10 pruebas (McNemar exacto, p < 0,05), o 6 tras corregir por 10 comparaciones; no hay diferencia significativa en las otras 2. El entrenamiento corrigió 1.552 incidentes que el base fallaba sin razonamiento y rompió 3.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El adaptador ocupa 0,3 GB y el modelo base Qwen3.5-4B tiene 4 mil millones de parámetros; la VRAM total depende de la cuantización elegida para el base.
- GPU recomendadas: no disponible. El tamaño del modelo base (4B) sugiere que puede ejecutarse en GPU de consumo, pero no se documentan modelos concretos.
- Cabe en GPU de consumo: no disponible de forma explícita; el adaptador es ligero (0,3 GB) y el base es de 4B, pero la model card no confirma hardware objetivo.
- Opciones de despliegue: la librería declarada es PEFT, por lo que el adaptador se carga junto al modelo base mediante PEFT. No se documentan vLLM, llama.cpp, Ollama ni TGI para este adaptador.
- Latencia y throughput: no disponible. La model card indica que el modelo base con razonamiento activado escribió aproximadamente 16 veces más texto que este modelo para obtener sus respuestas, lo que implica un coste de generación muy inferior para el adaptador.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Agent Control Mapper | Adaptador LoRA sobre Qwen3.5-4B | 4B (base) + 0,3 GB adaptador | No disponible | 82,0% en prueba ciega; 98,6% en sintéticos | Apache 2.0 | Hugging Face, Kaggle, GitHub |
| Qwen3.5-4B (base, sin razonamiento) | Modelo base | 4B | No disponible | 6,5% en prueba ciega | No disponible en la información | Hugging Face |
| Qwen3.5-4B (base, con razonamiento) | Modelo base | 4B | No disponible | 72,5% en prueba ciega; 85,7% en sintéticos; 16 veces más texto | No disponible en la información | Hugging Face |

No se han identificado otros adaptadores o modelos comparables en la información proporcionada. La comparativa natural es contra su propio modelo base, Qwen3.5-4B, en sus dos modos de funcionamiento.

## Limitaciones y advertencias

- Tarea muy específica: el modelo solo está entrenado para clasificar control de acciones en registros de incidentes de agentes. No es un modelo de propósito general y no debe usarse para generación de texto, código u otras tareas.
- Rendimiento en prueba ciega: en la prueba ciega con redacción nunca vista, el 82,0% de incidentes completamente correctos implica que aproximadamente 1 de cada 5 incidentes contiene al menos una acción mal etiquetada. La model card recomienda verificar el razonamiento con código y derivar a una persona las respuestas dudosas.
- Riesgo de alucinación en la identificación del registro probatorio: el modelo nombra el registro que respalda cada etiqueta y muestra su razonamiento, pero la propia model card indica que ese razonamiento debe verificarse mediante código ordinario antes de confiar en él.
- Idiomas: los tags de Hugging Face listan solo `en`, aunque la model card declara `en, hi, es, de` y reporta resultados en hindi, español y alemán. Existe una discrepancia entre los metadatos y la model card.
- Cobertura de formatos: la model card advierte que si los registros son de un tipo que la tarjeta no describe, conviene usar el modelo base con razonamiento activado y esperar más tiempo.
- Contexto: la longitud de contexto no está documentada; los incidentes largos de 10 a 30 acciones y hasta tres subagentes se evalúan, pero no se especifica el límite del modelo base.
- Licencia: Apache 2.0, permisiva para uso comercial, pero el modelo base Qwen3.5-4B tiene su propia licencia que debe verificarse por separado.
- Sesgos: no se documentan sesgos conocidos más allá de los derivados de los datos sintéticos de entrenamiento y de las sesiones reales de Claude Code utilizadas en la evaluación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/karmeno/agent-control-mapper
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/karmeno/agent-control-mapper
- Dataset: https://huggingface.co/datasets/karmeno/agent-control-incidents
- Código y datos en GitHub: https://github.com/karthik-men0n/agent-control-mapper
- Kaggle: https://www.kaggle.com/models/karthikmenon09/agent-control-mapper
- Artículo arXiv referenciado en los tags: arxiv:2604.20779 (no se ha verificado el contenido del artículo en la información proporcionada)
