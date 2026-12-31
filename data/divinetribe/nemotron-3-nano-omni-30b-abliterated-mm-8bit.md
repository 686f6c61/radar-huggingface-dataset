# divinetribe/Nemotron-3-Nano-Omni-30B-Abliterated-MM-8bit

## Resumen

Nemotron-3-Nano-Omni-30B-Abliterated-MM-8bit es una compilacion abliterada (sin direccion de rechazo) del modelo tri-modal Nemotron-3-Nano-Omni-30B de NVIDIA, portada a MLX y cuantizada a 8 bits para ejecucion en Apple Silicon. El modelo original es un MoE hibrido con torres de vision y audio que acepta texto, imagen y audio como entrada y genera texto. Esta version, publicada por el usuario divinetribe, elimina el comportamiento de rechazo en la pila de lenguaje mientras mantiene intactas las torres de vision y audio, de modo que las capacidades multimodales se conservan.

El modelo resuelve el problema de ejecutar un modelo multimodal de gran tamano en hardware de consumo Apple (Mac con memoria unificada), donde las alternativas abliteradas existentes en NVFP4 o GGUF no son compatibles con MLX. Con 1.481 tensores (401 de lenguaje, 390 de vision, 684 de audio y 6 de proyeccion) y un repo de 35,8 GB, esta pensado para inferencia local en Mac mediante `mlx-vlm` 0.6.12 o superior. Su relevancia actual radica en ser, segun el autor, el primer Omni abliterado en MLX, lo que habilita flujos multimodales sin censura en un portatil o Mac Studio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido MoE con torres de vision y audio (NemotronH_Nano_Omni_Reasoning_V3) |
| Parametros totales | No disponible (el nombre indica 30B, dato no verificado) |
| Parametros activos | No disponible (el nombre indica A3B, dato no verificado) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 8 bits (MLX), ~33 GB |
| Idiomas soportados | No disponible |
| Licencia | other |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base es Nemotron-3-Nano-Omni, un modelo multimodal de NVIDIA con arquitectura hibrida que combina capas Mamba y atencion, con mezcla de expertos (MoE) en la pila de lenguaje, mas torres dedicadas de vision y audio. La model card menciona explicitamente proyecciones de escritura residual en `mamba out_proj`, atencion `o_proj`, `MoE routed-expert fc2`, `shared-expert down_proj` y embeddings de tokens, lo que confirma la presencia de esas componentes. Los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, RLHF/DPO) no se detallan en la informacion disponible.

La modificacion principal de esta compilacion es una ablacion direccional (metodo de Arditi et al.) que elimina la direccion de rechazo. Segun el autor, esa direccion esta repartida entre dos bloques (16 y 31), por lo que una ablacion de una sola capa deja el modelo rechazando. Ambas direcciones se ortogonalizan mediante Gram-Schmidt y se eliminan de todas las proyecciones que escriben en el flujo residual, incluidas las de los embeddings. Las torres de vision y audio se copian sin cambios, y los nombres de los tensores son identicos a los del modelo base. La cuantizacion a 8 bits se aplica sobre la pila de lenguaje abliterada.

## Capacidades

- Generacion de texto y razonamiento en modo conversacional (el sufijo Reasoning del modelo base indica soporte de razonamiento).
- Comprension de imagen: descripcion de imagenes y tareas image-text-to-text.
- Procesamiento de audio: transcripcion de habla.
- Entrada multimodal combinada (texto, imagen y audio) segun la pipeline image-text-to-text.
- Inferencia local en Apple Silicon mediante MLX y `mlx-vlm`.
- Comportamiento sin rechazo (abliterado) en la pila de lenguaje.
- Soporte de tool calling, agentes y multi-step reasoning: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.

## Casos de uso

