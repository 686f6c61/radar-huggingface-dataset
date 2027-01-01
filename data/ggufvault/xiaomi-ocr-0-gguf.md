# ggufvault/Xiaomi-OCR-0-GGUF

## Resumen

Xiaomi-OCR-0 es un modelo vision-language de 873 millones de parametros orientado a OCR, parsing de documentos y comprension visual de documentos, desarrollado por Xiaomi Research a partir de la arquitectura `Qwen3_5ForConditionalGeneration` (linaje Qwen3.5-0.8B-Base). Resuelve el problema de extraer texto, estructura y contenido semantico de imagenes de documentos (paginas escaneadas, tablas, graficos, capturas de GUI) en entornos donde no es viable servir un VLM de gran tamano.

Esta ficha cubre la version GGUF publicada por el usuario ggufvault (`ggufvault/Xiaomi-OCR-0-GGUF`), que ofrece pesos cuantizados estaticos en formatos Q6_K, Q5_K_M y Q4_K_M junto con el proyector multimodal (`mmproj`), listos para ejecutarse en llama.cpp, Ollama, LM Studio, Jan y Open WebUI. El repositorio ocupa 2.1 GB en total y la licencia Apache 2.0 permite uso comercial sin restricciones adicionales.

Su relevancia actual radica en la relacion calidad/tamano: con 0,8B de parametros alcanza 96,83 en OmniDocBench v1.6 y 95,24 en Real5-OmniDocBench, cifras comparables o superiores a modelos de 0,9B-1,2B como TeleOCR, OvisOCR2, PaddleOCR-VL-1.6, MinerU2.5-Pro y GLM-OCR, lo que permite desplegar OCR de alta calidad en hardware de consumo o en CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal con proyector de vision, `mmproj`) |
| Parametros totales | 873M (772.845.888 segun metadatos del Hub; etiqueta del autor: 873M) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF estatico: Q6_K, Q5_K_M, Q4_K_M; variantes iMatrix/iQuants (IQ4_NL, IQ4_XS, IQ3_M, etc.) en repositorio separado |
| Idiomas soportados | no disponible (el autor no lista idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) + archivo `mmproj` para la torre de vision |

Datos adicionales del repositorio: template de chat ChatML (Qwen / Thinking-Ready) de 7.755 caracteres, compatible con `--jinja`; tokens de parada `<|im_end|>` y `<|im_start|>`; pipeline `image-text-to-text`; dataset declarado `custom-ocr-centric-corpus`.

## Arquitectura y entrenamiento

El modelo sigue la arquitectura `Qwen3_5ForConditionalGeneration`, es decir, un transformer multimodal compuesto por una torre de vision, un proyector y un backbone de lenguaje derivado de Qwen3.5-0.8B-Base. En la distribucion GGUF el componente visual se entrega como archivo `mmproj` independiente, que llama.cpp carga junto a los pesos cuantizados del modelo de lenguaje. El template de chat es compatible con el modo thinking de la familia Qwen (etiquetas think), aunque la model card no detalla si el modelo base fue entrenado explicitamente para ese modo.

Los datos de entrenamiento del modelo base no estan descritos en la informacion disponible: solo se indica el dataset `custom-ocr-centric-corpus`, sin numero de tokens, composicion, ni si se aplicaron etapas de RLHF o DPO. Para la cuantizacion, el autor de los GGUF declara un corpus de calibracion `vlm_multimodal` (mezcla de probes OCR/GUI/charts, Bartowski v5 y teknium/OpenHermes-2.5), pensado para preservar calidad en prompts de layout OCR, analisis de graficos, grounding de coordenadas y dialogo multimodal.

No se documentan innovaciones tecnicas especificas (decodificacion especulativa, atencion lineal, etc.) en la informacion proporcionada.

## Capacidades

