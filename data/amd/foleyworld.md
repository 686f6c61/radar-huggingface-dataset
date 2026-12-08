# amd/FoleyWorld

## Resumen

FoleyWorld es un framework de generación causal de vídeo a audio (V2A, video-to-audio) desarrollado por AMD, publicado como preview en Hugging Face bajo licencia Apache 2.0. El modelo aborda el problema de la síntesis de audio sincronizado con vídeo en régimen de streaming: a diferencia de los modelos V2A bidireccionales, FoleyWorld genera el audio por fragmentos a medida que el vídeo se reproduce, manteniendo una caché de tamaño fijo en lugar de requerir el vídeo completo antes de empezar a sintetizar.

El modelo se construye a partir de HunyuanVideo-Foley XXL, un modelo V2A bidireccional de Tencent, y se entrena con un esquema causal de tres etapas que combina difusión autorregresiva, destilación de consistencia causal y destilación de coincidencia de distribución causal con caché KV. El repositorio ocupa 10,3 GB y contiene pesos en formato `model.pt` (PyTorch), aunque el pipeline no está declarado en Hugging Face y el código de entrenamiento e inferencia se aloja en un repositorio de GitHub interno de AMD.

La relevancia del modelo radica en su enfoque hacia aplicaciones de streaming en tiempo real (vídeo en directo, doblaje, generación interactiva de efectos de sonido), un caso de uso que los modelos V2A bidireccionales no cubren de forma nativa. Al ser un preview con 0 descargas y 0 likes en el momento de la consulta, debe considerarse un artefacto de investigación emergente más que un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion causal para V2A, derivado de HunyuanVideo-Foley XXL (bidireccional) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (cache KV de tamano fijo, tamano no especificado) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (la salida es audio, no texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | `model.pt` (PyTorch); requiere encoder/decoder de HunyuanVideo-Foley |

## Arquitectura y entrenamiento

FoleyWorld parte de HunyuanVideo-Foley XXL, un modelo V2A bidireccional, y lo transforma en un modelo causal mediante un entrenamiento en tres etapas: (1) entrenamiento de difusión autorregresiva, (2) destilación de consistencia causal y (3) destilación de coincidencia de distribución causal con caché KV. Este esquema convierte un modelo que necesita el vídeo completo en uno que puede generar audio fragmento a fragmento manteniendo una caché de tamaño fijo, lo que habilita la inferencia en streaming.

La model card no especifica el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF o DPO (no aplicables directamente a un modelo de audio). Tampoco detalla el tamaño del modelo en parámetros ni la arquitectura interna del backbone (probablemente un transformer de difusión, pero no se confirma). La innovación técnica destacable es precisamente el pipeline de destilación causal que permite pasar de un modelo bidireccional a uno streaming sin reentrenar desde cero.

## Capacidades

- Generación de audio condicionada por vídeo (V2A): sintetiza efectos de sonido y audio ambiental sincronizados con el contenido visual.
- Generación en streaming: produce audio por fragmentos a medida que el vídeo se reproduce, con caché de tamaño fijo.
- Condicionamiento por descripción textual: la inferencia acepta una descripción de los sonidos deseados junto al vídeo.
- Sincronización audio-vídeo: el modelo está diseñado para alinear los eventos sonoros con los eventos visuales.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, multilingüismo textual, visión general ni modo thinking.

## Casos de uso

- Streaming en directo: generación de efectos de sonido en tiempo real para retransmisiones, ya que el modelo procesa el vídeo por fragmentos con caché fija en lugar de esperar al vídeo completo.
- Doblaje y postproducción: síntesis de Foley (pasos, roces, impactos) sincronizada con el metraje, usando la descripción textual para guiar el tipo de sonido.
- Videojuegos y motores interactivos: generación de audio reactivo a secuencias de vídeo o renderizado en tiempo real, aprovechando la naturaleza causal del modelo.
- Edición de vídeo asistida: creación automática de pistas de efectos de sonido para clips, reduciendo el trabajo manual de Foley.
- Accesibilidad: generación de descripciones sonoras o ambientes para contenido audiovisual, condicionadas por el vídeo y una descripción.
- Investigación en V2A causal: base para experimentos sobre destilación causal y streaming multimodal, dado que el código y el esquema de entrenamiento están publicados.
- Prototipado de pipelines de audio generativo: integración con los encoder/decoder de HunyuanVideo-Foley para construir sistemas de síntesis de audio condicionada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio pesa 10,3 GB, lo que da una cota inferior orientativa para cargar los pesos, pero se desconoce el pico de memoria en inferencia.
- GPU recomendadas: no disponible; el modelo procede de AMD y el repositorio de código es interno, por lo que no se confirman GPUs concretas (A100, H100, RTX 4090, etc.).
- Compatibilidad con GPU de consumo: no confirmada; el tamaño de 10,3 GB sugiere que podría caber en GPUs con 16-24 GB de VRAM, pero no hay datos oficiales.
- Opciones de despliegue: el repositorio incluye un script `infer_stream.sh` que invoca `model.pt`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (herramientas orientadas a LLMs, no a modelos de audio).
- Latencia y throughput: no disponibles; el diseño streaming con caché fija sugiere baja latencia por fragmento, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FoleyWorld (AMD) | V2A causal / streaming | no disponible | cache KV fija (tamano no disponible) | Apache 2.0 | Pesos en HF, codigo en repo interno |
| HunyuanVideo-Foley XXL (Tencent) | V2A bidireccional | no disponible | no disponible | no disponible en la informacion | Pesos en HF (encoder/decoder) |
| Otros modelos V2A | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones completas de los modelos comparables en la informacion proporcionada, por lo que la comparativa cuantitativa no es posible.

## Limitaciones y advertencias

- Es un preview: 0 descargas y 0 likes en el momento de la consulta, sin pipeline declarado en Hugging Face; no debe considerarse estable para producción.
- El código de entrenamiento e inferencia apunta a un repositorio interno de AMD (`AMD-BRAIN-Internal`), lo que puede limitar la reproducibilidad y el acceso público.
- Requiere pesos de encoder/decoder de HunyuanVideo-Foley, lo que añade una dependencia externa y posibles restricciones adicionales de licencia de ese modelo.
- No se documentan sesgos, pero al ser un modelo de audio generativo puede heredar sesgos de los datos de entrenamiento de HunyuanVideo-Foley.
- Riesgo de alucinación sonora: puede generar efectos no presentes en el vídeo o desincronizados, especialmente en escenas ambiguas.
- No se especifican idiomas ni cobertura lingüística (la salida es audio, no texto).
- Licencia Apache 2.0 permite uso comercial, pero la dependencia de pesos de terceros (HunyuanVideo-Foley) debe verificarse por separado.
- Sin datos de latencia, throughput ni VRAM, la planificación de despliegue en producción es arriesgada.

## Enlaces

- Hugging Face: https://huggingface.co/amd/FoleyWorld
- Codigo de entrenamiento e inferencia: https://github.com/AMD-BRAIN-Internal/FoleyWorld
- Pesos de referencia HunyuanVideo-Foley: https://huggingface.co/tencent/HunyuanVideo-Foley
