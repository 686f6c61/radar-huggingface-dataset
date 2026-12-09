# master-is-six/Omni-Agent-Qwen3.5-9B-Uncensored

## Resumen

Omni-Agent-Qwen3.5-9B-Uncensored es un ajuste fino multimodal del modelo Qwen/Qwen3.5-9B, publicado por el usuario master-is-six bajo licencia Apache 2.0. Se trata de un modelo de lenguaje y vision (image-text-to-text) orientado a tareas de agente: uso de ordenador (computer-use), automatizacion de interfaces graficas (GUI-agent), desarrollo web, ingenieria de prompts y tool calling. El autor lo describe como una version "uncensored" y "abliterated" (sin capa de rechazo), con un proceso que denomina "zero-lobotomy", es decir, que busca eliminar las respuestas de rechazo sin degradar en exceso las capacidades base.

El modelo cuenta con 9.653.104.368 parametros totales segun los pesos en safetensors, lo que lo situa en la categoria de 9B. El repositorio ocupa 19,3 GB en precision BF16. Soporta los idiomas ingles y chino (la model card anade japones en el campo de idiomas), y esta pensado para ejecutarse con la libreria transformers, aunque el autor remite a una version GGUF cuantizada para GPUs de consumo de 6-12 GB y Apple Silicon.

La relevancia actual del modelo radica en su enfoque hacia agentes que interactuan con interfaces graficas y herramientas, un area donde los modelos de 9B suelen quedarse cortos. El autor publica resultados de benchmarks completos (sin submuestreo) comparados con el modelo base, con mejoras en GSM8K, ARC-Challenge y ScreenSpot-v2, aunque con retrocesos en IFEval y HumanEval+.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text); detalles internos no disponibles |
| Parametros totales | 9.653.104.368 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (los benchmarks usan max_model_len=8192) |
| Tipos de cuantizacion | BF16 (repo principal); GGUF disponible en repo separado (4,95 GiB DP-5GB + mmproj) |
| Idiomas soportados | en, zh (la model card incluye ja en el campo language) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (transformers); GGUF en repositorio aparte |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla de que se trata de un modelo multimodal de tipo image-text-to-text basado en Qwen3.5-9B, con pipeline `image-text-to-text` y arquitectura declarada `qwen3_5`. El autor lo describe como un modelo "merging" y "abliterated", lo que sugiere una combinacion de pesos (model merging) y una tecnica de ablacion de la direccion de rechazo para eliminar respuestas negativas. No se especifican el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

La innovacion tecnica destacable es el proceso "zero-lobotomy", que segun el autor busca preservar las capacidades del modelo base mientras se eliminan los rechazos. Los benchmarks publicados comparan directamente contra Qwen/Qwen3.5-9B con identico framework, plantilla de chat, modo de razonamiento, temperatura y semilla, lo que permite aislar el efecto del ajuste. No se dispone de informacion sobre decodificacion especulativa ni tecnicas de atencion lineal.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento multimodal: procesa imagenes junto con texto (pipeline image-text-to-text).
- Computer-use y GUI-agent: localizacion de elementos en pantalla (ScreenSpot-v2 y ScreenSpot-Pro evaluados).
- Tool calling y function calling: el autor reporta un 100% de esquema correcto en ToolCall-20.
- Desarrollo web e ingenieria de prompts como areas de especializacion declaradas.
- Capacidades multilingues en ingles y chino (y japones segun el campo language).
- Modo sin rechazo (uncensored): el autor reporta 0 de 48 en un test de rechazo (Refusal-48).
- Compatible con endpoints (tag `endpoints_compatible`).

## Casos de uso

- Automatizacion de interfaces graficas: el modelo puede localizar botones y campos en capturas de pantalla (ScreenSpot-v2 94,58%), lo que permite construir agentes que operan aplicaciones de escritorio o web sin API.
- Agentes de navegacion web: con soporte de tool calling y vision, se puede integrar en pipelines que interpretan la pagina renderizada y ejecutan acciones (clic, escritura) de forma iterativa.
- Asistencia al desarrollo web: dado su enfoque en web-dev y prompt-engineering, sirve para generar y revisar componentes, asi como para tareas de refactorizacion guiadas por capturas de UI.
- Atencion al cliente multimodal: puede gestionar conversaciones multi-turno en ingles y chino, incluyendo imagenes enviadas por el usuario (capturas, fotos de producto).
- Generacion de codigo asistida: aunque HumanEval+ baja respecto al base (75,61% frente a 79,88%), sigue siendo utilizable en tareas de autocompletado y generacion de scripts, con soporte de tool calling para integrarse en CI/CD.
- Razonamiento matematico: con GSM8K al 88,32% (mejora de +4,47 pp sobre el base), es adecuado para tutoria o resolucion de problemas paso a paso.
- Despliegue en hardware de consumo: la version GGUF (4,95 GiB) permite ejecutarlo en GPUs de 6-12 GB y Apple Silicon para prototipos de agentes locales.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre el 100% del conjunto de test, comparados con Qwen/Qwen3.5-9B en identicas condiciones (vLLM 0.34.0, BF16, greedy, seed 42, enable_thinking=False):

