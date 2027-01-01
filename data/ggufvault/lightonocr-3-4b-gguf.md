# ggufvault/LightOnOCR-3-4B-GGUF

## Resumen
LightOnOCR-3-4B-GGUF es el paquete de cuantizaciones GGUF estáticas del modelo multimodal LightOnOCR-3-4B, publicado por el usuario ggufvault a partir del modelo original lightonai/LightOnOCR-3-4B. El modelo está orientado a OCR, comprensión de documentos, grounding visual, tablas y formularios, y se distribuye en formato GGUF con un proyector multimodal (mmproj) para su uso en entornos locales como llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

La arquitectura es Qwen3_5ForConditionalGeneration, con 4,54 millones de parámetros declarados en la ficha del autor y 4.205.751.296 parámetros de pesos completos según los metadatos del Hub. La ficha no proporciona la longitud de contexto ni los idiomas soportados.

Es relevante ahora porque permite ejecutar un modelo VLM de 4B con capacidades OCR y de grounding visual fuera de la nube, con cuantizaciones Q6_K, Q5_K_M y Q4_K_M, bajo licencia Apache 2.0, lo que facilita pipelines de extracción documental en local con requisitos de hardware moderados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration |
| Parámetros totales | 4,54B (la ficha del autor; 4.205.751.296 pesos completos según los metadatos del Hub) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q6_K, Q5_K_M, Q4_K_M (GGUF estáticas); variantes ponderadas IQ4_NL, IQ4_XS, IQ3_M en repositorio aparte |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) + mmproj; el modelo base también está en safetensors |

## Arquitectura y entrenamiento
Se trata de un modelo de visión-lenguaje de 4,54B parámetros basado en la arquitectura Qwen3_5ForConditionalGeneration con implementación multimodal a través de un proyector (mmproj). Llama la atención que los metadatos hablan de 4.205.751.296 parámetros en los pesos completos del Hub, mientras que el autor declara 4,54B, probablemente contando el proyector de visión y módulos auxiliares; no se detalla la composición exacta.

La cuantización se realizó con llama.cpp mediante GGUF estáticas. El corpus de calibración, según el autor, se denomina vlm_multimodal y combina VLM OCR/GUI/Chart Probes, Bartowski v5 y teknium/OpenHermes-2.5, con el fin de preservar prompts de layout OCR, análisis de gráficos, grounding por coordenadas y diálogo multimodal. No se informa del número de tokens de entrenamiento del modelo base ni de técnicas como RLHF, DPO o decodificación especulativa. La plantilla de chat es ChatML de Qwen, lista para el modo de razonamiento con etiquetas think y con soporte de llamadas a herramientas mediante el formato XML de tool_call.

## Capacidades
- Generación de texto multimodal a partir de texto e imagen (pipeline image-text-to-text).
- OCR de documentos con comprensión de layout (bloques, orden de lectura) y prompts de layout OCR según la calibración.
- Extracción de tablas y formularios, y análisis de gráficos.
- Grounding visual por coordenadas (visual grounding) sobre imágenes.
- Conversación multi-turno en formato ChatML (Qwen), compatible con system prompts y turnos asistente/usuario.
- Llamadas a herramientas (tool/function calling) en el formato XML `<tool_call>` indicado por la plantilla.
- Modo de razonamiento ("thinking-ready") mediante etiquetas think en la plantilla de chat.
- Idiomas soportados: no disponible.

