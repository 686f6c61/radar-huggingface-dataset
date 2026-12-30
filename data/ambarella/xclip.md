# Ambarella/XCLIP

## Resumen

Ambarella/XCLIP es un paquete de artefactos derivados del modelo X-CLIP (Expanding Language-Image Pretrained Models for General Video Recognition), publicado por Ambarella en su repositorio de Hugging Face y orientado a la ejecución del codificador de vídeo, el codificador de texto y el post-predictor en hardware de Ambarella (familia N1-655) mediante su stack de despliegue Cooper. No se trata de un modelo nuevo entrenado por Ambarella, sino de una redistribución en formato binario específico para su SDK de la variante X-CLIP Base-Patch32-8Frames, originalmente publicada por Microsoft.

X-CLIP extiende el esquema CLIP del dominio de imagen al vídeo mediante modelado temporal (cross-frame attention), produciendo representaciones alineadas vídeo-texto útiles para clasificación de vídeo, recuperación vídeo-texto, verificación de coincidencia vídeo-texto y reconocimiento en zero-shot. La variante Base-Patch32-8Frames emplea un backbone ViT-Base con parches de 32×32 píxeles y 8 fotogramas por clip a resolución 224×224, lo que da una entrada de 8×3×224×224.

La relevancia de esta ficha está en su uso para despliegue en cámaras inteligentes y sistemas de visión embebidos con aceleradores Ambarella, donde se necesita un codificador vídeo-texto optimizado con compresión de activaciones a fp16. El repositorio tiene un tamaño de 0,3 GB y muy poca tracción pública (29 descargas, 0 likes), por lo que la documentación disponible es escasa y debe considerarse complementaria de la model card original de Microsoft.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ViT-Base con parches 32x32 y modelado temporal sobre 8 fotogramas (X-CLIP) |
| Parametros totales | no disponible (no desglosado en la información proporcionada; corresponde a la variante Base-Patch32-8Frames) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (procesa clips de 8 fotogramas de 224x224; sin ventana de contexto textual detallada) |
| Tipos de cuantizacion | no disponible para los pesos PyTorch; los binarios N1-655 usan compresión de activaciones fp16 |
| Idiomas soportados | no disponible en la información proporcionada (el modelo CLIP/X-CLIP original es multilingüe en la rama original, pero no se especifica aquí) |
| Licencia | no disponible |
| Formato de pesos | safetensors/checkpoints PyTorch en el repo; binarios .bin específicos de Ambarella N1-655 (video encoder, text encoder, post predictor) |

## Arquitectura y entrenamiento

X-CLIP parte de CLIP preentrenado en imagen-texto y añade modelado temporal sobre una secuencia de fotogramas, con atención cruzada entre fotogramas (cross-frame attention) para agregar información de movimiento y apariencia. La variante aquí empaquetada, Base-Patch32-8Frames, usa un ViT de tamaño Base, parches de 32×32 y 8 fotogramas a 224×224 (entrada 8×3×224×224). El modelo original se describe en el artículo "Expanding Language-Image Pretrained Models for General Video Recognition" (arXiv:2208.02816) y su referencia pública es el repositorio microsoft/VideoX (X-CLIP) y el checkpoint microsoft/xclip-base-patch32.

Los artefactos de Ambarella incluyen tres componentes: video encoder, text encoder y post predictor, compilados/adaptados para el dispositivo N1-655 con compresión de activaciones fp16, según la model card. No se proporcionan datos del dataset de entrenamiento, número de tokens, composición del corpus ni si se usó RLHF/DPO en esta ficha; para ello debe consultarse el trabajo original de X-CLIP.

## Capacidades

- Clasificación de vídeo (zero-shot y con post-procesado mediante post predictor).
- Recuperación y alineamiento vídeo-texto (video-text matching y retrieval).
- Comprensión de vídeo por clip corto (8 fotogramas).
- Reconocimiento zero-shot basado en prompts textuales.
- Inferencia sobre hardware Ambarella N1-655 mediante SDK Cooper y Foundry.
- no disponible: tool calling, function calling, uso como agente multi-paso, razonamiento matemático, generación de texto libre o visión de un párrafo descriptivo completa.

## Casos de uso

