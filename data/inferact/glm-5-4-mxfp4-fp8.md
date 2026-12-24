# Inferact/GLM-5.4-MXFP4-FP8

## Resumen

GLM-5.4-MXFP4-FP8 es una cuantización mixta del modelo GLM-5.4 de zai-org, publicada por Inferact. La variante mantiene los expertos enrutados del MoE en MXFP4 y el resto de proyecciones cuantizadas en FP8 por canal, lo que reduce el peso total del checkpoint a 384,18 GiB repartidos en 142 shards. El modelo base es multimodal (pipeline image-text-to-text) y está orientado a generación de texto conversacional con capacidades de razonamiento y tool calling.

La relevancia de esta ficha radica en que documenta una configuración de despliegue muy específica: vLLM-SAIL sobre nodos de 8 PPU Zhenwu M890 de 144 GiB cada uno, con estrategias de paralelismo distintas para decodificación corta (TP8 con MTP2), prefill (TP4) y servicio concurrente (DP8 + EP8 con DeepEP). Es, por tanto, una receta de inferencia para hardware propietario más que un checkpoint de propósito general para GPU de consumo.

No se dispone de información sobre el número de parámetros totales ni activos del modelo base, ni sobre la licencia o los idiomas soportados, que la model card no declara.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (según tags: moe, glm_loop) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 65.536 tokens en la configuración de decodificación corta de referencia; `auto` en prefill y servicio concurrente |
| Tipos de cuantizacion | MXFP4 (expertos enrutados) + FP8 por canal (resto de proyecciones cuantizadas); cómputo y KV cache en BF16 |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (142 shards, 384,18 GiB) |

## Arquitectura y entrenamiento

El modelo es una cuantización de zai-org/GLM-5.4, un modelo MoE con pipeline image-text-to-text. La cuantización es mixta: los expertos enrutados se almacenan en MXFP4 y las demás proyecciones cuantizadas en FP8 por canal. La model card menciona además decodificación especulativa mediante MTP (multi-token prediction) con dos tokens borrador por paso y compartición del índice entre iteraciones, así como atención dispersa MQA ("sparse MQA") con ShardQ y prefix caching deshabilitados en la configuración de referencia.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO. Tampoco se detalla la innovación arquitectónica de "glm_loop" más allá de su mención en los tags.

## Capacidades

- Generación de texto conversacional en formato multi-turno.
- Entrada multimodal de imagen y texto (pipeline image-text-to-text).
- Razonamiento con parser dedicado (`--reasoning-parser glm45`), lo que implica soporte de modo de razonamiento con etiquetas think.
- Tool calling y function calling (`--tool-call-parser glm47`, `--enable-auto-tool-choice`).
- Decodificación especulativa con MTP de 2 tokens borrador.
- Atención dispersa MQA y soporte de contexto largo (hasta 65.536 tokens en la configuración TP8).
- Servicio concurrente con paralelismo de expertos (EP8) y DeepEP en modo de baja latencia.

## Casos de uso

- Servicio conversacional de baja latencia: con TP8 sobre 8 PPU y MTP2, el modelo atiende peticiones cortas con contexto de hasta 65.536 tokens, adecuado para asistentes en producción que requieren respuestas rápidas en multi-turno.
- Procesamiento por lotes de contexto largo (prefill): la configuración TP4 con MTP desactivado y `max-model-len auto` permite ingerir documentos extensos y validaciones de passkey retrieval, útil para resumen y extracción sobre corpus largos.
- Servicio concurrente multi-tenant: la configuración DP8 + EP8 con DeepEP distribuye ocho workers sobre un nodo, compartiendo expertos y admitiendo prefill y decode simultáneos, lo que encaja en plataformas de inferencia con múltiples clientes.
- Flujos de agentes con tool calling: los parsers de razonamiento y de tool call permiten integrar el modelo en pipelines de agentes que encadenan llamadas a herramientas y razonamiento multi-paso.
- Análisis de documentos con imagen y texto: el pipeline image-text-to-text habilita tareas como extracción de información de capturas, formularios o gráficos combinados con texto.
- Evaluación y benchmarking reproducibles: la receta de EvalScope 1.13.0 (GSM8K 4-shot, C-Eval 0-shot con 52 materias) sirve como referencia para validar despliegues propios antes de pasar a producción.

## Benchmarks y rendimiento

