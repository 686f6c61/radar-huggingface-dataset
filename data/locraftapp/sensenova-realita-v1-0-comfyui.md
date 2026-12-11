# locraftapp/SenseNova-Realita-V1.0-Comfyui

## Resumen

SenseNova-Realita-V1.0 (H3) es un modelo de generación de vídeo con avatar, empaquetado por el usuario locraftapp en un bundle orientado a ComfyUI y a LocAvatar. El paquete está pensado para ejecutarse en GPUs de consumo de gama alta (RTX 4090 con arquitectura `sm_89` y RTX 5090 con `sm_120`) usando un esquema de 4 pasos de Renoise nativo, un VAE de vídeo en streaming FAST8 y un upscaler NanoVSR 2x. El repositorio es una distribución de pesos y componentes auxiliares, no una model card técnica completa del modelo original.

La arquitectura subyacente es un transformer de difusión (DiT) denominado SenseNova-Realita-V1.0, acompañado de un codificador de condiciones multimodal Qwen3-VL de 32B y varios VAE especializados (vídeo, audio y retrato). El bundle pesa 46,6 GB en total, con los pesos del DiT en formato nvfp4 podado (11,67 GiB) y el text encoder en int8 (25,28 GiB), lo que refleja un esfuerzo claro por reducir el consumo de VRAM manteniendo la fidelidad del condicionamiento.

La relevancia de este paquete es práctica: permite desplegar un pipeline de generación de avatares con audio driving en hardware consumer, algo poco habitual en modelos de vídeo de esta categoría. No obstante, la información pública disponible es muy limitada: no hay datos de licencia, idiomas, benchmarks ni detalles de entrenamiento más allá de lo que describe el README del bundle.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer de difusión (DiT) SenseNova-Realita-V1.0 con text encoder Qwen3-VL 32B, VAE de vídeo FAST8, VAE de audio y VAE de retrato |
| Parámetros totales | no disponible (el DiT se distribuye podado en nvfp4; el encoder Qwen3-VL es de 32B) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | nvfp4 (DiT), int8 (text encoder), fp16 (VAE de vídeo y de retrato), fp32 (VAE de audio) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (DiT, text encoder, VAE, upscaler) y tokenizer.json |
| Tamaño del repositorio | 46,6 GB (43,39 GiB de archivos incluidos) |
| Pasos de inferencia | 4 pasos de Renoise nativo |
| Upscaling | NanoVSR 2x en tiempo real |

## Arquitectura y entrenamiento

El componente principal es un DiT de difusión para generación de vídeo, distribuido en el bundle como `minimax_h3_sensenova_realita_v1_pruned_nvfp4_convrot.safetensors` (11,67 GiB). El condicionamiento multimodal recae en Qwen3-VL 32B en int8 (25,28 GiB), que aporta codificación de texto e imagen. El pipeline se completa con un VAE de vídeo en fp16 (4,85 GiB) que actúa como codificador de retrato de referencia, un decodificador de vídeo en streaming FAST8 (1,02 GiB), un VAE de audio en fp32 (0,56 GiB) para el audio driving y un upscaler NanoVSR (2,75 MiB) para reescalado 2x en tiempo real.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni innovaciones de atención específicas más allá del esquema de 4 pasos de Renoise y la decodificación en streaming FAST8. El nombre del archivo del DiT sugiere una variante podada y cuantizada a nvfp4 con "convrot", presumiblemente una rotación de pesos para mejorar la estabilidad numérica en cuantización de 4 bits, pero no hay documentación pública que lo confirme.

## Capacidades

- Generación de vídeo con avatar a partir de audio driving y retrato de referencia.
- Condicionamiento multimodal texto-imagen mediante Qwen3-VL 32B.
- Streaming de vídeo con decodificador FAST8, orientado a baja latencia.
- Upscaling 2x en tiempo real con NanoVSR.
- Inferencia en 4 pasos de Renoise, lo que reduce el coste computacional frente a pipelines de decodificación más largos.
- Integración con ComfyUI y con LocAvatar para flujos de producción.
- Soporte de audio driving mediante VAE de audio dedicado.

## Casos de uso

- Generación de avatares parlantes para vídeo corporativo: el modelo toma un retrato de referencia y una pista de audio para producir un vídeo sincronizado, adecuado para formación interna o comunicaciones.
- Prototipado rápido de contenido para redes sociales: con 4 pasos de Renoise y streaming FAST8, se pueden iterar variaciones de un avatar en cuestión de segundos en una RTX 4090.
- Doblaje y localización de vídeo: el audio driving permite sustituir la pista de voz manteniendo la expresividad del avatar original.
- Asistentes virtuales con presencia visual: integrado en LocAvatar, el modelo puede generar respuestas habladas con avatar en tiempo real para atención al cliente.
- Creación de contenido educativo: avatares de instructores generados a partir de un retrato y un guion de audio, reduciendo costes de producción.
- Pruebas de concepto en investigación de generación de vídeo: el bundle permite reproducir el pipeline completo en hardware consumer, útil para experimentación académica.
- Postproducción de vídeo: el upscaler NanoVSR 2x permite reescalar material generado a resoluciones superiores sin salir del pipeline.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: el bundle completo suma 43,39 GiB de pesos, por lo que la inferencia requiere almacenar o descargar dinámicamente los componentes. El DiT en nvfp4 (11,67 GiB) y el text encoder en int8 (25,28 GiB) son los bloques dominantes; el VAE de vídeo en fp16 añade 4,85 GiB.
- GPU recomendadas: RTX 4090 (`sm_89`) y RTX 5090 (`sm_120`), según el README. No se documenta soporte para A100 o H100, aunque por capacidad de VRAM podrían ejecutarlo.
- Cabe en GPU consumer: sí, en RTX 4090 y RTX 5090 según el autor, aunque el text encoder de 32B en int8 exige una gestión cuidadosa de la memoria (offloading o carga por etapas).
- Opciones de despliegue: ComfyUI y LocAvatar son los entornos documentados. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que además no aplican a un pipeline de difusión de vídeo.
- Latencia y throughput: no disponibles. El autor menciona 4 pasos de Renoise y streaming FAST8, pero no aporta cifras de latencia ni de frames por segundo.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de rendimiento ni especificaciones comparables de otros modelos de generación de vídeo con avatar.

## Limitaciones y advertencias

- La licencia no está especificada, por lo que no se puede confirmar el uso comercial del modelo ni de los pesos redistribuidos.
- No hay información sobre sesgos, idiomas soportados ni calidad multilingüe.
- El repositorio tiene 0 descargas y 0 likes, y fue creado en diciembre de 2026; no hay evidencia de validación por parte de la comunidad.
- El modelo se distribuye podado y cuantizado (nvfp4, int8), lo que puede degradar la calidad respecto a los pesos originales en fp16 o bf16.
- El text encoder Qwen3-VL 32B en int8 requiere una cantidad de VRAM considerable; en GPUs de 24 GB puede ser necesario offloading a CPU, con la consiguiente penalización de latencia.
- No se documentan restricciones de uso, pero la ausencia de licencia explícita es un riesgo legal para producción.
- El bundle está orientado exclusivamente a ComfyUI/LocAvatar; no se garantiza compatibilidad con otros frameworks.
- Riesgo de alucinación visual y artefactos en la generación de vídeo, habitual en modelos de difusión, sin datos públicos que lo cuantifiquen.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/locraftapp/SenseNova-Realita-V1.0-Comfyui
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.