| Benchmark | Base Qwen3.5-9B | Este modelo | Delta |
|---|---|---|---|
| IFEval (N=541) | 84,47% | 78,19% | -6,28 pp |
| GSM8K (N=1.319) | 83,85% | 88,32% | +4,47 pp |
| ARC-Challenge (N=1.172) | 56,06% | 63,91% | +7,85 pp |
| EvalPlus HumanEval+ (N=164) | 79,88% | 75,61% | -4,27 pp |
| ScreenSpot-v2 (N=1.272) | 93,24% | 94,58% | +1,34 pp |
| ScreenSpot-Pro (N=1.581) | 52,88% | 53,07% | +0,19 pp |

No se han publicado resultados de MMLU ni de otros benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 19,3 GB de pesos, mas overhead de activaciones y KV cache; se recomienda 24 GB o mas.
- GPU recomendadas para BF16: A100 40/80 GB, H100, L40S, RTX 4090 (24 GB, justo para BF16 con contexto corto).
- Version GGUF: 4,95 GiB (DP-5GB) mas mmproj, apta para GPUs de 6-12 GB y Apple Silicon.
- Cabe en GPU de consumo: si, mediante la version GGUF en RTX 3060/4060 (8-12 GB) o superiores; en BF16 requiere gama alta.
- Opciones de despliegue: vLLM (usado en los benchmarks), transformers, llama.cpp/Ollama mediante GGUF, y servidores tipo SGLang segun el autor.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| Omni-Agent-Qwen3.5-9B-Uncensored | 9,65B | no disponible | Apache 2.0 | Multimodal, GUI-agent, uncensored |
| Qwen/Qwen3.5-9B (base) | ~9B | no disponible | Apache 2.0 | Multimodal generalista |
| Jumping-Omni-Qwen3.5-9B-Uncensored-GGUF | ~9B | no disponible | Apache 2.0 | Version GGUF del mismo autor, ScreenSpot-v2 94,42% |
| Jumping-Coder-Agent-Qwen3.5-9B-Uncensored-GGUF | ~9B | no disponible | Apache 2.0 | Enfoque coding agent, tool-call JSON 10/10 |

No se dispone de datos de benchmarks de los modelos comparables mas alla de los indicados por el autor en la model card.

## Limitaciones y advertencias

- El modelo es "uncensored" y "abliterated": no aplica filtros de rechazo, lo que puede producir contenido inapropiado o danino; no es apto para produccion sin moderacion externa.
- Retroceso en IFEval (-6,28 pp) y HumanEval+ (-4,27 pp) respecto al base: el ajuste degrada el seguimiento de instrucciones formativas y la generacion de codigo.
- Riesgo de alucinacion inherente a modelos de 9B; no se han publicado evaluaciones de factualidad.
- Cobertura limitada de idiomas (en, zh, ja); el castellano no esta declarado como soportado.
- La model card esta marcada como "archived earlier 9B release": el autor recomienda las versiones "Jumping" mas recientes para nuevos despliegues.
- Solo 152 descargas y 0 likes en el momento de la consulta: ecosistema de validacion muy reducido.
- Licencia Apache 2.0 permite uso comercial, pero el contenido generado sin filtros puede incumplir politicas de plataformas o normativa.
- No se especifica la longitud de contexto real del modelo; los benchmarks usan 8192 tokens.

## Enlaces

- Hugging Face: https://huggingface.co/master-is-six/Omni-Agent-Qwen3.5-9B-Uncensored
- Version GGUF: https://huggingface.co/master-is-six/Omni-Agent-Qwen3.5-9B-Uncensored-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Version Jumping Omni: https://huggingface.co/master-is-six/Jumping-Omni-Qwen3.5-9B-Uncensored-GGUF
- Version Jumping Coder Agent: https://huggingface.co/master-is-six/Jumping-Coder-Agent-Qwen3.5-9B-Uncensored-GGUF
- Artefactos de evaluacion: https://huggingface.co/master-is-six/Omni-Agent-Qwen3.5-9B-Uncensored/tree/main/eval_artifacts/full_benchmarks
