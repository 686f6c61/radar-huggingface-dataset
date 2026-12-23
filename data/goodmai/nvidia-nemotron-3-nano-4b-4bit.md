# goodmai/NVIDIA-Nemotron-3-Nano-4B-4bit

## Resumen

NVIDIA-Nemotron-3-Nano-4B-4bit es una cuantizacion en 4 bits en formato MLX del modelo nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16, publicada por el usuario goodmai y orientada a ejecucion local en Apple Silicon. El modelo base es un transformer de la familia Nemotron 3 Nano de NVIDIA, con arquitectura declarada como `nemotron_h` y 4B de parametros, disenado para generacion de texto conversacional y tareas de razonamiento, codigo y uso de herramientas.

La relevancia de esta publicacion concreta es de despliegue: al estar convertida a MLX con cuantizacion de 4 bits, permite ejecutar un modelo de 4B en Macs con chip Apple Silicon sin GPU dedicada, con un repositorio de 2,3 GB. La model card indica que la conversion se realizo con mlx-lm 0.31.2 desde los pesos BF16 originales y que el modelo se distribuye bajo la NVIDIA Nemotron Open Model License.

El modelo esta entrenado exclusivamente en ingles segun los metadatos, y su pipeline es text-generation con soporte conversacional. No se dispone de datos publicados en la informacion proporcionada sobre longitud de contexto, numero de tokens de entrenamiento ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de la familia Nemotron 3 Nano (tipo `nemotron_h`), segun tags del repositorio |
| Parametros totales | 4B (segun el nombre del modelo; recuento sin verificar) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits (formato MLX) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | NVIDIA Nemotron Open Model License (`other`) |
| Formato de pesos | safetensors en formato MLX (libreria `mlx`) |
| Tamano del repositorio | 2,3 GB |
| Modelo base | nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16 |
| Libreria de inferencia | mlx-lm (conversion con version 0.31.2) |
| Pipeline | text-generation |
| Plataforma objetivo | Apple Silicon (macOS) |

## Arquitectura y entrenamiento

La arquitectura corresponde a la familia Nemotron 3 Nano de NVIDIA, identificada en los tags como `nemotron_h`, un transformer de 4B de parametros. Esta publicacion es una conversion a MLX realizada con mlx-lm 0.31.2 a partir de los pesos BF16 de nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16, cuantizados a 4 bits para reducir el espacio en disco y la memoria necesaria en inferencia. No se detalla en la informacion disponible si el modelo emplea atencion lineal, decodificacion especulativa u otras innovaciones de eficiencia.

Los datasets declarados en la model card indican un entrenamiento y post-entrenamiento con datos propios de NVIDIA: Nemotron-CC-v2 (preentrenamiento de lenguaje), Nemotron-Post-Training-Dataset-v2, Nemotron-Science-v1, Nemotron-Instruction-Following-Chat-v1, Nemotron-Agentic-v1, Nemotron-Competitive-Programming-v1 y Nemotron-Math-Proofs-v1. Ademas, se listan datasets de refuerzo especificos para agentes y uso de herramientas: Nemotron-RL-Agentic-Conversational-Tool-Use-Pivot-v1, Nemotron-RL-instruction_following, Nemotron-RL-agent-calendar_scheduling y Nemotron-RL-instruction_following-structured_outputs. Esto sugiere un pipeline de post-entrenamiento con RL orientado a instrucciones, agentes, programacion competitiva, demostraciones matematicas y salidas estructuradas. No se especifica el numero total de tokens de entrenamiento ni la composicion exacta del dataset.

## Capacidades

- Generacion de texto conversacional en ingles, con plantilla de chat (`chat_template`) para formato multi-turno.
- Razonamiento e instrucciones: los datasets de post-entrenamiento incluyen instruction following y salidas estructuradas.
- Programacion: entrenamiento con Nemotron-Competitive-Programming-v1.
- Matematicas: entrenamiento con Nemotron-Math-Proofs-v1, orientado a demostraciones.
- Uso de herramientas y agentes: datasets de RL para tool use conversacional, calendar scheduling y agentes.
- Salidas estructuradas: dataset especifico de RL para instruction following con structured outputs.
- Capacidad cientifica: dataset Nemotron-Science-v1.
- No se declaran capacidades de vision, audio ni modo de razonamiento explicito (thinking) en la informacion disponible.
- Multilingue: limitado a ingles segun los metadatos.

## Casos de uso

