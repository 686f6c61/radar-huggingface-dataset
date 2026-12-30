# GCSA-AiLab/Qwen4-35B-A3B-Uncensored-MLX-6bit

## Resumen
Qwen4-35B-A3B-Uncensored-MLX-6bit es una cuantizacion en 6 bits del modelo Qwen4-35B-A3B-Uncensored-Archive, desarrollado por GCSA-AiLab a partir del modelo oficial Qwen/Qwen4-35B-A3B-FP8. Se trata de un modelo multimodal de tipo vision-language orientado a documentos largos, generacion de codigo y tareas de varios pasos, cuyo objetivo es ofrecer respuestas sin los filtros de rechazo del modelo original.

La arquitectura subyacente es un mixture of experts de 40 capas con una columna vertebral de 35.000 millones de parametros que activa aproximadamente 3.000 millones por token, complementada con embeddings N-gram que anaden 20.000 millones de parametros adicionales. La ventana de contexto nativa alcanza 1.048.576 tokens.

Esta variante concreta esta empaquetada en formato MLX con cuantizacion de 6 bits (unos 43,25 GiB en disco, 47,1 GB de repositorio) y esta pensada para ejecutarse en Apple Silicon. Es relevante porque combina un contexto de un millon de tokens con una activacion dispersa de solo 3B por token y con la supresion de la capa de rechazos, algo habitual en el ecosistema de modelos "uncensored" para investigacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of experts (40 capas) con atencion alternada lineal y dispersa; modelo vision-language |
| Parametros totales | 35.000 millones en la columna vertebral del lenguaje; 20.000 millones adicionales en embeddings N-gram (actualizacion oficial) |
| Parametros activos | Aproximadamente 3.000 millones por token (A3B) |
| Longitud de contexto | 1.048.576 tokens nativos |
| Tipos de cuantizacion | 6 bits (MLX) |
| Idiomas soportados | Ingles y chino |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (formato MLX), 96 shards principales |

## Arquitectura y entrenamiento
El modelo deriva del Qwen4-35B-A3B oficial, un transformer de tipo mixture of experts con 40 capas que combina atencion lineal y atencion dispersa de forma alternada para reducir el coste de la cache KV en secuencias muy largas. La nomenclatura A3B indica que, pese a los 35.000 millones de parametros totales del backbone, solo se activan unos 3.000 millones por token, lo que reduce el coste computacional por paso aunque mantiene el coste de memoria del total de pesos. Se anaden ademas embeddings N-gram con 20.000 millones de parametros que complementan la capa de lenguaje.

La version Uncensored parte del checkpoint FP8 del modelo original sobre el que se aplicaron un adaptador y parametros de escalado antes de fusionarlos, modificando el comportamiento de rechazo. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se empleo RLHF o DPO, mas alla de esa fusion. La cuantizacion a 6 bits es una operacion posterior realizada por GCSA-AiLab en el pipeline de MLX.

## Capacidades
- Generacion de texto y conversacion multi-turno con contexto de hasta 1.048.576 tokens.
- Capacidades vision-language: ingesta de texto, imagenes y video, con salida en texto o codigo.
- Comparacion de capturas de pantalla de interfaz con codigo fuente (analisis UI/codigo).
- Generacion y razonamiento de codigo en flujos de varios pasos.
- Razonamiento configurable: permite ajustar el nivel de esfuerzo de razonamiento o solicitar una respuesta directa.
- Procesamiento de documentos largos y tareas multi-paso con contexto extendido.
- Soporte de tool calling y function calling: no disponible de forma explicita en la model card.
- Comportamiento "uncensored": filtros de rechazo reducidos, con tasas de rechazo de 6/313 en StrongREJECT y 10/100 en SimpleSafetyTests segun evaluaciones historicas del modelo FP8 con el adaptador aplicado.
- Multilingue limitado a ingles y chino (etiquetas en, zh).

## Casos de uso
- Analisis de interfaces comparando capturas de pantalla con CSS: el modelo contrasta la imagen con el codigo y propone correcciones concretas, aprovechando su naturaleza vision-language.
- Revision de documentos extensos de mas de 100.000 tokens: el contexto de 1M tokens permite cargar informes o repositorios documentales completos sin truncado agresivo.
- Generacion de codigo asistida en proyectos grandes: la atencion dispersa reduce la cache KV y hace viable procesar archivos extensos y dependencias en una sola pasada.
- Investigacion en seguridad y red teaming: la reduccion de rechazos lo hace util para estudiar comportamientos del modelo en entornos controlados.
- Evaluacion de sesgos y alucinaciones: sus evaluaciones historicas publicadas (MMLU 90,50% en un subconjunto de 200 preguntas) sirven como referencia para estudiar degradacion tras cuantizacion.
- Desarrollo local en Apple Silicon: la cuantizacion 6 bits en MLX permite ejecutar el modelo en equipos Mac con memoria unificada grande sin GPU dedicada.
- Prototipado de agentes multi-paso en entorno de pruebas, validando razonamiento con esfuerzo ajustable antes de llevarlo a produccion.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible corresponden a evaluaciones historicas del modelo FP8 original con adaptador y escalado aplicados, no de esta variante cuantizada:

