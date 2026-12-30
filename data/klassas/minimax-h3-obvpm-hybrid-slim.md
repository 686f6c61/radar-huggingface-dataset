# klassas/minimax-h3-obvpm-hybrid-slim

## Resumen

`klassas/minimax-h3-obvpm-hybrid-slim` es un repositorio de pesos preparado para servir un endpoint serverless en RunPod, construido como fork "slim" del modelo híbrido MiniMax H3 en su variante FL2VA/Ref2VA (frame-to-video / reference-to-video con audio). Lo publica el usuario klassas y agrupa un checkpoint de difusión en int8 junto con el resto de componentes necesarios para la inferencia (text encoder compartido, VAE y un LoRA turbo de Ref2V).

El interés del repositorio es operativo más que de investigación: no se distribuye el modelo base completo, sino un subconjunto curado de ficheros copiados de terceros (`qq2845547190/Minimax-H3-fl2va-ref2va-hybrid-models` y `fkyyy/minimax-h3-comfy-r2v-slim`) para reducir el tamaño de descarga en un entorno de caché serverless. El modelo de difusión Ref2VA "plano" se excluye intencionadamente.

Con 47,2 GB de peso total en el repositorio, está claramente orientado a entornos con GPU de gama alta o servidores con VRAM amplia, y no a ejecución local en equipos de consumo. La información pública disponible es muy limitada: no consta licencia, idiomas, pipeline declarados ni resultados de benchmark.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion hibrido FL2VA/Ref2VA (frame-to-video/reference-to-video con audio), checkpoint en int8 |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 (checkpoint `b25-49-int8.safetensors`); el resto de componentes sin cuantizacion especificada |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (estructura tipo ComfyUI/diffusers con carpetas `diffusion_models/`, text encoder, VAE) |

## Arquitectura y entrenamiento

El repositorio contiene un modelo de difusión híbrido identificado como `minimax_h3_hybrid_fl2va_ref2va_b25-49-int8.safetensors`, lo que apunta a una variante de MiniMax H3 capaz de resolver tanto tareas frame-to-video con audio (FL2VA) como reference-to-video con audio (Ref2VA). El sufijo `b25-49` sugiere un recorte o selección de bloques/etapas concretas del modelo original, aunque la model card no detalla el criterio. El checkpoint está cuantizado a int8, presumiblemente para reducir la huella de memoria y acelerar la inferencia en GPU.

No se proporciona información sobre el número de tokens de entrenamiento, la composición del dataset, ni sobre si hubo etapas de ajuste tipo RLHF o DPO. Tampoco se describe ninguna innovación técnica específica más allá del propio diseño híbrido y la cuantización int8. El resto de componentes (text encoder compartido, VAEs y un LoRA turbo de Ref2V) proviene del repositorio `fkyyy/minimax-h3-comfy-r2v-slim`, según indica la model card.

## Capacidades

- Generación de vídeo a partir de fotogramas iniciales (FL2VA) con audio asociado.
- Generación de vídeo a partir de imágenes de referencia (Ref2VA) con audio asociado.
- Uso combinado de ambos modos en un único checkpoint híbrido.
- LoRA turbo de Ref2V incluido, orientado a reducir pasos de muestreo en la generación de vídeo por referencia.
- Integración esperada con pipelines tipo ComfyUI, por la estructura de carpetas y nombres de fichero.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Otras capacidades especiales (modo thinking, visión, audio): la generación de audio forma parte del diseño (FL2VA/Ref2VA con audio), pero no hay detalles técnicos publicados.

## Casos de uso