- Asistente conversacional local en macOS: el modelo puede servirse en Apple Silicon mediante mlx-lm o Basalt (`basalt serve --model goodmai/NVIDIA-Nemotron-3-Nano-4B-4bit --rest`) y atender conversaciones multi-turno en ingles sin conexion a la nube, gracias a la cuantizacion de 4 bits que reduce el peso a 2,3 GB.
- Automatizacion de agentes con tool calling: los datasets de RL para tool use y calendar scheduling lo hacen adecuado para prototipos de agentes que invocan funciones y APIs en flujos de varios pasos.
- Generacion de codigo asistida en local: su entrenamiento en programacion competitiva permite usarlo como autocompletado o generador de funciones en editores y scripts sobre Mac, sin enviar codigo a servicios externos.
- Generacion de salidas estructuradas: util para extraer datos en JSON o formatos fijos en pipelines de procesamiento de documentos en ingles, aprovechando el dataset de RL para structured outputs.
- Apoyo a tareas matematicas y demostraciones: puede emplearse como asistente de resolucion de problemas y verificacion de pasos en entornos educativos o de investigacion en ingles.
- Servidor local compatible con APIs OpenAI y Anthropic: mediante Basalt, el modelo expone endpoints `/v1/*` y `/v1/messages`, lo que permite integrarlo como backend local en aplicaciones existentes que ya hablan esos protocolos.
- Prototipado rapido en investigacion: al ser un modelo de 4B en 4 bits, permite iterar sobre prompts y evaluaciones en un portatil Apple Silicon sin depender de GPUs dedicadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repositorio ocupa 2,3 GB en disco en cuantizacion de 4 bits; en inferencia se necesita memoria adicional para el contexto y el runtime de MLX, por lo que se recomienda al menos 8 GB de memoria unificada en Apple Silicon.
- GPU recomendadas: chips Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) con soporte MLX. No esta pensado para GPUs NVIDIA en este formato; para esas plataformas habria que usar los pesos BF16 originales o una cuantizacion GGUF.
- Cabe en hardware de consumo: si, en Macs con Apple Silicon y 8 GB o mas de memoria unificada.
- Opciones de despliegue: mlx-lm (Python), Basalt v0.11.0 o superior (Swift 6.4, macOS 27+, servidor local con APIs OpenAI, Anthropic y MCP), y el lanzador web de Basalt. No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI para este formato MLX.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Plataforma |
|---|---|---|---|---|---|
| goodmai/NVIDIA-Nemotron-3-Nano-4B-4bit | 4B | no disponible | MLX 4 bits | NVIDIA Nemotron Open Model License | Apple Silicon |
| nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16 | 4B | no disponible | BF16 (safetensors) | NVIDIA Nemotron Open Model License | GPU NVIDIA / generico |
| mlx-community/NVIDIA-Nemotron-3-Nano-4B-4bit | 4B | no disponible | MLX 4 bits | NVIDIA Nemotron Open Model License | Apple Silicon |

La diferencia principal entre las tres variantes es el formato y la plataforma de ejecucion, no la arquitectura ni los datos de entrenamiento. No se dispone de datos de benchmarks para comparar el rendimiento numerico frente a otras familias de modelos de 4B.

## Limitaciones y advertencias

- Solo soporta ingles segun los metadatos; el rendimiento en castellano no esta garantizado.
- Riesgo de alucinacion propio de modelos de 4B, especialmente en tareas de conocimiento factual y razonamiento largo.
- La cuantizacion a 4 bits puede degradar la precision respecto a los pesos BF16 originales, sobre todo en matematicas y codigo.
- La licencia NVIDIA Nemotron Open Model License es una licencia propia con condiciones especificas; es necesario revisar el enlace oficial antes de uso comercial o redistribucion.
- El recuento de parametros figura como no verificado en los metadatos de Hugging Face.
- El formato MLX limita el despliegue a Apple Silicon; no es directamente usable en GPUs NVIDIA ni en servidores Linux con CUDA.
- No se dispone de informacion sobre longitud de contexto maxima, lo que impide planificar aplicaciones con documentos largos.
- La model card de esta publicacion es una conversion de terceros (goodmai) del modelo de NVIDIA; conviene contrastar con la model card oficial del modelo base.
- Los botones y enlaces de la model card estan en ruso y remiten a herramientas de terceros (Basalt); su uso implica confiar en software externo a NVIDIA.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/goodmai/NVIDIA-Nemotron-3-Nano-4B-4bit
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16
- Conversion MLX de referencia: https://huggingface.co/mlx-community/NVIDIA-Nemotron-3-Nano-4B-4bit
- Licencia: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-nemotron-open-model-license/
- Basalt (GitHub, v0.11.0): https://github.com/goodmai/basalt/releases/tag/v0.11.0
- Basalt (GitHub, v0.23.0): https://github.com/goodmai/basalt/releases/tag/v0.23.0
- Basalt (web): https://bas-alt.vercel.app
- Basalt (indice para agentes): https://bas-alt.vercel.app/llms.txt
- Basalt (ModelScope): https://www.modelscope.ai/models/goodmai/Basalt
- Lanzador web de Basalt: https://goodmai-run-with-basalt.static.hf.space/?model=goodmai%2FNVIDIA-Nemotron-3-Nano-4B-4bit&role=chat
