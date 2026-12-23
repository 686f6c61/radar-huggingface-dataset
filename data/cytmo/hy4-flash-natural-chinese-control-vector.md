# cytmo/Hy4-Flash-Natural-Chinese-Control-Vector

## Resumen

`Hy4-Flash-Natural-Chinese-Control-Vector` es un vector de direccion de activacion (control vector) en formato GGUF, publicado por el usuario cytmo, disenado para modificar el estilo de generacion en chino moderno del modelo Hy4-Flash. No es un modelo de lenguaje autonomo: es un fichero de 505.792 bytes (0,48 MB) que se aplica en tiempo de inferencia sumando una direccion de 3072 dimensiones a las activaciones ocultas de las capas 16 a 33, sin alterar los pesos del modelo base.

El problema que aborda es un patron de expresiones poco naturales en chino generado por Hy4-Flash: omision de particulas gramaticales necesarias, compresion de sintagmas verbales en caracteres sueltos y fragmentacion de una misma accion en varias oraciones breves. El vector se extrae con un metodo propio denominado Mean + Anchors a partir de 22 pares de textos (original frente a revision humana) y 1.033 anclas de tokens alineadas por subsecuencia comun mas larga.

Es relevante para desarrolladores que despliegan Hy4-Flash en llama.cpp y necesitan ajustar el registro del chino sin reentrenar ni recuantizar el modelo. Su aplicacion es opcional y reversible: basta con anadir dos parametros a la linea de comandos de `llama-server` o eliminarlos para volver al comportamiento original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vector de control (activation steering) para el modelo base Hy4-Flash, arquitectura `hy_v4_flash` |
| Parametros totales | No aplica al vector; el modelo base Hy4-Flash figura con 125.952 parametros en los metadatos del Hub |
| Parametros activos | No disponible |
| Longitud de contexto | No aplica al vector; los ejemplos de uso emplean `-c 131072` en el modelo base |
| Tipos de cuantizacion | No aplica; el vector se almacena en FP32 (3072 dimensiones por capa) |
| Idiomas soportados | Chino (`zh`) |
| Licencia | No disponible |
| Formato de pesos | GGUF (`mean_anchors.gguf`, 505.792 bytes, SHA-256 `b016e8153b3b6068176242573c424234965e1824d7c42933735cffb6bc2f65ca`) |

## Arquitectura y entrenamiento

El fichero contiene direcciones de activacion por capa, almacenadas con la convencion de numeracion de llama.cpp como `direction.1` hasta `direction.41` en un modelo base de 42 capas. Cada direccion es un vector FP32 de 3072 dimensiones, normalizado individualmente con norma L2. En inferencia, llama.cpp suma el vector escalado a los estados ocultos de las capas indicadas por `--control-vector-layer-range`; el rango recomendado y evaluado es 16-33 (18 capas activas).

La extraccion sigue el metodo Mean + Anchors en cinco pasos: (1) recoleccion de texto generado por Hy4-Flash con muestreo normal, sin forzar estilo telegrafico ni penalizaciones de repeticion altas; (2) revision humana local de los fragmentos rigidos para construir 22 pares negativo/positivo, con dos rondas de revision; (3) alineacion por LCS de identificadores de token, excluyendo posiciones iniciales, particulas frecuentes, pronombres y parte de la puntuacion, hasta 1.033 anclas (11-76 por par); (4) calculo de la diferencia "revision menos original" en los estados ocultos de las cuatro corrientes residuales tras la salida de la red feed-forward de cada capa, con media interna por par y media equiponderada entre los 22 pares; (5) normalizacion L2 por capa y exportacion a GGUF. El generador estandar `llama-cvector-generator` de llama.cpp no reproduce automaticamente esta alineacion y agregacion; se uso un programa de captura de estados ocultos a medida.

## Capacidades

- Ajuste del registro y el ritmo del chino moderno generado por Hy4-Flash: introduce particulas gramaticales omitidas, evita compresiones verbales en un solo caracter y reduce la fragmentacion en oraciones cortas.
- Control escalar de intensidad mediante `--control-vector-scaled mean_anchors.gguf:<valor>`, con valores evaluados de 0.4, 0.7, 1.0 y 1.3 (0.7 recomendado como punto de partida).
- Aplicacion restringida a un rango de capas configurable (`--control-vector-layer-range 16 33`).
- Desactivacion inmediata: eliminando los dos parametros y reiniciando, el modelo base recupera su comportamiento original sin cambios en los pesos.
- No proporciona capacidades generativas propias: no hay tool calling, razonamiento multi-paso, vision, audio ni modo de pensamiento en el vector; todas esas capacidades dependen del modelo base Hy4-Flash.
- No soporta otros idiomas distintos del chino en la practica, ya que el vector se extrajo exclusivamente de pares en `zh`.

## Casos de uso

