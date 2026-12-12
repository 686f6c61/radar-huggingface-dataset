# harshagowtham/qwen3-14b-code-agent-v2

## Resumen

qwen3-14b-code-agent-v2 es un modelo derivado de Qwen/Qwen3-14B publicado por el usuario harshagowtham en Hugging Face. No se trata de un entrenamiento desde cero, sino de una receta de fusión de pesos: parte de un fine-tune propio (`qwen3-14b-code-agent`), le aplica un parche de pesos denominado "wsurgery" sobre 13 tensores de proyección residual y finalmente fusiona un adaptador LoRA orientado a tool calling mediante `merge_and_unload()`. El resultado se distribuye como safetensors estándar, sin necesidad de aplicar parches ni cargar adaptadores por separado.

El modelo hereda la arquitectura de Qwen3-14B: un transformer denso de 40 capas, dimensión oculta de 5120 y una ventana de contexto nativa de 32 768 tokens. Su propósito declarado es actuar como agente de código: generación de código, llamadas a herramientas estructuradas y generación long-form de sitios y código. Es relevante para quienes buscan un modelo de 14B con comportamiento de agente ya integrado en los pesos, desplegable con transformers, vLLM o el motor propio del autor (`llm_engine`), y compatible con cuantización NF4 de bitsandbytes.

La información pública disponible es escasa: cero descargas y cero likes en el momento de redactar esta ficha, sin pipeline declarado ni idiomas etiquetados en el hub. La model card, en cambio, es detallada en cuanto al proceso de construcción reproducible (script CLI y notebook de Kaggle), pero no aporta datos de benchmarks ni de evaluación cuantitativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3), 40 capas, hidden size 5120 |
| Parametros totales | 14B (heredados de Qwen3-14B) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 32 768 tokens nativos (32k) |
| Tipos de cuantizacion | bfloat16 nativo; bitsandbytes NF4 soportado (auto en llm_engine por debajo de 24 GB de VRAM) |
| Idiomas soportados | Ingles (codigo y uso general), segun model card |
| Licencia | Apache-2.0 (heredada de Qwen3-14B y repos constituyentes) |
| Formato de pesos | safetensors (fusionados, sin adaptador ni parche separado) |

## Arquitectura y entrenamiento

La arquitectura es la de Qwen3-14B sin modificaciones estructurales: transformer denso de 40 capas con hidden size 5120 y atención estándar de Qwen3, incluyendo el flag `enable_thinking` de la plantilla de chat. El modelo no se entrena desde cero; la receta consta de tres pasos. Primero se parte de los pesos del fine-tune `harshagowtham/qwen3-14b-code-agent`. Segundo, se aplica un parche de pesos ("wsurgery") que interpola `W = W_base + 0.70*(W_ft - W_base)` sobre los 8 tensores `o_proj` y 5 `down_proj` de mayor energía residual (13 tensores en total, con splice byte-exacto), con el objetivo de recortar un 30 % de la deriva del fine-tune sobre los escritores residuales de mayor energía, concentrados en capas profundas. Tercero, se fusiona un adaptador LoRA (`qwen3-14b-code-agent-mcp-lora`) orientado a tool calling mediante `merge_and_unload()`.

No se especifican en la información disponible el volumen de tokens de entrenamiento, la composición del dataset, ni si hubo RLHF o DPO en el fine-tune original. La innovación técnica destacable es el procedimiento de construcción reproducible: un script `build_v2.py` y un notebook de Kaggle que ejecutan la fusión en CPU en bf16 con ~28-29 GB de RAM y ~35 GB de disco, verificando sha256 de cada parche, la fusión del adaptador y una prueba de humo de 50 tokens antes de publicar. El build gestiona el espacio en disco liberando el snapshot del fine-tune tras la fusión del LoRA (aprovechando que los safetensors mapeados en memoria siguen legibles tras el unlink en Linux), reduciendo el pico de ~56 GB a ~30 GB.

## Capacidades

- Generación de código y finalización de código en inglés, heredada del fine-tune sobre Qwen3-14B.
- Tool calling / function calling estructurado, reforzado por el adaptador LoRA MCP fusionado en los pesos.
- Comportamiento de agente de código: razonamiento multi-paso orientado a tareas de programación y uso de herramientas.
- Modo thinking mediante el flag `enable_thinking` de la plantilla de chat de Qwen3.
- Generación long-form de sitios y código (caso de uso declarado en la model card).
- Capacidades multilingües: la model card declara únicamente inglés; no se documentan otros idiomas.
- No se documentan capacidades de visión ni de audio.

## Casos de uso

