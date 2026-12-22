# AEUPH/jinxai-wan21-t2v-1.3b-nc5-ue-pro-turbo1

## Resumen

`AEUPH/jinxai-wan21-t2v-1.3b-nc5-ue-pro-turbo1` es un adaptador LoRA de rank 32 (12 bloques) entrenado para convertir el modelo base `AEUPH/jinxai-wan21-t2v-1.3b-nc5-ue-pro` —un fine-tune de Wan2.1-T2V-1.3B orientado a generación de vídeo texto-a-vídeo— en un modelo de generación en un solo paso mediante destilación por consistency flow-matching. Lo publica el usuario AEUPH bajo licencia Apache 2.0 y su peso es de apenas 2,25 MB, lo que lo convierte en un complemento ligero sobre el modelo base en lugar de un modelo autónomo.

El interés técnico reside en que reduce el coste de muestreo: en lugar de requerir decenas de pasos de denoising (como es habitual en modelos de difusión para vídeo), el adaptador permite generar en un único paso, lo que abre la puerta a inferencia en tiempo casi real sobre GPU de gama media. El autor reporta un entrenamiento de 120 pasos de destilación AdamW sobre una NVIDIA A16 en 1,99 segundos y una reducción de la pérdida MSE del 20,76 % (de 0,591938 a 0,46906).

No obstante, la información publicada es muy escasa: el repositorio ocupa 0,0 GB, no hay benchmarks ni ejemplos visuales, y el pipeline declarado es `video-to-video` pese a que el nombre del modelo indica texto-a-vídeo. Cualquier evaluación en producción debería validarse empíricamente antes de adoptarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Flow-matching de vídeo (Wan2.1-T2V-1.3B) con adaptador de consistencia de 1 paso; rank 32, 12 bloques |
| Parametros totales | 1,3 mil millones (modelo base); adaptador de 2,25 MB |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (adaptador de 2,25 MB; presumiblemente safetensors, no confirmado) |

## Arquitectura y entrenamiento

El modelo base es Wan2.1-T2V-1.3B, un transformer de difusión/flow-matching para generación de vídeo a partir de texto con 1.300 millones de parámetros. Sobre él se aplica un adaptador de consistencia de un solo paso (1-step flow-matching consistency adapter) de rank 32 y 12 bloques, que destila el proceso de denoising multi-paso en una única evaluación del modelo. El adaptador se entrenó en una NVIDIA A16 con 120 pasos de destilación AdamW, completados en 1,99 segundos, y el autor reporta una reducción de la pérdida MSE del 20,76 % (0,591938 → 0,46906). No se especifican los datos de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO.

La innovación principal es, por tanto, la destilación a un paso: elimina la necesidad de cadenas de muestreo largas y reduce drásticamente el coste computacional por clip generado. El adaptador es de muy pequeño tamaño (2,25 MB, SHA-256 `5c0e07fee03bbfa0ecd937df59fc6232dc199211f9511a074a196261f7c2e392`), lo que facilita su distribución e integración sobre el modelo base.

## Capacidades

- Generación de vídeo a partir de texto (text-to-video) heredada del modelo base Wan2.1-T2V-1.3B.
- Generación en un solo paso (turbo 1-step) mediante el adaptador de consistencia.
- Conversión de vídeo a vídeo (video-to-video), según el pipeline declarado en la ficha de Hugging Face.
- Estilizado de vídeo (V2V styling) según la API pública referenciada por el autor.
- Integración con una API HTTP de generación y estilizado de vídeo (`mcp.dubwarz.live`).
- Capacidades multilingües, tool calling, agentes y razonamiento: no disponibles (el modelo es de generación de vídeo, no de texto).

## Casos de uso