- Asistente multimodal local en Mac: el modelo acepta texto, imagen y audio, por lo que puede usarse como asistente de escritorio que describe capturas, transcribe notas de voz y responde preguntas, ejecutandose integramente en memoria unificada sin conexion.
- Descripcion y accesibilidad de imagenes: con la torre de vision intacta, se puede integrar en un pipeline que genere descripciones de imagenes para personas con discapacidad visual, ejecutandose en un Mac Studio o MacBook con 64 GB o mas.
- Transcripcion de audio en local: la torre de audio permite transcribir grabaciones de reuniones o notas de voz sin enviar datos a la nube, util en entornos con requisitos de privacidad.
- Agente de codigo local en Apple Silicon: el autor lo enmarca dentro de "Claude Code Local", un servidor compatible con la API de Anthropic sobre MLX, lo que permite usarlo como modelo de agente en tareas de edicion de ficheros y ejecucion de comandos.
- Prototipado de aplicaciones multimodales sin censura: para investigacion sobre robustez, red-teaming y evaluacion de modelos sin alineacion de seguridad, sirve como referencia ejecutable en un portatil.
- Analisis de documentos con imagenes y audio: combinando OCR visual y transcripcion de audio, puede procesar expedientes que incluyan capturas y grabaciones en un flujo local.
- Pruebas de inferencia comparativa en MLX: util para ingenieros que quieran medir rendimiento y calidad de un Omni abliterado frente a la version bf16 base en el mismo hardware.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El unico dato cuantitativo de evaluacion es la verificacion de eliminacion de rechazo: 6/6 en un conjunto dañino retenido (held-out), segun el autor.

## Requisitos de hardware

- Repo de 35,8 GB; pesos cuantizados a 8 bits de aproximadamente 33 GB.
- Requiere Apple Silicon con memoria unificada. Con 33 GB de pesos, un Mac con 48 GB o 64 GB es el minimo practico; con 32 GB no cabe con margen para el contexto y las torres multimodales.
- No es compatible con GPU NVIDIA ni AMD: es un formato MLX.
- Despliegue: `mlx-vlm` 0.6.12 o superior; el ejemplo de la model card usa `python -m mlx_vlm generate --model ... --image ... --prompt ...`. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, que no ejecutan MLX.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| divinetribe/Nemotron-3-Nano-Omni-30B-Abliterated-MM-8bit | No disponible (nombre: 30B, A3B) | No disponible | Texto, vision, audio | MLX safetensors 8-bit | other | Hugging Face, 1.349 descargas |
| mlx-community/Nemotron-3-Nano-Omni-30B-A3B-Reasoning-bf16 | No disponible (nombre: 30B, A3B) | No disponible | Texto, vision, audio | MLX safetensors bf16 | No disponible | Hugging Face (modelo base) |
| Otras compilaciones abliteradas de Nemotron-3-Nano-Omni en NVFP4 o GGUF | No disponible | No disponible | Texto, vision, audio | NVFP4 / GGUF | No disponible | Hugging Face; no ejecutan en MLX |

La diferencia clave frente al modelo base es la abliteracion y la cuantizacion a 8 bits; frente a otras compilaciones abliteradas, es el unico formato ejecutable en Apple Silicon segun el autor.

## Limitaciones y advertencias

- La alineacion de seguridad ha sido eliminada deliberadamente: el modelo puede generar contenido danino. La responsabilidad recae en el usuario.
- Licencia "other" sin terminos detallados en la informacion disponible; conviene revisar la licencia del modelo base de NVIDIA antes de uso comercial.
- La ablacion se aplica solo a la pila de lenguaje; las torres de vision y audio no se modifican, por lo que su comportamiento de seguridad es el del modelo original.
- La longitud de contexto, los idiomas soportados y los datos de entrenamiento no estan documentados.
- La cuantizacion a 8 bits puede degradar calidad frente a la version bf16 base; no hay evaluaciones publicadas que lo cuantifiquen.
- El alcance del recuento de parametros no esta verificado: no se deben inferir tamano de pesos ni VRAM a partir de los 30B del nombre.
- Requiere `mlx-vlm` reciente (0.6.12+) con soporte Omni; versiones anteriores fallaran.
- No hay resultados de benchmarks publicados, por lo que la comparacion de calidad con otros modelos es solo cualitativa.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/divinetribe/Nemotron-3-Nano-Omni-30B-Abliterated-MM-8bit
- Modelo base: https://huggingface.co/mlx-community/Nemotron-3-Nano-Omni-30B-A3B-Reasoning-bf16
- Repositorio de referencia en GitHub: https://github.com/nicedreamzapp/nemotron-omni-mlx
- Proyecto Claude Code Local: https://github.com/nicedreamzapp/claude-code-local
- Leaderboard Agent-12: https://nicedreamzapp.github.io/agent12/
- Perfil del autor en GitHub: https://github.com/nicedreamzapp
- Perfil del autor en Hugging Face: https://huggingface.co/divinetribe
