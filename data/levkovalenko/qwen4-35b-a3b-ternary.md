# levkovalenko/Qwen4-35B-A3B-Ternary

## Resumen

Qwen4-35B-A3B-Ternary (v5 balanced-refit) es un checkpoint de investigación publicado por levkovalenko bajo la etiqueta Ternary Lab, derivado del modelo Qwen4-35B-A3B-FP8 de Qwen Team mediante una cuantización ternaria personalizada. Se trata de un modelo de mezcla de expertos (MoE) con 35.000 millones de parámetros totales y 3.000 millones activos por token, cuyo peso textual ha sido convertido a un formato propietario de planos ternarios con escalas por bloque y correcciones aprendidas.

Su relevancia radica en explorar si una representación de muy baja precisión (ternaria, con bloques de 128 pesos en 28 bytes por plano) puede preservar parte de las capacidades del modelo original. El paquete no es un runtime de inferencia: contiene únicamente los pesos en un layout denominado `ternary-lab-v5` que los cargadores estándar de Transformers y vLLM no pueden ejecutar directamente. Está pensado para inspección de pesos y estudio de técnicas de cuantización.

El resultado ocupa 8,995 GiB en 105 ficheros safetensors y omite el tower de visión, el módulo MTP y la tabla de embeddings n-gram (Engram, unos 19,07 GiB) que deben obtenerse por separado del checkpoint original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) transformer, 40 capas, 10.240 expertos enrutados |
| Parametros totales | 35.000 millones (denominacion del modelo base) |
| Parametros activos | 3.000 millones (denominacion del modelo base) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Ternaria por planos con escalas por bloque de 128 pesos (28 bytes por plano), 3 o 4 planos ternarios balanceados en pesos densos, correccion de rango 64 por bloque; algunos pesos sensibles en mayor precision |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (105 ficheros, 9.658.205.276 bytes / 8,995 GiB), layout propietario `ternary-lab-v5` |

## Arquitectura y entrenamiento

El modelo parte de Qwen4-35B-A3B-FP8, un MoE de 40 capas con 10.240 expertos enrutados. Ternary Lab ha convertido las proyecciones gate, up y down de forma conjunta a un esquema de planos ternarios: cada grupo de 128 pesos se almacena en 28 bytes por plano, y se aplica una correccion de rango 64 por bloque almacenada en `correction.safetensors`. Un subconjunto de 465 expertos recibe un segundo plano adicional (ficheros con prefijo `extra-`), mientras que las matrices densas emplean tres o cuatro planos ternarios balanceados. Algunos pesos sensibles permanecen en mayor precision, de modo que varias matrices resultan tener mas de tres niveles efectivos.

No se menciona entrenamiento desde cero ni datos de entrenamiento en la informacion disponible. La conversion produce un paquete de 8,995 GiB en 105 ficheros safetensors, con `index.json` (hashes, perfil y asignacion de expertos) y `schema.json` (formas, indice de origen y parametros externos). Se incluye un lector CPU en NumPy (`inspect_checkpoint.py`, Python 3.11+) que fue comparado con el decodificador C++ del laboratorio para tres expertos en las capas 0, 37 y 39, con una diferencia absoluta maxima observada de 1,20e-7 o inferior. El autor advierte que esta prueba no constituye una verificacion de equivalencia de extremo a extremo.

## Capacidades

- Investigacion y auditoria de cuantizacion ternaria: inspeccion de pesos, escalas y correcciones por bloque en 10.240 expertos y 40 capas.
- Decodificacion de expertos individuales en CPU mediante el lector NumPy proporcionado.
- Generacion de texto: no disponible de forma nativa, ya que el paquete no incluye un runtime de inferencia completo y requiere tokenizador, configuracion y tabla Engram del checkpoint original.
- Tool calling / function calling: no disponible en este paquete.
- Agentes y razonamiento multi-paso: no disponible en este paquete.
- Capacidades multilingues: no disponibles.
- Vision: omitida, el tower de vision no forma parte del paquete.
- Modo de pensamiento (MTP): omitido del paquete.

## Casos de uso

- Auditoria de pesos cuantizados: desarrolladores que estudian tecnicas de cuantizacion extrema pueden inspeccionar planos ternarios, escalas y correcciones por bloque en los 40 ficheros base y los ficheros `extra-` de los 465 expertos con segundo plano.
- Investigacion en inferencia de bajo bit: el formato permite evaluar combinaciones de planos ternarios y correcciones de rango 64 antes de desarrollar kernels especificos.
- Reproduccion de experimentos de cuantizacion: `index.json` y `schema.json` documentan hashes, formas y asignacion de expertos, lo que facilita la reproduccion de la conversion desde Qwen4-35B-A3B-FP8.
- Validacion de decodificadores: el lector NumPy sirve de referencia para comparar la implementacion C++ del laboratorio o terceras implementaciones (diferencia documentada de 1,20e-7).
- Estudio de compensacion precision-rendimiento: los resultados publicados (MMLU-Pro 5.857/12.032 frente a 6.210/12.032 del FP8) permiten analizar la perdida de calidad segun la tarea.
- Formacion en tecnicas de cuantizacion: como ejemplo documentado de layout ternario con planos adicionales para expertos sensibles, util en cursos o proyectos de ingenieria de modelos.