- OCR de documentos: extraccion de texto de imagenes, con soporte implicito de layout (el autor menciona "OCR layout prompts").
- Parsing y comprension de documentos: interpretacion de estructura de paginas, tablas y graficos (dataset de calibracion con "OCR/GUI/Chart Probes").
- Visual question answering (VQA) sobre imagenes de documentos.
- Extraccion de informacion clave (key information extraction).
- Grounding de coordenadas: el autor cita "coordinate grounding" entre los propositos del calibrado, lo que sugiere capacidad de localizar elementos en la imagen.
- Dialogo multimodal multi-turno mediante template ChatML.
- Tool calling / function calling: el template incluye bloque `# Tools` con `<tools>` y respuesta `<tool_call>`, por lo que el formato esta soportado a nivel de plantilla.
- Modo thinking: el template se etiqueta como "Thinking-Ready" (etiquetas think de la familia Qwen); no se confirma en la model card que el modelo lo use de forma efectiva.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Digitalizacion masiva de archivo administrativo: procesar lotes de documentos escaneados en un servidor sin GPU dedicada usando Q4_K_M, extrayendo texto y estructura; el modelo cabe en unos pocos GB de RAM y su licencia Apache 2.0 permite uso en administracion publica sin friccion legal.
- Extraccion de campos de facturas y albaranes: combinar la capacidad de key information extraction y grounding de coordenadas para devolver pares campo-valor con su posicion en la pagina, integrable en un pipeline de contabilidad.
- Parsing de tablas y graficos financieros: los probes de chart del corpus de calibracion indican soporte para interpretar graficos; util en informes trimestrales o memorias anuales en PDF.
- Automatizacion de entrada de datos desde capturas de GUI: el modelo se calibro con "GUI calibration mix", lo que lo hace adecuado para agentes RPA que leen pantallas y localizan botones o campos por coordenadas.
- OCR en el borde (edge) o en portatil: con 0,8B de parametros y cuantizaciones Q4_K_M/Q5_K_M, puede ejecutarse en Ollama o LM Studio en un portatil moderno para digitalizar documentos localmente sin enviar datos confidenciales a la nube.
- Asistente de lectura de documentos en aplicaciones de escritorio: integrado via llama.cpp u Open WebUI, permite preguntas en lenguaje natural sobre imagenes de contratos o manuales tecnicos en conversaciones multi-turno con formato ChatML.
- Preprocesado para RAG documental: usar el modelo como extractor OCR/estructurador antes de indexar en un vector store, reduciendo coste respecto a un VLM generalista de mayor tamano.

## Benchmarks y rendimiento

Datos copiados por el autor de los GGUF desde la model card del modelo base (cifras previas a la cuantizacion):

| Modelo | Tamano | OmniDocBench v1.6 ↑ | Real5 ↑ | Wild ↑ |
|---|---:|---:|---:|---:|
| Xiaomi-OCR-0 | 0.8B | 96.83 | 95.24 | 87.94 |
| TeleOCR | 1.2B | 96.87 | no disponible | 88.53 |
| OvisOCR2 | 0.8B | 96.58 | 92.29 | 87.91 |
| PaddleOCR-VL-1.6 | 0.9B | 96.33 | 93.19 | 87.36 |
| MinerU2.5-Pro | 1.2B | 95.75 | 88.94 | 87.33 |
| GLM-OCR | 0.9B | 95.22 | 90.32 | 85.08 |

No se han publicado en la informacion disponible resultados de benchmarks de la version GGUF cuantizada (solo del modelo base sin cuantizar). Tampoco hay datos de MMLU, HumanEval ni GSM8K.

## Requisitos de hardware

