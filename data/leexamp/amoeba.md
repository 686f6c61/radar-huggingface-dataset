# leexamp/amoeba

## Resumen

Amoeba es una familia de cuatro modelos de lenguaje pequenos (0,3B, 0,6B, 1B y 2B parametros) publicada por el autor independiente leexamp bajo licencia Apache-2.0. Se construye sobre modelos base de terceros (MiniCPM5, Qwen3 y MNN-Pocket) y su aportacion principal es Amoeba-DA, un mecanismo de decodificacion especulativa verifier-based que combina K cabezas draft en paralelo con una verificacion en lote del modelo base congelado.

El proyecto se presenta explicitamente como un estudio empirico de fronteras, no como un acelerador universal. El hallazgo central es que la aceleracion depende de la arquitectura y del harness: Amoeba-DA logra un speedup de 2,015x en MiniCPM5-2B con atencion completa, pero no aporta beneficios en hibridos de ventana deslizante ni en modelos MoE/KDA. Los cuatro tamanos estan post-entrenados para emitir llamadas a herramientas.

Es relevante ahora porque documenta de forma inusual resultados negativos completos (early exit rechazado tras 16 experimentos, speedups de la familia Qwen retirados por incompatibilidad con su KV cache) y porque ofrece checkpoints autonomos en safetensors con scripts de inferencia para el modo draft-head.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (bases MiniCPM5, Qwen3 y MNN-Pocket) con cabezas draft paralelas en Amoeba-DA |
| Parametros totales | 0,3B / 0,6B / 1B / 2B segun variante |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoints en safetensors; el ejemplo usa `dtype="auto"`) |
| Idiomas soportados | no disponible (el ejemplo de la model card usa texto en chino: "你好") |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (checkpoint HF autonomo con tokenizer) |

## Arquitectura y entrenamiento

Amoeba se apoya en modelos base ya entrenados y anade dos capas de trabajo. Por un lado, Amoeba-DA implementa decodificacion especulativa con verificacion: K cabezas draft de cuello de botella proponen tokens futuros a partir de un unico estado oculto cacheado, y el modelo base congelado verifica todos los candidatos en un unico forward en lote. Este mecanismo solo se distribuye para las variantes de 2B y 1B. Por otro lado, los cuatro tamanos reciben post-entrenamiento para emitir llamadas a herramientas, con un script de inferencia estilo ReAct incluido.

El informe de investigacion (12 paginas, en el repositorio) documenta tambien lineas descartadas: early exit a nivel de token (16 experimentos, rechazado, ningun modelo liberado lo incluye), mas cabezas draft, forward-KL y prediccion de KV. Como resultado ortogonal se reporta un enrutado dinamico de profundidad de bucle sobre SenseNova-Loop-9B que alcanza un 45% de ahorro con +0,04 nats de entropia cruzada, presentado como un compromiso calidad-velocidad separado. Los speedups de la familia Qwen se retiran por incompatibilidad del motor de verificacion con su KV cache. No se detallan el numero de tokens de entrenamiento ni la composicion del dataset; se indica que CCI3 y otros corpus de baja calidad solo se usaron en experimentos abandonados y no forman parte de ningun checkpoint liberado.

## Capacidades

- Generacion de texto autoregresiva en modelos de 0,3B a 2B parametros.
- Decodificacion especulativa con cabezas draft paralelas y verificacion en lote (solo variantes 2B y 1B).
- Llamada a herramientas (tool calling) en los cuatro tamanos: 4/4 en 2B y 1B, 3/3 en 0,6B y 0,3B segun la tabla de resultados.
- Razonamiento multi-paso mediante script de inferencia ReAct incluido.
- Capacidad evaluada en 79 preguntas objetivas: 91,14% en el modelo base frente a 93,67% en Amoeba-2B, sin regresiones.
- No se declaran capacidades de vision, audio ni modo de razonamiento explicito.
- Idiomas soportados no disponibles; el ejemplo de la model card emplea chino.

## Casos de uso

- Atencion al cliente automatizada en entornos con recursos limitados: los modelos de 0,3B y 0,6B pueden ejecutarse en CPU o GPU de gama baja para gestionar conversaciones multi-turno simples, con tool calling para consultar sistemas internos.
- Agentes ligeros con llamada a herramientas: el post-entrenamiento de tool calling y el script ReAct permiten construir agentes de varios pasos para tareas acotadas (consulta de APIs, extraccion de datos) sin depender de modelos de decenas de miles de millones de parametros.
- Aceleracion de inferencia en pipelines de Python: Amoeba-2B con Amoeba-DA pasa de 26,6 a 53,6 tok/s en una RTX 4080S de 32 GB bajo el harness de `generate`, util en prototipado y entornos de investigacion donde no se usa vLLM.
- Evaluacion de tecnicas de decodificacion especulativa: el repositorio incluye el informe con resultados positivos y negativos, util como referencia metodologica para investigadores que comparan Medusa, EAGLE, JetSpec, LCKV, CLA o AttentionPredictor.
- Clasificacion y respuesta a preguntas objetivas: el conjunto de 79 preguntas QA con 93,67% de acierto en 2B sirve como base para tareas de extraccion o QA de dominio acotado.
- Despliegue en entornos con requisitos de licencia permisiva: al ser Apache-2.0 tanto los pesos como los modelos base, se puede integrar en productos comerciales sin restricciones copyleft.

