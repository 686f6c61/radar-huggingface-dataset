# micdun/ct-dense-v3-lungblue

## Resumen

ct-dense-v3-lungblue es un ajuste fino denso (todos los pesos entrenables) de Qwen/Qwen2.5-VL-3B-Instruct, publicado por el autor micdun en Hugging Face. El modelo está especializado en el análisis de tomografías computarizadas (TC): recibe volúmenes de TC codificados como vídeos de cortes axiales o como figuras individuales, y genera hallazgos, respuestas de presencia/ausencia de patología, localización, tamaño y descripciones de informe radiológico. Se entrena sobre una mezcla de tres conjuntos de datos de TC: Merlin (TC abdominal, 32.349 filas), RadGenome-ChestCT sobre volúmenes CT-RATE (24.128 filas) y figuras de TC de MultiCaRe (21.659 filas), sumando 78.136 filas y aproximadamente 293 millones de tokens.

El modelo parte de una arquitectura Qwen2.5-VL de 3B parámetros (3.754.622.976 parámetros de pesos completos según los metadatos del Hub), pensada para entrada imagen-texto y conversación multimodal. La única diferencia respecto a su predecesor ct-dense-v2-toknorm es el canal azul de los fotogramas de Merlin, sustituido por la ventana pulmonar empleada en RadGenome, de modo que la codificación de tres ventanas Hounsfield en RGB queda unificada para TC abdominal y torácico.

Es relevante ahora por su enfoque de codificación de ventanas de TC en canales RGB y su ajuste conjunto sobre tres fuentes de datos radiológicos, además de su compatibilidad con la librería estándar transformers y con text-generation-inference. Se trata de un modelo de investigación, no apto para uso clínico, y no incluye todavía evaluación con conjunto de validación reservado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal Qwen2.5-VL (image-text-to-text, segmento de vídeo para cortes axiales) |
| Parametros totales | 3.754.622.976 |
| Parametros activos | No aplica (modelo denso; todos los pesos entrenables) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos guardados en bf16) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors |
| Modelo base | Qwen/Qwen2.5-VL-3B-Instruct |
| Pipeline | image-text-to-text |
| Libreria | transformers (Qwen2_5_VLForConditionalGeneration) |
| Tamano del repositorio | 7.5 GB |

## Arquitectura y entrenamiento

El modelo mantiene la arquitectura Qwen2.5-VL de 3B parámetros del modelo base, con codificador visual para imágenes y vídeos y un generador de texto multimodal. Los volúmenes de TC se introducen como vídeos de cortes axiales desde la cabeza hasta los pies, con 64 cortes axiales a 336 píxeles y 1 fotograma por segundo en los conjuntos Merlin y RadGenome-ChestCT, o como 1 a 16 imágenes en el caso de las figuras de MultiCaRe.

El entrenamiento fue denso, de una sola época, con AdamW, tasa de aprendizaje 2e-5, 10 % de calentamiento, semilla 42, checkpointing de gradientes y lote efectivo de 192 (1 por GPU × 48 pasos de acumulación × 4 GPU), completando 407 pasos de optimizador. La pérdida es la media sobre todos los tokens supervisados de cada paso; se supervisa cada turno del asistente y se enmascaran los tokens de imagen y vídeo, los turnos del usuario y las cabeceras de rol. Los pesos se mantuvieron en float32 con autocast bf16 y se convirtieron a bf16 para el modelo publicado. La pérdida de entrenamiento terminó en torno a 0,83 (0,97 de media en la época) y no se realizó evaluación con conjunto reservado.

La innovación principal es la codificación de tres ventanas Hounsfield en los canales RGB: rojo = ventana amplia (-1024 a 1024 HU), verde = tejido blando (-150 a 250 HU) y azul = ventana pulmonar (-1350 a 150 HU). Para este modelo, el canal azul de Merlin (originalmente ventana hepática de -5 a 145 HU) se sustituyó por la ventana pulmonar, calculada a partir del canal rojo de 8 bits y no renderizada desde las exploraciones originales. Es obligatorio codificar así la TC abdominal en inferencia.

## Capacidades

- Generación de texto y respuestas analíticas a partir de imágenes y vídeos médicos (TC).
- Respuestas de sí/no sobre hallazgos radiológicos y generación de descripciones de informe.
- Soporte multi-turno en el caso de RadGenome-ChestCT: presencia de hallazgos, anomalía, localización, región, trastornos, tamaño e informe.
- Interpretación de figuras de TC individuales (1 a 16 imágenes) para generar subtítulos y hallazgos.
- Procesamiento de secuencias de vídeo de cortes axiales (64 cortes a 336 px, 1 fps).
- Conversación multimodal y generación de texto a partir de secuencias imagen-texto.
- Capacidades multilingües: no disponibles en los metadatos del modelo, aunque el modelo base Qwen2.5-VL soporta múltiples idiomas; para este ajuste no se especifican.
- Tool calling, razonamiento de agente y modo de razonamiento extendido: no documentados en la información disponible.

