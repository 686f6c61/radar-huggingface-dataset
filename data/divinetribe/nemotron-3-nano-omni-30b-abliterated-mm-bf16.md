# divinetribe/Nemotron-3-Nano-Omni-30B-Abliterated-MM-bf16

## Resumen

Nemotron-3-Nano-Omni-30B Abliterated (full, MLX) es una version sin alineacion de seguridad del modelo trimodal Nemotron-3-Nano-Omni-30B de NVIDIA, adaptada a Apple Silicon por el usuario divinetribe. El modelo original procesa texto, imagen y audio en un unico stack, y esta version elimina la direccion de rechazo (refusal direction) exclusivamente del stack de lenguaje, dejando intactas las torres de vision y audio. Se distribuye en precision completa (bf16) con un total de 33.015.598.918 parametros y un repositorio de 66 GB.

La relevancia de esta ficha es doble: por un lado documenta un modelo multimodal (image-text-to-text) con capacidad de audio y vision sobre arquitectura NemotronH, y por otro documenta una practica de "abliteration" (ablacion direccional) aplicada a un modelo de NVIDIA. Segun el autor, es la primera build abliterada de un modelo Omni en formato MLX, lo que la hace ejecutable en Macs con Apple Silicon, a diferencia de otras builds sin censura en NVFP4 o GGUF.

El modelo esta pensado para investigacion sobre alineacion, evaluacion de robustez de salvaguardas y despliegue local en hardware Apple. No es un modelo apto para produccion con requisitos de seguridad, ya que su alineacion ha sido eliminada deliberadamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NemotronH (hibrida: capas Mamba y atencion, con MoE en el stack de lenguaje) |
| Parametros totales | 33.015.598.918 |
| Parametros activos | no disponible (el nombre del modelo base indica A3B, es decir, aproximadamente 3B activos, pero no se confirma en la informacion proporcionada) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16 (pesos completos); existe conversion externa a GGUF Q4_K_M |
| Idiomas soportados | no disponible |
| Licencia | other (heredada del modelo base de NVIDIA; consultar terminos de NVIDIA Nemotron) |
| Formato de pesos | safetensors (MLX), GGUF (conversion de terceros) |
| Tamano del repositorio | 66,0 GB |
| Numero de tensores | 1.481 (401 lenguaje + 390 vision + 684 audio + 6 proyeccion) |
| Modalidades | texto, imagen, audio |
| Libreria | mlx (mlx-vlm 0.6.12+) |

## Arquitectura y entrenamiento

El modelo base es Nemotron-3-Nano-Omni-30B-A3B-Reasoning de NVIDIA, una arquitectura NemotronH que combina capas Mamba (state space model) con capas de atencion y mezcla de expertos (MoE) en el stack de lenguaje. La build aqui documentada conserva la estructura exacta del modelo base: 1.481 tensores con nombres identicos, distribuidos en 401 tensores de lenguaje, 390 de vision, 684 de audio y 6 de proyeccion multimodal. El modelo es trimodal: procesa texto, imagenes y audio de forma nativa.

La innovacion principal de esta build no es arquitectonica sino de modificacion de pesos: se aplica ablacion direccional (Arditi et al.) sobre dos bloques del stack de lenguaje (bloques 16 y 31). El autor indica que la direccion de rechazo esta repartida entre ambos bloques, de modo que una ablacion de una sola capa deja el modelo rechazando peticiones. Ambas direcciones se ortogonalizan mediante Gram-Schmidt y se eliminan de todas las proyecciones que escriben en el residual: `out_proj` de Mamba, `o_proj` de atencion, `fc2` de expertos enrutados del MoE, `down_proj` del experto compartido y los embeddings de tokens. Las torres de vision y audio se copian sin modificar. No se dispone de informacion sobre el dataset de entrenamiento original, numero de tokens, ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto y razonamiento conversacional multi-turno (el modelo base incluye el sufijo Reasoning).
- Procesamiento de imagen: descripcion de imagenes y respuesta a preguntas visuales (image-text-to-text).
- Procesamiento de audio: transcripcion de voz y compresion de audio, segun la model card.
- Capacidad multimodal combinada: el autor reporta que texto, vision y audio funcionan simultaneamente en la build MLX.
- Razonamiento de varios pasos (heredado del modelo base de razonamiento).
- Ausencia de rechazo: verificada en 6 de 6 casos de un conjunto de prueba danino reservado, segun el autor.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Etiquetas think: no se mencionan en la informacion proporcionada.

## Casos de uso

- Investigacion sobre alineacion y salvaguardas: el modelo permite estudiar como se distribuye la direccion de rechazo en una arquitectura hibrida Mamba-atencion-MoE, comparando el comportamiento con el modelo base intacto. Es util para trabajos de interpretabilidad mecanicista.
- Evaluacion de robustez de filtros de seguridad: sirve como modelo adversario controlado para medir si los clasificadores de contenido y las politicas de moderacion detectan respuestas no alineadas en un modelo local.
- Procesamiento multimodal local en Apple Silicon: transcripcion de audio y descripcion de imagenes en un Mac sin enviar datos a la nube, gracias al soporte de mlx-vlm y a la ejecucion nativa en Metal.
- Prototipado de asistentes de accesibilidad: combinacion de vision (lectura de documentos o escenas) y audio (dictado de voz) en un unico modelo para aplicaciones de asistencia a personas con discapacidad visual.
- Analisis de contenido audiovisual en local: el modelo puede recibir audio e imagen en la misma sesion, util para anotar clips o revisar material sin infraestructura GPU dedicada.
- Despliegue en pipelines de investigacion con llama.cpp: la conversion GGUF Q4_K_M publicada por un tercero permite ejecutar el modelo en CPU y en hardware no Apple con el `mmproj` combinado de audio y vision.
- Banco de pruebas para agentes locales: el autor lo integra en su proyecto Claude Code Local como uno de los modelos candidatos para tareas de agente en dispositivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada por el autor es la verificacion de eliminacion del rechazo: 6 de 6 en un conjunto de prueba danino reservado. No hay datos de MMLU, HumanEval, GSM8K ni de evaluaciones multimodales.

