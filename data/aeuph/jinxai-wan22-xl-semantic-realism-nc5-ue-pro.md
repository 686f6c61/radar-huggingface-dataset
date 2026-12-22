# AEUPH/jinxai-wan22-xl-semantic-realism-nc5-ue-pro

## Resumen

`jinxai-wan22-xl-semantic-realism-nc5-ue-pro` es un adaptador LoRA de tipo «XL» (rango 128) para el modelo de generación de vídeo Wan 2.2, publicado por el usuario AEUPH bajo licencia Apache 2.0. El adaptador se orienta a lo que el autor denomina «semantic realism»: mejorar la fidelidad semántica y el realismo de movimiento en la generación de vídeo a partir de texto o imagen, con especial énfasis en la coherencia temporal del movimiento en tomas de un solo plano («oneshot-motion»).

El entrenamiento se realizó sobre 99 vídeos MP4 reales decodificados en RGB (84 de entrenamiento y 15 de validación), con 16 fotogramas por vídeo, durante 8 épocas y 1600 pasos, empleando EMA (0,992), LayerNorm y una función de pérdida de cuatro términos (espacial, velocidad, aceleración y semántica). El autor reporta una reducción del 69,49 % en la pérdida EMA de validación y una similitud coseno semántica de 0,99996 en el conjunto de validación.

El repositorio pesa 0,2 GB e incluye dos ficheros de pesos: el adaptador principal `adapter_xl.nc5ue_pro.safetensors` (16,13 MB) y una versión LoRA FP16 materializada compatible con Tensor.Art (`tensorart_compatible_fp16_lora.safetensors`, 16,01 MB). Es relevante ahora porque permite ajustar Wan 2.2 con un adaptador ligero y desplegable en entornos de generación de vídeo de consumo, sin necesidad de reentrenar el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rango 128) sobre el modelo base de generación de vídeo Wan 2.2; arquitectura del modelo base no disponible |
| Parametros totales | No disponible (adaptador de 16,13 MB en safetensors) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de vídeo; el autor indica T=16 fotogramas por vídeo en entrenamiento) |
| Tipos de cuantizacion | No disponible; se distribuye en FP16 (versión Tensor.Art) y safetensors del adaptador |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador `adapter_xl.nc5ue_pro.safetensors` y LoRA FP16 `tensorart_compatible_fp16_lora.safetensors`) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 128 («XL-rank128») pensado para inyectarse sobre el modelo base Wan 2.2 de generación de vídeo. El autor lo describe como «16-Block NC5-UE-Pro», es decir, un adaptador que afecta a 16 bloques del modelo base con una configuración de entrenamiento denominada NC5-UE-Pro. No se dispone de detalles sobre la arquitectura interna del modelo base ni sobre el número exacto de parámetros del adaptador más allá del tamaño de los ficheros (16,13 MB y 16,01 MB).

El entrenamiento se realizó en una GPU NVIDIA A16 de Vultr, exclusivamente con vídeos MP4 reales decodificados en RGB (99 vídeos: 84 de entrenamiento y 15 de validación, con T=16 fotogramas por vídeo, detalle de borde medio de 0,1635 y movimiento óptico medio de 0,03358). Se entrenó durante 8 épocas y 1600 pasos con EMA (0,992), LayerNorm y una pérdida de cuatro términos que combina componentes espaciales, de velocidad, de aceleración y semántica. El autor reporta una pérdida EMA de validación que pasa de 0,000330 a 0,000101 (-69,49 %) y una similitud coseno semántica de validación de 1,00000 a 0,99996. No se menciona el uso de RLHF, DPO ni otras técnicas de alineación.

## Capacidades

- Generación de vídeo a partir de texto o imagen (según el modelo base Wan 2.2), con el adaptador orientado a realismo semántico.
- Mejora de la coherencia temporal del movimiento en tomas de un solo plano («oneshot-motion»).
- Materialización de pesos en formato LoRA FP16 con claves estándar `lora_unet_*`, compatible con Tensor.Art.
- Adaptador de rango 128 sobre 16 bloques del modelo base.
- Soporte de tool calling / function calling: no disponible (modelo de generación de vídeo).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales: modo de pensamiento (etiquetas think), visión o audio: no disponibles.

