# ggufvault/Xiaomi-OCR-0-i1-GGUF

## Resumen

Xiaomi-OCR-0-i1-GGUF es una cuantización en formato GGUF del modelo Xiaomi-OCR-0, un modelo vision-lenguaje (VLM) especializado en OCR y comprensión de documentos desarrollado por Xiaomi Research. La cuantización la ha realizado ggufvault usando la metodología iMatrix de llama.cpp, con el perfil IQ4_XS y un proyector multimodal (mmproj) separado, pensada para despliegue local en Ollama, llama.cpp, LM Studio, Jan y Open WebUI.

El modelo base tiene 873 millones de parámetros y sigue la arquitectura Qwen3_5ForConditionalGeneration, con linaje en Qwen/Qwen3.5-0.8B-Base. Está entrenado sobre un corpus OCR-céntrico propio y se orienta a tareas de parseo de documentos, extracción de información clave y respuesta visual a preguntas, compitiendo con modelos de tamaño similar como OvisOCR2 o PaddleOCR-VL-1.6.

Su relevancia actual radica en que ofrece cifras competitivas en OmniDocBench v1.6 (96,83) y Real5-OmniDocBench (95,24) con un tamaño de 0,8B, lo que permite ejecutarlo en hardware muy modesto mediante cuantización de 4 bits, algo útil para pipelines de digitalización documental en local sin depender de APIs externas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal vision-lenguaje) |
| Parametros totales | 873M (772.845.888 segun metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_XS (iMatrix, perfil tensor-protected kaggle_27b_q8); otras cuantizaciones K-quant disponibles en ggufvault/Xiaomi-OCR-0-GGUF |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), con proyector multimodal mmproj y plantilla Jinja2 embebida |

## Arquitectura y entrenamiento

El modelo base sigue la arquitectura Qwen3_5ForConditionalGeneration, un transformer multimodal con codificador visual y proyector hacia el modelo de lenguaje, con linaje directo en Qwen/Qwen3.5-0.8B-Base. El modelo está especializado en OCR y comprensión documental, y se entrenó sobre un dataset propio denominado custom-ocr-centric-corpus. No se dispone de información sobre el número de tokens de entrenamiento, la composición detallada del dataset ni si se aplicaron fases de RLHF o DPO.

La versión cuantizada se ha generado con llama.cpp aplicando cuantización iMatrix con el perfil kaggle_27b_q8 y el corpus de calibración vlm_multimodal, que combina probes de OCR, GUI y gráficos con Bartowski v5 y teknium/OpenHermes-2.5. El objetivo del calibrado es preservar la precisión en prompts de layout OCR, análisis de gráficos, grounding de coordenadas y diálogo multimodal. La plantilla de chat es ChatML estilo Qwen con soporte de modo thinking (etiquetas think) y de tool calling mediante etiquetas tool_call.

## Capacidades

- Reconocimiento óptico de caracteres (OCR) sobre imágenes de documentos, con comprensión de layout.
- Parseo y extracción estructurada de información a partir de documentos e imágenes.
- Respuesta visual a preguntas (VQA) orientada a documentos.
- Extracción de información clave (key information extraction).
- Análisis de gráficos y grounding de coordenadas (según el perfil de calibración multimodal).
- Soporte de tool calling / function calling mediante el formato ChatML con etiquetas tool_call.
- Soporte de modo thinking (etiquetas think) en la plantilla de chat.
- Capacidades conversacionales multi-turno con imágenes (el template impone que los mensajes de sistema no contengan imágenes).
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Digitalización de facturas y albaranes: el modelo puede recibir la imagen de un documento y devolver el texto y los campos clave estructurados, aprovechando su especialización en key information extraction para automatizar contabilidad.
- Procesamiento de contratos y documentos legales: extracción de cláusulas y partes intervinientes desde imágenes o PDFs renderizados, con salida JSON para integrar en un sistema de gestión documental.
- Automatización de atención al cliente con imágenes: un usuario envía una captura de un recibo o comprobante y el modelo extrae los datos relevantes en una conversación multi-turno; el tamaño de 0,8B permite desplegarlo en servidores modestos.
- Enriquecimiento de archivos históricos escaneados: conversión de documentos en papel a texto con comprensión de layout, ejecutable en local con llama.cpp u Ollama sin enviar datos sensibles a la nube.
- Análisis de gráficos e informes: gracias al perfil de calibración orientado a chart probes, puede responder preguntas sobre gráficos de informes financieros o científicos presentados como imagen.
- Verificación de documentos en pipelines de onboarding: validación automática de DNI, certificados o formularios escaneados mediante extracción de campos y comparación con datos de entrada.
- Agente documental con tool calling: encadenar la lectura de un documento con llamadas a funciones (por ejemplo, registrar datos en una base de datos o consultar un CRM) aprovechando el soporte de function calling del chat template.