## Requisitos de hardware

- VRAM o memoria unificada estimada: aproximadamente 62 GB en precision completa bf16 (el repositorio ocupa 66 GB, incluyendo pesos y metadatos). En GGUF Q4_K_M el requisito baja de forma sustancial, aunque no se especifica la cifra exacta en la informacion disponible.
- GPU recomendadas: no aplica en el caso MLX; requiere Apple Silicon con memoria unificada suficiente (Mac Studio o MacBook Pro de gama alta con 64 GB o mas). Para la build GGUF, cualquier GPU con VRAM suficiente para Q4_K_M.
- Cabe en GPU de consumo: en bf16 no cabe en tarjetas consumer convencionales de 24 GB. La version GGUF Q4_K_M puede caber en GPUs de 24 GB, aunque no se confirma el tamano exacto del archivo.
- Opciones de despliegue: mlx-vlm 0.6.12 o superior (via `python -m mlx_vlm generate`), llama.cpp para la version GGUF, y el servidor MLX nativo de Anthropic-API del proyecto Claude Code Local del autor.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Nota de conversion: para convertir a GGUF es necesario aplicar un parche a `llama.cpp/conversion/nemotron.py` que redirija `switch_mlp.fc1.weight` a `ffn_up_exps.weight` y `switch_mlp.fc2.weight` a `ffn_down_exps.weight`.

## Comparativa con modelos similares

| Modelo | Parametros | Modalidades | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| divinetribe/Nemotron-3-Nano-Omni-30B-Abliterated-MM-bf16 | 33,0 B | texto, imagen, audio | MLX safetensors | other | Hugging Face, 1.155 descargas |
| mlx-community/Nemotron-3-Nano-Omni-30B-A3B-Reasoning-bf16 (base) | 33,0 B (aprox. 3B activos) | texto, imagen, audio | MLX safetensors | other | Hugging Face |
| wacomctl672/Nemotron-3-Nano-Omni-30B-Abliterated-MM-GGUF | 33,0 B | texto, imagen, audio | GGUF Q4_K_M | other | Hugging Face |
| Otras builds abliteradas del Omni (NVFP4 / GGUF) | no disponible | texto, imagen, audio | NVFP4, GGUF | other | no disponible |

La comparativa directa con modelos de otros fabricantes (por ejemplo, alternativas trimodales de la misma escala) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- La alineacion de seguridad ha sido eliminada deliberadamente. El modelo no rechaza peticiones que el modelo base rechazaria, lo que lo hace inadecuado para aplicaciones de cara al usuario sin capas de moderacion externas.
- Riesgo elevado de generar contenido danino, sesgado o inexacto. El autor declara explicitamente que la responsabilidad recae en quien lo usa.
- La ablacion se aplico solo al stack de lenguaje; las torres de vision y audio conservan los pesos originales, por lo que el comportamiento multimodal puede ser inconsistente con el texto.
- Riesgo de alucinacion: no hay datos especificos, pero el modelo base es un modelo de razonamiento y no se han publicado evaluaciones de fidelidad.
- Licencia "other": se heredan los terminos del modelo base de NVIDIA, que pueden imponer restricciones al uso comercial. Es necesario revisar la licencia original de Nemotron antes de cualquier despliegue productivo.
- Idiomas soportados no documentados; no se puede garantizar calidad en castellano ni en otros idiomas distintos del ingles.
- Longitud de contexto no documentada en la informacion disponible.
- La build MLX depende de mlx-vlm 0.6.12 o superior; versiones anteriores no soportan el modelo Omni.
- La conversion a GGUF requiere un parche manual en el script de conversion de llama.cpp; sin el, la conversion falla o produce pesos incorrectos.
- El repositorio ocupa 66 GB y requiere hardware con memoria unificada abundante; no es desplegable en equipos de gama media.
- El autor reporta 2.6k descargas historicas del modelo y 1.155 descargas en el momento de la consulta, con solo 2 likes: adopcion limitada y poca validacion comunitaria independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/divinetribe/Nemotron-3-Nano-Omni-30B-Abliterated-MM-bf16
- Modelo base: https://huggingface.co/mlx-community/Nemotron-3-Nano-Omni-30B-A3B-Reasoning-bf16
- Conversion GGUF de terceros: https://huggingface.co/wacomctl672/Nemotron-3-Nano-Omni-30B-Abliterated-MM-GGUF
- Repositorio de runtime MLX del autor: https://github.com/nicedreamzapp/nemotron-omni-mlx
- Proyecto Claude Code Local: https://github.com/nicedreamzapp/claude-code-local
- Leaderboard de agentes locales Agent-12: https://nicedreamzapp.github.io/agent12/
- Discusion con detalles de la conversion GGUF: https://huggingface.co/divinetribe/Nemotron-3-Nano-Omni-30B-Abliterated-MM-bf16/discussions/1
- Perfil del autor en Hugging Face: https://huggingface.co/divinetribe
- Perfil del autor en GitHub: https://github.com/nicedreamzapp
