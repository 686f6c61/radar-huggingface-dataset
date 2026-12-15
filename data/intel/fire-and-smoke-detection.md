# Intel/fire-and-smoke-detection

## Resumen

Fire and Smoke Detection es una solución de visión por computador con alertas en lenguaje natural desarrollada por Intel, publicada en Hugging Face como `Intel/fire-and-smoke-detection`. No es un modelo entrenado desde cero, sino una aplicación empaquetada sobre el modelo base Qwen3.5-2B (Alibaba, licencia Apache-2.0) en su variante pre-cuantizada a INT4 en formato OpenVINO IR (`OpenVINO/Qwen3.5-2B-int4-ov`). El objetivo es identificar llamas abiertas y columnas de humo en imágenes y flujos de vídeo mediante una pregunta en lenguaje natural ("Is there fire or smoke in this image?") y mostrar una alerta en pantalla cuando la respuesta es afirmativa.

La propuesta es relevante porque demuestra un caso de uso de "vision-language alerting" ejecutado localmente sobre CPU o GPU mediante OpenVINO GenAI, sin depender de servicios en la nube. El repositorio incluye scripts de ejemplo (`openvino_sample.py` y un flujo para DLStreamer) que muestrean un fotograma cada N frames, consultan al VLM y superponen el resultado como banner de alerta. El tamaño del repositorio es de aproximadamente 0,1 GB.