- Agente de código en IDE o CLI: el modelo puede recibir contexto de repositorio y emitir llamadas a herramientas (leer ficheros, ejecutar tests) gracias al adaptador MCP fusionado, con una ventana de 32k tokens suficiente para módulos medianos.
- Automatización de tareas de refactorización: con tool calling estructurado, se integra en pipelines que aplican parches y verifican resultados, usando el modo thinking para planificar cambios multi-fichero.
- Generación long-form de sitios web: la model card lo declara como uso previsto; produce HTML/CSS/JS completos en una sola pasada aprovechando el contexto de 32k.
- Asistente de revisión de código en CI/CD: desplegado con vLLM, puede analizar diffs y emitir comentarios estructurados o llamadas a herramientas de linting dentro de un pipeline.
- Servicio local en GPU de consumo: con cuantización NF4 automática por debajo de 24 GB de VRAM en `llm_engine`, cabe en una RTX 4090 y sirve una API compatible con OpenAI para prototipos de agentes.
- Evaluación de recetas de fusión de pesos: el repositorio incluye el script de construcción completo, por lo que sirve como caso de estudio reproducible de weight surgery y fusión de LoRA para investigadores.
- Backend de agentes con herramientas MCP: al estar el adaptador fusionado, cualquier servidor que hable el protocolo MCP puede conectarse sin cargar adaptadores adicionales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de MMLU, HumanEval, GSM8K ni evaluaciones de tool calling, y no se dispone de comparaciones cuantitativas con el fine-tune original ni con Qwen3-14B base.

## Requisitos de hardware

- VRAM estimada en bf16: aproximadamente 28 GB solo para pesos, más overhead de activaciones y KV cache; requiere GPU de 40 GB o más (A100 40/80 GB, H100) para inferencia cómoda a contexto completo.
- Con cuantización NF4 (bitsandbytes): aproximadamente 8-9 GB de pesos, viable en GPUs de 12-16 GB; `llm_engine` la activa automáticamente por debajo de 24 GB de VRAM.
- GPU de consumo: cabe en RTX 4090 (24 GB) en bf16 ajustado o en NF4 con margen amplio; en RTX 3090/4080 también en NF4.
- Opciones de despliegue: transformers (carga directa con `AutoModelForCausalLM`), vLLM (arquitectura Qwen3 estándar), `llm_engine` del autor (API compatible con OpenAI, modo thinking, tool calls, 4-bit automático) y llama.cpp/Ollama si se generan GGUF a partir de los safetensors (no se distribuyen GGUF en el repositorio).
- Construcción del modelo: el propio build reproducible requiere ~28-29 GB de RAM y ~35 GB de disco en CPU bf16, ejecutable en Kaggle con GPU T4 x2 en 40-60 minutos.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen3-14b-code-agent-v2 | 14B | 32k | Fine-tune de código + parche de pesos + LoRA MCP fusionado | Apache-2.0 | Hugging Face (0 descargas) |
| Qwen/Qwen3-14B | 14B | 32k | Modelo base generalista con modo thinking | Apache-2.0 | Hugging Face, ampliamente desplegado |
| harshagowtham/qwen3-14b-code-agent | 14B | 32k | Fine-tune de código previo al parche y al LoRA | Apache-2.0 (heredada) | Hugging Face |
| Qwen2.5-Coder-14B | 14B | 32k (128k en variantes) | Modelo especializado en código | Apache-2.0 | Hugging Face, ecosistema amplio |

La comparación cuantitativa de rendimiento no está disponible: no hay benchmarks publicados para este modelo ni para el fine-tune del que deriva en la información proporcionada.

## Limitaciones y advertencias

- Sin benchmarks ni evaluaciones publicadas: no hay evidencia cuantitativa de que el parche de pesos y el LoRA mejoren el rendimiento frente a Qwen3-14B o al fine-tune original; la afirmación de "recortar el 30 % de la deriva" proviene del propio autor y no está validada de forma independiente.
- Idioma: la model card declara únicamente inglés; el rendimiento en castellano u otros idiomas no está documentado y probablemente sea inferior al del modelo base.
- Riesgo de alucinación: inherente a los modelos de 14B en tareas de código y tool calling; el adaptador MCP puede emitir llamadas a herramientas con argumentos incorrectos sin validación externa.
- Sesgos: no documentados; al heredar de Qwen3-14B, arrastra los sesgos del corpus de entrenamiento original, no evaluados en esta ficha.
- Licencia: Apache-2.0 heredada, lo que permite uso comercial, pero el autor no ofrece garantías y el modelo no ha pasado auditorías de seguridad.
- Madurez: repositorio con cero descargas y cero likes, creado y actualizado en noviembre de 2026; sin mantenimiento demostrado ni comunidad. No se declara pipeline en el hub.
- Dependencia de un motor propio: algunas funciones (4-bit automático, API OpenAI-compatible) requieren `llm_engine`, un paquete del mismo autor con menor madurez que vLLM o TGI.
- Contexto: 32k tokens nativos; no se documenta extensión mediante YaRN ni otras técnicas, por lo que superar esa longitud degradará la calidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/harshagowtham/qwen3-14b-code-agent-v2
- Fine-tune de partida: https://huggingface.co/harshagowtham/qwen3-14b-code-agent
- Repositorio del parche de pesos (incluye `SURGERY_REPORT.md`): https://huggingface.co/harshagowtham/qwen3-14b-code-agent-wsurgery
- Adaptador LoRA MCP: https://huggingface.co/harshagowtham/qwen3-14b-code-agent-mcp-lora
- Scripts y motor de inferencia: https://huggingface.co/harshagowtham/qwen-agent-scripts
- Modelo base: https://huggingface.co/Qwen/Qwen3-14B
