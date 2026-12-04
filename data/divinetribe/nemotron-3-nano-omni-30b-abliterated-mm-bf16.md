# divinetribe/Nemotron-3-Nano-Omni-30B-Abliterated-MM-bf16

## Resumen

Nemotron-3-Nano-Omni-30B-Abliterated-MM-bf16 es una compilacion no oficial del modelo multimodal Nemotron-3-Nano-Omni-30B de NVIDIA, publicada por el usuario divinetribe. Se trata de una version "abliterated" en la que se ha eliminado la direccion de rechazo (refusal direction) de la pila de lenguaje mediante ablacion direccional, manteniendo intactos los torres de vision y audio. El resultado es un modelo tri-modal (texto, imagen y audio) que responde sin los filtros de seguridad del modelo original.

El modelo base es la variante NemotronH_Nano_Omni_Reasoning_V3 en formato MLX bf16, publicada por mlx-community, y esta compilacion esta pensada especificamente para Apple Silicon mediante la libreria mlx-vlm. Cuenta con 33.015.598.918 parametros totales segun los safetensors, con un repositorio de 66 GB en precision completa.

Su relevancia actual radica en que, segun el autor, es la primera compilacion abliterated de un modelo Omni en MLX capaz de ejecutarse en un Mac, ya que las otras versiones sin censura disponibles son NVFP4 o GGUF. Ademas, existe una conversion a GGUF realizada por un tercero que permite ejecutarlo en llama.cpp con cuantizacion Q4_K_M.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NemotronH_Nano_Omni_Reasoning_V3 (hibrida: Mamba + atencion + MoE, con torres de vision y audio) |
| Parametros totales | 33.015.598.918 |
| Parametros activos | no disponible (el nombre del modelo base sugiere 3B activos, sin confirmacion en la informacion proporcionada) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16 (completa); existe conversion GGUF Q4_K_M por terceros |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | safetensors (MLX); GGUF disponible en repositorio de terceros |

## Arquitectura y entrenamiento

El modelo base pertenece a la familia NemotronH, una arquitectura hibrida que combina capas Mamba (modelos de espacio de estados) con capas de atencion y capas de mezcla de expertos (MoE). La model card del autor confirma la presencia de proyecciones MoE con expertos enrutados (`switch_mlp.fc1`, `switch_mlp.fc2`) y expertos compartidos (`down_proj`), ademas de proyecciones de salida Mamba (`out_proj`) y de atencion (`o_proj`). La pila multimodal se compone de 401 tensores de lenguaje, 390 de vision, 684 de audio y 6 de proyeccion, con nombres identicos a los del modelo base.

El proceso de abliteracion aplicado sigue el metodo de ablacion direccional de Arditi et al. El autor senala que la direccion de rechazo de este modelo esta distribuida en dos bloques (16 y 31), de modo que una ablacion de una sola capa deja el modelo rechazando peticiones. Ambas direcciones se ortogonalizan mediante Gram-Schmidt y se eliminan de todas las proyecciones que escriben en el flujo residual: `out_proj` de Mamba, `o_proj` de atencion, `fc2` de expertos enrutados, `down_proj` del experto compartido y los embeddings de tokens. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo original.

## Capacidades