## Casos de uso
- Digitalización de archivos administrativos: extraer texto, fechas y partes formales de facturas y requerimientos escaneados, usando el VLM en local con Q4_K_M en una GPU de consumo; adecuado por su dimensión 4B y su especialización OCR.
- Captura de tablas para análisis de datos: pasar páginas de informes con tablas complejas y obtener estructura fila-columna en Markdown/JSON, aprovechando la calibración en chart probes y layout.
- Procesamiento de formularios: leer formularios cumplimentados y mapear campos a una estructura JSON validable, integrándolo en un pipeline OCR→LLM con llama.cpp vía servidor OpenAI-compatible.
- Grounding visual en flujos de automatización de documentos: localizar el cuadro de firmas, el sello o un campo específico con coordinados devueltas por el modelo para tareas de recorte y verificación.
- Asistencia a personas con baja visión: describir y responder preguntas sobre capturas o documentos delante del usuario en dispositivo local, preservando privacidad y sin conexión.
- Moderación y revisión de capturas de pantalla: extraer texto y estructuras de interfaz de GUI para auditoría de contenido en entornos corporativos con requisitos de confidencialidad.
- Prototipado de agentes de extracción documental: usar el modelo con tool calling para encadenar pasos (OCR→normalización→consulta a sistema de gestión) en prueba de concepto sin depender de APIs externas.
- Clasificación y enrutado de correo escaneado: analizar la imagen de una carta o anexo y emitir una categoría y resumen para su enrutado interno.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible en la ficha; para un VLM de 4,54B en Q4_K_M se razone típicamente entre 3 y 5 GB (pesos + proyector + KV cache), en Q5_K_M entre 4 y 6 GB y en Q6_K entre 5 y 7 GB, dependiendo de la resolución y número de imágenes procesadas. Cifras orientativas, no publicadas por el autor.
- GPU recomendadas: no indicadas por el autor; por tamaño, caben en GPUs de consumo con 8-12 GB de VRAM como RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 o RTX 4080; en el alta gama, A10G, L4, A100 40/80 GB o H100 para servir múltiples peticiones.
- Cabe en GPU de consumo: sí, previsiblemente, en GPUs con 8 GB o más a Q4_K_M o Q5_K_M, según la ficha técnica del modelo base (no confirmado por el autor de la cuantización).
- Opciones de despliegue: llama.cpp (gguf + mmproj), Ollama, LM Studio, Jan, Open WebUI; endpoint compatible con la API de OpenAI según la etiqueta endpoints_compatible.
- Latencia y throughput: no disponible. El tamaño del repositorio (10,1 GB) incluye todos los archivos de cuantizaciones y se debe descargar únicamente el GGUF + mmproj correspondiente.

## Comparativa con modelos similares
No se dispone de datos concretos de rendimiento de este modelo ni de alternativas publicadas con suficiente detalle en la información proporcionada para una comparativa numérica fiable. Se indican alternativas de la misma categoría (VLM pequeño para OCR) sin cifras inventadas:

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| LightOnOCR-3-4B-GGUF (este) | 4,54B | no disponible | Apache 2.0 | GGUF Q4/Q5/Q6, mmproj, ChatML Qwen |
| lightonai/LightOnOCR-3-4B (base) | 4,20B pesos (4,54B declarados) | no disponible | Apache 2.0 | Modelo original en safetensors/transformers |
| Alternativas VLM pequeñas (p. ej., Qwen-VL, PaliGemma, GOT-OCR) | no disponible en la ficha | no disponible | variadas | No se han comparado en la información disponible |

## Limitaciones y advertencias
- Riesgo de alucinación: como VLM generativo, puede inventar texto, cifras o celdas cuando la imagen es de baja calidad, con oclusión o con escritura manuscrita; validar siempre la extracción en producción.
- Idiomas no documentados: la ficha no especifica qué lenguas están soportadas; la calibración incluye mezclas mayoritariamente en inglés, por lo que el rendimiento en castellano no está garantizado.
- Longitud de contexto no publicada: no se puede dimensionar un caso de uso multi-página sin medirla empíricamente.
- Resolución de imagen: los VLM consumen tokens según el tamaño de la imagen; páginas muy grandes pueden superar el contexto o degradar el OCR; conviene trocear páginas y probar diferentes resoluciones.
- Calibración específica: las cuantizaciones Q4/Q5/Q6 se calibraron con un mezcla centrada en OCR/GUI/chart y datos de texto genéricos; puede haber degradación en prompts no relacionados con visión o texto general.
- Licencia Apache 2.0: permite uso comercial, pero debe cumplirse la atribución y las obligaciones del modelo base, cuyos términos exactos no se detallan en la ficha de la cuantización.
- Repositorio con múltiples cuantizaciones: seleccionar el archivo GGUF y el mmproj correspondientes; no mezclar mmproj de distintas variantes.
- Soporte de etiquetas think: la plantilla admite modo de razonamiento con etiquetas think, pero no se han documentado su disponibilidad ni los costes de latencia en esta cuantización.
- Formato de tool calling: la plantilla usa XML `<tool_call>` con `<function=...>` y `<parameter=...>`; otros parsers de tool calling (por ejemplo, los de la API OpenAI) pueden requerir adaptación del servidor.

## Enlaces
- Modelo en Hugging Face (cuantización): https://huggingface.co/ggufvault/LightOnOCR-3-4B-GGUF
- Modelo base: https://huggingface.co/lightonai/LightOnOCR-3-4B
- Cuantizaciones ponderadas iQuants (repositorio citado): https://huggingface.co/ggufvault/LightOnOCR-3-4B-i1-GGUF
- Perfil del autor de la cuantización: https://huggingface.co/ggufvault
- Proyecto llama.cpp: https://github.com/ggml-org/llama.cpp
