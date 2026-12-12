# AndrPixel/NVIDIA-Nemotron-3.5-Bolt-74B-A9B-24GB-GGUF-mirror

## Resumen

Este repositorio no es un modelo original, sino un espejo no oficial (mirror) byte a byte del fichero GGUF `NVIDIA-Nemotron-3.5-Bolt-74B-A9B-24GB.gguf`, publicado originalmente por NVIDIA en el repositorio `nvidia/NVIDIA-Nemotron-3.5-Bolt-74B-A9B-24GB-GGUF`. El autor del espejo, AndrPixel, declara que la copia se realizó sobre la revisión `e0fecb69cb3e5e4c5e8a056fa2aec98c78e91246` sin modificación alguna, con SHA-256 `91d63363e782c8a3d5f4be42816eba8e0d42dd2530bd07a7d0d2dc440599af75`, y que su propósito es probar la aplicación "Mi servidor con IA".

El modelo subyacente es un Nemotron de la familia "Bolt" de NVIDIA, con 74.042.720.848 parámetros totales según los metadatos de safetensors, y una nomenclatura que sugiere una arquitectura de mezcla de expertos (MoE) con 9B de parámetros activos (A9B) y un objetivo de despliegue en 24 GB de VRAM. La información disponible en este repositorio es muy limitada: no incluye model card técnica, datos de entrenamiento, benchmarks ni especificaciones detalladas más allá de los metadatos del espejo.

Por tanto, esta ficha describe lo que se puede verificar desde el repositorio del espejo y advierte explícitamente de que cualquier dato técnico adicional debe contrastarse en el repositorio original de NVIDIA, que es la fuente autoritativa y el titular de la licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (la nomenclatura A9B sugiere mezcla de expertos, sin confirmar) |
| Parametros totales | 74.042.720.848 |
| Parametros activos | no disponible (la nomenclatura A9B sugiere ~9B activos, sin confirmar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (fichero pre-cuantizado de 22 GB en el repo) |
| Idiomas soportados | no disponible |
| Licencia | other (fichero LICENSE del repositorio original) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna, los datos de entrenamiento ni el proceso de alineación del modelo en este repositorio. El nombre del fichero (`74B-A9B`) y el tamaño del GGUF (22 GB) son compatibles con un modelo de gran tamaño total y un subconjunto de parámetros activos por token, patrón típico de las arquitecturas MoE, pero este extremo no está confirmado en la información proporcionada.

El repositorio es un espejo: no contiene pesos en safetensors, no incluye scripts de entrenamiento ni documentación sobre el corpus, el número de tokens o las técnicas de RLHF/DPO aplicadas. Cualquier afirmación sobre la arquitectura o el entrenamiento debe verificarse en el repositorio original de NVIDIA.

## Capacidades

- Generación de texto conversacional: el tag `conversational` del repositorio indica que el modelo está orientado a diálogo.
- Compatibilidad con endpoints: el tag `endpoints_compatible` sugiere que puede servirse mediante infraestructura de inferencia estándar.
- Capacidades específicas (razonamiento, código, matemáticas, tool calling, agentes, multilingüismo, visión, audio, modo thinking): no disponibles en la información proporcionada.

## Casos de uso

- Despliegue local de un modelo de gran tamaño en formato GGUF: el fichero de 22 GB permite probar inferencia cuantizada en entornos con recursos limitados, usando runners compatibles con GGUF.
- Evaluación de aplicaciones de servidor de IA: el autor declara que el espejo sirve para probar la aplicación "Mi servidor con IA", por lo que encaja en pruebas de integración de backends de inferencia.
- Verificación de integridad de artefactos: al incluir SHA-256 y revisión de origen, el repositorio es útil para validar pipelines de descarga y comprobación de ficheros.
- Experimentación con modelos MoE de gran tamaño: si se confirma la arquitectura, permitiría comparar latencia y calidad frente a modelos densos equivalentes en un mismo hardware.
- Réplica de entornos de producción: al ser una copia byte a byte, sirve para reproducir el comportamiento del modelo original en pruebas sin depender del repositorio de NVIDIA.
- Docencia y formación: útil para explicar el formato GGUF, la cuantización y la verificación de procedencia de artefactos en cursos de IA open source.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el fichero GGUF ocupa 22 GB, por lo que se necesita al menos ese espacio en memoria (GPU o RAM del sistema) para cargarlo, más overhead del runner.
- GPU recomendadas: no disponibles en la información proporcionada; por tamaño, encajaría en GPUs con 24 GB o más (por ejemplo, RTX 4090, A100 40/80 GB, H100) si la cuantización lo permite.
- GPU de consumo: plausible en tarjetas de 24 GB si el fichero está cuantizado a un tamaño que quepa, aunque no está confirmado.
- Opciones de despliegue: runners compatibles con GGUF (llama.cpp, Ollama y similares); el tag `endpoints_compatible` sugiere también servidores de inferencia con API compatible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Nemotron-3.5-Bolt-74B-A9B (este espejo) | 74.042.720.848 | no disponible | other | GGUF en HF (espejo) |
| Modelos MoE de ~70B con ~9B activos de otros fabricantes | no disponible | no disponible | variable | no disponible |
| Modelos densos de ~70B en GGUF | no disponible | no disponible | variable | no disponible |

No se dispone de datos suficientes para establecer una comparativa rigurosa con alternativas concretas.

## Limitaciones y advertencias

- Este repositorio es un espejo no oficial: no es una publicación de NVIDIA y no debe citarse como fuente autoritativa.
- La licencia es `other`; es imprescindible revisar el fichero LICENSE del repositorio original antes de cualquier uso comercial.
- No hay información sobre sesgos, alucinación, idiomas o limitaciones de contexto en este repositorio.
- El SHA-256 y la revisión declarados permiten verificar la integridad, pero no sustituyen la revisión del repositorio original.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.
- El uso en producción requiere verificar la procedencia, la licencia y las capacidades reales del modelo en el repositorio de NVIDIA.

## Enlaces

- Espejo en Hugging Face: https://huggingface.co/AndrPixel/NVIDIA-Nemotron-3.5-Bolt-74B-A9B-24GB-GGUF-mirror
- Repositorio original: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-74B-A9B-24GB-GGUF
- Revisión referenciada: `e0fecb69cb3e5e4c5e8a056fa2aec98c78e91246`
