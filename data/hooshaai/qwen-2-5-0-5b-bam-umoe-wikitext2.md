# Hooshaai/qwen-2.5-0.5b-bam-umoe-wikitext2

## Resumen

Hooshaai/qwen-2.5-0.5b-bam-umoe-wikitext2 es un checkpoint experimental derivado de Qwen/Qwen2.5-0.5B en el que se ha aplicado una "cirugía de atención" (attention surgery) para sustituir 18 de las 24 capas de atención originales por el operador BAMUMoEBlock (clave `bam_umoe`), una atención dispersa de tipo Mixture of Experts con complejidad subcuadrática, desarrollada en la librería NeuralOps. Tras el transplante, el modelo se destiló en dos etapas (knowledge distillation sobre representaciones ocultas) usando el split de validación de WikiText-2 (Salesforce/wikitext, wikitext-2-raw-v1).

El modelo mantiene la arquitectura base de Qwen2.5-0.5B: 494 millones de parámetros, 24 capas de decodificador, dimensión oculta D=896, 14 cabezas de consulta y 2 cabezas KV (GQA), con RoPE (θ=1 000 000) y atención causal autorregresiva. La particularidad es el layout híbrido 3:1: las capas [0,1,2,4,5,6,8,9,10,12,13,14,16,17,18,20,21,22] usan el operador BAMUMoE envuelto en un QwenAttentionAdapter, mientras que las capas [3,7,11,15,19,23] conservan la atención GQA de Qwen2 original como "anclas" de recuperación de contexto.

Es relevante como pieza de un benchmark controlado (Attention Surgery Zoo de Hoosha AI) que compara arquitecturas de atención alternativas bajo el mismo protocolo y presupuesto de destilación. La perplexity en WikiText-2 tras la destilación es 80.85 frente a 15.38 del modelo profesor (Qwen2.5-0.5B original), lo que cuantifica el coste de sustituir un 75 % de las capas de atención.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con atención híbrida 3:1 (18/24 capas con operador BAMUMoEBlock de atención dispersa; 6/24 capas con GQA Softmax nativa) |
| Parametros totales | 494.085.760 (494 M) según metadatos del Hub |
| Parametros activos | No disponible (el operador es de tipo MoE disperso, pero no se declara cuántos parámetros se activan por token) |
| Longitud de contexto | No disponible (el base Qwen2.5-0.5B soporta hasta 32 768 tokens; en la model card solo se reporta evaluación a secuencia 512) |
| Tipos de cuantizacion | No disponible (el checkpoint se publica en FP16 completo, 942,46 MB, más adapter) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (FP16) |
| Librería | neuralops |
| Modelo base | Qwen/Qwen2.5-0.5B |
| Repo | 1,1 GB |

## Arquitectura y entrenamiento

El punto de partida es Qwen/Qwen2.5-0.5B (494 M parámetros, 24 capas, D=896, H_q=14, H_kv=2, d_h=64, RoPE con θ=1 000 000, soporte GQA). Sobre esa base se aplica un transplante quirúrgico determinista: 18 de 24 capas de decodificador (75 %, índices 0,1,2,4,5,6,8,9,10,12,13,14,16,17,18,20,21,22) se reemplazan por el operador `bam_umoe` (BAMUMoEBlock, familia `sparse`), que implementa una atención con mezcla de expertos unificada y consciente de la activación; las 6 capas restantes (25 %, índices 3,7,11,15,19,23) conservan la atención GQA Softmax original como "anclas" de recuperación inductiva y enrutamiento global de contexto. Cada capa transplantada hereda las proyecciones `q_proj`, `k_proj`, `v_proj` y `o_proj` del model profesor, con expansión de cabezas KV de 2 a 14, e incluye un adaptador (`QwenAttentionAdapter`) que gestiona RoPE. El operador dispone de despacho de kernel en tres niveles (CUDA, Triton y PyTorch) y soporta máscara causal autorregresiva.

El refinamiento se realizó mediante destilación del conocimiento en dos etapas ("NeuralOps Offline Representation Caching Architecture"), entrenada en una NVIDIA GeForce RTX 3090 de 24 GB con 0 MB de VRAM ocupada por el profesor durante la destilación. La etapa 1 (presupuesto del 30 %, 121 pasos) congela el backbone salvo los módulos de atención (`self_attn`) y las normalizaciones (`layernorm`), dejando congelados embeddings, MLP y `lm_head`, con pesos maestros FP32, AMP FP16 con GradScaler y AdamW (lr=2.0e-4, weight_decay=0.01). Los detalles de la etapa 2 no están disponibles en la información proporcionada. La destilación se realizó sobre el split de validación de WikiText-2 (`Salesforce/wikitext`, `wikitext-2-raw-v1`).

## Capacidades

- Generación de texto causal en inglés (pipeline `text-generation`, tags `conversational`).
- Razónamiento y conversación multirrondo heredados de Qwen2.5-0.5B, aunque degradados por la destilación.
- Codificación y matemáticas provienen del modelo base, pero no hay evaluación específica en este checkpoint.
- Atención causal autorregresiva con máscara y soporte GQA en las capas nativas.
- No se declara soporte de tool calling, function calling, agentes ni modos de razonamiento en la información disponible.
- No se declara soporte de visión ni de audio.
- Multilingüismo: no disponible; la model card declara únicamente inglés.

## Casos de uso

