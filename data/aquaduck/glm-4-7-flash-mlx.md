# aquaduck/GLM-4.7-Flash-MLX

## Resumen

`aquaduck/GLM-4.7-Flash-MLX` es una redistribución en formato MLX de 4 bits del modelo `zai-org/GLM-4.7-Flash`, un modelo de lenguaje causal de Z.ai con 31.200 millones de parámetros, arquitectura GLM-4.7-Flash (GQA con 20 cabezas de consulta y 20 de clave/valor, 47 capas y dimensión oculta de 2048) y una ventana de contexto nativa de 202.752 tokens. El repositorio no entrena ni recuantiza: empaqueta los pesos MLX de 4 bits ya producidos por `mlx-lm` y añade, de forma opcional, dos shards de capas contiguas cortados en el punto medio (capa 24) para carga escalonada o distribuida en varios nodos.

La relevancia práctica del repositorio es de despliegue: ofrece un único archivo safetensors MLX de 4 bits (~16,85 GB) compatible con `mlx-lm` para ejecución local en Apple Silicon, más dos paquetes de capas (`layers-0-24` y `layers-24-47`, ~8,45 GB y ~8,58 GB) pensados para el cargador escalonado de la aplicación de escritorio de Aquaduck. La licencia es MIT, heredada del modelo base.

El modelo está orientado a generación de texto conversacional multilingüe, con plantilla de chat propia del modelo base que incluye modos de instrucción y de razonamiento (etiquetas think). No se han publicado evaluaciones específicas para esta cuantización ni para los shards.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GLM-4.7-Flash (transformer causal, GQA: 20 cabezas Q / 20 cabezas KV, 47 capas, hidden dim 2048) |
| Parametros totales | 31,2 B |
| Parametros activos | no disponible (la model card no indica que sea MoE; el tag `glm4_moe_lite` aparece en los metadatos del repo) |
| Longitud de contexto | 202.752 tokens (nativa) |
| Tipos de cuantizacion | 4 bits (MLX) |
| Idiomas soportados | Multilingüe (los mismos que el modelo base; no se detallan) |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX); empaquetado `mlx-package-v1` con shards de capas |

## Arquitectura y entrenamiento

El modelo base es un transformer causal de 31,2 B de parámetros con atención por grupos de consulta (GQA) de 20 cabezas Q y 20 cabezas KV, 47 capas y dimensión oculta de 2048. El repositorio de Aquaduck no ejecuta entrenamiento ni ajuste fino: los pesos provienen de Z.ai y la cuantización a 4 bits en MLX fue generada con `mlx-lm` por el propio origen `zai-org/GLM-4.7-Flash`. Este repositorio solo aloja el archivo MLX completo y, cuando se divide, lo empaqueta en shards de capas contiguas con índices de fin exclusivos.

El empaquetado divide las 47 capas en dos etapas con frontera válida en la capa 24 (`maxStages: 2`): `layers-0-24/model.safetensors` (capas 0 a 23, ~8,45 GB) y `layers-24-47/model.safetensors` (capas 24 a 46, ~8,58 GB). Los shards no introducen cambios en los pesos más allá del empaquetado y no son modelos completos utilizables directamente con `mlx-lm` estándar. No se documentan datos de entrenamiento, composición del dataset ni métodos de alineación (RLHF/DPO) en la información disponible.

## Capacidades

- Generación de texto conversacional en modo instrucción y en modo de razonamiento (etiquetas think), según la plantilla de chat del modelo base.
- Ventana de contexto nativa de 202.752 tokens, adecuada para documentos largos y conversaciones multi-turno extensas.
- Soporte multilingüe heredado del modelo base (no se enumeran los idiomas concretos).
- Capacidades de código, matemáticas y razonamiento: no disponible en la información proporcionada para esta ficha; deben consultarse en la model card del modelo base.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Inferencia local en Apple Silicon: cargar `model-00001-of-00004.safetensors` con `mlx-lm` para ejecutar el modelo de 4 bits en un Mac con memoria unificada suficiente, sin depender de GPU dedicada ni de servicios en la nube.
- Procesamiento de documentos largos: aprovechar la ventana de 202.752 tokens para resumir, extraer información o responder preguntas sobre contratos, informes o bases de código extensas en una sola pasada.
- Asistentes conversacionales multi-turno: usar la plantilla de chat del modelo base en modo instrucción para mantener diálogos largos con memoria de contexto amplia.
- Carga escalonada en varios nodos: emplear los shards `layers-0-24` y `layers-24-47` con el cargador `aqd` de la aplicación de escritorio de Aquaduck para distribuir la carga de un modelo de ~17 GB entre dos dispositivos o etapas de arranque.
- Razonamiento guiado en local: activar el modo de razonamiento (etiquetas think) del modelo base para tareas de análisis y resolución de problemas donde interesa ver el proceso intermedio.
- Evaluación y prototipado de cuantización: comparar la calidad del MLX de 4 bits frente a versiones de mayor precisión del modelo base en tareas propias antes de decidir el despliegue en producción.
- Integración en pipelines de generación de texto: usar el formato safetensors MLX desde scripts de Python con `mlx-lm` para tareas por lotes de generación y clasificación de texto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no hay evaluaciones separadas para el MLX alojado ni para los shards, y remite a la model card de `zai-org/GLM-4.7-Flash`.