Resultados reportados por el autor con EvalScope 1.13.0 (adapter v1.1), GSM8K test completo 4-shot y C-Eval validation 0-shot (52 materias), batch 64, semilla 42, temperatura 1.0, top-p 0.95 y una muestra:

| Configuracion | GSM8K | C-Eval |
|---|---:|---:|
| TP8, MTP2 | 97,57% (1.287/1.319) | 93,39% (1.257/1.346) |
| TP4, MTP off | 97,57% (1.287/1.319) | 93,16% (1.254/1.346) |

Además, el autor indica que TP8 y TP4 superaron cuatro comprobaciones cortas cada uno, que la configuración TP4 pasó ambos controles de passkey retrieval y que los ocho workers de la configuración DP8 respondieron correctamente sus comprobaciones individuales (8/8). No hay datos de MMLU, HumanEval ni comparativas con otros modelos en la información disponible.

## Requisitos de hardware

- Peso del checkpoint: 384,18 GiB en 142 shards safetensors; no se infiere VRAM concreta a partir del recuento de parámetros, que no está verificado.
- Hardware de referencia: un nodo con 8 PPU Zhenwu M890 de 144 GiB cada una (driver 2.3.1-r684ce), es decir, 1.152 GiB de memoria total en el nodo.
- Paralelismo recomendado: TP8 con MTP2 para decodificación corta; TP4 con MTP desactivado para prefill; DP8 + EP8 con DeepEP para servicio concurrente.
- No cabe en GPU de consumo: el tamaño del checkpoint (412,5 GB de repo) excede la memoria de cualquier GPU consumer y requiere un nodo multi-dispositivo.
- Software: SAIL SDK 2.2.2, vLLM 0.36.0rc1 (commit 6404946911), Transformers 5.27.0, meteorjson 3.13.0; build adaptada de vLLM-SAIL para GLM Loop (commit de referencia 092138c).
- Opciones de despliegue: únicamente vLLM-SAIL en entorno PPU según la model card; no se documentan rutas con llama.cpp, Ollama ni TGI.
- Latencia y throughput: no se publican cifras; el servidor de referencia usa `max-num-batched-tokens 4096` y `max-num-seqs 64` (256 tokens por worker en DP8) y `VLLM_ENGINE_READY_TIMEOUT_S=2400` para el arranque.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GLM-5.4-MXFP4-FP8 (esta ficha) | no disponible | 65.536 (TP8) / auto | GSM8K 97,57%; C-Eval 93,39% | no disponible | Hugging Face, requiere vLLM-SAIL y PPU Zhenwu |
| zai-org/GLM-5.4 (base) | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Otras cuantizaciones de GLM-5.4 | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre alternativas comparables en la misma categoría ni de sus cifras.

## Limitaciones y advertencias

- Licencia no declarada: no se puede confirmar si el uso comercial está permitido; hay que consultar la licencia del modelo base zai-org/GLM-5.4 antes de desplegar.
- Dependencia de hardware propietario: la receta de referencia está atada a PPU Zhenwu M890, SAIL SDK 2.2.2 y un build específico de vLLM-SAIL; no se documenta compatibilidad con GPU NVIDIA.
- Restricciones de configuración: ShardQ y prefix caching deben permanecer deshabilitados; en DP8 el presupuesto del scheduler y `VLLM_SAIL_DEEPEP_LL_MAX_TOKENS` deben quedarse en 256 tokens por worker, ya que un buffer mayor puede exceder el rango direccionable.
- Gestión de checkpoints: hay que mantener juntos tokenizer, chat template, índice y pesos MTP, y ejecutar un solo servidor cada vez.
- Riesgo de alucinación: no cuantificado en la información disponible; los benchmarks reportados son de opción múltiple y matemáticas, sin evaluación de fidelidad factual.
- Idiomas: no se especifican los idiomas soportados; solo C-Eval (chino) y GSM8K (inglés) aparecen en las evaluaciones.
- Sesgos: no se documentan análisis de sesgos ni de seguridad en la model card.
- Cuantización: los expertos en MXFP4 y el resto en FP8 pueden introducir degradación frente al modelo base; no se publica comparación con la versión sin cuantizar.

## Enlaces

- Hugging Face: https://huggingface.co/Inferact/GLM-5.4-MXFP4-FP8
- Modelo base: https://huggingface.co/zai-org/GLM-5.4
