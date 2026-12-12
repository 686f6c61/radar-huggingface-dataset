# harshagowtham/qwen-agent-scripts

## Resumen

`harshagowtham/qwen-agent-scripts` no es un modelo de lenguaje en sentido estricto, sino un repositorio de scripts que implementa un motor de inferencia local de un solo archivo (`llm_engine.py`) para envolver el fine-tune `harshagowtham/qwen3-14b-code-agent`, basado en Qwen3-14B. El motor expone una API compatible con OpenAI tanto en proceso (`llm.chat.completions.create(...)`) como mediante un servidor HTTP (`/v1/chat/completions` y `/v1/models`), de modo que cualquier SDK de OpenAI puede apuntarse a `http://localhost:8000/v1` sin cambios en el codigo cliente.

El componente diferencial es el soporte de "weight surgery": el motor detecta y aplica automaticamente el repositorio de parches `harshagowtham/qwen3-14b-code-agent-wsurgery`, que realiza un empalme (splicing) de tensores safetensors verificado por sha256 y reanudable, sin depender de PyTorch para esa fase. Ademas, aplica cuantizacion automatica a 4 bits NF4 cuando la VRAM disponible es inferior a 24 GB, lo que permite ejecutarlo en GPUs de consumo y en entornos Kaggle con T4 o P100.

El publico objetivo es el desarrollo de agentes de codigo en entornos con recursos limitados: el motor integra soporte de adaptadores LoRA via PEFT (por ejemplo, el adaptador de tool calling MCP `harshagowtham/qwen3-14b-code-agent-mcp-lora`), streaming, tool calling nativo de Qwen3 y modo de razonamiento (etiquetas think) con `reasoning_content`. El repositorio no incluye pesos propios: es infraestructura de despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Motor de inferencia en Python sobre transformer Qwen3-14B (arquitectura del modelo base: no disponible en detalle) |
| Parametros totales | 14B (modelo base envuelto) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | ~31k tokens efectivos (el motor limita `max_tokens` al contexto de Qwen3-14B; el ejemplo `50000` se recorta a ~31k) |
| Tipos de cuantizacion | 4-bit NF4 automatica cuando VRAM < 24 GB; precision completa/16-bit si hay VRAM suficiente |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (con soporte de parches safetensors y adaptadores LoRA PEFT) |

## Arquitectura y entrenamiento

El repositorio no entrena un modelo: proporciona un motor de inferencia de un solo archivo con dependencias ligeras (`transformers`, `accelerate`, `peft`, `bitsandbytes`, `sentencepiece`, `huggingface_hub`, `fastapi`, `uvicorn`). El motor carga el fine-tune `qwen3-14b-code-agent` (Qwen3-14B ajustado para tareas de agente de codigo) y, opcionalmente, aplica un parche de pesos del repositorio hermano `qwen3-14b-code-agent-wsurgery`. Segun la model card, el fine-tune desplazo 280 tensores de proyeccion de forma uniforme (energia relativa de ~0,3-0,7%), lo que describe como una fusion ligera de estilo LoRA sin una direccion dominante; la cirugia conserva ese delta donde resulta util (capas profundas) y lo revierte donde no.

El motor incorpora ademas un adaptador LoRA de tool calling MCP (`qwen3-14b-code-agent-mcp-lora`), cargable via PEFT, y gestiona el modo de razonamiento de Qwen3 con etiquetas think, exponiendo el contenido interno en el campo `reasoning_content`. El recorte automatico de `max_tokens` al contexto del modelo evita fallos en generaciones largas. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el fine-tune.

## Capacidades