## Benchmarks y rendimiento

| Modelo | Base | Speedup Amoeba-DA | Capacidad (79 QA) | Tool calling |
|---|---|---|---|---|
| Amoeba-2B | MiniCPM5-2B | 2,015x (26,6 -> 53,6 tok/s) | 91,14% -> 93,67%, 0 regresiones | 4/4 |
| Amoeba-1B | MiniCPM5-1B | 1,30x | no disponible | 4/4 |
| Amoeba-0,6B | Qwen3-0,6B | no distribuido | no disponible | 3/3 |
| Amoeba-0,3B | MNN-Pocket-0,3B | no distribuido | no disponible | 3/3 |

Mediciones en una unica RTX 4080S de 32 GB, harness `generate` de HuggingFace, decodificacion greedy. La concordancia de tokens en 2B es 0,734 y el ROUGE-L es 0,94; el autor no reclama perdida cero bit-exacta, sino preservacion de capacidad aguas abajo. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; por tamano, 2B en safetensors ocupa aproximadamente 4-5 GB en fp16/bf16 y el repo completo pesa 0,1 GB segun Hugging Face (posiblemente pesos cuantizados o parciales).
- GPU recomendadas: el autor reporta mediciones en una RTX 4080S de 32 GB; no se publican resultados en A100, H100 ni otras GPU.
- Cabe en GPU de consumo: si, los cuatro tamanos son compatibles con GPU consumer; el 2B con Amoeba-DA se midio en RTX 4080S.
- Opciones de despliegue: HuggingFace `transformers` (ejemplo oficial con `AutoModelForCausalLM`), scripts propios `amoeba_da_infer.py` e `infer_with_gate.py`; el informe incluye una comprobacion de serving con vLLM, donde el mismo modelo ya corre mas rapido.
- Latencia y throughput: 26,6 tok/s base y 53,6 tok/s con Amoeba-DA en 2B (RTX 4080S, greedy, `generate`); no se reportan cifras para el resto de tamanos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Amoeba-2B | 2B | no disponible | 2,015x speedup vs base; 93,67% en 79 QA | Apache-2.0 | Hugging Face (leexamp/amoeba) |
| MiniCPM5-2B (base) | 2B | no disponible | linea base de Amoeba-2B | Apache-2.0 | publico |
| Qwen3-0,6B (base) | 0,6B | no disponible | linea base de Amoeba-0,6B | Apache-2.0 | publico |
| MNN-Pocket-0,3B (base) | 0,3B | no disponible | linea base de Amoeba-0,3B | Apache-2.0 | publico |

La comparativa se limita a los modelos base, ya que la informacion disponible no incluye mediciones frente a otros modelos de la misma categoria (por ejemplo, Llama 3.2 1B o Gemma 3 1B).

## Limitaciones y advertencias

- La aceleracion de Amoeba-DA es dependiente de arquitectura y harness: no funciona en hibridos de ventana deslizante (Gemma, SparkX) ni en modelos MoE/KDA (Ling).
- Los speedups se miden contra `generate` de HuggingFace; bajo vLLM el modelo base ya es mas rapido, por lo que la ventaja practica puede desaparecer.
- No hay garantia de salida bit-exacta: la concordancia de tokens en 2B es 0,734; la afirmacion es de preservacion de capacidad, no de equivalencia exacta.
- La decodificacion greedy puede entrar en bucles en respuestas largas; el autor recomienda sampling con temperatura 0,8, top_p 0,95 y repetition_penalty 1,05.
- El tool calling requiere un mensaje de sistema con definicion de herramientas; sin el, el modelo puede no emitir llamadas correctas.
- Los speedups de la familia Qwen estan retirados por incompatibilidad del motor de verificacion con su KV cache.
- El proyecto es investigacion independiente, sin afiliacion con OpenBMB, Alibaba o Taobao; no se declara soporte ni mantenimiento a largo plazo.
- Idiomas y contexto no estan documentados, lo que limita su uso en produccion multilingue o con ventanas largas.
- Riesgo de alucinacion no cuantificado; el modelo es de tamano reducido y no se reportan evaluaciones de seguridad ni de sesgo.

## Enlaces

- Hugging Face: https://huggingface.co/leexamp/amoeba
- Informe de investigacion: `AMOEBA_PAPER_DRAFT.pdf` (incluido en el repositorio, 12 paginas)
- Scripts de inferencia: `amoeba_da_infer.py`, `infer_with_gate.py` (en el repositorio)
- Manifiesto de checksums: `MANIFEST.json` (en el repositorio)
- Licencias upstream: `_LICENSES/` (en el repositorio)