Es importante señalar que se trata de una demo de prompt-based detection: la propia model card advierte de que no sustituye a sistemas certificados de detección de incendios ni a protocolos de alerta de emergencia, y que las detecciones pueden ser incorrectas o perderse.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language model (VLM) basado en Qwen3.5-2B; detalles internos de la arquitectura no disponibles |
| Parametros totales | 2B (heredados del modelo base Qwen3.5-2B) |
| Parametros activos | No aplica (no es MoE según la información disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | INT4 (única precisión soportada por el script de exportación) |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT (el modelo base Qwen3.5-2B es Apache-2.0) |
| Formato de pesos | OpenVINO IR (pre-cuantizado INT4), con ficheros de tokenizer asociados |

## Arquitectura y entrenamiento

El modelo es un VLM construido sobre Qwen3.5-2B, un modelo de 2.000 millones de parámetros de Alibaba con licencia Apache-2.0. La información disponible no detalla la arquitectura interna del transformer, el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO. Tampoco se documenta un entrenamiento específico para detección de fuego y humo: el repositorio empaqueta el modelo base pre-cuantizado y lo utiliza mediante prompting en lenguaje natural.

La innovación técnica destacable está en el pipeline de despliegue: cuantización INT4 en OpenVINO IR, inferencia con OpenVINO GenAI (`VLMPipeline`) y soporte para DLStreamer en pipelines de vídeo. El muestreo de un fotograma cada `FRAME_STRIDE` frames (15 por defecto en el ejemplo) y el mantenimiento del estado de alerta entre inferencias son decisiones de ingeniería orientadas a mantener la respuesta del sistema en tiempo real sobre hardware de borde.

## Capacidades

- Respuesta a preguntas binarias sobre presencia de fuego o humo en una imagen, con formato yes/no.
- Procesamiento de flujos de vídeo mediante muestreo de fotogramas y superposición de alertas.
- Comprensión de imagen y texto (pipeline `image-text-to-text`).
- Ejecución local en CPU y GPU mediante OpenVINO GenAI; la NPU no está soportada.
- Posibilidad de cambiar el prompt para explorar otros peligros, aunque la model card indica que requiere validación separada.
- Capacidades de tool calling, agentes, razonamiento multi-paso, visión avanzada, audio o modo thinking: no disponibles en la información proporcionada.

## Casos de uso

- Vigilancia de incendios forestales en torres de observación: el modelo se integra en un pipeline de vídeo que consulta cada N fotogramas si hay fuego o humo y muestra un banner de alerta para revisión del operador.
- Monitorización de instalaciones industriales: cámaras fijas en almacenes o plantas pueden alimentar el VLM para señalar posibles conatos de incendio, siempre como aviso preliminar sujeto a verificación humana.
- Sistemas de videovigilancia en edificios: el ejemplo con DLStreamer permite añadir detección de humo a flujos RTSP existentes sin salir del entorno local.
- Prototipado en borde con CPU: al ejecutarse en CPU con INT4 y OpenVINO, es adecuado para dispositivos sin GPU dedicada en pruebas de concepto.
- Investigación en vision-language alerting: sirve como base para evaluar cómo de fiable es un VLM de 2B en tareas de clasificación binaria de seguridad.
- Demostraciones de integración OpenVINO GenAI: el repositorio incluye scripts listos para ejecutar que ilustran el uso de `VLMPipeline` con imágenes y vídeo.
- Validación de prompts alternativos: el equipo puede modificar la pregunta para detectar otros riesgos, aunque la model card exige validación independiente antes de cualquier uso operativo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el modelo base es de 2B parámetros en INT4, lo que sugiere una huella reducida, pero no se proporcionan cifras exactas.
- GPU recomendadas: no se especifican modelos concretos; la model card indica soporte para CPU y GPU (incluida GPU integrada en el ejemplo, con `DEVICE = "GPU"`).
- Cabe en GPU de consumo: no confirmado en la información disponible, aunque el tamaño del modelo (2B INT4) es compatible con GPUs de gama media.
- Opciones de despliegue: OpenVINO GenAI 2026.4.1 con Tokenizers 2026.4.1.0, o DLStreamer 2026.2.0 enlazado a ese stack. La imagen oficial de DLStreamer 2026.2.0 no está soportada por incluir librerías más antiguas.
- Latencia y throughput: no disponibles; el ejemplo usa `FRAME_STRIDE = 15` para mantener la respuesta del pipeline, pero no se publican cifras.
- Requisitos adicionales: Python 3.11+, FFmpeg, y el flag `--system-site-packages` al crear el entorno virtual.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| Intel/fire-and-smoke-detection | 2B (base Qwen3.5-2B) | No disponible | MIT | VLM + alertas de fuego/humo | Hugging Face, OpenVINO |
| Qwen3.5-2B (base) | 2B | No disponible | Apache-2.0 | VLM generalista | Hugging Face |
| OpenVINO/Qwen3.5-2B-int4-ov | 2B | No disponible | Apache-2.0 | VLM generalista pre-cuantizado | Hugging Face |

No se dispone de información sobre otros modelos comparables específicos de detección de fuego y humo basados en VLM en la información proporcionada.

## Limitaciones y advertencias

- La model card advierte explícitamente de que las detecciones pueden ser incorrectas o perderse.
- No sustituye a sistemas certificados de detección de incendios ni a protocolos de alerta de emergencia.
- Uso previsto únicamente como demostración para revisión del operador, no para escalado automático de emergencias.
- El cambio de prompt para otros peligros requiere validación separada.
- Solo soporta inglés y las clases `fire` y `smoke` mediante prompt en lenguaje natural.
- No se dibujan cajas delimitadoras; solo se muestra un banner de alerta.
- La NPU no está soportada; solo CPU y GPU.
- La imagen oficial de DLStreamer 2026.2.0 no es compatible con este modelo por incluir librerías más antiguas.
- El script de exportación solo acepta INT4 y no exporta pesos ni cuantiza localmente.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: inherente a un VLM de 2B; la model card recomienda tratar la salida como indicativa.

## Enlaces

- Hugging Face: https://huggingface.co/Intel/fire-and-smoke-detection
- Modelo base Qwen3.5-2B: https://huggingface.co/Qwen/Qwen3.5-2B
- Variante pre-cuantizada: https://huggingface.co/OpenVINO/Qwen3.5-2B-int4-ov
- Guía de instalación de OpenVINO GenAI: https://docs.openvino.ai/2026/get-started/install-openvino/install-openvino-genai.html
- Guía de instalación de DLStreamer en Ubuntu: https://docs.openedgeplatform.intel.com/dev/edge-ai-libraries/dlstreamer/install/install_guide_ubuntu.html
- Inferencia con OpenVINO GenAI: https://docs.openvino.ai/2026/openvino-workflow-generative/inference-with-genai.html
- FFmpeg: https://ffmpeg.org/
- Script de exportación y cuantización: https://huggingface.co/Intel/fire-and-smoke-detection/resolve/main/export_and_quantize.sh
