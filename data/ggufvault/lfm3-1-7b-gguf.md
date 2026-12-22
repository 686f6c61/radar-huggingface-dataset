# ggufvault/LFM3-1.7B-GGUF

## Resumen

LFM3-1.7B-GGUF es la version cuantizada en formato GGUF del modelo LiquidAI/LFM3-1.7B, publicada por el usuario ggufvault. Se trata de un modelo de generacion de texto de 1,73 mil millones de parametros, pensado para despliegue local en entornos con recursos limitados (edge, portatiles, GPUs de consumo) mediante llama.cpp, Ollama, LM Studio, Jan o Open WebUI. La arquitectura subyacente es Lfm3ForCausalLM (familia LFM3 de LiquidAI), con una ventana de contexto maxima de 262.144 tokens.

El modelo esta disenado para conversacion y generacion de texto en ocho idiomas (ingles, arabe, chino, frances, aleman, italiano, japones y coreano), con soporte de plantilla ChatML "thinking-ready" y de tool/function calling. Su relevancia actual radica en que ofrece un contexto muy largo (256K) en un tamano de 1,73B, lo que lo hace adecuado para tareas de recuperacion de informacion, agentes ligeros y asistentes conversacionales que deben ejecutarse en hardware modesto.

Esta ficha describe la distribucion cuantizada GGUF; los detalles de entrenamiento del modelo original no estan disponibles en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Lfm3ForCausalLM (transformer, familia LFM3 de LiquidAI) |
| Parametros totales | 1.728.801.600 (1,73B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens (256K) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quants estaticos via llama.cpp) |
| Idiomas soportados | en, ar, zh, fr, de, it, ja, ko |
| Licencia | other |
| Formato de pesos | GGUF (repo de 1,8 GB) |
| Modelo base | LiquidAI/LFM3-1.7B (lineage: LiquidAI/LFM3-1.7B-Base) |
| Plantilla de chat | ChatML (Qwen / Thinking-Ready), 12.128 caracteres, compatible con --jinja |
| Tokens de parada / EOS | `<|im_end|>`, `<|im_start|>` |
| Defaults de muestreo | temperature=0.1, top_k=50, repetition_penalty=1.1 |
| Libreria | transformers (custom_code) |

## Arquitectura y entrenamiento

La arquitectura es Lfm3ForCausalLM, un modelo causal de 1,73B parametros de la familia LFM3 de LiquidAI. La model card de esta distribucion no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; por tanto, esos datos se consideran no disponibles. Tampoco se describe si la arquitectura incorpora mecanismos de atencion lineal, SSM o hibridos, aunque la etiqueta "liquid" de la familia sugiere el enfoque de LiquidAI.

La innovacion destacable en esta distribucion es la cuantizacion estatica K-Quants generada con llama.cpp (Q8_0 y variantes Q6_K, Q5_K_M y Q4_K_M), que permite ejecutar el modelo en runtimes locales como Ollama, llama.cpp, LM Studio, Jan y Open WebUI. La plantilla ChatML incrustada en el GGUF soporta un modo "thinking" (etiquetas think) y tool calling con formato `<tool_call>`, lo que facilita su uso en flujos de agentes y function calling. La ventana de contexto de 262.144 tokens es un rasgo tecnico relevante para un modelo de este tamano.

## Capacidades

- Generacion de texto conversacional y multi-turno en ocho idiomas (en, ar, zh, fr, de, it, ja, ko).
- Razonamiento con modo "thinking" (etiquetas think) configurable mediante `enable_thinking` en la plantilla.
- Soporte de tool calling / function calling con formato `<tool_call>` y parametros estructurados.
- Capacidad de agentes y razonamiento multi-paso mediante la plantilla ChatML y el modo thinking.
- Contexto largo de hasta 262.144 tokens, adecuado para documentos extensos y recuperacion.
- Compatibilidad con endpoints y runtimes locales (llama.cpp, Ollama, LM Studio, Jan, Open WebUI).
- La plantilla incluye marcadores de vision (`<|vision_start|>`, `<|image|>`, `<|video|>`), aunque no se confirma que el modelo tenga capacidades multimodales reales.

