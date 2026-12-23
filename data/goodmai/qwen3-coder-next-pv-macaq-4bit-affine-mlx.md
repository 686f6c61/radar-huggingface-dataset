# goodmai/Qwen3-Coder-Next-PV-MACaQ-4bit-Affine-MLX

## Resumen

Qwen3-Coder-Next-PV-MACaQ-4bit-Affine-MLX es una cuantizacion de 4 bits del modelo Qwen/Qwen3-Coder-Next, un transformer MoE de la familia `qwen3_next` de clase 80B con 48 capas, 512 expertos enrutados (top-10) y 1 experto compartido. El checkpoint lo publica el usuario goodmai y esta empaquetado en formato MLX para su ejecucion en Apple Silicon, con un esquema de cuantizacion propio denominado PV-MACaQ que combina rotacion Walsh-Hadamard por bloques de 64, pre-escalado `std^0.5`, barrido de clipping, pulido V-step `±1` y refit de `pre_scale` por minimos cuadrados.

El modelo resuelve el problema de desplegar un MoE de clase 80B en memoria unificada de Macs de 64-96 GB mediante streaming de expertos por shards. El repo ocupa 45,3 GB (42,18 GiB, 49 shards safetensors, 4,52 bpw) y declara una SQNR media de 21,67 dB frente a 20,54 dB de una cuantizacion affine RTN ingenua. Es relevante porque demuestra una via practica para inferir modelos MoE grandes en hardware de consumo Apple sin GPU dedicada, usando un runtime propio (Basalt) con cache de expertos, eviction SIEVE y prefetch.

La validacion es estructural (62 ficheros verificados en Hugging Face e informe `sqnr_report.md` por capa), pero el rendimiento end-to-end de esta variante de 4 bits no se ha medido de forma independiente: las cifras de throughput publicadas (14,74 tok/s SLO, 19,93 tok/s pico) corresponden al checkpoint hermano de 3 bits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE `qwen3_next` (48 capas, 512 expertos enrutados top-10 + 1 experto compartido) |
| Parametros totales | Clase 80B (recuento sin verificar; no se infiere tamano de pesos ni VRAM de el) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4-bit PV-MACaQ para expertos MoE, capas densas, GDN y experto compartido (`group_size=64`, `hadamard_block=64`); 6-bit affine para embeddings y `lm_head` (`group_size=64`) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (formato MLX), 49 shards, 45,3 GB en repo |

## Arquitectura y entrenamiento

El modelo base es Qwen3-Coder-Next, un transformer de tipo Mixture-of-Experts con 48 capas, 512 expertos enrutados con top-10 activacion y un experto compartido. La model card menciona tambien bloques GDN (gated delta network) junto a capas densas, lo que apunta a una arquitectura hibrida con componentes de atencion lineal. La cuantizacion se aplica de forma selectiva: los expertos MoE y las capas densas/GDN usan PV-MACaQ de 4 bits con rotacion Walsh-Hadamard por bloques de 64, mientras que embeddings y `lm_head` se mantienen en affine de 6 bits para preservar la fidelidad de la proyeccion de salida.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en el modelo base. La innovacion tecnica documentada es el pipeline de cuantizacion PV-MACaQ (pre-escalado, barrido de clipping, pulido V-step y refit de minimos cuadrados) y el mecanismo de streaming de expertos de Basalt, que cachea expertos en RAM con politica de eviction SIEVE, route prior, PSR y prefetch de profundidad 2. El checkpoint incluye un informe de SQNR por capa como evidencia de calidad numerica.

## Capacidades

- Generacion de texto y codigo, heredadas del modelo base Qwen3-Coder-Next.
- Razonamiento multi-paso y resolucion de tareas de programacion (el nombre del modelo indica especializacion en codigo).
- Soporte de tool calling y function calling segun las capacidades del modelo base (no verificado en esta cuantizacion).
- Capacidades de agente y razonamiento multi-paso, segun el modelo base.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo thinking: no disponible en la informacion proporcionada.
- Vision y audio: no disponible en la informacion proporcionada.
- Inferencia local en Apple Silicon mediante MLX y el runtime Basalt, con servidor compatible con APIs OpenAI (`/v1/*`), Anthropic (`/v1/messages`) y MCP.

## Casos de uso

- Asistente de programacion local en Mac: el modelo puede atender peticiones de generacion de codigo en un portatil o sobremesa Apple Silicon con 64-96 GB de memoria unificada, sin depender de la nube ni de GPU dedicada, gracias al streaming de expertos por shards.
- Integracion en pipelines de CI/CD: el servidor Basalt expone endpoints compatibles con OpenAI y Anthropic, de modo que el modelo se puede conectar a herramientas existentes de revision de codigo o generacion de parches sin reescribir clientes.
- Agentes autonomos con MCP: el flag `--mcp` de Basalt permite exponer el modelo como servidor de herramientas para agentes, aprovechando el soporte de tool calling del modelo base en tareas de edicion y refactorizacion.
- Prototipado de aplicaciones de codigo en local: desarrolladores que necesitan evaluar un MoE de clase 80B sin infraestructura cloud pueden usar este checkpoint como banco de pruebas con cuantizacion de 4 bits y calidad numerica documentada (SQNR 21,67 dB).
- Investigacion sobre cuantizacion de MoE: el repo incluye `sqnr_report.md` por capa y un esquema reproducible (PV-MACaQ), lo que lo hace util para estudiar el impacto de la rotacion Hadamard y el refit de `pre_scale` en modelos MoE grandes.
- Servicio de asistencia tecnica sobre documentacion y bases de codigo: el modelo puede gestionar conversaciones multi-turno con contexto de codigo, siempre que la longitud de contexto del modelo base sea suficiente (no verificada en esta ficha).
- Despliegue de bajo coste en entornos de desarrollo: al no requerir GPU NVIDIA, equipos Mac con 64-96 GB pueden servir el modelo con el runtime Basalt y politicas de cache configurables (`--expert-cache-gb`, `--expert-ram-tier-gb`).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta metricas de calidad de cuantizacion y throughput del checkpoint hermano de 3 bits:

| Metrica | Valor | Notas |
|---|---|---|
| SQNR media | 21,67 dB | Frente a 20,54 dB de affine RTN naive |
| Throughput decode (SLO) | 14,74 tok/s | Medido en checkpoint hermano de 3 bits, Apple M4 Pro |
| Throughput pico | 19,93 tok/s | Medido en checkpoint hermano de 3 bits, Apple M4 Pro |
| Throughput 4-bit end-to-end | No medido | Pendiente en Macs de 64-96 GB |

No hay datos de MMLU, HumanEval, GSM8K ni otros benchmarks del modelo base o de esta cuantizacion en la informacion proporcionada.

## Requisitos de hardware

- Memoria: el repo ocupa 42,18 GiB (45,29 GB) en disco; la model card apunta a Macs de 64-96 GB como objetivo para inferencia end-to-end, con streaming de expertos para no cargar todos los pesos a la vez.
- GPU recomendadas: Apple Silicon (M4 Pro y superiores segun la validacion declarada); no se mencionan GPU NVIDIA porque el formato es MLX.
- Cabe en GPU de consumo: si, en Macs con memoria unificada de 64-96 GB; no cabe en GPUs de consumo con 24 GB o menos sin streaming agresivo.
- Opciones de despliegue: runtime Basalt (Swift 6.4 / MLX) con `basalt serve --model ... --rest`, soporte de APIs OpenAI, Anthropic y MCP; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: 14,74 tok/s SLO y 19,93 tok/s pico en el checkpoint hermano de 3 bits sobre Apple M4 Pro; para esta variante de 4 bits no hay medicion publicada.
- Configuracion recomendada de streaming: `--expert-streaming --expert-cache-gb 6 --expert-eviction-policy sieve --expert-route-prior 1.0 --expert-route-margin 0.5 --expert-psr --expert-prefetch-depth 2 --expert-ram-tier-gb 2.0`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| goodmai/Qwen3-Coder-Next-PV-MACaQ-4bit-Affine-MLX | Clase 80B MoE (sin verificar) | No disponible | MLX safetensors | Apache-2.0 | Hugging Face, 91 descargas |
| goodmai/Qwen3-Coder-Next-PV-MACaQ-3bit-Affine-MLX | Clase 80B MoE (sin verificar) | No disponible | MLX safetensors | Apache-2.0 | Hugging Face (checkpoint hermano) |
| Qwen/Qwen3-Coder-Next | Clase 80B MoE | No disponible | safetensors (formato original) | Apache-2.0 | Hugging Face (modelo base) |

La comparativa se limita a los tres modelos referenciados en la informacion proporcionada. No hay datos de benchmarks ni de contexto que permitan una comparacion de rendimiento con alternativas de otros fabricantes.

## Limitaciones y advertencias

- La validacion es estructural y de calidad numerica (SQNR), no de rendimiento funcional: no hay benchmarks de tareas reales publicados para esta cuantizacion.
- El throughput end-to-end de esta variante de 4 bits no se ha medido; las cifras de 14,74 y 19,93 tok/s provienen del checkpoint hermano de 3 bits y no son extrapolables.
- El recuento de parametros es "clase 80B" sin verificar; no se debe inferir tamano de pesos ni VRAM a partir de el.
- La longitud de contexto, los idiomas soportados y las capacidades concretas (tool calling, thinking, vision) no estan documentadas en la informacion disponible y deben verificarse contra el modelo base.
- El modelo esta empaquetado en formato MLX y depende del runtime Basalt; no hay evidencia de compatibilidad con vLLM, llama.cpp, Ollama o TGI, lo que limita su portabilidad fuera de Apple Silicon.
- La cuantizacion de 4 bits introduce perdida de calidad respecto al modelo base; la SQNR de 21,67 dB es una medida agregada y no garantiza comportamiento equivalente en tareas de codigo complejas.
- Riesgo de alucinacion y sesgos: no documentados en la informacion proporcionada; al ser una cuantizacion de un modelo base, hereda los del modelo original.
- Licencia Apache-2.0 en el repo; la model card advierte de que cada repositorio de modelo lleva su propia licencia de pesos, por lo que conviene revisar la del modelo base antes de uso comercial.
- El checkpoint tiene 91 descargas y 0 likes en el momento de la consulta; el ecosistema de validacion externa es minimo.

## Enlaces

- Hugging Face: https://huggingface.co/goodmai/Qwen3-Coder-Next-PV-MACaQ-4bit-Affine-MLX
- Modelo base: https://huggingface.co/Qwen/Qwen3-Coder-Next
- Checkpoint hermano de 3 bits: https://huggingface.co/goodmai/Qwen3-Coder-Next-PV-MACaQ-3bit-Affine-MLX
- Basalt v0.23.0 (GitHub): https://github.com/goodmai/basalt/releases/tag/v0.23.0
- Agent Index (`llms.txt`): https://bas-alt.vercel.app/llms.txt
- ModelScope Index (`goodmai/Basalt`): https://www.modelscope.ai/models/goodmai/Basalt
- 1-Click Launcher: https://goodmai-run-with-basalt.static.hf.space/
