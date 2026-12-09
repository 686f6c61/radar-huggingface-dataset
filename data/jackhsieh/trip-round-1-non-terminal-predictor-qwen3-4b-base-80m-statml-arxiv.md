# JackHsieh/TRIP.round-1-non-terminal.predictor.Qwen3-4B-Base.80M.statML-arxiv

## Resumen

TRIP.round-1-non-terminal.predictor.Qwen3-4B-Base.80M.statML-arxiv es un modelo derivado de Qwen/Qwen3-4B-Base desarrollado por el usuario JackHsieh, consistente en un continued-pretraining sobre texto LaTeX de arXiv del area stat.ML. La particularidad tecnica es que cada fragmento de documento se entrena precedido por una "nota de pensamiento" (thought) generada por un modelo auxiliar, de modo que el modelo aprende a condicionar la prediccion del texto sobre una descripcion previa de los 8 tokens que vienen a continuacion. El resultado es un modelo de lenguaje base de 4.022 millones de parametros que incorpora un sesgo inductivo de prediccion condicionada, orientado a experimentos de chain-of-thought y RL sobre representaciones internas.

El modelo pertenece a la familia de runs "prestar" del autor y forma parte de una secuencia de artefactos (thinker, thoughts, terminal y non-terminal predictor) que documentan un pipeline de entrenamiento con notas prepended. La variante "non-terminal" se distingue de la "terminal" en que excluye los ultimos 256 documentos de la ventana de entrenamiento (train[19200:19456]), que quedan reservados como held-out para, por ejemplo, RL contra este modelo. Se entrena sobre 19.200 documentos de 4.096 tokens con un 25% de replay de dclm-replay.

Es relevante ahora porque ejemplifica una linea de investigacion emergente: usar notas generadas por un modelo para inyectar informacion futura en el contexto de entrenamiento, un enfoque que roza la decodificacion especulativa y el aprendizaje de representaciones predictivas. No obstante, se trata de un artefacto de investigacion con cero descargas y sin benchmarks publicados, por lo que su interes es fundamentalmente experimental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3-4B-Base), continued-pretraining con notas prepended |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrenado con fragmentos de 4.096 tokens) |
| Tipos de cuantizacion | no disponible (pesos exportados en fp32; compatible con cuantizacion estandar de transformers) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (copia maestra fp32, exportada sin casting) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3-4B-Base, un transformer decoder-only denso de 4.022 millones de parametros. Sobre esa base se aplica un continued-pretraining con una modificacion clave: cada fragmento de documento se precede de una nota con formato `<|note|>\nKEY:{los 8 tokens anteriores al fragmento}\nTHOUGHT:{nota}\n<|/note|>`, donde la nota describe los siguientes 8 tokens. Las notas provienen del dataset JackHsieh/TRIP.round-1.thoughts.Qwen3-4B.80M.statML-arxiv, generado por un modelo thinker entrenado con RL (1.472 pasos) usando el warmstart como rewarder, con thinking desactivado y un prompt general-paragraph-nothink-prefill cuya respuesta se prellena con "The text". Se usa una de las dos notas por fragmento y epoca, con max_thought_length de 1152.

El condicionamiento es de tipo suffix conditional: todos los fragmentos de 8 tokens no iniciales de cada documento reciben nota (stride=1, k=8), y la evaluacion se hace sobre una rejilla iid stride-32 (r_val = 15/512). Los datos son 19.200 documentos de 4.096 tokens de statML-arxiv-iid-160M-20M, con un 25% de replay de dclm-replay.seq-4096.tokens-32B y reordenacion del orden principal en cada epoca. La optimizacion usa AdamW con lr 7e-06 (beta 0.9/0.95, epsilon 1e-08, weight decay 0.01), schedule cosine con 5% warmup, grad clip 1.0, batch de 32 documentos, 2 epocas (1.600 pasos) y seed 0. El sistema es FSDP2 full-shard con pesos maestros fp32, computo bf16, flash-attention-2 y 8xH100, entrenado en jobs encadenados de 48 h en Slurm. Se anaden dos tokens especiales: `<|note|>` (151669) y `<|/note|>` (151670), con inicializacion gaussian-diag e incluidos en el tokenizer del repo en ese orden.

## Capacidades

- Generacion de texto y modelado de lenguaje sobre dominio cientifico (LaTeX de stat.ML).
- Prediccion condicionada por notas: el modelo aprende a usar una nota previa sobre los proximos 8 tokens para reducir la perplejidad del fragmento siguiente.
- Soporte de etiquetas think a nivel de formato de prompt (tokens `<|note|>` y `<|/note|>`), aunque el modelo no es un modelo de razonamiento entrenado con RLHF general.
- Capacidad de servir como base para RL: la particion held-out train[19200:19456] esta pensada para entrenar contra este modelo.
- Capacidades multilingues: no disponibles (el entrenamiento se limita a LaTeX de arXiv en ingles tecnico).
- Tool calling / function calling: no disponible.
- Vision, audio o modalidades adicionales: no disponibles.
- Modo thinking nativo: no disponible (el thinker asociado se entreno con thinking desactivado).

## Casos de uso