## Benchmarks y rendimiento

Resultados del modelo base (pre-cuantización) copiados de la model card de xiaomi-research/Xiaomi-OCR-0:

| Modelo | Tamaño | OmniDocBench v1.6 ↑ | Real5 ↑ | Wild ↑ |
|---|---:|---:|---:|---:|
| **Xiaomi-OCR-0** | 0,8B | **96,83** | **95,24** | **87,94** |
| TeleOCR | 1,2B | 96,87 | no disponible | 88,53 |
| OvisOCR2 | 0,8B | 96,58 | 92,29 | 87,91 |
| PaddleOCR-VL-1.6 | 0,9B | 96,33 | 93,19 | 87,36 |
| MinerU2.5-Pro | 1,2B | 95,75 | 88,94 | 87,33 |
| GLM-OCR | 0,9B | 95,22 | 90,32 | 85,08 |

No se han publicado resultados de benchmarks propios de la versión cuantizada IQ4_XS en la información disponible; las cifras anteriores corresponden al modelo base sin cuantizar.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo GGUF ocupa aproximadamente 0,6 GB, por lo que la cuantización IQ4_XS requiere en torno a 1 GB de VRAM sumando el proyector mmproj y los buffers de contexto (estimación orientativa, no publicada por el autor).
- GPU recomendadas: cualquier GPU consumer reciente; cabe holgadamente en tarjetas con 4 GB o más, como RTX 3060, RTX 4060 o superiores. Para lotes grandes o mayor paralelismo, A100 o H100 no son necesarias dado el tamaño del modelo.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU con 2-4 GB de VRAM, y también puede ejecutarse en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI (según la model card), con soporte de plantilla Jinja2 (--jinja). El repo está marcado como endpoints_compatible.
- Latencia y throughput estimados: no disponibles en la información proporcionada. Dado el tamaño (menos de mil millones de parámetros), se espera una inferencia muy rápida en hardware consumer, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Tamaño | OmniDocBench v1.6 | Real5 | Wild | Licencia | Disponibilidad |
|---|---:|---:|---:|---:|---|---|
| Xiaomi-OCR-0 (IQ4_XS, GGUF) | 0,8B | 96,83 (base) | 95,24 (base) | 87,94 (base) | Apache 2.0 | GGUF en Hugging Face (ggufvault) |
| TeleOCR | 1,2B | 96,87 | no disponible | 88,53 | no disponible | no disponible en la búsqueda |
| OvisOCR2 | 0,8B | 96,58 | 92,29 | 87,91 | no disponible | no disponible en la búsqueda |
| PaddleOCR-VL-1.6 | 0,9B | 96,33 | 93,19 | 87,36 | no disponible | no disponible en la búsqueda |

Xiaomi-OCR-0 destaca con el mejor Real5 (95,24) y Wild (87,94) del grupo comparado, quedando a 0,04 puntos de TeleOCR en OmniDocBench v1.6 pese a tener menos parámetros. Las cifras de los rivales proceden de la model card del autor; no se han verificado de forma independiente con los datos disponibles.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: como todo modelo de lenguaje generativo, puede inventar texto o campos en documentos degradados o poco legibles; se recomienda validación posterior en extracción crítica.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no están documentados en la información disponible, lo que impide garantizar cobertura multilingüe.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base xiaomi-research/Xiaomi-OCR-0 y las licencias de los datasets de calibración.
- El proyecto es reciente (creado el 29 de diciembre de 2026) y cuenta con pocas descargas (562) y un like; no hay evidencia comunitaria de producción todavía.
- La cuantización IQ4_XS introduce pérdida de precisión frente al modelo base; los benchmarks mostrados corresponden al modelo sin cuantizar.
- El chat template limita imágenes y vídeos a mensajes de usuario (no se permiten en mensajes de sistema).
- No se dispone de datos sobre longitud máxima de entrada visual, resolución soportada ni número máximo de imágenes por conversación.
- En despliegue local conviene revisar el uso de memoria con el proyector mmproj, que se distribuye por separado y debe cargarse junto al modelo.

## Enlaces

- Repositorio GGUF (IQ4_XS): https://huggingface.co/ggufvault/Xiaomi-OCR-0-i1-GGUF
- Cuantizaciones K-quant estándar: https://huggingface.co/ggufvault/Xiaomi-OCR-0-GGUF
- Modelo base: https://huggingface.co/xiaomi-research/Xiaomi-OCR-0
- Linaje upstream (Qwen3.5-0.8B-Base): https://huggingface.co/Qwen/Qwen3.5-0.8B-Base
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Perfil del cuantizador: https://huggingface.co/ggufvault
