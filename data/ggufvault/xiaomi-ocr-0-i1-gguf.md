# ggufvault/Xiaomi-OCR-0-i1-GGUF

## Resumen
Xiaomi-OCR-0-i1-GGUF es una conversión a formato GGUF del modelo multimodal Xiaomi-OCR-0 (familia Qwen3.5), publicada por el usuario ggufvault con cuantización IQ4_XS para llama.cpp. El modelo base, desarrollado por Xiaomi Research, está diseñado para OCR y comprensión de documentos: extracción de texto de imágenes, parsing de layout, VQA sobre documentos y grounding de coordenadas. Con 772,8 millones de parámetros en los metadatos del Hub (la model card declara 873M), pertenece a la categoría de modelos de visión y lenguaje compactos que caben en GPUs de consumo. Su relevancia radica en que ofrece OCR de alta precisión (96,83 en OmniDocBench v1.6) en un tamaño reducido, ahora disponible en GGUF para despliegue local con Ollama, llama.cpp o LM Studio. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (multimodal imagen-texto) |
| Parametros totales | 772.845.888 segun metadatos del Hub (873M segun la model card) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_XS con iMatrix (esta repo); Q8_0, Q6_K, Q5_K_M, Q4_K_M en ggufvault/Xiaomi-OCR-0-GGUF |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (apache-2.0) |
| Formato de pesos | GGUF (llama.cpp, con mmproj para la parte de visión) |

## Arquitectura y entrenamiento
El modelo sigue la arquitectura Qwen3_5ForConditionalGeneration, un transformer multimodal que procesa imágenes y texto para tareas de image-text-to-text. Los pesos se han cuantizado a IQ4_XS mediante iMatrix, con un perfil de tensores protegidos (`kaggle_27b_q8`) y el corpus de calibración `vlm_multimodal`, compuesto por sondas de OCR, GUI y gráficos, más Bartowski v5 y teknium/OpenHermes-2.5. La parte visual se distribuye como archivo mmproj separado, necesario para la inferencia multimodal en llama.cpp.

El entrenamiento del modelo base se realizó sobre un dataset denominado `custom-ocr-centric-corpus`; no se especifican el número de tokens ni si hubo fases de RLHF o DPO. El modelo base desciende de Qwen/Qwen3.5-0.8B-Base y la plantilla de chat es ChatML con soporte de etiquetas think.

## Capacidades
- OCR y extracción de texto de documentos e imágenes.
- Parsing de layout y comprensión de documentos (document-parsing, document-understanding).
- Visual question answering sobre documentos, gráficos y capturas.
- Extracción de información clave (key information extraction).
- Grounding de coordenadas y análisis de gráficos segun el corpus de calibración.
- Soporte de tool calling / function calling mediante plantilla ChatML.
- Conversación multi-turno con formato ChatML compatible con `--jinja`.
- Cabecera de etiquetas think ready para modo razonamiento.

## Casos de uso
- Digitalización de facturas y albaranes: extracción de campos clave (totales, fechas, proveedor) mediante prompts de key information extraction, aprovechando su entrenamiento específico en OCR de documentos.
- Procesamiento en lote de documentos escaneados: ejecución local con llama.cpp u Ollama sin depender de APIs en la nube, adecuado para datos sensibles.
- VQA sobre gráficos e informes: responder preguntas numéricas o de tendencias sobre gráficas gracias a la calibración en chart analysis.
- Automatización de interfaces (GUI grounding): localizar elementos en capturas de pantalla mediante prompts de coordenadas para agentes de automatización.
- Extracción de texto en aplicaciones de accesibilidad: convertir imágenes en texto legible y estructurado para lectores de pantalla.
- Asistente de atención al cliente sobre documentación: chats multi-turno con ChatML para resolver dudas sobre manuales o contratos adjuntos como imagen.
- Pipelines de CI/CD documental: integración con LM Studio o Open WebUI para validar y extraer metadatos de documentos en flujos automatizados.

## Benchmarks y rendimiento
La model card copia los resultados del modelo base (pre-cuantización) de la ficha de xiaomi-research/Xiaomi-OCR-0. No se han publicado resultados de benchmarks del GGUF cuantizado IQ4_XS en la información disponible.

| Modelo | Tamaño | OmniDocBench v1.6 ↑ | Real5 ↑ | Wild ↑ |
|:--|--:|--:|--:|--:|
| Xiaomi-OCR-0 | 0.8B | 96.83 | 95.24 | 87.94 |
| TeleOCR | 1.2B | 96.87 | — | 88.53 |
| OvisOCR2 | 0.8B | 96.58 | 92.29 | 87.91 |
| PaddleOCR-VL-1.6 | 0.9B | 96.33 | 93.19 | 87.36 |
| MinerU2.5-Pro | 1.2B | 95.75 | 88.94 | 87.33 |
| GLM-OCR | 0.9B | 95.22 | 90.32 | 85.08 |

## Requisitos de hardware
- VRAM estimada: inferior a 1 GB con IQ4_XS (el repo ocupa 0,6 GB), más la memoria del mmproj visual; cómodo en menos de 2 GB en total.
- GPU recomendadas: RTX 3060, RTX 4060, RTX 4090, A100, H100; también viable en CPU con llama.cpp.
- Cabe en cualquier GPU de consumo con al menos 2 GB de VRAM libre, y en Apple Silicon.
- Despliegue con llama.cpp, Ollama, LM Studio, Jan y Open WebUI; requiere cargar el mmproj para visión.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (OmniDocBench v1.6) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xiaomi-OCR-0 (IQ4_XS) | 0.8B | no disponible | 96.83 (base) | Apache 2.0 | GGUF en ggufvault |
| OvisOCR2 | 0.8B | no disponible | 96.58 | no disponible | no disponible |
| PaddleOCR-VL-1.6 | 0.9B | no disponible | 96.33 | no disponible | no disponible |
| GLM-OCR | 0.9B | no disponible | 95.22 | no disponible | no disponible |

## Limitaciones y advertencias
- Los benchmarks corresponden al modelo base en precisión completa; la cuantización IQ4_XS puede reducir la precisión de OCR, especialmente en textos pequeños o densos.
- Riesgo de alucinación en campos ausentes o documentos degradados; conviene validar la extracción en producción.
- Idiomas soportados no documentados; el rendimiento multilingüe no está confirmado.
- Longitud de contexto no disponible; documentos muy extensos pueden requerir segmentación.
- El despliegue multimodal exige usar el archivo mmproj junto al GGUF; sin él, el modelo no procesa imágenes.
- Licencia Apache 2.0 permite uso comercial, pero el aviso no garantiza exactitud de resultados en aplicaciones críticas.

## Enlaces
- Repositorio GGUF: https://huggingface.co/ggufvault/Xiaomi-OCR-0-i1-GGUF
- Modelo base: https://huggingface.co/xiaomi-research/Xiaomi-OCR-0
- Cuantizaciones K: https://huggingface.co/ggufvault/Xiaomi-OCR-0-GGUF
- Linaje Qwen3.5: https://huggingface.co/Qwen/Qwen3.5-0.8B-Base
- llama.cpp: https://github.com/ggml-org/llama.cpp
