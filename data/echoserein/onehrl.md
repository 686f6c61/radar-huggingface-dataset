# EchoSerein/OneHRL

## Resumen

OneHRL es un modelo de fusión de imágenes infrarrojas y visibles degradadas que combina restauración y fusión en un único paso de generación. Lo desarrollan investigadores de la University of Science and Technology Beijing y Amap (Alibaba Group), y se presentó como Spotlight en NeurIPS 2026. El problema que resuelve es doble: por un lado, las imágenes infrarrojas y visibles captadas en condiciones reales suelen estar degradadas (ruido, baja iluminación, desenfoque); por otro, la fusión tradicional requiere pipelines de varios pasos y modelos separados de restauración y fusión.

La propuesta técnica es un pipeline de difusión de un solo paso destilado, entrenado con aprendizaje por refuerzo híbrido y recompensas de grueso a fino que preservan la coherencia semántica global y los detalles a nivel de objeto. El repositorio publica los pesos finales (tras la etapa de RL) para dos benchmarks: MSRS (salida 640×480) y M3FD (salida 1024×768), cada uno en un directorio con pipeline Diffusers completo en FP32 safetensors.

El modelo es relevante porque demuestra que la destilación a un paso combinada con RL puede sustituir pipelines multi-etapa en tareas de restauración y fusión, reduciendo la latencia de inferencia y manteniendo calidad competitiva en benchmarks de fusión infrarrojo-visible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de difusión de un paso (transformer `OneHRL` de 8 capas y 8 cabezas + `FeatureFusionBlock` de 2 capas y 8 cabezas + VAE `AutoencoderKLQwenImage`) |
| Parametros totales | 342.620.723 (suma de VAE 126.892.531 + fusion_block 52.667.392 + transformer 163.060.800) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de imagen, no de texto) |
| Tipos de cuantizacion | No disponible (pesos publicados en FP32 safetensors) |
| Idiomas soportados | No disponible (modelo de imagen, sin componente textual) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (FP32), pipeline Diffusers local |

## Arquitectura y entrenamiento

OneHRL es un pipeline de difusión de un solo paso para fusión infrarrojo-visible con restauración integrada. Se compone de tres módulos principales: un VAE tomado de Qwen-Image-Edit (`AutoencoderKLQwenImage`, 126,9 M de parámetros), un `FeatureFusionBlock` de 2 capas y 8 cabezas de atención (52,7 M) que combina las representaciones de las dos modalidades, y un transformer `OneHRL` de 8 capas y 8 cabezas (163,1 M) que genera la imagen fusionada. El scheduler es `FlowMatchEulerDiscreteScheduler`, coherente con un esquema de flow matching.

El entrenamiento combina destilación a un paso (para eliminar la necesidad de múltiples pasos de denoising) con aprendizaje por refuerzo híbrido. Las recompensas son de grueso a fino: una recompensa global que preserva la coherencia semántica y recompensas a nivel de objeto que mantienen los detalles finos. El repositorio publica los pesos tras la etapa de RL, no los checkpoints intermedios. No se detallan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se usó DPO o RLHF clásico; el paper (arXiv:2611.33857) es la referencia para esos datos.

## Capacidades

- Fusión de imágenes infrarrojas y visibles en un solo paso de generación.
- Restauración integrada de imágenes degradadas (ruido, baja iluminación, desenfoque) durante la propia fusión.
- Generación image-to-image con resolución de salida configurable (por defecto 640×480 para MSRS y 1024×768 para M3FD).
- Preservación de coherencia semántica global y detalles a nivel de objeto gracias a las recompensas de grueso a fino del RL.
- Inferencia en un único paso de denoising, lo que reduce la latencia frente a pipelines de difusión multi-paso.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente de imagen.

## Casos de uso