- Benchmark de atención híbrida: el checkpoint sirve para comparar de forma controlada el operador BAMUMoE frente a otras variantes del Attention Surgery Zoo bajo el mismo presupuesto de destilación (leaderboard público del proyecto). Es su uso principal, dado que se trata de un experimento de investigación.
- Investigación en atención subcuadrática sobre modelos compactos: permite medir cómo se comporta una atención dispersa MoE combinada con 6 capas de GQA nativas como anclas, replicando en modelos de 0,5 B hallazgos observados a mayor escala.
- Estudio de recuperación tras cirugía de capas: el par de métricas (perplexity 338 496,47 antes de destilar y 80,85 después) permite cuantificar cuánta capacidad se recupera con destilación de representaciones y cuánta no, usado como referencia experimental.
- Destilación de representaciones en hardware consumo: la pipeline de NeuralOps Offline Representation Caching permite reproducir la destilación con una RTX 3090 de 24 GB y sin carga de profesor en GPU, útil para validar técnicas de KD en entornos de laboratorio modestos.
- Generación de texto en inglés con restricciones de interpretabilidad: al ser un modelo pequeño de 494 M con licencia MIT, puede integrarse en pruebas de concepto donde se quiere inspeccionar cada capa de atención o analizar el efecto de la disposición 3:1, siempre que se acepten las limitaciones de calidad.
- Docencia y demostración de arquitecturas híbridas: el código fuente del operador (`neuralops/layers/sparse/bam_umoe.py`) y el adaptador QwenAttentionAdapter hacen del checkpoint un ejemplo didáctico de sustitución de módulos de atención preservando las proyecciones del profesor.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (no verificados: `verified: false`). Evaluados sobre WikiText-2 (`wikitext-2-raw-v1`), secuencia 512, batch_size 8, grad_accum 4, en NVIDIA GeForce RTX 3090 24 GB.

| Métrica | Valor |
|---|---:|
| Perplexity del profesor (Qwen/Qwen2.5-0.5B) | 15,38 |
| Perplexity zero-shot tras transplante (pre-KD) | 338 496,47 |
| Perplexity tras destilación (post-KD) | 80,85 |
| Reducción relativa de PPL | 99,98 % |
| Delta absoluto de PPL | -338 415,61 |

No hay resultados publicados de MMLU, HumanEval, GSM8K ni otras tareas estándar en la información proporcionada. No se publica comparativa numérica con otras variantes del zoo dentro de la información disponible; solo se enlaza al leaderboard público.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: ~1 GB para los pesos (942,46 MB declarados) más sobrecoste de activaciones y caché KV; con cuantización a 8 bits el peso ronda los 0,5 GB, y a 4 bits los 0,25 GB (estimaciones, no hay datos del autor).
- GPU recomendadas: cualquier GPU con 2 GB o más de VRAM para FP16 es suficiente a este tamaño; la RTX 3090 de 24 GB es la GPU usada por el autor para la destilación, no un requisito de inferencia.
- Cabe en GPU de consumo: sí, en RTX 3060, RTX 4070, RTX 4090 o tarjetas con 2-4 GB o más de VRAM.
- Despliegue: el autor usa la librería `neuralops` (library_name del repo); para el operador `bam_umoe` se declara despacho de kernel CUDA/Triton/PyTorch, por lo que la ejecución óptima requiere el stack de NeuralOps. La compatibilidad con vLLM, llama.cpp, Ollama o TGI no está declarada como disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Perplexity WikiText-2 | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| Hooshaai/qwen-2.5-0.5b-bam-umoe-wikitext2 | 494 M | No disponible | 80,85 | MIT | Hugging Face (332 descargas) |
| Qwen/Qwen2.5-0.5B (profesor) | 494 M | 32 768 (base) | 15,38 | Apache 2.0 (según modelo base) | Hugging Face |
| Otras variantes del Attention Surgery Zoo | No disponible | No disponible | No disponible | MIT (repo NeuralOps) | Leaderboard de Hoosha AI |

No se dispone de datos comparativos con modelos de terceros de tamaño similar (p. ej. SmolLM2-360M o Gemma 2B) en la información proporcionada.

## Limitaciones y advertencias

- La perplexity post-destilación (80,85) sigue siendo más de cinco veces la del profesor (15,38), por lo que la calidad de generación de texto está seriamente degradada frente al modelo original. No es apto para producción sin validación adicional.
- La cirugía sustituye el 75 % de las capas de atención; el resultado conserva 6 capas GQA nativas, lo que puede producir comportamientos inconsistentes entre capas y fallos de recuperación de contexto a distancias largas.
- La evaluación se limita a WikiText-2 a longitud 512; no hay datos sobre tareas instructivas, código, matemáticas ni conversación.
- El modelo declara solo inglés; cualquier uso en otros idiomas queda fuera de su alcance declarado.
- Riesgo de alucinación y degradación semántica elevado debido a la destructuración y destilación; no hay evaluación de seguridad.
- La licencia MIT implica que el modelo base original de Qwen se distribuía bajo Apache 2.0; al derivar de él, conviene revisar las obligaciones de atribución del modelo base antes de uso comercial.
- Depende de la librería `neuralops` y del código del repositorio NeuralOps para ejecutar el operador `bam_umoe`; la falta de soporte nativo en frameworks estándar puede complicar el despliegue.
- Los benchmarks son declarados por el autor y no están verificados (`verified: false`).
- El checkpoint se describe explícitamente como un experimento controlado de benchmark; no está orientado a usuarios finales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hooshaai/qwen-2.5-0.5b-bam-umoe-wikitext2
- Leaderboard Attention Zoo: https://huggingface.co/spaces/Hooshaai/Attention-Zoo-Leaderboard
- Dataset de métricas: https://huggingface.co/datasets/Hooshaai/neuralops-results
- Dataset WikiText-2: https://huggingface.co/datasets/Salesforce/wikitext
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementación del operador BAMUMoE: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/sparse/bam_umoe.py
- Licencia MIT (NeuralOps): https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