## Casos de uso

- Asistente conversacional local en portatil: con 1,73B parametros y cuantizacion Q4_K_M o Q5_K_M, el modelo cabe en GPUs de consumo y puede gestionar conversaciones multi-turno con contexto largo (hasta 256K tokens) sin depender de la nube.
- Analisis de documentos extensos: la ventana de 262.144 tokens permite cargar contratos, informes o codebases completos y hacer preguntas sobre ellos en una sola pasada, util para resumen y extraccion de informacion.
- Agentes ligeros con tool calling: la plantilla ChatML con `<tool_call>` permite integrar el modelo en flujos que invocan APIs o funciones externas, por ejemplo para consultar bases de datos o ejecutar acciones en un pipeline.
- Atencion al cliente automatizada: el soporte multilingue (ocho idiomas) y el formato conversacional lo hacen adecuado para bots de soporte en entornos con recursos limitados, con la ventaja de ejecucion local y privacidad de datos.
- Generacion de codigo asistida en IDE local: mediante LM Studio o Ollama, el modelo puede ofrecer autocompletado y explicaciones de codigo en un portatil sin GPU dedicada, usando cuantizaciones Q4_K_M.
- Prototipado de aplicaciones RAG en edge: el contexto largo y el bajo requisito de VRAM permiten montar sistemas de recuperacion aumentada en dispositivos con 8-16 GB de RAM/VRAM.
- Traduccion y procesamiento multilingue en local: con soporte para arabe, chino, japones y coreano, ademas de idiomas europeos, puede usarse para tareas de traduccion o clasificacion en entornos sin conectividad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,8-2 GB en Q8_0 (el repo pesa 1,8 GB); en Q4_K_M se reduce a alrededor de 1,0-1,2 GB. El contexto de 256K incrementa el consumo de KV cache de forma significativa, por lo que conviene limitar la ventana segun la tarea.
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM para cuantizaciones bajas; RTX 3060/4060 o superiores para Q8_0 con contexto moderado; A100/H100 no son necesarias para este tamano.
- Cabe en GPU de consumo: si, en GPUs con 4-8 GB de VRAM (por ejemplo RTX 3050, RTX 4060, GTX 1660) usando Q4_K_M o Q5_K_M.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; la plantilla ChatML es compatible con `--jinja`.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Con 1,73B parametros y cuantizacion Q4/Q8, se espera una generacion interactiva en GPU de consumo, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| LFM3-1.7B-GGUF (este) | 1,73B | 262.144 | other | GGUF en HF (ggufvault) |
| LiquidAI/LFM3-1.7B (original) | 1,73B | 262.144 | other | Pesos originales en HF |
| Modelos de ~1-2B de la familia Qwen/Llama | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada; la comparativa se limita a parametros, contexto y licencia del modelo base frente a su version cuantizada.

## Limitaciones y advertencias

- Licencia "other": no se especifican los terminos exactos; es necesario revisar la licencia del modelo base LiquidAI/LFM3-1.7B antes de uso comercial.
- Riesgo de alucinacion inherente a modelos de 1,73B parametros, especialmente en tareas de razonamiento complejo o contextos muy largos.
- El contexto de 262.144 tokens es nominal; el rendimiento real en ventanas extremas puede degradarse y el consumo de KV cache crece con la longitud.
- El soporte multilingue se limita a los ocho idiomas listados; no hay garantia para otros.
- La plantilla incluye marcadores de vision, pero no se confirma que el modelo procese imagenes o video; no asumir capacidades multimodales.
- La cuantizacion Q8_0 y las K-Quants introducen perdida de precision respecto al modelo original; para tareas sensibles conviene validar frente a los pesos sin cuantizar.
- Los defaults de muestreo (temperature=0.1) son conservadores; para generacion creativa puede requerirse ajuste.
- Es una distribucion de terceros (ggufvault), no oficial de LiquidAI; la responsabilidad de la cuantizacion recae en el publicador.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/LFM3-1.7B-GGUF
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Modelo base upstream: https://huggingface.co/LiquidAI/LFM3-1.7B-Base
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
