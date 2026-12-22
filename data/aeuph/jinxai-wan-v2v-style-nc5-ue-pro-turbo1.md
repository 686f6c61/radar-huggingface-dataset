# AEUPH/jinxai-wan-v2v-style-nc5-ue-pro-turbo1

## Resumen

`AEUPH/jinxai-wan-v2v-style-nc5-ue-pro-turbo1` es un adaptador de consistencia de flujo de un solo paso (1-Step Flow-Matching Consistency Adapter) de rango 32 y 12 bloques, publicado por AEUPH, que se aplica sobre el modelo base `AEUPH/jinxai-wan22-ti2v-5b-nc5-ue-pro` para tareas de estilización de vídeo (video-to-video). El adaptador se entrenó en una GPU NVIDIA A16 con 120 pasos de destilación AdamW, y según la model card reduce la pérdida MSE de 0,501419 a 0,433669 (un -13,51 %).

El interés de esta publicación radica en que propone una destilación a un único paso para un pipeline de generación de vídeo basado en Wan (family de modelos de difusión para vídeo), lo que en teoría permite inferencia en un solo paso de muestreo en lugar de las decenas habituales. Sin embargo, el repositorio tiene 0 descargas, 0 likes y un tamaño de 0,0 GB, lo que sugiere que los pesos del adaptador no están realmente alojados en el Hub o el repositorio está vacío.

La información disponible es muy limitada: no se publican especificaciones de arquitectura del modelo base, ni datos de entrenamiento detallados, ni benchmarks, ni requisitos de hardware más allá de la GPU usada para el entrenamiento del adaptador.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador de consistencia de flujo (flow-matching consistency adapter), rango 32, 12 bloques, sobre un modelo base de difusión de vídeo Wan 2.2 (5B) |
| Parametros totales | No disponible (el adaptador pesa 3,0 MB; el modelo base es de 5B según su nombre) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible (tamaño del repo: 0,0 GB) |

## Arquitectura y entrenamiento

El adaptador se describe como un "1-Step Flow-Matching Consistency Adapter" de rango 32 con 12 bloques, acoplado al modelo base `AEUPH/jinxai-wan22-ti2v-5b-nc5-ue-pro`, que a su vez es un fine-tune de un modelo Wan 2.2 de 5B parámetros orientado a texto-a-vídeo (ti2v). La técnica de consistencia de flujo busca destilar el proceso de muestreo multi-paso de un modelo de difusión en un único paso, reduciendo la latencia de inferencia.

El entrenamiento del adaptador se realizó en una NVIDIA A16 con 120 pasos de destilación AdamW en 0,84 segundos, y la model card reporta una reducción de la pérdida MSE de 0,501419 a 0,433669 (-13,51 %). No se especifican el dataset de entrenamiento, la composición de los datos, el número de tokens ni si hubo etapas de RLHF o DPO. Tampoco se detalla la innovación técnica concreta más allá de la propia destilación a un paso.

## Capacidades

- Estilización de vídeo (video-to-video): transforma el estilo visual de un vídeo de entrada manteniendo su estructura temporal.
- Generación de vídeo en un solo paso de muestreo gracias al adaptador de consistencia de flujo.
- Integración con el modelo base Wan 2.2 ti2v de 5B parámetros.
- Exposición mediante API HTTP: `POST https://mcp.dubwarz.live/v1/videos/generations` y `POST https://mcp.dubwarz.live/v1/videos/stylize`.
- Disponible a través de un Space de Hugging Face (Video Studio).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, multilingüismo ni visión/audio más allá de la propia tarea de vídeo.

## Casos de uso

- Estilización de vídeo para postproducción: aplicar un estilo visual consistente a material rodado sin reentrenar el modelo base, usando el endpoint `/v1/videos/stylize` con el adaptador cargado sobre el modelo Wan 2.2.
- Prototipado rápido de pipelines de vídeo: la destilación a un paso permite iterar sobre estilos con menor coste de muestreo que un modelo de difusión multi-paso, útil en fases de exploración creativa.
- Integración en un estudio de vídeo basado en web: el Space `jinxai-wan-nc5-ue-pro-video-studio` ofrece una interfaz lista para probar el adaptador sin infraestructura propia.
- Automatización de flujos de contenido generativo: la API HTTP permite encadenar la generación y la estilización de vídeo dentro de pipelines programáticos.
- Investigación sobre destilación de modelos de difusión de vídeo: el adaptador sirve como ejemplo reproducible de destilación a un paso con métricas de pérdida reportadas.
- Evaluación comparativa de adaptadores de bajo rango: al ser un adaptador de 3,0 MB y rango 32, es adecuado para estudiar el impacto del rango y el número de bloques en la calidad de la estilización.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única métrica reportada es la pérdida MSE del entrenamiento del adaptador (0,501419 → 0,433669, -13,51 %), que no es un benchmark de calidad perceptual ni de generación de vídeo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El adaptador pesa 3,0 MB, pero el modelo base Wan 2.2 de 5B parámetros requiere VRAM no especificada en la información disponible.
- GPU recomendadas: la model card solo menciona una NVIDIA A16 como GPU de entrenamiento del adaptador; no se indican GPU recomendadas para inferencia.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: el autor expone un Space de Hugging Face y una API HTTP en `mcp.dubwarz.live`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de difusión de vídeo).
- Latencia y throughput: no disponibles. El entrenamiento del adaptador se completó en 0,84 s en una A16, pero no se reporta latencia de inferencia.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (adaptadores de consistencia para vídeo) ni datos de rendimiento que permitan una comparación rigurosa.

## Limitaciones y advertencias

- El repositorio tiene 0 descargas, 0 likes y un tamaño de 0,0 GB, lo que sugiere que los pesos del adaptador podrían no estar realmente disponibles en el Hub.
- No se documentan sesgos conocidos, pero al ser un modelo de generación de vídeo entrenado con datos no especificados, es probable que herede sesgos del modelo base y del dataset de entrenamiento.
- Riesgo de alucinación visual y de artefactos temporales: no se reportan métricas de calidad perceptual (FVD, CLIP score, etc.) que permitan estimar la fidelidad de la estilización.
- Limitaciones de contexto e idioma: no disponibles.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base tiene su propia licencia que debe verificarse antes de producción.
- El adaptador es de un solo paso, lo que puede implicar menor calidad que un muestreo multi-paso; no se aportan comparativas que lo confirmen.
- La información técnica es muy escasa (sin dataset, sin benchmarks, sin requisitos de hardware), por lo que no se recomienda su uso en producción sin una validación propia.

## Enlaces

- Hugging Face: https://huggingface.co/AEUPH/jinxai-wan-v2v-style-nc5-ue-pro-turbo1
- Modelo base: https://huggingface.co/AEUPH/jinxai-wan22-ti2v-5b-nc5-ue-pro
- Space de vídeo: https://huggingface.co/spaces/AEUPH/jinxai-wan-nc5-ue-pro-video-studio
- API de generación de vídeo: `POST https://mcp.dubwarz.live/v1/videos/generations`
- API de estilización de vídeo: `POST https://mcp.dubwarz.live/v1/videos/stylize`