- Generacion de texto y razonamiento con modo thinking de Qwen3 (etiquetas think) activado por defecto y desactivable con `enable_thinking=False`.
- Generacion de codigo, incluida la produccion de sitios web completos de multiples paginas en HTML/CSS/JS (ejemplo `02_linux_mastery_site.py`).
- Tool calling nativo estilo OpenAI (`tools` con esquema JSON, respuesta en `message.tool_calls`).
- Streaming de respuestas con `include_usage=True` y separacion de `reasoning_content` y `content`.
- Servidor HTTP compatible con OpenAI (`/v1/chat/completions`, `/v1/models`), usable con el cliente `openai` o `curl`.
- Carga de adaptadores LoRA via PEFT (por ejemplo, el adaptador MCP de tool calling).
- Aplicacion automatica de parches de pesos safetensors con verificacion sha256 y reanudacion.
- Cuantizacion automatica a 4 bits NF4 en GPUs con menos de 24 GB de VRAM.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Desarrollo de agentes de codigo en Kaggle: el motor esta disenado para notebooks con GPU T4 x2 o P100; se instala en tres pasos y permite invocar el fine-tune de 14B con cuantizacion NF4 automatica, sin infraestructura adicional.
- Prototipado de asistentes con API compatible OpenAI: al exponer `/v1/chat/completions`, se puede apuntar el SDK oficial de OpenAI a `localhost:8000` y reutilizar codigo existente sin reescribir la capa de integracion.
- Automatizacion de tareas de shell en sandbox: con el adaptador MCP y la herramienta `run_command`, el modelo puede proponer y ejecutar comandos de shell para listar archivos, inspeccionar directorios o automatizar operaciones de sistema.
- Generacion de sitios web completos: el ejemplo de Linux Mastery demuestra la produccion de un sitio multipagina en una sola generacion, aprovechando el recorte automatico de `max_tokens` al contexto del modelo para evitar fallos.
- Evaluacion de fine-tunes con parches de pesos: el soporte de weight surgery permite comparar el modelo base con la version parcheada sin reentrenar, util para investigacion sobre merges de estilo LoRA.
- Despliegue ligero en produccion interna: el servidor FastAPI integrado y la carga opcional de adaptadores LoRA permiten servir el modelo en una sola GPU de consumo con cuantizacion 4-bit.
- Integracion en pipelines de CI/CD para generacion de codigo: el modo sin thinking (`enable_thinking=False`) reduce latencia en tareas simples de autocompletado o generacion de fragmentos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona el "Linux Mastery website test" como el benchmark para el que se ajusto el motor, pero no proporciona metricas numericas (MMLU, HumanEval, GSM8K ni similares).

## Requisitos de hardware

- VRAM estimada: con cuantizacion 4-bit NF4, el modelo de 14B requiere aproximadamente 8-10 GB de VRAM para pesos, mas overhead de contexto; en precision 16-bit, en torno a 28 GB.
- GPUs recomendadas: T4 (16 GB) y P100 (16 GB) son los objetivos declarados en Kaggle; con cuantizacion 4-bit cabe en RTX 3090, RTX 4090 y A100/H100 con margen amplio.
- Cabe en GPU de consumo: si, en RTX 3090/4090 (24 GB) y potencialmente en GPUs de 16 GB con NF4, aunque el contexto largo reduce el margen.
- Opciones de despliegue: el motor propio (`llm_engine.py`) con `transformers`, `accelerate`, `peft` y `bitsandbytes`; servidor FastAPI/uvicorn integrado compatible con OpenAI. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| qwen-agent-scripts (este repo) | 14B (base Qwen3) | ~31k efectivos | no disponible | Motor de inferencia + parches de pesos + LoRA |
| Qwen3-14B (base) | 14B | no disponible | no disponible | Modelo base de lenguaje |
| qwen3-14b-code-agent | 14B | ~31k efectivos | no disponible | Fine-tune para agentes de codigo |
| qwen3-14b-code-agent-mcp-lora | 14B + LoRA | ~31k efectivos | no disponible | Adaptador de tool calling MCP |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio no contiene pesos de modelo: es un motor de inferencia que depende de descargar `qwen3-14b-code-agent`, su parche y el adaptador LoRA, lo que requiere conexion a Internet y, en el caso del adaptador MCP, un token de Hugging Face (el repositorio se describe como privado).
- La licencia no esta declarada en la informacion disponible, por lo que no se puede confirmar el uso comercial; conviene verificar la licencia del modelo base Qwen3-14B y de los repositorios asociados antes de desplegar.
- El recorte automatico de `max_tokens` al contexto (~31k) puede truncar generaciones largas sin aviso explicito al usuario.
- El modo thinking activado por defecto incrementa el consumo de tokens y la latencia; en tareas simples conviene desactivarlo.
- El parche de pesos modifica 280 tensores de proyeccion; aunque el proceso es verificado por sha256, introduce una divergencia respecto al modelo base que debe validarse en cada caso de uso.
- No hay datos publicados sobre sesgos, tasas de alucinacion ni rendimiento multilingue.
- El soporte de tool calling depende del adaptador LoRA MCP y de la correcta definicion del esquema JSON de las herramientas; no se documentan garantias de ejecucion segura de comandos de shell.
- El motor esta orientado a entornos Kaggle y GPUs de 16 GB; el rendimiento en produccion a gran escala no esta caracterizado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/harshagowtham/qwen-agent-scripts
- Modelo base del fine-tune: https://huggingface.co/harshagowtham/qwen3-14b-code-agent
- Repositorio de parches de pesos: https://huggingface.co/harshagowtham/qwen3-14b-code-agent-wsurgery
- Adaptador LoRA MCP: https://huggingface.co/harshagowtham/qwen3-14b-code-agent-mcp-lora