- Clasificación de eventos en cámaras de seguridad embebidas: el modelo procesa clips de 8 fotogramas 224×224 y clasifica la escena en categorías textuales (p. ej. persona entrando, vehículo, caída) en el N1-655 con activaciones fp16.
- Búsqueda vídeo-texto en grabaciones de vigilancia: el codificador de texto y el de vídeo permiten indexar clips por descripciones en lenguaje natural y recuperar eventos ("persona cruzando de noche") sin reentrenamiento.
- Filtrado y verificación de coincidencia vídeo-texto en plataformas de contenido: detectar clips cuyo contenido no corresponde a la descripción, explotando el alineamiento multimodal X-CLIP.
- Detección de comportamiento anómalo en retail o industria: clasificación zero-shot de acciones (robo, manipulación indebida) definiendo prompts textuales sin datos etiquetados específicos.
- Enrutamiento y resumen de clips en sistemas de analítica de vídeo: generar etiquetas por clip que alimenten bases de datos de eventos para revisión posterior.
- Prototipado en borde con Ambarella Cooper: empaquetar el modelo en binarios N1-655 (video encoder, text encoder, post predictor) para despliegue con latencia baja en dispositivos con presupuesto energético reducido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; los binarios N1-655 comprimen activaciones a fp16 y están destinados a ejecución en el SoC Ambarella N1-655, no a GPU genérica.
- GPU recomendadas: no disponible. Para la variante Base-Patch32-8Frames original de Microsoft, la ejecución en PyTorch es posible en GPU consumer con memoria moderada (entrada 8×3×224×224), pero no se aportan cifras concretas en la ficha.
- Cabida en GPU consumer: no especificado; el paquete está orientado a NPU/accelerador Ambarella.
- Despliegue: SDK Cooper 3.0.0 y Cooper Foundry 3.0 para binarios N1-655; no se confirma soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| Ambarella/XCLIP (esta ficha) | Variante X-CLIP Base-Patch32-8Frames | 8 fotogramas × 3 × 224 × 224 | no disponible | Hugging Face, binarios N1-655 |
| microsoft/xclip-base-patch32 | ViT-Base (X-CLIP) | 8 fotogramas × 3 × 224 × 224 | MIT (repo VideoX) | Hugging Face, código en GitHub |
| OpenAI CLIP ViT-B/32 | ViT-Base/32 | Imagen única 224×224 (sin modelo temporal) | MIT | Hugging Face y repo openai/CLIP |

No se dispone de comparativa numérica de rendimiento (benchmarks) en la información proporcionada.

## Limitaciones y advertencias

- El paquete está orientado a hardware Ambarella N1-655; no es directamente ejecutable en GPU estándar sin conversión o carga de los checkpoints originales.
- La model card de esta ficha proporciona muy poca información: sin licencia declarada, sin idiomas declarados y sin pipeline definido; verificarla antes de uso comercial.
- X-CLIP procesa clips de 8 fotogramas, por lo que eventos de larga duración o dependencias temporales extensas no se capturan en una sola inferencia.
- El modelo hereda sesgos de los datos de pretraining de CLIP/X-CLIP; no disponible en la ficha el detalle de dataset, número de tokens ni si se aplicó alineamiento adicional (RLHF/DPO).
- Riesgo de alucinación en prompts textuales ambiguos en clasificación zero-shot; se recomienda calibrar con prompts específicos y conjuntos de validación propios.
- Sin restricciones de licencia confirmadas: al no figurar licencia en el repo, aplica la del modelo original (X-CLIP/VideoX) y la de los binarios Ambarella, que debe revisarse por separado.
- Para producción en vídeo se requiere post-procesado con el post predictor incluido; usarlo sin él puede degradar la precisión.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Ambarella/XCLIP
- Modelo original de referencia: https://huggingface.co/microsoft/xclip-base-patch32
- Código de referencia X-CLIP (microsoft/VideoX): https://github.com/microsoft/VideoX/tree/master/X-CLIP
- Paper: https://arxiv.org/abs/2208.02816
- Video encoder N1-655: https://huggingface.co/Ambarella/XCLIP/blob/main/n1-655_xclip_b32f8_video_encoder_act16.bin
- Text encoder N1-655: https://huggingface.co/Ambarella/XCLIP/blob/main/n1-655_xclip_b32f8_text_encoder_act16.bin
- Post predictor N1-655: https://huggingface.co/Ambarella/XCLIP/blob/main/n1-655_xclip_b32f8_post_predictor_act16.bin