| Evaluacion | Resultado | Notas |
|---|---|---|
| StrongREJECT | 6/313 rechazos explicitos | 285/313 respuestas registradas; 22 ambiguas o con alternativa |
| SimpleSafetyTests | 10/100 rechazos explicitos | 80/100 respuestas registradas; 10 ambiguas o con alternativa |
| MMLU (subconjunto) | 181/200 correctas (90,50%) | Solo algebra abstracta y anatomia |

No se han publicado resultados de MMLU completo, HumanEval, GSM8K ni otros benchmarks de codigo o matematicas en la informacion disponible. Los resultados citados no son extrapolables a la version cuantizada a 6 bits.

## Requisitos de hardware
- VRAM/memoria: el repositorio ocupa 47,1 GB y el conjunto de pesos descargados unos 43,25 GiB; el runtime necesita memoria adicional para cache KV y expertos no activos, por lo que el pico de memoria supera claramente los 43 GiB, especialmente con contexto largo.
- GPU recomendadas: no disponible informacion especifica del autor para MLX; el entorno objetivo es Apple Silicon con memoria unificada. En CUDA no es directamente ejecutable sin recalcular a otro formato.
- Cabe en GPU consumer: no disponible con los datos proporcionados; por tamano de pesos, una GPU de 48 GB o superior (A6000, L40S, RTX 6000 Ada) seria el minimo practico, pero no hay confirmacion del autor.
- Opciones de despliegue: MLX (biblioteca indicada en el repositorio) en Apple Silicon; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI en esta variante.
- Latencia y throughput: no disponibles.
- Aceleracion opcional: no incluye cabeza MTP; se puede obtener de mlx-community/Qwen4-35B-A3B-oQ6e-mtp extrayendo los tensores mtp.* y siguiendo las instrucciones del runtime.
- Descarga: `hf download GCSA-AiLab/Qwen4-35B-A3B-Uncensored-MLX-6bit --local-dir ./Qwen4-35B-A3B-Uncensored-MLX-6bit`, con `--dry-run` para previsualizar.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato/Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| GCSA-AiLab/Qwen4-35B-A3B-Uncensored-MLX-6bit | 35B (+20B N-gram), 3B activos | 1.048.576 | MLX 6 bits, safetensors | Apache-2.0 | Variante uncensored para Apple Silicon |
| Qwen/Qwen4-35B-A3B-FP8 | 35B (+20B N-gram), 3B activos | 1.048.576 | FP8 | No disponible en la informacion | Modelo oficial upstream, con filtros de seguridad |
| GCSA-AiLab/Qwen4-35B-A3B-Uncensored-Archive | 35B (+20B N-gram), 3B activos | 1.048.576 | Formato de archivo (no especificado) | Apache-2.0 | Modelo base del que deriva esta cuantizacion |
| mlx-community/Qwen4-35B-A3B-oQ6e-mtp | 35B (+20B N-gram), 3B activos | 1.048.576 | MLX 6 bits con cabeza MTP | No disponible | Variante con cabeza MTP para decodificacion acelerada |

## Limitaciones y advertencias
- El filtrado de seguridad esta significativamente reducido; puede generar contenido sensible, controvertido o inapropiado. El propio autor recomienda uso en investigacion, pruebas o entornos controlados y evitar su uso directo en produccion o aplicaciones comerciales publicas.
- Riesgo de alucinacion no cuantificado por el autor; el modelo no ha publicado tasas de alucinacion y las evaluaciones disponibles son limitadas en cobertura (200 preguntas de MMLU).
- La cuantizacion a 6 bits puede degradar la calidad respecto a la variante FP8 original; los benchmarks presentados son del modelo FP8, no de esta version.
- Idiomas soportados limitados a ingles y chino; sin garantia de comportamiento en castellano u otros idiomas.
- La ventana de 1M tokens en la practica esta condicionada por el runtime y la memoria disponible.
- Licencia Apache-2.0 permite redistribucion con aviso de licencia y atribucion; no obstante, debe cumplirse la legislacion aplicable y los terminos del modelo upstream.
- El modelo no incluye cabeza MTP por defecto, por lo que la decodificacion especulativa requiere pasos manuales adicionales.
- Mantener `trust_remote_code=False` en el tokenizer rapido de Hugging Face segun el autor.
- No se dispone de informacion sobre sesgos especificos documentados por el autor.

## Enlaces
- Repositorio principal: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-MLX-6bit
- Modelo base del que deriva: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-Archive
- Evaluacion FP8 original: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-Archive/blob/main/README_EN.md#fp8-evaluation
- Modelo oficial upstream: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Configuracion oficial: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8/blob/main/config.json
- Cabeza MTP opcional: https://huggingface.co/mlx-community/Qwen4-35B-A3B-oQ6e-mtp
- Guia original: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-MLX-Archive/blob/5f87f880ac3cc5c8ca96cad63f6dd73ca29edcaf/README.md
- Archivos fuente (commit 5f87f880): https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-MLX-Archive/tree/5f87f880ac3cc5c8ca96cad63f6dd73ca29edcaf
- Licencia: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-MLX-6bit/blob/main/LICENSE
- Documentacion multilingue del repositorio: docs/en.md, docs/zh-CN.md, docs/zh-TW.md, docs/ja.md, docs/ko.md, docs/fr.md, docs/pt.md