- Servicio serverless de generación de vídeo en RunPod: el repositorio está explícitamente pensado como "cached model" para un endpoint serverless, de modo que el contenedor no descargue los 47,2 GB en cada arranque en frío sino que los tenga precargados. Es el caso de uso principal por diseño.
- Animar una imagen fija (image-to-video con audio) en un pipeline ComfyUI: el fichero FL2VA permite crear clips a partir de un fotograma inicial con pista de audio generada, útil para prototipos de publicidad o contenido corto.
- Generación de vídeo guiada por referencia visual (Ref2VA): permite condicionar el resultado por una o varias imágenes de referencia para mantener consistencia de personaje o estilo entre clips.
- Prototipado de herramientas creativas con LoRA turbo: al incluir el LoRA turbo de Ref2V, encaja en flujos donde se prioriza la velocidad frente a la máxima fidelidad, reduciendo pasos de muestreo.
- Caché de pesos compartida en un cluster de inferencia: el tamaño del repo (47,2 GB) y la exclusión deliberada del modelo Ref2VA plano lo hacen adecuado como artefacto único para nodos GPU dedicados a la familia MiniMax H3 híbrida.
- Pruebas de cuantización int8 en difusión de vídeo: sirve como referencia para evaluar impacto de int8 en fidelidad y latencia dentro de la familia MiniMax H3, comparando contra checkpoints sin cuantizar si se dispone de ellos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia aproximada, un checkpoint de difusión de vídeo en int8 y un repo de 47,2 GB suele requerir GPUs de 24 GB o superiores solo para cargar pesos, y con frecuencia 40-80 GB para inferencia cómoda, pero no hay cifras confirmadas en la información disponible.
- GPU recomendadas: no disponibles en la model card. Por el tamaño y por el contexto de RunPod serverless, encaje esperable en A100 80 GB, H100 80 GB o L40S 48 GB; no confirmado.
- Encaje en GPU de consumo: poco probable en tarjetas de 16 GB o menos; en RTX 4090 (24 GB) sería ajustado y no confirmado.
- Opciones de despliegue: RunPod Serverless (caso de uso declarado). Compatible presumiblemente con ComfyUI (por la estructura de ficheros), y posiblemente con Diffusers/V-A/H 后, pero no se explicita. No hay mención a vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de difusión.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `klassas/minimax-h3-obvpm-hybrid-slim` | no disponible | no disponible | no disponible | HF, repo 47,2 GB | Fork slim para RunPod, incluye solo FL2VA/Ref2VA híbrido int8 + text encoder + VAE + LoRA turbo Ref2V |
| `qq2845547190/Minimax-H3-fl2va-ref2va-hybrid-models` | no disponible | no disponible | no disponible | HF | Origen del checkpoint de difusión; probablemente contiene más variantes y no solo el int8 b25-49 |
| `fkyyy/minimax-h3-comfy-r2v-slim` | no disponible | no disponible | no disponible | HF | Origen de text encoder, VAE y LoRA turbo Ref2V; orientado a ComfyUI |

No se dispone de datos de benchmark ni de especificaciones comparativas fiables para otros modelos de vídeo con audio de la misma categoría.

## Limitaciones y advertencias

- Licencia no declarada: el repositorio no especifica licencia, por lo que el uso comercial no puede asumirse y convendría verificar la licencia de los repositorios de origen (`qq2845547190/...` y `fkyyy/...`) antes de producción.
- Es un fork operativo, no un modelo original: la model card es explícitamente una nota de despliegue, no una ficha técnica; faltan datos de entrenamiento, benchmarks y evaluación.
- Exclusión intencionada del difusión Ref2VA plano: no es un paquete completo de la familia MiniMax H3; si se necesita generación Ref2VA sin el modo híbrido, hay que buscar el checkpoint en otro repositorio.
- Riesgo de alucinación visual y artefactos: aplicable a modelos de difusión de vídeo, sin evaluación cuantitativa publicada que lo mitigue o documente.
- Sin datos de idiomas, sesgos, contexto ni resolución de salida: no se puede garantizar comportamiento multilingüe ni estabilidad estética más allá de lo que publique el autor original.
- Sin pipeline declarado en Hugging Face: no aparece un `pipeline_tag`, lo que dificulta el descubrimiento automático y su uso directo con `pipeline()` de Diffusers.
- Tamaño de 47,2 GB: implica una descarga y almacenamiento considerables y probablemente una máquina con VRAM amplia; no apto para equipos personales sin GPU de gama alta.
- Repo con 0 descargas y 0 likes en la fecha de consulta: no hay señales de validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/klassas/minimax-h3-obvpm-hybrid-slim
- Origen del checkpoint de difusión híbrido: https://huggingface.co/qq2845547190/Minimax-H3-fl2va-ref2va-hybrid-models
- Origen de text encoder, VAE y LoRA turbo Ref2V: https://huggingface.co/fkyyy/minimax-h3-comfy-r2v-slim
