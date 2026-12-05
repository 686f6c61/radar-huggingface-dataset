# auRose94/Qwen2.5-32B-waeq

## Resumen

Qwen2.5-32B-waeq es una representación comprimida del checkpoint Qwen2.5-32B de Alibaba Qwen, recodificado por el desarrollador independiente auRose94 mediante la librería experimental waeq (weights-as-equations). En lugar de almacenar las matrices de pesos como números, cada página de 512 pesos se codifica como una pequeña curva monótona más coordenadas empaquetadas en bits, y cada grupo de capas incorpora además una trayectoria continua de profundidad. El objetivo es reducir el espacio en disco del modelo manteniendo la fidelidad funcional, y se distribuye en tres archivos con anchos de 6, 4 y 3 bits por parámetro.

El modelo subyacente es un transformer denso de 32.760 millones de parámetros con 64 capas, dimensión oculta de 5120 y un vocabulario de 152.064 entradas. La relevancia de esta ficha no reside en nuevas capacidades del modelo, sino en la técnica de compresión: el archivo de 6 bits ocupa 23,85 GiB frente a los 61,03 GiB del checkpoint BF16, una reducción de 2,56x, con una pérdida de perplejidad estadísticamente indistinguible de la fuente en la evaluación del autor.

La ficha se publicó en diciembre de 2026 y cuenta con cero descargas y cero likes en el momento de la consulta. La licencia es Apache 2.0, heredada del modelo base, y los pesos solo son utilizables a través de la herramienta waeq, que materializa los pesos en bf16 en el momento de la inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen2.5-32B), recodificado con waeq |
| Parametros totales | 32,76 mil millones |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | 6,25 bits/param (PCHIP), 4,25 bits/param (DCT por bloques), 3,25 bits/param (PCHIP) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | archivos propietarios .waeq (no safetensors ni GGUF); requiere waeq 0.8.0 |

## Arquitectura y entrenamiento

El modelo base Qwen2.5-32B es un transformer denso de 64 capas con hidden size 5120 y vocabulario de 152.064 tokens. No se ha reentrenado ni ajustado: la ficha es una recodificación del checkpoint original. El autor no documenta en la model card los datos de entrenamiento del modelo base ni si hubo RLHF o DPO; esa información corresponde a la ficha original de Qwen.

La innovación técnica está en el códec de páginas. El códec PCHIP representa cada página de 512 pesos como una curva cuantílica monótona de 8 nudos, con cada peso asignado a su nivel más cercano (redondeo nearest). El códec DCT aplica una transformada discreta del coseno ortonormal por bloques de 16x16 conservando todas las frecuencias, seguida de una curva cuantílica de Chebyshev de grado 7 por página de 512 coeficientes. Además, cada grupo de capas incorpora una trayectoria continua de profundidad; en esta ficha la trayectoria es la identidad y conserva todas las páginas reales. Los tensores unidimensionales se guardan en fp16 y las coordenadas toman el ancho indicado en el nombre del archivo. El formato interno es la versión 0.2.0, con 7 grupos de trayectoria y 323 tensores independientes.

## Capacidades

- Generación de texto y razonamiento general, heredados del checkpoint Qwen2.5-32B sin modificaciones funcionales.
- Continuación coherente verificada en las tres anchuras: el autor muestra una respuesta greedy correcta sobre splines cúbicos y oscilaciones de Runge incluso en el archivo de 3 bits.
- Conocimiento factual y matemático del modelo base; no se documentan capacidades adicionales específicas de esta recodificación.
- Soporte de tool calling y function calling: no documentado en la model card; depende de si la plantilla de chat del modelo base se aplica correctamente sobre los pesos reconstruidos.
- Capacidades de agente y razonamiento multi-paso: no documentadas.
- Capacidades multilingües: no disponibles; la ficha no lista idiomas.
- No se documentan modos especiales (thinking, visión, audio) en esta recodificación.

## Casos de uso

- Archivado y distribución de modelos grandes con ancho de banda limitado: el archivo de 6 bits reduce el checkpoint de 61,03 a 23,85 GiB, lo que facilita su transporte y almacenamiento en repositorios con cuotas ajustadas, a costa de requerir waeq para abrirlo.
- Evaluación de técnicas de compresión extrema: el archivo de 3 bits (12,41 GiB, 4,92x de reducción) permite estudiar el límite de degradación aceptable con una pérdida medida de +0,1941 nats y una caída de top-1 al 72,5 %.
- Investigación sobre representación de pesos como ecuaciones: los tres anchos permiten comparar códecs PCHIP frente a DCT por bloques sobre el mismo checkpoint, con métricas pareadas por token en `metrics.json`.
- Inferencia en entornos con poca memoria de almacenamiento pero RAM abundante: como los pesos se materializan en bf16 al ejecutar cada capa, el modelo puede servirse desde disco con un consumo de RAM cercano al del checkpoint completo, útil en máquinas con almacenamiento escaso.
- Reproducción de experimentos de cuantización: los hashes SHA-256 de payload y archivo permiten verificar la integridad de cada archivo antes de usarlo en un pipeline de evaluación.
- Docencia y divulgación sobre cuantización post-entrenamiento: la comparación entre 6, 4 y 3 bits con perplejidad, coseno de logits y acuerdo top-1 ofrece un caso concreto y medido para explicar el compromiso entre tamaño y calidad.

## Benchmarks y rendimiento

Evaluación teacher-forced sobre 8 pasajes fijos (1.006 tokens con este tokenizador), en CPU y bf16, con comparación pareada por token contra la fuente:

