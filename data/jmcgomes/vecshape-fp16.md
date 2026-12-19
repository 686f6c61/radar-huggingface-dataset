# jmcgomes/VecShape-fp16

## Resumen

VecShape-fp16 es una conversión no oficial a media precisión (float16) del modelo VecShape de wushuang98, orientado a la tarea image-to-3d, es decir, la reconstrucción de geometría 3D a partir de una imagen de entrada. El modelo original emplea una arquitectura DiT (Diffusion Transformer) combinada con un decodificador VAE, y este repositorio reproduce exactamente la precisión en la que el modelo se ejecuta habitualmente: los pesos y sesgos de las capas lineales del DiT y del decodificador VAE se almacenan en float16, mientras que normas y embeddings permanecen en float32.

El interés práctico de esta conversión es la reducción de tamaño: el repositorio ocupa 8,7 GB frente a los 17,4 GB de los ficheros float32 originales, manteniendo los pesos bit a bit idénticos a cargar el modelo original y convertir las capas lineales a float16 en tiempo de carga. El único cambio adicional es que `model_index.json` apunta el codificador de imagen a `jmcgomes/dinov2-large-fp16`, una copia en float16 de `facebook/dinov2-large`. Se distribuye bajo licencia MIT, igual que el modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (Diffusion Transformer) con decodificador VAE y codificador de imagen DINOv2-large |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (modelo de imagen a 3D, no de texto) |
| Tipos de cuantizacion | float16 para capas lineales del DiT y del decodificador VAE; float32 para normas y embeddings |
| Idiomas soportados | no disponible (no aplica, modelo image-to-3d) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue un esquema de difusión basado en transformer (DiT) para generar representaciones 3D, con un decodificador VAE que convierte la representación latente en geometría y un codificador de imagen DINOv2-large que extrae las características visuales de la imagen de entrada. En esta conversión, todas las capas `nn.Linear` del DiT y del decodificador VAE se almacenan en float16, mientras que las normas y los embeddings se mantienen en float32 para preservar la estabilidad numérica.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni sobre si se aplicaron técnicas de ajuste como RLHF o DPO. Tampoco se documentan innovaciones técnicas adicionales más allá de la propia arquitectura DiT + VAE + DINOv2. La conversión se realizó sobre el commit `91ce3b055dd3564e5db9f519e5a63195ce640050` del repositorio original.

## Capacidades

- Reconstrucción de geometría 3D a partir de una única imagen (pipeline image-to-3d).
- Generación de representaciones 3D mediante difusión con backbone transformer (DiT).
- Extracción de características visuales mediante el codificador DINOv2-large incluido como dependencia en float16.
- Ejecución en media precisión (float16) con pesos bit a bit idénticos a la conversión en tiempo de carga del modelo original.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, tool calling, agentes ni multilingüismo, al no ser un modelo de lenguaje.

## Casos de uso

- Prototipado de reconstrucción 3D desde imagen única: el modelo permite obtener una malla o representación 3D a partir de una fotografía, útil para experimentar con pipelines image-to-3d sin necesidad de cargar los 17,4 GB del modelo original en float32.
- Despliegue en entornos con VRAM limitada: al ocupar 8,7 GB en disco y ejecutarse en float16, facilita la carga en GPUs de gama alta consumer o profesional con menos memoria disponible que la requerida por la versión float32.
- Integración en aplicaciones de diseño y modelado asistido: permite generar borradores 3D a partir de referencias visuales para flujos de trabajo de diseño de producto o arquitectura.
- Investigación en visión por computador: sirve como base para experimentos de reconstrucción 3D, comparación de codificadores visuales (DINOv2-large) o evaluación de técnicas de difusión en el dominio 3D.
- Generación de activos para videojuegos y realidad aumentada: obtención rápida de geometría preliminar a partir de imágenes de referencia para prototipado de assets.
- Reproducción de resultados: al mantener los pesos bit a bit idénticos a la conversión en tiempo de carga del original, es adecuado para reproducir experimentos del modelo base con menor huella de almacenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 8,7 GB en disco en float16, por lo que se requiere al menos una GPU con capacidad suficiente para cargar los pesos en memoria (orientativamente 10-12 GB o más, incluyendo activaciones y el codificador DINOv2-large).
- GPU recomendadas: no disponible; por tamaño de pesos, GPUs con 16 GB o más de VRAM (por ejemplo, RTX 4090, A100, H100) son las candidatas razonables, aunque el autor no lo especifica.
- Cabe en GPU consumer: probablemente en GPUs con 16 GB o más de VRAM, aunque no se confirma en la información disponible.
- Opciones de despliegue: no disponible; al usar safetensors y un `model_index.json` compatible con pipelines de difusión, se integraría en frameworks tipo diffusers, aunque no se documenta explícitamente.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| jmcgomes/VecShape-fp16 | no disponible | no aplica (image-to-3d) | no disponible | MIT | Hugging Face (0 descargas, 0 likes) |
| wushuang98/VecShape (original) | no disponible | no aplica (image-to-3d) | no disponible | MIT | Hugging Face (modelo base) |
| facebook/dinov2-large (codificador) | no disponible | no aplica | no disponible | no disponible en la informacion | Hugging Face (usado como dependencia) |

No se dispone de datos suficientes para comparar rendimiento numérico con alternativas de la misma categoría (image-to-3d).

## Limitaciones y advertencias

- Es una conversión no oficial: no ha sido validada por el autor original del modelo, aunque los pesos son bit a bit idénticos a la conversión en tiempo de carga del original.
- La precisión float16 en las capas lineales puede introducir diferencias numéricas en algunos entornos frente a float32, aunque el autor indica que la carga es equivalente.
- Dependencia externa: `model_index.json` apunta a `jmcgomes/dinov2-large-fp16`, por lo que es necesario descargar también ese repositorio para la ejecución completa.
- No hay información sobre sesgos, tasas de alucinación geométrica ni calidad de reconstrucción 3D en la documentación disponible.
- El repositorio tiene 0 descargas y 0 likes, lo que indica que no ha sido ampliamente probado por la comunidad.
- Licencia MIT: permite uso comercial, pero se recomienda revisar la licencia del modelo base y del codificador DINOv2-large por separado.
- No se documentan requisitos de hardware ni opciones de despliegue, por lo que la puesta en producción requeriría validación adicional.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/jmcgomes/VecShape-fp16
- Modelo base: https://huggingface.co/wushuang98/VecShape
- Codificador de imagen en float16: https://huggingface.co/jmcgomes/dinov2-large-fp16
- Codificador original: https://huggingface.co/facebook/dinov2-large
