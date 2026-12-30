# IteraCompute/IteraCoder-2B-v5-FP8

## Resumen

IteraCoder-2B-v5-FP8 es la publicacion cuantizada en FP8 con bloques de 128x128 del modelo IteraCoder-2B-v5, desarrollado por IteraCompute a partir del checkpoint base Qwen/Qwen3.5-2B. Se trata de un modelo multimodal de tipo image-text-to-text orientado a generacion de codigo, uso de herramientas (tool calling) y conversacion, afinado mediante un pipeline de tres etapas SFT + ORPO + KL-RLVR. El resultado es un modelo de 2.274 millones de parametros que reduce el peso del repo a 2,96 GiB (un 30,1 % menos que en BF16) manteniendo una SQNR media de 31,55 dB.

El modelo resuelve dos problemas practicos en modelos pequenos de codigo: la excesiva verbosidad del razonamiento interno (reduce los tokens de pensamiento un 64,6 % en HumanEval+ y un 46,1 % en BFCL v3 respecto al base) y la tasa de cierre incompleto de la etiqueta think (sube del 57,9 % al 90,8 % en HumanEval+). Es relevante ahora porque demuestra que la cuantizacion FP8 blockwise es viable en un modelo de 2B con capacidad de vision y MTP, permitiendo despliegues en GPUs de gama media y entornos edge sin renunciar a tool calling fiable (100 % de cierre en BFCL v3).

La licencia es Apache 2.0, los pesos estan en safetensors y el modelo cuenta con soporte explicito para vLLM y SGLang, lo que facilita su integracion en pipelines de inferencia en servidor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) derivado de Qwen3.5, con capas de vision y MTP; no disponible el detalle completo de la arquitectura |
| Parametros totales | 2.274.069.824 |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP8 con bloques 128x128 (weights); Vision y MTP mantienen BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B y se afina con un pipeline de tres etapas documentado en el repositorio del proyecto: SFT (supervised fine-tuning), ORPO (odds-ratio preference optimization) y KL-RLVR (reinforcement learning con verificador y regularizacion KL). El checkpoint publicado es la variante FP8 del parent IteraCoder-2B-v5, con cuantizacion blockwise de 128x128 aplicada a los pesos del transformer; las componentes de vision y MTP se conservan en BF16 para preservar su comportamiento. La SQNR media de los pesos reportada es de 31,55 dB y el tamano final es de 2,96 GiB frente al BF16 del parent (reduccion del 30,1 %).

El modelo incluye vision (pipeline image-text-to-text) y MTP (multi-token prediction), lo que sugiere capacidades de decodificacion especulativa o aceleracion durante la generacion. El pipeline de evaluacion reportado se ejecuto sobre el parent BF16, no sobre el checkpoint FP8, a 4096 tokens maximos, decodificacion greedy (do_sample=False) y con enable_thinking=True por defecto.

## Capacidades

- Generacion de codigo (Python y otros lenguajes, calidad medida en HumanEval y HumanEval+).
- Tool calling / function calling con evaluacion en BFCL v3 (splits simple, multiple, parallel, parallel_multiple e irrelevance).
- Modo de razonamiento con etiquetas think, activado por defecto (enable_thinking=True) y cierre de etiqueta fiable (100 % en BFCL v3, 90,8 % en HumanEval+).
- Capacidad multimodal image-text-to-text (vision ligada a la arquitectura Qwen3.5 y al pipeline del Hub).
- Razonamiento multi-paso y uso de herramientas adecuado para agentes, con presupuestos de tokens ajustados.
- Conversacion multi-turno (tag conversational).
- Decodificacion con MTP (multi-token prediction) presente en BF16 para posible aceleracion.

## Casos de uso

- Autocompletado y generacion de funciones en editores: el modelo puede resolver problemas de HumanEval en una sola pasada con 753,9 tokens medios de pensamiento (frente a 2128,5 del base), lo que reduce coste y latencia por llamada en integraciones interactivas.
- Agentes de tool calling en produccion: con 83,87 % de precision en BFCL v3 y 100 % de cierre de etiqueta think, puede integrarse en flujos de function calling (busqueda, ejecucion de codigo, APIs internas) donde la fiabilidad del formato es critica.
- Pipelines de CI/CD con revision de codigo: al ser multimodal (image-text-to-text) puede recibir capturas de errores o diagramas y generar parches o explicaciones tecnicas, con despliegue via vLLM en una Tesla T4 o equivalente.
- Asistentes de codigo para entornos edge: el checkpoint FP8 pesa 2,96 GiB, por lo que cabe en GPUs consumer de 8 GB o menos en BF16/FP8, permitiendo un copiloto local sin conexion a la nube.
- Agente conversacional con vision: el pipeline image-text-to-text posibilita asistentes que interpretan capturas de interfaz o pantallas de error y proponen soluciones basadas en codigo, con modo thinking activable o desactivable.
- Generacion de predicados o llamadas a funciones paralelas: el split parallel de BFCL v3 sube a 82,5 % (+2,0 pp), adecuado para tareas donde se requiere invocar varias herramientas en una sola turno (por ejemplo, consultas a varios microservicios).

## Benchmarks y rendimiento

Los resultados reportados se midieron sobre el parent BF16 IteraCoder-2B-v5 con decodificacion greedy y 4096 tokens maximos; el modelo FP8 no tiene tabla de benchmarks propia, aunque la model card indica que la cuantizacion preserva 31,55 dB de SQNR.