## Benchmarks y rendimiento

| Evaluacion | Source FP8 | v5 serving export |
|---|---|---|
| MMLU-Pro | 6.210 / 12.032 | 5.857 / 12.032 |
| HumanEval | 154 / 164 | 123 / 164 |
| MERA (6 subconjuntos) | 888 / 1.867 | 770 / 1.867 |

Estas mediciones proceden de prompts emparejados del propio laboratorio. La evaluacion de serving v5 convirtio los pesos de expertos a FP8 y uso la ruta de correccion del laboratorio, por lo que no miden el rendimiento de kernels ternarios nativos. La evaluacion mas amplia se detuvo tras 14.375 de 21.150 peticiones programadas. El perfil v5 se selecciono con 384 preguntas de MMLU-Pro, por lo que el resultado completo de MMLU-Pro no es independiente de la seleccion de modelo. La linea base FP8 se ejecuto en el mismo proyecto y no corresponde a las puntuaciones publicadas por Qwen Team.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El autor indica que el tamano de fichero (8,995 GiB) no predice la VRAM de inferencia ni el throughput, ya que dependen de la cache KV, activaciones, areas de trabajo y de la conversion a otra precision.
- GPU recomendadas: no disponibles; los pesos requieren un cargador personalizado que no existe en Transformers ni en vLLM.
- GPU consumer: no disponible. El paquete no es ejecutable directamente con los cargadores estandar.
- Opciones de despliegue: ninguna directa. El paquete incluye un lector CPU en NumPy (`inspect_checkpoint.py`, Python 3.11+) para inspeccion de expertos, no para generacion de lenguaje. vLLM y Transformers no cargan el layout `ternary-lab-v5`.
- Latencia y throughput estimados: no disponibles. No se han publicado mediciones con kernels ternarios nativos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-Ternary (v5) | 35B totales / 3B activos (denominacion base) | No disponible | Apache 2.0 | Checkpoint de investigacion, requiere runtime personalizado |
| Qwen4-35B-A3B-FP8 | 35B totales / 3B activos (denominacion base) | No disponible | Apache 2.0 | Cargable en Transformers y vLLM |
| Otros modelos MoE de ~35B en cuantizacion agresiva | No disponible | No disponible | No disponible | No disponible |

La comparativa relevante es con el modelo del que deriva: el original FP8 obtiene 6.210/12.032 en MMLU-Pro y 154/164 en HumanEval, frente a 5.857/12.032 y 123/164 del export v5, respectivamente. Sin embargo, ambas evaluaciones comparten proyecto y los resultados no equivalen a las puntuaciones oficiales de Qwen Team.

## Limitaciones y advertencias

- El paquete no es ejecutable: requiere un runtime personalizado para el layout `ternary-lab-v5`, ademas de tokenizador, configuracion y tabla Engram (~19,07 GiB) obtenidos por separado.
- Omite el tower de vision y el modulo MTP, por lo que no reproduce las capacidades multimodales ni el modo de pensamiento del modelo base.
- La evaluacion v5 se detuvo en 14.375 de 21.150 peticiones y el perfil se selecciono con 384 preguntas de MMLU-Pro, lo que introduce sesgo en la cifra de MMLU-Pro.
- Las metricas publicadas usan conversion a FP8 y la ruta de correccion del laboratorio; no demuestran rendimiento ternario nativo.
- El autor descarta explicitamente conservar un 90% de la calidad de la linea base: MMLU-Pro pierde 353 puntos sobre 12.032 y HumanEval 31 puntos sobre 164.
- La comprobacion del decodificador NumPy se limita a tres expertos (capas 0, 37 y 39) y no valida la equivalencia de extremo a extremo.
- No se han publicado datos de idiomas, contexto, sesgos ni alucinacion para este paquete.
- Es una publicacion de investigacion independiente, no un checkpoint oficial de Qwen; el uso en produccion requeriria validacion adicional y desarrollo de kernels.
- Licencia Apache 2.0, con atribucion al trabajo original de Qwen Team y cambios de Ternary Lab.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/levkovalenko/Qwen4-35B-A3B-Ternary
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Lector CPU incluido en el repositorio: `inspect_checkpoint.py`
- Metadatos de conversion: `index.json` y `schema.json` en el repositorio