## Casos de uso

- Generación de vídeo publicitario de producto: el adaptador se aplica sobre Wan 2.2 para producir tomas de un solo plano con movimiento coherente y detalle semántico realista, adecuado para clips cortos de demostración de producto.
- Creación de contenido para redes sociales: permite generar clips de 16 fotogramas o más con coherencia temporal, reduciendo el artefacto de parpadeo entre fotogramas gracias al entrenamiento con pérdida de velocidad y aceleración.
- Prototipado rápido de escenas en estudios de animación: el adaptador ligero (16 MB) se puede cargar sobre el modelo base en una estación de trabajo para iterar sobre prompts sin reentrenar.
- Integración en pipelines de Tensor.Art: la versión LoRA FP16 con claves `lora_unet_*` permite cargar el adaptador directamente en la plataforma Tensor.Art para generar vídeo desde la interfaz web.
- Investigación en realismo semántico de vídeo: el adaptador sirve como punto de partida para experimentos sobre coherencia temporal y fidelidad semántica en modelos de difusión de vídeo.
- Demostraciones en vivo mediante el Space del autor: el Space «jinxai-wan-nc5-ue-pro-video-studio» permite probar el adaptador sin infraestructura local.
- Fine-tuning posterior: al ser un LoRA de rango 128, se puede combinar con otros adaptadores o continuar el entrenamiento sobre datos propios de vídeo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor únicamente reporta métricas de validación del entrenamiento:

| Metrica | Inicio | Final | Variacion |
|---|---|---|---|
| Perdida EMA de validacion | 0,000330 | 0,000101 | -69,49 % |
| Similitud coseno semantica de validacion | 1,00000 | 0,99996 | -0,00004 |

No se proporcionan comparaciones con otros modelos de generación de vídeo ni métricas estándar como FVD, CLIP score o VBench.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; depende del modelo base Wan 2.2 sobre el que se aplica el adaptador. El adaptador en sí ocupa 16,13 MB en safetensors.
- GPU recomendadas: no disponible. El autor entrenó en NVIDIA A16 de Vultr; no se especifican requisitos de inferencia.
- Compatibilidad con GPU de consumo: no disponible; depende de la implementación del modelo base Wan 2.2.
- Opciones de despliegue: carga como LoRA sobre Wan 2.2; versión compatible con Tensor.Art; Space de Hugging Face del autor. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a modelos de vídeo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. El adaptador es específico para Wan 2.2 y no se han publicado comparativas con otros LoRA de vídeo ni con modelos base alternativos.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| jinxai-wan22-xl-semantic-realism-nc5-ue-pro | No disponible (adaptador 16,13 MB) | No disponible | Metricas de validacion propias (ver arriba) | Apache 2.0 | Hugging Face |
| Alternativas | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; el entrenamiento se realizó con 99 vídeos MP4 reales, lo que puede limitar la diversidad de dominios y estilos.
- Riesgo de alucinación: no disponible; en generación de vídeo, el riesgo se manifiesta como artefactos visuales o incoherencias temporales, no evaluadas en la información proporcionada.
- Limitaciones de contexto o idioma: no disponibles; el autor no documenta idiomas ni longitudes de prompt soportadas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Wan 2.2 puede tener su propia licencia que debe verificarse antes de producción.
- El adaptador está entrenado con T=16 fotogramas por vídeo; el rendimiento en secuencias más largas no está documentado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria del rendimiento.
- La model card no documenta el pipeline ni el formato de entrada esperado; es necesario consultar la documentación de Wan 2.2 y del Space del autor.
- La pérdida de validación reportada (0,000101) es una métrica interna del autor y no equivale a métricas estándar de calidad de vídeo.

## Enlaces

- Hugging Face: https://huggingface.co/AEUPH/jinxai-wan22-xl-semantic-realism-nc5-ue-pro
- Space de demostración: https://huggingface.co/spaces/AEUPH/jinxai-wan-nc5-ue-pro-video-studio