| Benchmark | Tareas | Qwen/Qwen3.5-2B (base) | IteraCoder-2B-v5 | Delta | Tokens think (base -> cand) | Cierre think |
|---|---|---|---|---|---|---|
| EvalPlus HumanEval+ | 164 | 42,70 % | 50,60 % | +7,90 pp | 2128,5 -> 753,9 (-64,6 %) | 57,9 % -> 90,8 % |
| EvalPlus HumanEval | 164 | 43,90 % | 53,70 % | +9,80 pp | no disponible | no disponible |
| BFCL v3 (AST) | 1240 | 83,39 % | 83,87 % | +0,48 pp | 167,0 -> 90,0 (-46,1 %) | 99,7 % -> 100,0 % |

Desglose BFCL v3: simple 86,8 % -> 87,0 % (+0,2 pp); multiple 90,5 % -> 89,5 % (-1,0 pp); parallel 80,5 % -> 82,5 % (+2,0 pp); parallel_multiple 78,0 % -> 79,5 % (+1,5 pp); irrelevance 78,8 % -> 78,8 % (+0,0 pp).

## Requisitos de hardware

- VRAM estimada: 2,96 GiB en FP8 para los pesos, mas overhead de KV cache y activaciones; con 4 GB de VRAM el modelo cabe en FP8 para contextos cortos; 8 GB proporciona margen amplio.
- GPU recomendadas: Tesla T4 (entorno de evaluacion reportado con vllm_half), GPUs consumer de 8 GB o superiores (RTX 3060, RTX 4060, RTX 2080) y, para throughput alto, A100, H100 o L40S.
- Cabe en GPU consumer: si, en modelos con 4-8 GB de VRAM ajustando el contexto y usando FP8.
- Opciones de despliegue: vLLM (comando documentado: `vllm serve IteraCompute/IteraCoder-2B-v5-FP8 --dtype bfloat16 --gpu-memory-utilization 0.90`), SGLang (tag incluido en el modelo), transformers. No se cita llama.cpp ni GGUF para este checkpoint concreto.
- Latencia y throughput: no se han publicado cifras de throughput o latencia; la reduccion de tokens think del 46-64 % respecto al base sugiere una mejora proporcional en latencia de extremo a extremo en tareas de codigo y tool use.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| IteraCoder-2B-v5-FP8 | 2,27 B | no disponible | HumanEval+ 50,60 %, BFCL v3 83,87 % (parent BF16) | Apache 2.0 | HF (safetensors) |
| IteraCoder-2B-v3 | 2 B (clase) | no disponible | "100 % tight-budget tool-use" segun model card; datos de benchmark no disponibles | Apache 2.0 (segun licencia de la familia) | HF |
| IteraCoder-4B-v4 | 4 B (clase) | no disponible | "-40,2 % fast think", GGUF 2,62 GiB | Apache 2.0 (segun licencia de la familia) | HF |
| IteraCoder-9B-v3 | 9 B (clase) | no disponible | "100 % tight-budget tool-use", "-36,5 % think", GGUF 5,43 GiB | Apache 2.0 (segun licencia de la familia) | HF |
| Qwen/Qwen3.5-2B (base) | 2 B (clase) | no disponible | HumanEval+ 42,70 %, BFCL v3 83,39 % | Apache 2.0 | HF |

No se dispone de comparativa directa con otros modelos de 2 B fuera de la familia IteraCompute en la informacion proporcionada.

## Limitaciones y advertencias

- Los benchmarks se reportan sobre el parent BF16; el checkpoint FP8 no tiene evaluacion independiente publicada, aunque la cuantizacion declara 31,55 dB de SQNR.
- La cuantizacion FP8 requiere hardware con soporte FP8 nativo o fallback a BF16 en vLLM (`--dtype bfloat16` en el comando de despliegue); en GPUs sin soporte FP8 el rendimiento puede degradarse o no aplicarse la aceleracion esperada.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda conservar los avisos de licencia y atribucion a IteraCompute y Qwen.
- Contexto maximo no especificado en la informacion proporcionada; las evaluaciones se realizaron con presupuesto de 4096 tokens, por lo que no hay garantias documentadas sobre ventanas mayores.
- Idiomas soportados no documentados: no hay evaluacion multilingue publicada.
- Riesgo de alucinacion presente como en modelos de 2 B; el modo thinking activado por defecto puede aumentar el coste en contextos largos si no se gestiona.
- El modulo de vision y MTP se mantiene en BF16, por lo que el ahorro total es inferior al de una cuantizacion completa.
- No se publican tasas de error en produccion, resultados de LiveCodeBench para esta version concreta ni evaluaciones de seguridad.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta: no hay evidencia comunitaria de uso ni validacion independiente.

## Enlaces

- Hugging Face: https://huggingface.co/IteraCompute/IteraCoder-2B-v5-FP8
- Modelo parent BF16: https://huggingface.co/IteraCompute/IteraCoder-2B-v5
- Modelo base Qwen3.5-2B: https://huggingface.co/Qwen/Qwen3.5-2B
- Plataforma IteraCompute: https://iteracompute.com/
- Catalogo de modelos: https://iteracompute.com/models/
- IteraBot (harness): https://iteracompute.com/harness/
- Repositorio de cuantizacion: https://github.com/IteraCompute/qwen4-35b-a3b-quant
- Repositorio del pipeline IteraCoder: https://github.com/IteraCompute/iteracoder-4b-adaptive
- Agent Skills MCP: https://github.com/IteraCompute/agent-skills-mcp
- Releases de IteraBot: https://github.com/IteraCompute/IteraBot-Releases