| Archivo | Tamano | bits/param | vs BF16 | PPL | Ratio PPL | dNLL vs fuente | Coseno logits | Acuerdo top-1 |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| BF16 (Qwen2.5-32B) | 61,03 GiB | 16 | 1x | 2,9854 | 1,000x | — | — | — |
| PCHIP 6 bits | 23,85 GiB | 6,25 | 2,56x | 2,9995 | 1,005x | +0,0047 ± 0,0039 | 0,9981 | 96,1 % |
| DCT 4 bits | 16,23 GiB | 4,25 | 3,76x | 3,1421 | 1,052x | +0,0512 ± 0,0129 | 0,9773 | 85,9 % |
| PCHIP 3 bits | 12,41 GiB | 3,25 | 4,92x | 3,6249 | 1,214x | +0,1941 ± 0,0270 | 0,9044 | 72,5 % |

El autor advierte que la perplejidad no es comparable entre modelos con tokenizadores distintos y que la muestra de 8 pasajes es pequeña: diferencias inferiores a dos errores estándar deben leerse como «sin diferencia medida». El 6 bits queda a 1,2 errores estándar de la fuente; el 4 bits a 4,0; el 3 bits a 7,2. Para calibrar, el mismo codificador a 3 bits cuesta un factor de 1,91 en perplejidad a Qwen3.5-9B y 2,02 a Qwen2.5-1.5B-Instruct, según el repositorio de waeq. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/RAM para inferencia: los pesos se materializan en bf16 al ejecutar cada capa, por lo que el consumo en ejecución se aproxima al del checkpoint completo (unos 61 GiB en bf16). La CLI de waeq genera en float32, lo que según el autor requeriría unos 130 GB de RAM para este modelo.
- GPU recomendadas: no documentadas; por tamaño, una GPU de 80 GB (A100, H100) o varias GPU con paralelismo tensorial serían necesarias para mantener el modelo completo en memoria de dispositivo.
- GPU de consumo: no cabe en tarjetas consumer de 24 GB (RTX 4090) ni de 48 GB sin técnicas adicionales de offload; el formato no es compatible con llama.cpp ni GGUF, por lo que no hay ruta de cuantización adicional documentada.
- Opciones de despliegue: exclusivamente la CLI de waeq 0.8.0 (`waeq inspect`, generación) y la librería Python waeq; no se documenta integración con vLLM, TGI, Ollama ni llama.cpp.
- Latencia y throughput: no disponibles; la decodificación se hace en CPU en la evaluación del autor, y no se publican cifras de rendimiento en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tamano en disco | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen2.5-32B (BF16) | 32,76 B | no disponible | 61,03 GiB | Apache 2.0 | safetensors |
| Qwen2.5-32B-waeq PCHIP 6 bits | 32,76 B | no disponible | 23,85 GiB | Apache 2.0 | .waeq |
| Qwen2.5-32B-waeq DCT 4 bits | 32,76 B | no disponible | 16,23 GiB | Apache 2.0 | .waeq |
| Qwen2.5-32B-waeq PCHIP 3 bits | 32,76 B | no disponible | 12,41 GiB | Apache 2.0 | .waeq |

La comparación relevante es interna: los tres archivos parten del mismo checkpoint y solo difieren en el códec y el ancho. Frente a cuantizaciones convencionales de 4 bits (GPTQ, AWQ) del mismo modelo base, no se dispone de datos comparativos en la información proporcionada, y las perplejidades no serían directamente comparables si cambia el tokenizador de evaluación. No se identifican en la información disponible otros modelos de la misma categoría (recodificación de pesos como ecuaciones) para comparar.

## Limitaciones y advertencias

- Dependencia total de waeq: los archivos solo se abren con waeq 0.8.0; no hay conversión a safetensors, GGUF ni otros formatos documentada, lo que limita la portabilidad y la integración con ecosistemas estándar.
- El 3 bits presenta una pérdida real y medible (+0,1941 nats, 7,2 errores estándar, top-1 del 72,5 %); no es recomendable para producción sensible a la fidelidad.
- El 4 bits pierde +0,0512 nats (4,0 errores estándar) y baja el acuerdo top-1 al 85,9 %; aceptable para tareas tolerantes, arriesgado para generación factual.
- La evaluación se basa en 8 pasajes y 1.006 tokens: muestra pequeña, sin benchmarks estándar, por lo que las conclusiones de calidad son preliminares.
- El consumo de memoria en ejecución no se reduce con el ancho almacenado: los pesos se materializan en bf16, de modo que el ahorro es de disco, no de VRAM.
- Riesgo de alucinación y sesgos: no evaluados en esta recodificación; hereda los del modelo base Qwen2.5-32B, no documentados aquí.
- Idiomas soportados no declarados en la ficha; no se puede asumir cobertura multilingüe sin verificación.
- Licencia Apache 2.0 permite uso comercial, pero la obligación de usar waeq (repositorio GitHub del autor) añade una dependencia de software externo que conviene auditar antes de desplegar.
- Integridad verificable: cada archivo incluye SHA-256 del payload y del archivo completo; conviene ejecutar `waeq inspect --verify` antes de usar los pesos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/auRose94/Qwen2.5-32B-waeq
- Modelo base Qwen2.5-32B: https://huggingface.co/Qwen/Qwen2.5-32B
- Repositorio de waeq: https://github.com/auRose94/waeq
- Versión de waeq fijada por la ficha: https://github.com/auRose94/waeq/tree/v0.8.0
