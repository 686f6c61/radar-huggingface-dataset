# IteraCompute/IteraCoder-4B-v5

## Resumen
IteraCoder-4B-v5 es un fine-tuning de Qwen/Qwen3.5-4B desarrollado por IteraCompute, pensado para generacion de codigo, uso de herramientas (tool calling) y razonamiento controlado. La version v5 se centra en un ajuste muy concreto: eliminar el exceso de llamadas a herramientas cuando la peticion del usuario no las requiere (tareas de irrelevancia), manteniendo la capacidad de resolucion de problemas de codigo del modelo base.

El modelo conserva intactos los pesos del codificador de vision (model.visual.*) y del cabezal MTP (mtp.*) del modelo multimodal de Qwen, de modo que mantiene la entrada imagen-texto ademas de texto. La mejora se logra con datos adicionales de abstención de herramientas (SFT + ORPO + RLVR) sin degradar HumanEval+.

El resultado es un modelo de 4,66 mil millones de parametros, licencia Apache-2.0, con pesos en safetensors y soporte nativo en transformers y vLLM. Su relevancia para desarrolladores: es un modelo pequeno de codigo con capacidad de agente (tool use) que puede desplegarse en hardware modesto (hasta una Tesla T4) manteniendo un rendimiento competitivo en HumanEval+ y BFCL v3.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal Qwen3.5-4B (vision + texto), con cabezal MTP para decodificacion especulativa; tipo Qwen3.5 |
| Parametros totales | 4.659.865.088 (~4,66 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible especifico en la model card; compatible con cuantizacion estandar de safetensors (FP16, etc.) y vLLM |
| Idiomas soportados | ingles (en), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |
| Libreria / pipeline | transformers; pipeline image-text-to-text |
| Base | Qwen/Qwen3.5-4B -> IteraCompute/IteraCoder-4B-v4 -> IteraCoder-4B-v5 |

## Arquitectura y entrenamiento
El modelo es un fine-tuning por adaptadores rsLoRA en precision FP16 (r=16, alpha=16, LoRA+ factor 2.0x) sobre IteraCoder-4B-v4, que a su vez deriva de Qwen/Qwen3.5-4B (Apache-2.0). El entrenamiento se estructura en tres etapas: SFT con lr=1.0e-5, ORPO con beta=0.06 y lr=6.0e-6, y KL-GRPO con kl_beta=0.10 y lr=8.0e-6. El foco de la v5 es la abstencion de herramientas: se añaden 24 tareas originales de irrelevancia (no solapadas con evaluacion), sobremuestreadas 3x (+72 filas SFT, +72 pares de preferencia ORPO) y un pool adicional de RLVR online.

La preservacion multimodal es estricta: todos los tensores model.visual.* (codificador de vision) y mtp.* (decodificacion especulativa) se copian sin modificar de IteraCoder-4B-v4, garantizando el comportamiento de imagen-texto. La mejora busca reducir llamadas a tools innecesarias en peticiones irrelevantes (p. ej. via BFCL irrelevance) sin penalizar la generacion de codigo (HumanEval+).

## Capacidades
- Generacion de codigo en Python (validada con HumanEval+): el modelo alcanza 86,60% frente al 53,66% del base.
- Razonamiento con modo thinking: por defecto enable_thinking=True, con etiquetas think (del prompt del autor) y cierre correcto del razonamiento (97,6% de cierre correcto frente al 62,8% del base).
- Tool calling / function calling: soporta BFCL v3 (simple, multiple, parallel, parallel_multiple) y, novedad en v5, mejor deteccion de irrelevancia (abstener llamadas innecesarias).
- Multi-step reasoning y comportamiento de agente: pensado para pipelines con herramientas, con control del uso de tools.
- Multimodal (imagen-texto): capacidad heredada de Qwen3.5-4B, manteniendo el codificador de vision intacto.
- Idiomas: ingles y chino.
- Compatible con endpoints y despliegue via vLLM.

## Casos de uso
- Atencion al desarrollador en IDE: el modelo puede responder preguntas de codigo y decidir cuando NO llamar a herramientas (componente de abstencion entrenado), evitando acciones erroneas en asistentes de codigo integrados.
- Agente de codigo con tools en CI/CD: puede encadenar generacion de codigo + ejecucion de herramientas de build/test, usando BFCL v3 como referencia de fiabilidad en tool calling.
- Generacion de funciones Python a partir de especificaciones: HumanEval+ 86,6% hace del modelo un candidato para autocompletado y sintesis de funciones en pipelines internos.
- Asistentes multimodales (imagen-texto): al conservar el codificador de vision y el cabezal MTP, sirve para tareas que combinan capturas de pantalla/cdiagramas con codigo (p. ej. explicar codigo de una imagen de IDE).
- Evaluacion y benchmarking interno: el repo incluye scripts de repeticion de benchmarks (eval_official_benchmarks.py), adecuado para validar modelos en pipelines de investigacion.
- Chat conversacional con tool use controlado: util en entornos donde se requiere que el modelo se abstenga de usar herramientas cuando no toca, como asistentes de empresa con acceso a APIs sensibles.
- Razonamiento con presupuesto acotado: el modelo muestra una reduccion de tokens de razonamiento (de 2185,8 a 639,1 en HumanEval+), util para entornos con limites de latencia o coste.

## Benchmarks y rendimiento

| Benchmark | Tareas | Qwen3.5-4B (base) | IteraCoder-4B-v5 | Delta |
|---|---:|---:|---:|---:|
| EvalPlus HumanEval+ | 164 | 53,66% | 86,60% | +32,94 pp |
| BFCL v3 (Tool-Use AST) | 1240 | 86,45% | 87,66% | +1,21 pp |

Desglose BFCL v3 (base -> v5):
- simple: 90,2% -> 90,0% (-0,2 pp)
- multiple: 92,0% -> 91,5% (-0,5 pp)
- parallel: 84,0% -> 86,0% (+2,0 pp)
- parallel_multiple: 82,5% -> 83,5% (+1,0 pp)
- irrelevance: 80,8% -> 85,4% (+4,6 pp)

Metricas de eficiencia de razonamiento:
- Tokens medios de think (etiquetas think) en HumanEval+: 2185,8 -> 639,1 (-70,8%)
- Cierre correcto de think: 62,8% -> 97,6%
- En BFCL v3: 160,0 -> 125,9 tokens (-21,3%), cierre 99,8% -> 99,9%

Condiciones de evaluacion: vLLM con decodificacion greedy deterministico (do_sample=False, max_new_tokens=4096), enable_thinking=True por defecto, ejecutado en Tesla T4 (vllm_half). Los splits multi-turno en vivo de BFCL y LiveCodeBench quedan pendientes segun el autor.

## Requisitos de hardware
- VRAM estimada: 4,66 B parametros. En FP16 ~9,3 GB de pesos (el repo ocupa 9,3 GB), por lo que se recomienda >=12 GB de VRAM; con cuantizacion de 8 bits ~5 GB y con cuantizacion de 4 bits ~3 GB (estimaciones generales, no provistas por el autor).
- GPU recomendadas: el autor evaluo en una Tesla T4 (16 GB) con vLLM en FP16/Half. Tambien valido en A100, H100 y RTX 4090.
- Consumer GPU: cabe en RTX 3090/4090 (24 GB) en FP16 sin problema; cabe en GPUs de 12 GB en FP16 con margen justo y en 8-12 GB con cuantizacion 8/4 bits.
- Despliegue: vLLM (recomendado por el autor, con soporte de MTP), transformers, endpoints compatibles. No hay mención explicita a llama.cpp/Ollama/TGI en la model card; por los formatos (safetensors) son posibles conversiones pero no estan documentadas por el autor.
- Latencia y throughput: no disponibles; el autor reporta numeros de tokens de razonamiento (no de inferencia) y usa vllm_half en T4.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | HumanEval+ | BFCL v3 | Licencia | Disponibilidad |
|---|---:|---:|---:|---:|---|---|
| IteraCoder-4B-v5 | 4,66 B | no disponible | 86,60% | 87,66% | Apache-2.0 | HF (iteracompute) |
| Qwen/Qwen3.5-4B (base) | ~4 B | no disponible | 53,66% | 86,45% | Apache-2.0 | HF |
| IteraCoder-4B-v4 | ~4 B | no disponible | no disponible | no disponible | Apache-2.0 | HF |
| Alternativas 4B de codigo (Qwen2.5-Coder-3B/7B, etc.) | — | — | no disponible en esta ficha | — | — | — |

Nota: el autor no incluye mas comparativas; los datos de v4 no se publican en la model card. Las alternativas de codigo de otros autores no se han verificado en la informacion proporcionada (no disponible).

## Limitaciones y advertencias
- Sesgos: no documentados por el autor; el modelo hereda los sesgos de Qwen3.5-4B y de los datos de entrenamiento de codigo (mayoritariamente ingles/chino).
- Alucinacion: no se reporta tasa de alucinacion; como LLM de codigo existe riesgo en APIs inventadas y uso incorrecto de tools.
- Idioma: solo en y zh oficialmente; el rendimiento en castellano no esta verificado.
- Contexto: la longitud de contexto no figura en la model card; no asumir ventanas grandes sin comprobar la configuracion del tokenizer.
- Licencia: Apache-2.0 permite uso comercial, pero el modelo es un fine-tuning de Qwen/Qwen3.5-4B (tambien Apache-2.0); revisar atribuciones requeridas.
- Alcance de evaluacion: las metricas son solo con decodificacion greedy y max_new_tokens=4096 en T4; no hay datos de temperatura muestral ni de splits multi-turno de BFCL ni LiveCodeBench, pendientes de ejecucion.
- No extrapolar resultados de 4B a modelos mayores sin verificar; el autor lo advierte explicitamente.
- Capacidad multimodal preservada bit-exacta pero no evaluada en benchmarks propios en esta model card.

## Enlaces
- Hugging Face: https://huggingface.co/IteraCompute/IteraCoder-4B-v5
- Modelo base v4: https://huggingface.co/IteraCompute/IteraCoder-4B-v4
- Modelo base Qwen: https://huggingface.co/Qwen/Qwen3.5-4B
- Plataforma API IteraCompute: https://iteracompute.com/ (catalogo: https://iteracompute.com/models/, docs: https://iteracompute.com/docs.html)
- Repositorio de pipeline de entrenamiento y benchmark: https://github.com/IteraCompute/iteracoder-4b-adaptive
- Toolkits de cuantizacion: https://github.com/IteraCompute/qwen4-35b-a3b-quant
- Desktop agent (IteraBot): https://iteracompute.com/harness/ y https://github.com/IteraCompute/IteraBot-Releases
- Dataset HumanEval+: https://huggingface.co/datasets/evalplus/humanevalplus
- Dataset BFCL v3: https://huggingface.co/datasets/gorilla-llm/Berkeley-Function-Calling-Leaderboard