- VRAM estimada (solo pesos, sin contar overhead de contexto ni buffers de vision): Q6_K en torno a 0,7-0,8 GB, Q5_K_M en torno a 0,6-0,7 GB y Q4_K_M en torno a 0,5-0,6 GB, mas el `mmproj` (no se indica su tamano exacto; el repo completo ocupa 2,1 GB con todas las variantes).
- Cabe en cualquier GPU de consumo actual: RTX 3060 12 GB, RTX 4060 8 GB, RTX 4090, e incluso GPUs integradas o CPU con unos pocos GB de RAM libre.
- GPU de datacenter (A100, H100) innecesarias para inferencia; solo tendrian sentido para servir muchas peticiones concurrentes en paralelo.
- Despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI (mencionados por el autor); tambien es posible usar transformers con los pesos originales del modelo base.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | OmniDocBench v1.6 | Real5 | Wild | Licencia | Disponibilidad |
|---|---:|---|---:|---:|---:|---|---|
| Xiaomi-OCR-0 (GGUF) | 0.8B | no disponible | 96.83 | 95.24 | 87.94 | Apache 2.0 | Hugging Face (GGUF y original) |
| TeleOCR | 1.2B | no disponible | 96.87 | no disponible | 88.53 | no disponible | no disponible en la informacion |
| OvisOCR2 | 0.8B | no disponible | 96.58 | 92.29 | 87.91 | no disponible | no disponible en la informacion |
| PaddleOCR-VL-1.6 | 0.9B | no disponible | 96.33 | 93.19 | 87.36 | no disponible | no disponible en la informacion |
| MinerU2.5-Pro | 1.2B | no disponible | 95.75 | 88.94 | 87.33 | no disponible | no disponible en la informacion |
| GLM-OCR | 0.9B | no disponible | 95.22 | 90.32 | 85.08 | no disponible | no disponible en la informacion |

Xiaomi-OCR-0 destaca en Real5 (95,24, el mejor de la tabla) y queda a 0,04 puntos de TeleOCR en OmniDocBench v1.6 pese a tener un 33% menos de parametros. La comparativa de licencias y contexto no puede completarse por falta de datos de los modelos competidores.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; al estar especializado en OCR y documentos, es previsible un rendimiento limitado en tareas generales de lenguaje o vision fuera de ese dominio.
- Riesgo de alucinacion: como todo VLM, puede inventar texto en imagenes de baja calidad o confundir caracteres; no hay evaluaciones de tasa de alucinacion publicadas.
- Idiomas: la model card no declara idiomas soportados, por lo que no se puede garantizar el rendimiento en castellano u otras lenguas distintas de las usadas en `custom-ocr-centric-corpus`.
- Longitud de contexto: no disponible; esto impide planificar documentos muy largos sin troceado previo.
- Cuantizacion: los benchmarks publicados corresponden al modelo base sin cuantizar; las versiones Q4_K_M/Q5_K_M/Q6_K pueden degradar ligeramente la precision en OCR de texto pequeno o tablas densas. Conviene validar con una muestra propia antes de produccion.
- Licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion y aviso de cambios; no impone restricciones de uso adicionales conocidas.
- El repositorio GGUF es una cuantizacion de terceros (ggufvault), no oficial de Xiaomi; la trazabilidad de la calibracion depende del autor de la cuantizacion.
- El archivo `mmproj` es imprescindible para el modo multimodal: cargar solo el GGUF de lenguaje desactiva la vision.
- La plantilla de chat incluye soporte de thinking y tool calling, pero no hay evidencia publicada de que el modelo base aproveche esas capacidades de forma fiable.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Xiaomi-OCR-0-GGUF
- Modelo base: https://huggingface.co/xiaomi-research/Xiaomi-OCR-0
- Linaje upstream: https://huggingface.co/Qwen/Qwen3.5-0.8B-Base
- Variantes iMatrix/iQuants: https://huggingface.co/ggufvault/Xiaomi-OCR-0-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Activos graficos del modelo base: https://huggingface.co/xiaomi-research/Xiaomi-OCR-0/resolve/main/assets/omni-parameters.png , https://huggingface.co/xiaomi-research/Xiaomi-OCR-0/resolve/main/assets/vqa-parameters.png , https://huggingface.co/xiaomi-research/Xiaomi-OCR-0/resolve/main/assets/real5-parameters.png