- Vigilancia nocturna y seguridad perimetral: el modelo fusiona la imagen térmica (infrarrojo) con la visible para producir una única imagen con información térmica y de color, útil cuando la iluminación es baja o hay degradación por ruido. La inferencia en un solo paso permite procesar flujos de vídeo en tiempo casi real.
- Conducción autónoma y ADAS: la fusión de infrarrojo y visible mejora la detección de peatones y obstáculos en condiciones de niebla, lluvia o noche. El checkpoint M3FD a 1024×768 es adecuado para percepción a media distancia.
- Inspección industrial y mantenimiento predictivo: la fusión restaurada permite localizar puntos calientes (infrarrojo) sobre la imagen visible de la maquinaria, facilitando el diagnóstico visual.
- Agricultura de precisión y teledetección: la fusión de bandas térmicas y visibles en drones permite evaluar estrés hídrico o sanitario de cultivos con una sola imagen de salida.
- Monitorización medioambiental y búsqueda y rescate: la restauración integrada ayuda cuando las capturas aéreas llegan degradadas por humo, polvo o baja visibilidad, y la fusión con infrarrojo mejora la localización de personas o focos de incendio.
- Investigación en fusión de imágenes: el repositorio sirve como baseline reproducible (pesos FP32, manifest con SHA-256, código de inferencia) para comparar métodos de fusión infrarrojo-visible en los benchmarks MSRS y M3FD.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye tablas de métricas (por ejemplo, EN, SD, MI, VIF, Qabf) ni comparativas numéricas con otros métodos; esos datos deben consultarse en el paper arXiv:2611.33857.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en FP32 suman aproximadamente 1,37 GB por checkpoint (342,6 M de parámetros). Con activaciones y buffers de inferencia, se estima un consumo en torno a 3-5 GB de VRAM, aunque no se proporciona una cifra oficial.
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM; para el checkpoint M3FD a 1024×768 se recomienda una GPU con 8-12 GB o más para evitar cuellos de botella de memoria.
- Compatibilidad con GPU de consumo: sí, cabe en GPUs de consumo como RTX 3060, RTX 4060, RTX 4070 o RTX 4090, siempre que se disponga de VRAM suficiente para la resolución de salida elegida.
- Opciones de despliegue: el repositorio usa Diffusers 0.35.1 con PyTorch 2.5.0 y CUDA 12.1, y un script `infer.py` propio. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de imagen de este tipo). El pipeline es un directorio Diffusers local cargable con `--model-path`.
- Latencia y throughput: no disponibles en la información proporcionada. Al ser un modelo de un solo paso, la latencia esperada es inferior a la de pipelines de difusión multi-paso, pero no se publican cifras.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparativas publicadas en la información proporcionada para establecer una comparativa numérica con alternativas. Como referencia cualitativa de la categoría (fusión infrarrojo-visible), los métodos habituales son pipelines separados de restauración y fusión (por ejemplo, enfoques basados en GAN o en difusión multi-paso), frente a los cuales OneHRL propone un único paso con RL híbrido. No se han encontrado en la información disponible modelos comparables con especificaciones verificables para incluir en una tabla.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la model card; al ser un modelo entrenado sobre MSRS y M3FD, su comportamiento puede degradarse fuera de la distribución de esos datasets (otras cámaras, otras condiciones atmosféricas).
- Riesgo de alucinación: como modelo generativo de imagen, puede introducir detalles inexistentes en la escena fusionada; en aplicaciones críticas (seguridad, conducción) conviene validar las salidas.
- Limitaciones de contexto o idioma: no aplica componente textual; el modelo está especializado en pares infrarrojo-visible y no en otras modalidades.
- Restricciones de licencia: Apache 2.0 para el modelo, pero los componentes upstream (VAE de Qwen-Image-Edit) mantienen sus propios términos de licencia, que deben revisarse para uso comercial.
- Caveats para producción: los pesos se publican en FP32 (1,37 GB por checkpoint), sin versiones cuantizadas oficiales; el código de inferencia está en el repositorio de GitHub y no en el repo de Hugging Face; el modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria extensa.
- El checkpoint está entrenado para resoluciones concretas (640×480 para MSRS, 1024×768 para M3FD); usar otras resoluciones puede afectar a la calidad.

## Enlaces

- Hugging Face: https://huggingface.co/EchoSerein/OneHRL
- Paper (arXiv): https://arxiv.org/abs/2611.33857
- Código (GitHub): https://github.com/yuhongwei22/OneHRL
- Project page: https://yuhongwei22.github.io/onehrl-site/
- Qwen-Image-Edit (VAE upstream): https://huggingface.co/Qwen/Qwen-Image-Edit
- X2Edit (agradecimiento): https://github.com/OPPO-Mente-Lab/X2Edit
- Diffusers: https://github.com/huggingface/diffusers