- Generación rápida de clips publicitarios: el adaptador permite obtener un vídeo en un único paso de denoising, lo que reduce el tiempo de generación frente a un flujo multi-paso y facilita iterar creativamente sobre prompts en un estudio de producción.
- Estilizado de metraje existente: mediante el pipeline video-to-video y la API de stylize, se puede aplicar un estilo visual coherente a clips grabados sin reentrenar el modelo base.
- Prototipado de storyboards en preproducción: generar variantes de una escena a partir de texto para validar dirección de arte antes de rodar, aprovechando el bajo coste por generación del modo 1-step.
- Creación de contenido para redes sociales: clips cortos generados en GPU de gama media (el modelo base de 1,3 B cabe en tarjetas consumer con cuantización adecuada), útil para equipos pequeños sin infraestructura de datacenter.
- Integración en pipelines automatizados de vídeo: la API HTTP de generación (`POST /v1/videos/generations`) permite encadenar la generación con postprocesado, subtitulado o publicación en un flujo CI/CD de contenidos.
- Investigación en destilación de modelos de difusión: el adaptador sirve como caso de estudio reproducible de destilación a un paso sobre un modelo de vídeo de 1,3 B, con métricas de pérdida publicadas y semilla de entrenamiento documentada (120 pasos, A16).
- Demos interactivas en Spaces: el autor mantiene un Space público (`jinxai-wan-nc5-ue-pro-video-studio`) que permite probar el modelo sin infraestructura propia, útil para evaluación cualitativa rápida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El único dato cuantitativo reportado por el autor es la reducción de la pérdida MSE durante el entrenamiento del adaptador (0,591938 → 0,46906, −20,76 %), que no constituye un benchmark de calidad de vídeo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información publicada. Como referencia, un modelo de vídeo de 1,3 B en precisión FP16 requiere del orden de 3-4 GB solo para pesos, más el coste de los latentes de vídeo (que depende de resolución y número de frames, no especificados).
- GPU recomendadas: el autor entrenó el adaptador en una NVIDIA A16. Para inferencia, el modelo base de 1,3 B es lo bastante pequeño para caber en GPU consumer de gama media-alta (RTX 3060 12 GB, RTX 4070, RTX 4090) siempre que se ajusten resolución y duración del clip; no hay datos oficiales de rendimiento por GPU.
- Cabe en consumer GPU: previsiblemente sí, dado el tamaño del modelo base, aunque no hay confirmación oficial ni cifras de VRAM medidas.
- Opciones de despliegue: no se documentan en la ficha. El autor ofrece un Space de Hugging Face y una API HTTP propia (`mcp.dubwarz.live`), pero no se mencionan vLLM, llama.cpp, Ollama ni TGI (herramientas orientadas a LLM, no a modelos de vídeo).
- Latencia y throughput estimados: no disponibles. El modo 1-step reduce teóricamente el coste de muestreo frente a un flujo multi-paso, pero no se publican tiempos por clip.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / duración | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AEUPH/jinxai-wan21-t2v-1.3b-nc5-ue-pro-turbo1 | 1,3 B (base) + adaptador 2,25 MB | no disponible | T2V/V2V con destilación 1-step | Apache 2.0 | Hugging Face + Space + API |
| Wan2.1-T2V-1.3B (modelo original) | 1,3 B | no disponible | T2V multi-paso | Apache 2.0 | Hugging Face |
| AEUPH/jinxai-wan21-t2v-1.3b-nc5-ue-pro (base del adaptador) | 1,3 B | no disponible | T2V fine-tune | Apache 2.0 | Hugging Face |

No se dispone de datos comparativos de rendimiento entre estas variantes en la información proporcionada. Otros modelos de vídeo de tamaño similar (por ejemplo, variantes de AnimateDiff o modelos T2V de menos de 2 B) no aparecen en la búsqueda y no se incluyen para no introducir datos no verificados.

## Limitaciones y advertencias

- La información publicada es mínima: no hay ejemplos visuales, benchmarks, ni especificación de resolución, duración de clip o número de frames soportados.
- El repositorio ocupa 0,0 GB y tiene 0 descargas y 0 likes en el momento de la consulta, lo que sugiere un modelo recién publicado y sin validación comunitaria.
- El pipeline declarado es `video-to-video`, mientras que el nombre del modelo indica texto-a-vídeo; esta discrepancia debe resolverse antes de integrarlo en producción.
- El adaptador es un LoRA de 2,25 MB: no funciona de forma autónoma, requiere cargar el modelo base `AEUPH/jinxai-wan21-t2v-1.3b-nc5-ue-pro` y aplicar el adaptador.
- La destilación a un solo paso puede degradar la calidad frente a un muestreo multi-paso; la reducción de MSE reportada (−20,76 %) es una métrica de entrenamiento, no una garantía de calidad perceptual del vídeo generado.
- La API pública referenciada (`mcp.dubwarz.live`) es un servicio de terceros no auditado; su disponibilidad, términos de uso y política de datos no están documentados en la ficha.
- No se especifican sesgos conocidos, idiomas soportados ni restricciones de uso comercial más allá de la licencia Apache 2.0.
- Riesgo de alucinación visual y artefactos propios de modelos de vídeo de 1,3 B en resoluciones altas o clips largos: no cuantificado en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/AEUPH/jinxai-wan21-t2v-1.3b-nc5-ue-pro-turbo1
- Modelo base: https://huggingface.co/AEUPH/jinxai-wan21-t2v-1.3b-nc5-ue-pro
- Space de demostración: https://huggingface.co/spaces/AEUPH/jinxai-wan-nc5-ue-pro-video-studio
- API de generación de vídeo: `POST https://mcp.dubwarz.live/v1/videos/generations`
- API de estilizado de vídeo: `POST https://mcp.dubwarz.live/v1/videos/stylize`