## Requisitos de hardware

- VRAM/memoria unificada estimada para inferencia: aproximadamente 17 GB solo para los pesos en 4 bits (archivo `model-00001-of-00004.safetensors` de ~16,85 GB), más la memoria de la caché KV para el contexto utilizado; con 202.752 tokens de contexto la caché KV puede ser muy grande y exige memoria adicional significativa.
- GPU recomendadas: el formato MLX está pensado para Apple Silicon (series M); no es un formato para GPU NVIDIA/AMD con CUDA o ROCm.
- Cabe en equipos consumer Apple: Mac con memoria unificada de 32 GB o superior es el escenario razonable para el archivo completo con contexto moderado; los shards de ~8,5 GB permiten cargas por etapas en equipos con menos memoria.
- Opciones de despliegue: `mlx-lm` (compatible con el archivo completo `model-00001-of-00004.safetensors`), aplicación de escritorio de Aquaduck (cargador `aqd` con paquetes `mlx-package-v1` para los shards). Los shards no son compatibles con `mlx-lm` estándar. No disponible para vLLM, llama.cpp, Ollama ni TGI, que no consumen pesos MLX.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion / formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| aquaduck/GLM-4.7-Flash-MLX | 31,2 B | 202.752 tokens | 4 bits, MLX safetensors + shards de capas | MIT | Hugging Face (394 descargas) |
| zai-org/GLM-4.7-Flash | 31,2 B | 202.752 tokens | pesos originales y variante 4 bits MLX | MIT | Hugging Face (modelo base) |
| Alternativas de ~30 B con contexto largo | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparación documentada en la información disponible es con el modelo base `zai-org/GLM-4.7-Flash`, del que este repositorio hereda arquitectura, capacidades y licencia, diferenciándose solo por el empaquetado MLX de 4 bits y los shards de capas.

## Limitaciones y advertencias

- La cuantización a 4 bits puede degradar la calidad respecto a las versiones de mayor precisión del modelo base.
- Los shards `layers-0-24` y `layers-24-47` no son modelos completos: no funcionan como modelos independientes ni con `mlx-lm` estándar; solo sirven para el cargador escalonado `aqd`.
- Es obligatorio usar la plantilla de chat del modelo base (incluidos los modos de razonamiento e instrucción); otros formatos de prompt no funcionarán correctamente.
- Sesgos conocidos: los mismos que el modelo base `zai-org/GLM-4.7-Flash`; no se detallan en la información disponible.
- Riesgo de alucinación: no cuantificado en la información disponible; aplican las advertencias generales del modelo base.
- Idiomas: el modelo es multilingüe según el modelo base, pero no se enumeran los idiomas soportados ni su calidad relativa.
- Licencia MIT: permite uso comercial, pero deben respetarse las indicaciones de la model card del modelo base.
- El repositorio es solo de alojamiento y empaquetado: no hay soporte, evaluaciones ni garantías propias de Aquaduck más allá de la redistribución.
- El formato MLX limita el despliegue a Apple Silicon; no es utilizable en infraestructura con GPU NVIDIA.
- El contexto de 202.752 tokens exige memoria adicional considerable para la caché KV, lo que puede hacer inviable el contexto completo en equipos con memoria unificada limitada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/aquaduck/GLM-4.7-Flash-MLX
- Modelo base: https://huggingface.co/zai-org/GLM-4.7-Flash
- Cuantización MLX de origen: https://huggingface.co/zai-org/GLM-4.7-Flash
- Perfil de Aquaduck en Hugging Face: https://huggingface.co/aquaduck
- mlx-lm: https://github.com/ml-explore/mlx-lm