- Investigacion en chain-of-thought y notas prepended: usar el modelo como banco de pruebas para medir como una nota sobre tokens futuros reduce la NLL de un fragmento, comparando la pasada thoughtful (1.2139) con la thoughtless (1.2210) sobre la rejilla iid stride-32.
- Entrenamiento por RL con recompensa basada en modelo: la particion held-out train[19200:19456] permite definir un rewarder o un conjunto de evaluacion contra este predictor sin contaminacion de entrenamiento.
- Estudio de representaciones predictivas: analizar las activaciones internas cuando el modelo procesa el token `<|note|>` y su efecto sobre la distribucion de los 8 tokens siguientes, util para interpretabilidad.
- Generacion asistida de LaTeX cientifico: el modelo ha visto 19.200 documentos de stat.ML y puede emplearse para completar fragmentos de formulas y prosa tecnica en ese subdominio, con la cautela de que no se han publicado evaluaciones de calidad generativa.
- Baseline para continued-pretraining en dominios especializados: sirve como referencia para comparar estrategias de inyeccion de contexto (notas prepended frente a concatenacion simple o recuperacion aumentada).
- Reproducibilidad de pipelines de entrenamiento: el wandb run y el script de conversion de checkpoint a HF permiten replicar el flujo FSDP2 + flash-attention-2 con pesos maestros fp32, util para equipos que disenen infraestructura de entrenamiento.

## Benchmarks y rendimiento

Los unicos datos publicados en la model card son de evaluacion interna (NLL por token en la rejilla iid stride-32, paso 1600):

| Metrica | Valor |
|---|---|
| NLL/token thoughtful | 1.2139 |
| NLL/token thoughtless (mismos fragmentos) | 1.2210 |
| Win rate thoughtful vs thoughtless | 54,5% |
| NLL hibrida all-chunk | 1.2411 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 16 GB solo para pesos, mas overhead de activaciones y cache KV; en bf16 unos 8 GB.
- GPU recomendadas: H100 o A100 para entrenamiento o evaluacion a gran escala; el entrenamiento se hizo en 8xH100.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) en bf16 o cuantizacion de 8 bits; en RTX 3090 (24 GB) tambien en bf16 con contexto moderado.
- Opciones de despliegue: transformers con safetensors (formato nativo del repo), vLLM y TGI para serving, llama.cpp/Ollama si se convierte a GGUF (no se proporciona conversion en el repo).
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TRIP.round-1-non-terminal.predictor.Qwen3-4B-Base.80M.statML-arxiv | 4.022 M | no disponible (fragmentos de 4.096) | Continued-pretraining con notas prepended sobre stat.ML | apache-2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen3-4B-Base | 4.022 M | no disponible en la informacion | Pretraining general multilingue | apache-2.0 | Hugging Face, ampliamente usado |
| JackHsieh/TRIP.round-1-terminal.predictor.Qwen3-4B-Base.80M.statML-arxiv | 4.022 M | no disponible | Igual pero incluyendo train[19200:19456], 1.622 pasos | apache-2.0 | Hugging Face, 0 descargas |
| JackHsieh/TRIP.round-1.thinker.Qwen3-4B.80M.statML-arxiv | 4.022 M | no disponible | Modelo thinker con RL, usado como generador de notas | apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- Modelo de investigacion con cero descargas y cero likes: no hay validacion externa ni uso en produccion documentado.
- Entrenado exclusivamente sobre LaTeX de arXiv del area stat.ML: el dominio es muy estrecho y el rendimiento fuera de el sera previsiblemente pobre.
- Idiomas soportados no documentados; el corpus es en ingles tecnico.
- Sin benchmarks estandar publicados: no se puede afirmar calidad en MMLU, HumanEval, GSM8K ni tareas generativas.
- Las etiquetas think y el formato `<|note|>` forman parte del pipeline de entrenamiento; usarlas fuera de ese contexto puede degradar la generacion.
- La ventana de contexto efectiva de entrenamiento es de 4.096 tokens por documento; no se documenta la maxima soportada.
- Riesgo de alucinacion alto en generacion libre, como en cualquier modelo base de 4B sin alineamiento adicional.
- Sesgos: no documentados; el corpus arXiv tiene sesgos de estilo academico y de seleccion de articulos.
- Licencia apache-2.0 permite uso comercial, pero el modelo base Qwen3-4B-Base arrastra sus propios terminos; conviene revisar la licencia del modelo base antes de desplegar.
- Los pesos se exportan en fp32 sin casting: el repo ocupa 16,1 GB, lo que multiplica los requisitos de almacenamiento y transferencia frente a una version bf16.
- El checkpoint incluye checkpoint_meta.json con el paso y nombre del run; no se garantiza compatibilidad con versiones futuras de transformers.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/JackHsieh/TRIP.round-1-non-terminal.predictor.Qwen3-4B-Base.80M.statML-arxiv
- Modelo terminal equivalente: https://huggingface.co/JackHsieh/TRIP.round-1-terminal.predictor.Qwen3-4B-Base.80M.statML-arxiv
- Modelo thinker: https://huggingface.co/JackHsieh/TRIP.round-1.thinker.Qwen3-4B.80M.statML-arxiv
- Dataset de notas: https://huggingface.co/datasets/JackHsieh/TRIP.round-1.thoughts.Qwen3-4B.80M.statML-arxiv
- Dataset de entrenamiento: https://huggingface.co/datasets/JackHsieh/statML-arxiv-iid-160M-20M
- Dataset de replay: https://huggingface.co/datasets/JackHsieh/dclm-replay.seq-4096.tokens-32B
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Base
- Run de wandb: https://wandb.ai/latent-thoughts/prestar/runs/dydyl62t