## Casos de uso

- Análisis de TC abdominal en investigación: el modelo recibe vídeos de 64 cortes axiales codificados en ventanas Hounsfield RGB y genera respuestas de presencia/ausencia de hallazgos y descripciones de informe; es adecuado porque fue entrenado específicamente con Merlin bajo esa codificación.
- Revisión de TC torácica CT-RATE en estudios de radiómica: soporta consultas multi-turno sobre localización, región anatómica, trastorno, tamaño y hallazgos, lo que permite construir un asistente de consulta secuencial sobre el mismo volumen.
- Catalogación automática de figuras de TC en bases de datos científicas: con 1 a 16 imágenes de entrada, genera subtítulos y hallazgos para figuras de artículos de MultiCaRe, útil para enriquecer metadatos en repositorios académicos.
- Prototipado de pipelines de soporte a la decisión radiológica: el modelo se carga con Qwen2_5_VLForConditionalGeneration sin código personalizado, y puede integrarse en prototipos de investigación antes de validar con datos propios.
- Educación y casos de estudio: generación de descripciones explicativas de hallazgos a partir de volúmenes de TC, adecuado por su capacidad de trabajar con secuencias completas de cortes axiales.
- Investigación sobre ventanas Hounsfield: el modelo unifica la codificación de ventana pulmonar entre TC abdominal y torácica, lo que permite comparar el impacto de distintas codificaciones sobre la generación de informes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

| Metrica de entrenamiento | Valor |
|---|---|
| Perdida final de entrenamiento | ~0,83 |
| Perdida media sobre la epoca | 0,97 |
| Evaluacion en conjunto reservado | No realizada |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con pesos bf16 y 3.754.622.976 parámetros, los pesos ocupan aproximadamente 7,5 GB, más la memoria de activaciones del codificador visual para secuencias de 64 cortes.
- GPU recomendadas: no disponibles en la información; el entrenamiento se realizó con 4 GPU y lote de acumulación de 48 pasos.
- Compatibilidad con GPU de consumo: no confirmada en la información; los pesos bf16 de ~7,5 GB sugieren necesidad de GPU con al menos ese margen de memoria, aunque no se especifican tarjetas concretas.
- Opciones de despliegue: transformers (clase Qwen2_5_VLForConditionalGeneration), text-generation-inference (tag text-generation-inference) y endpoints compatibles (tag endpoints_compatible). No se mencionan vLLM, llama.cpp, Ollama ni TGI con versiones concretas.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ct-dense-v3-lungblue | 3,75 B | No disponible | TC (abdominal y torácica), ajuste denso | No disponible | Hugging Face (micdun/ct-dense-v3-lungblue) |
| ct-dense-v2-toknorm | No disponible | No disponible | TC, solo difiere en el canal azul de Merlin | No disponible | Hugging Face (micdun/ct-dense-v2-toknorm) |
| Qwen/Qwen2.5-VL-3B-Instruct | ~3 B (base del ajuste) | No disponible en esta ficha | Visión-lenguaje general | No disponible en esta ficha | Hugging Face |

No se dispone de datos comparativos de rendimiento entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Modelo de investigación: no apto para uso clínico, según el propio autor.
- No se ha realizado evaluación sobre conjunto reservado ni de validación; el rendimiento empírico fuera de los datos de entrenamiento es desconocido.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no evaluado; los modelos de visión-lenguaje pueden generar descripciones plausibles no respaldadas por la imagen.
- Dependencia crítica de la codificación de entrada: usar ventanas Hounsfield incorrectas en los canales RGB produce entradas fuera de la distribución de entrenamiento; la TC abdominal debe codificarse con ventana pulmonar en el canal azul.
- Idiomas soportados no documentados en los metadatos; no se garantiza el comportamiento multilingüe del modelo base tras el ajuste.
- Restricciones de licencia para uso comercial: no disponibles; no se especifica licencia en el repositorio.
- Longitud de contexto no documentada; la cardinalidad de secuencias de vídeo queda fijada a 64 cortes a 336 px y 1 fps en los datos de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/micdun/ct-dense-v3-lungblue
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-3B-Instruct
- Version anterior: https://huggingface.co/micdun/ct-dense-v2-toknorm
- Paper, blog, repositorio o demo adicionales: no disponibles en la información proporcionada.