- Ajuste de estilo en asistentes conversacionales en chino: en un despliegue de `llama-server` con Hy4-Flash, anadir el vector con intensidad 0.7 mejora la naturalidad de respuestas de atencion al cliente, donde la omision de particulas y las frases telegraficas resultan especialmente visibles.
- Generacion de dialogo para narrativa y guiones: los ejemplos de la model card muestran que el vector convierte resumenes en dialogo con vocativos y explicaciones causales ("奶奶，番茄都熟透了..."), util para producir guiones de cuatro lineas o escenas breves.
- Redaccion de correos y mensajes profesionales en chino: el caso del companero que envio una tabla erronea muestra un cambio de "explicar por que actue" a "tranquilizar al interlocutor", adecuado para comunicaciones internas donde prima la cordialidad.
- Control de tono en productos de escritura asistida: el parametro de intensidad permite ofrecer al usuario un deslizador de formalidad/naturalidad entre 0.4 y 1.0 sin reentrenar ni mantener varios checkpoints.
- Evaluacion comparativa A/B de calidad linguistica: al ser un fichero de 0,48 MB y activable por parametro, permite lanzar dos instancias de llama.cpp (con y sin vector) sobre el mismo modelo y medir preferencias con evaluadores humanos.
- Despliegue en local con llama.cpp: integrable en el mismo comando que ya se usa para Hy4-Flash-Maya-S IQ2_S, incluida la configuracion de 131.072 tokens de contexto, sin coste adicional de VRAM apreciable (el vector ocupa menos de 1 MB).

## Benchmarks y rendimiento

La model card publica una evaluacion ciega del autor con dos rondas de 6 preguntas cada una, una generacion por pregunta y configuracion, puntuadas de 1 a 5 por el propio autor sin conocer los parametros:

| Configuracion | Ronda 1 (media) | Ronda 2 (media) |
|---|---:|---:|
| Sin vector | 1,33 | 1,33 |
| Mean + Anchors 0.4 | No medido | 1,67 |
| Mean + Anchors 0.7 | 3,50 | 2,83 |
| Mean + Anchors 1.0 | No medido | 3,17 |
| Mean + Anchors 1.3 | No medido | 2,17 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Las puntuaciones anteriores reflejan unicamente la preferencia personal del autor sobre la expresion en chino y no miden exactitud factual ni estabilidad en contexto largo.

## Requisitos de hardware

- VRAM adicional por el vector: despreciable, menos de 1 MB (505.792 bytes en disco, 18 capas x 3072 dimensiones x 4 bytes).
- Requisitos de VRAM, GPU recomendadas y encaje en GPU de consumo vienen determinados integramente por el modelo base Hy4-Flash en su cuantizacion concreta (los ejemplos usan Hy4-Flash-Maya-S IQ2_S); la model card no publica cifras de VRAM ni de latencia.
- Opciones de despliegue: llama.cpp, concretamente `llama-server` con los parametros `--control-vector-scaled` y `--control-vector-layer-range`. Se requiere una compilacion basada en el snapshot `30b3543c9` del repositorio, con soporte para `per_layer_token_embd.weight` sin tensor de escala independiente (tablas de embedding FP8) y con ejecucion efectiva de la suma del vector en el grafo de computo de `hy_v4_flash`.
- No hay datos publicados sobre compatibilidad con vLLM, TGI, Ollama u otros motores, ni sobre latencia o throughput.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye otros vectores de control ni modelos comparables con los que establecer una tabla de parametros, contexto, rendimiento y licencia. El propio autor advierte que el vector solo se ha validado con Hy4-Flash-Maya-S IQ2_S y que otros modelos Hy4F, cuantizaciones, ajustes finos o pesos oficiales sin modificar no han sido verificados, incluso si comparten dimension oculta de 3072.

## Limitaciones y advertencias

- Compatibilidad muy restringida: solo se ha probado con Hy4-Flash-Maya-S IQ2_S (arquitectura `hy_v4_flash`) y con pesos base a los que se aplico una ablacion de la direccion de rechazo. No se ha validado con otras cuantizaciones, ajustes finos ni pesos oficiales de Hy4-Flash.
- Requiere una compilacion especifica de llama.cpp (snapshot `30b3543c9` o posterior con soporte FP8 de embeddings y suma de vectores en el grafo de `hy_v4_flash`); en versiones sin ese soporte el vector se ignora o el modelo falla al cargar.
- La intensidad no es monotona: 1.3 rinde peor que 0.7 y 1.0 en la evaluacion del autor, y en 0.7 ya aparecen casos de exceso de particulas ("了", "呢", "吧") y acciones inverosimiles.
- Riesgo de deriva de contenido: en los ejemplos publicados el vector transforma hechos concretos (un "硬纸盒" pasa a ser "tomates de piel gruesa"), por lo que no debe usarse cuando la fidelidad al contenido sea critica.
- En el ejemplo de estilo de vida (autobus pasado de parada) el vector empeora el resultado con compresiones tipo "晨起乘车犯困"; el autor recomienda comparar con el vector desactivado antes de fijar una configuracion.
- Evaluacion sesgada y de muestra minima: dos rondas de 6 preguntas, una generacion por ajuste, puntuadas por el propio autor sin cegado respecto a la hipotesis; no hay validacion independiente.
- No se ha verificado la estabilidad en contexto largo (los ejemplos usan 131.072 tokens de ventana) ni se ha medido si mejora la exactitud factual.
- Licencia no especificada en el Hub: no hay autorizacion explicita para uso comercial; debe consultarse al autor antes de integrarlo en produccion.
- Solo chino: aplicado a otros idiomas o a texto mixto su comportamiento es impredecible y no esta documentado.
- En Windows se recomienda ruta relativa para el fichero del vector, porque el separador de intensidad y el de unidad de disco usan ambos dos puntos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/cytmo/Hy4-Flash-Natural-Chinese-Control-Vector
- Documentacion de `llama-server` en llama.cpp: https://github.com/ggml-org/llama.cpp/blob/master/tools/server/README.md
- Repositorio de llama.cpp: https://github.com/ggml-org/llama.cpp
