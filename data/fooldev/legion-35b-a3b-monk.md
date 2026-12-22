# FoolDev/Legion-35B-A3B-MONK

## Resumen

Legion-35B-A3B-MONK es una edicion abliterada del modelo multimodal Qwen4-35B-A3B (familia Qwen4-Exp, arquitectura `qwen4_moe`) publicada por el usuario FoolDev. La abliteracion elimina la "direccion de rechazo" del modelo base mediante una edicion directa de pesos, sin fine-tuning ni cambios de arquitectura, de modo que el modelo responde a peticiones que el original rechazaria. El resultado conserva la torre de vision y la cabeza MTP sin modificar; solo se han alterado los tensores que escriben en el flujo residual del decodificador de lenguaje.

Arquitectonicamente es un transformer hibrido con atencion completa y atencion lineal gated-DeltaNet, con mezcla dispersa de expertos (256 expertos, 8 enrutados mas 1 compartido por token) y un contexto nativo de 1.048.576 tokens. El modelo base declara unos 57.000 millones de parametros totales (incluida la tabla PLE de n-gramas) y unos 3.000 millones activos por token. Es relevante para quienes necesitan un VLM de contexto muy largo sin filtros de rechazo y con despliegue via GGUF en llama.cpp u Ollama.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4-Exp MoE hibrida (atencion completa + gated-DeltaNet lineal), vision-language (`Qwen4MoeForConditionalGeneration`) |
| Parametros totales | ~57B (incluye la tabla PLE de n-gramas); el nombre comercial indica 35B-A3B |
| Parametros activos | ~3B por token |
| Longitud de contexto | 1.048.576 tokens nativos |
| Tipos de cuantizacion | GGUF (se menciona Q4_K_M); safetensors en bf16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16) y GGUF (solo el modelo de lenguaje; sin torre de vision) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B usa un decodificador de 40 capas con atencion hibrida: 10 capas de atencion completa (una cada cuatro) y 30 capas de atencion lineal gated-DeltaNet, con RoPE parcial (factor 0,25). Solo las capas de atencion completa mantienen cache KV creciente, lo que abarata el contexto largo. La mezcla de expertos cuenta con 256 expertos, de los que se enrutan 8 mas 1 compartido por token. Emplea hyper-connections (`hc_count=4`) con un residual entre capas de 4 flujos de 8192 que se colapsa a 2048 en el mezclador final; las normalizaciones viven en los mezcladores. La dimension oculta es 2048, `head_dim` 256, 16 cabezas de atencion y 2 KV, vocabulario de 248.320 tokens. Incluye una tabla de embedding PLE de n-gramas aprendida, que supone la mayor parte del recuento de ~57B.

La abliteracion se aplico con la herramienta `monk`, una reimplementacion en Rust del flujo de `heretic`, siguiendo el enfoque de projected-abliteration. Se ejecutaron prompts contrastivos daninos/inocuos, se estimo la direccion de rechazo como la diferencia media normalizada de activaciones en la capa mas separadora (capa 20 en esta ejecucion) y se ortogonalizo esa direccion en 121 tensores que escriben en el residual: embedding de entrada, `o_proj` de atencion completa, `out_proj` de atencion lineal, `down_proj` de expertos compartidos y `down_proj` fusionado de cada experto enrutado. No se anadieron pesos ni se hizo fine-tuning. La torre de vision (333 tensores `model.visual.*`) y la cabeza MTP (31 tensores `mtp.*`) no se tocaron. El checkpoint completo tiene 1466 tensores (~113,6 GB en bf16).

## Capacidades

- Generacion de texto conversacional en modo chat (incluye `chat_template.jinja`).
- Razonamiento y generacion de codigo y matematicas como capacidades heredadas del modelo base (no se detallan evaluaciones en la informacion disponible).
- Entrada multimodal imagen-texto y video-texto, siempre que se empareje con el procesador del modelo base (`AutoProcessor.from_pretrained("Qwen/Qwen4-35B-A3B")`), ya que este repo no incluye preprocesador de imagen.
- Contexto muy largo de hasta 1.048.576 tokens nativos.
- Respuestas sin rechazo por abliteracion (comportamiento "uncensored" declarado por el autor).
- No se documenta en la informacion disponible soporte explicito de tool calling, function calling ni agentes multi-paso.

## Casos de uso