- Generacion de texto y razonamiento: el modelo base incluye "Reasoning" en su denominacion, lo que indica capacidades de razonamiento multi-paso.
- Vision: descripcion de imagenes y comprension de contenido visual, verificado por el autor.
- Audio: transcripcion de voz y procesamiento de entrada de audio, verificado por el autor.
- Procesamiento conjunto de imagen y texto (pipeline image-text-to-text).
- Conversacion multi-turno.
- Ejecucion local en Apple Silicon mediante mlx-vlm 0.6.12 o superior.
- Ejecucion en llama.cpp con cuantizacion Q4_K_M usando el mmproj combinado de audio y vision del repositorio ggml-org.
- Respuestas sin rechazo: el autor verifica 6 de 6 casos en un conjunto danino de validacion.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo permite estudiar el comportamiento de un modelo sin filtros de rechazo en entornos controlados, comparando sus respuestas con las del modelo original para analizar como se distribuye la direccion de rechazo en arquitecturas hibridas Mamba-MoE.
- Procesamiento de documentos con imagenes en local: al ejecutarse en Apple Silicon mediante MLX, permite describir y extraer informacion de imagenes sin enviar datos a servicios en la nube, adecuado para entornos con requisitos de privacidad.
- Transcripcion de audio en dispositivo: la torre de audio permite transcribir voz directamente en un Mac, util para notas de reunion o dictado sin conexion.
- Desarrollo de agentes locales: el autor integra el modelo en Claude Code Local, un servidor compatible con la API de Anthropic que ejecuta agentes de codigo completamente en dispositivo; el modelo puede usarse como motor de un agente local.
- Evaluacion comparativa de inferencia en Apple Silicon: sirve como referencia para medir rendimiento de modelos de 33B parametros en MLX frente a alternativas GGUF o NVFP4.
- Prototipado multimodal sin restricciones de contenido: para equipos que necesitan probar flujos de texto, imagen y audio sin que el modelo rechace peticiones por motivos de seguridad, asumiendo la responsabilidad legal y etica correspondiente.
- Despliegue en llama.cpp con Q4_K_M: la conversion GGUF de terceros permite ejecutar el modelo en hardware mas modesto que el requerido por bf16, manteniendo las tres modalidades.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor unicamente reporta una verificacion cualitativa de eliminacion de rechazo (6 de 6 en un conjunto danino de validacion), sin metricas estandar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM o memoria unificada estimada: aproximadamente 62-66 GB para la version bf16 completa (el autor indica ~62 GB de precision y el repositorio ocupa 66 GB).
- En Apple Silicon se requiere un Mac con al menos 64 GB de memoria unificada; 96 GB o 128 GB ofrecen margen para el contexto y el procesamiento multimodal.
- GPU discretas: la version bf16 no cabe en GPUs de consumo de 24 GB (RTX 4090) ni en A100 de 40 GB; requiere A100 80 GB, H100 80 GB o multiples GPUs.
- La version GGUF Q4_K_M de terceros reduce el requisito a aproximadamente 18-20 GB, lo que permite ejecucion en RTX 4090 (24 GB) y en Mac con 32 GB de memoria unificada.
- Opciones de despliegue: mlx-vlm 0.6.12 o superior para MLX; llama.cpp para GGUF (requiere un parche en `llama.cpp/conversion/nemotron.py` para convertir desde el original); el autor mantiene un runtime de referencia en github.com/nicedreamzapp/nemotron-omni-mlx.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidades | Licencia | Formato |
|---|---|---|---|---|---|
| Nemotron-3-Nano-Omni-30B-Abliterated-MM-bf16 | 33,0 B | no disponible | texto, imagen, audio | other | safetensors (MLX), GGUF por terceros |
| Nemotron-3-Nano-Omni-30B-A3B-Reasoning (base, mlx-community) | no disponible | no disponible | texto, imagen, audio | no disponible | safetensors (MLX) |
| Otras compilaciones abliterated de Omni | no disponible | no disponible | texto, imagen, audio | no disponible | NVFP4, GGUF |
| wacomctl672/Nemotron-3-Nano-Omni-30B-Abliterated-MM-GGUF | mismo modelo | no disponible | texto, imagen, audio | other | GGUF Q4_K_M |

La comparativa se limita a variantes del mismo modelo base, ya que la informacion proporcionada no incluye datos de rendimiento ni especificaciones de modelos alternativos de otros desarrolladores. No es posible comparar con modelos de la misma categoria (por ejemplo, otros modelos multimodales abliterated de tamano similar) sin datos verificables.

## Limitaciones y advertencias

- La alineacion de seguridad ha sido eliminada deliberadamente; el modelo puede generar contenido danino, ilegal o eticamente problematico. El autor declara explicitamente que la responsabilidad recae en el usuario.
- La licencia es "other" y no se detallan sus terminos en la informacion proporcionada; es imprescindible revisar las condiciones del modelo base de NVIDIA antes de cualquier uso comercial.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad factual; al tratarse de un modelo con razonamiento, puede generar cadenas de pensamiento plausibles pero incorrectas.
- La abliteracion puede degradar capacidades generales del modelo; el autor no reporta evaluaciones de rendimiento posteriores a la modificacion.
- Idiomas soportados no documentados; no se garantiza un rendimiento adecuado en castellano.
- Longitud de contexto no documentada, lo que dificulta planificar casos de uso con documentos largos.
- La version MLX requiere hardware Apple Silicon y versiones recientes de mlx-vlm; la conversion a GGUF requiere un parche manual en el script de conversion de llama.cpp.
- El modelo tiene solo 2 likes y 1160 descargas en el momento de la consulta, lo que indica una validacion comunitaria limitada.
- No se dispone de informacion sobre sesgos especificos, pero al derivar de un modelo entrenado con datos web es probable que herede sesgos del corpus original.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/divinetribe/Nemotron-3-Nano-Omni-30B-Abliterated-MM-bf16
- Modelo base: https://huggingface.co/mlx-community/Nemotron-3-Nano-Omni-30B-A3B-Reasoning-bf16
- Conversion GGUF de terceros: https://huggingface.co/wacomctl672/Nemotron-3-Nano-Omni-30B-Abliterated-MM-GGUF
- Discusion con detalles de la conversion GGUF: https://huggingface.co/divinetribe/Nemotron-3-Nano-Omni-30B-Abliterated-MM-bf16/discussions/1
- Runtime de referencia: https://github.com/nicedreamzapp/nemotron-omni-mlx
- Claude Code Local: https://github.com/nicedreamzapp/claude-code-local
- Leaderboard de agentes locales Agent-12: https://nicedreamzapp.github.io/agent12/
- Perfil del autor en Hugging Face: https://huggingface.co/divinetribe
- Perfil del autor en GitHub: https://github.com/nicedreamzapp