- Analisis de documentos extensos: con 1.048.576 tokens de contexto y solo 10 capas con cache KV creciente, es adecuado para resumir o consultar libros, expedientes o bases de codigo completas en una sola pasada.
- Procesamiento de imagen y video combinado con texto: al ser un VLM completo (torre de vision intacta en safetensors), sirve para descripcion de imagenes y preguntas visuales emparejandolo con el procesador del modelo base.
- Investigacion sobre alineacion y seguridad: permite estudiar el efecto de la abliteracion comparando respuestas frente al Qwen4-35B-A3B original en la misma tarea.
- Generacion de codigo y asistencia tecnica en entornos donde se requiere respuesta sin filtros de rechazo, desplegando el GGUF Q4_K_M en llama.cpp u Ollama.
- Chat conversacional de largo alcance en local: el GGUF de solo lenguaje permite ejecutar conversaciones multi-turno con contexto amplio en hardware con memoria suficiente para los expertos residentes.
- Evaluacion de tecnicas de edicion de pesos: el repo documenta el procedimiento (capa 20, 121 tensores) y sirve como referencia reproducible para experimentos de projected-abliteration.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El checkpoint completo en safetensors bf16 ocupa ~113,6 GB (1466 tensores); el repo completo pesa 185,6 GB.
- Al ser un MoE con 256 expertos y ~3B activos, todos los expertos deben permanecer residentes en memoria, por lo que el requisito de VRAM se acerca al del modelo completo y no al de los parametros activos.
- Para el GGUF Q4_K_M (solo lenguaje) se puede estimar una huella menor que el bf16, pero no se proporciona cifra exacta en la informacion disponible.
- GPU recomendadas: no disponible de forma explicita; por tamano, el bf16 completo requiere GPUs de clase A100/H100 de 80 GB en configuracion multi-GPU.
- No cabe en GPU de consumo (RTX 4090 de 24 GB) en bf16; el GGUF cuantizado podria requerir aun asi mas memoria de la disponible en una unica GPU de consumo, dato no confirmado en la informacion disponible.
- Despliegue: Ollama (`ollama run hf.co/FoolDev/Legion-35B-A3B-MONK:Q4_K_M`), `ogre` (servidor compatible con Ollama sobre `llama-server`), llama.cpp y transformers. Requiere runtime con soporte qwen4: llama.cpp b12973 o superior (Ollama >= 0.40.21); versiones anteriores fallan con `unknown pre-tokenizer type: 'qwen4'`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Notas |
|---|---|---|---|---|---|
| Legion-35B-A3B-MONK | ~57B totales / ~3B activos | 1.048.576 | Texto + imagen/video (safetensors) | Apache 2.0 | Abliterado con monk; GGUF solo lenguaje |
| Qwen/Qwen4-35B-A3B (base) | ~57B totales / ~3B activos | 1.048.576 | Texto + imagen/video | Apache 2.0 | Modelo original con rechazo intacto |
| Janus-35B-HERETIC (FoolDev) | no disponible | no disponible | no disponible | no disponible | Hermano abliterado con heretic |
| Thanatos-27B-HERETIC (FoolDev) | no disponible | no disponible | no disponible | no disponible | Hermano abliterado con heretic |

## Limitaciones y advertencias

- La abliteracion elimina deliberadamente el rechazo: el modelo puede producir contenido danino o inapropiado, lo que exige controles adicionales en produccion.
- Riesgo de alucinacion no evaluado; no hay benchmarks publicados en la informacion disponible.
- El repo no incluye preprocesador de imagen: para entrada visual hay que cargar el procesador del modelo base; el GGUF no lleva la torre de vision.
- Idiomas soportados no documentados.
- Requiere runtimes recientes con soporte qwen4 (llama.cpp b12973+ / Ollama >= 0.40.21); versiones antiguas fallan.
- La edicion de pesos puede degradar capacidades del modelo base; no se aportan metricas de comparacion.
- El recuento de parametros (~57B) no coincide con el nombre comercial 35B-A3B; conviene verificar requisitos de memoria reales antes de desplegar.
- Licencia Apache 2.0 permite uso comercial, pero la responsabilidad sobre el contenido generado sin filtros recae en el desplegador.

## Enlaces

- Hugging Face: https://huggingface.co/FoolDev/Legion-35B-A3B-MONK
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Herramienta monk: https://github.com/foolish-dev/monk
- Herramienta heretic: https://github.com/p-e-w/heretic
- Servidor ogre: https://github.com/foolish-dev/ogre
- Blog projected-abliteration: https://huggingface.co/blog/grimjim/projected-abliteration
- Modelo hermano Janus-35B-HERETIC: https://huggingface.co/FoolDev/Janus-35B-HERETIC
- Modelo hermano Thanatos-27B-HERETIC: https://huggingface.co/FoolDev/Thanatos-27B-HERETIC
- Apoyo al autor: https://buymeacoffee.com/cardoffoolm
