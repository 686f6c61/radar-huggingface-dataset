# Hooshaai/qwen-2.5-0.5b-compressed-attention-wikitext2

## Resumen

`Hooshaai/qwen-2.5-0.5b-compressed-attention-wikitext2` es un checkpoint experimental derivado de `Qwen/Qwen2.5-0.5B` en el que se han sustituido 18 de las 24 capas de atencion del decoder por un operador de atencion comprimida basado en SVD (descomposicion en valores singulares truncada), seguido de un proceso de destilacion de conocimiento en dos etapas sobre WikiText-2. Lo publica el usuario Hooshaai dentro de su proyecto NeuralOps "Attention Surgery Zoo", un banco de pruebas controlado para comparar arquitecturas de atencion alternativas sobre modelos causales pequenos.

El modelo mantiene la arquitectura base Qwen2 (24 capas, dimension oculta 896, 14 cabezas de consulta y 2 de clave-valor, RoPE con theta 1.000.000) con 501,8 millones de parametros en total, pero aplica una topologia hibrida 3:1: 18 capas usan `compressed_attention` y 6 capas conservan la atencion GQA nativa de Qwen2 como anclas de recuperacion contextual. Su relevancia es fundamentalmente de investigacion: sirve para medir el coste real en perplejidad de sustituir atencion softmax cuadratica por una variante subcuadratica en un modelo de 0,5B, no como un modelo listo para produccion.

El resultado principal declarado por el autor es una perplejidad de 95,76 en el split de validacion de WikiText-2 tras la destilacion, frente a una linea base del profesor de 15,38. La licencia es MIT y los pesos se distribuyen en safetensors (FP16 completo, unos 957 MB) mas un adaptador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal Qwen2 con atencion hibrida: 18/24 capas con `compressed_attention` (SVD truncado) y 6/24 capas con GQA softmax nativa |
| Parametros totales | 501.827.200 (segun metadatos del Hub; la model card cita 494M para el base) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible de forma explicita en la model card (evaluado a longitud de secuencia 512; el base Qwen2.5-0.5B soporta hasta 32.768 tokens) |
| Tipos de cuantizacion | No disponible (los pesos se publican en FP16; no se declaran variantes cuantizadas) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT (enlace a LICENSE del repositorio NeuralOps) |
| Formato de pesos | safetensors: FP16 completo (957,20 MB) mas adaptador; tamano del repo 1,1 GB |
| Libreria | neuralops (no transformers estandar) |
| Modelo base | Qwen/Qwen2.5-0.5B |
| Dimensiones internas | D=896, 24 capas, H_q=14, H_kv=2, d_h=64, RoPE theta=1.000.000 |
| Topologia de cirugia | `hybrid_3_1`: capas transplantadas [0,1,2,4,5,6,8,9,10,12,13,14,16,17,18,20,21,22]; capas GQA nativas [3,7,11,15,19,23] |
| Dispatch de kernels | 3 niveles: CUDA / Triton / PyTorch |

## Arquitectura y entrenamiento

La arquitectura parte de `Qwen/Qwen2.5-0.5B` y sustituye el operador de atencion en 18 de las 24 capas del decoder por `CompressedAttentionLayer` (`compressed_attention` en el registro `ATTENTION_REGISTRY` de NeuralOps), una atencion multi-cabeza comprimida mediante SVD truncado con soporte causal, manejo de GQA y RoPE. Las 6 capas restantes (indices 3, 7, 11, 15, 19 y 23) conservan la atencion GQA softmax original como anclas de enrutamiento global y recuperacion. Cada capa transplantada hereda los tensores `q_proj`, `k_proj`, `v_proj` y `o_proj` preentrenados del profesor, con una unica proyeccion de salida y expansion de las cabezas KV de 2 a 14 para evitar el colapso de proyecciones no inicializadas.

El ajuste posterior es una destilacion de conocimiento de representaciones ocultas en dos etapas sobre WikiText-2 (`Salesforce/wikitext`, `wikitext-2-raw-v1`), entrenada con una arquitectura de cacheado offline de representaciones del profesor en una NVIDIA GeForce RTX 3090 de 24 GB. La etapa 1 (30% del presupuesto, 76 pasos) congela el backbone y entrena solo los modulos de atencion (`self_attn`) y las normalizaciones de capa, dejando embeddings, MLPs y `lm_head` congelados. La model card proporcionada se interrumpe antes de detallar la etapa 2, por lo que su configuracion exacta no esta disponible. Tras la cirugia, sin destilar, la perplejidad zero-shot era de 340.984,77; la destilacion la redujo a 95,76 (un 99,97% de reduccion relativa).

## Capacidades

- Generacion de texto causal en ingles, objetivo declarado (`text-generation`).
- Soporte de atencion autoregresiva causal con enmascaramiento, RoPE y GQA en las capas transplantadas.
- Capacidad conversacional declarada en los metadatos de pipeline (`conversational`), heredada del modelo base.
- Razonamiento, codigo y matematicas: capacidades genericas heredadas del base Qwen2.5-0.5B, aunque no evaluadas ni verificadas en este checkpoint.
- Tool calling / function calling: no declarado de forma especifica en la model card.
- Modo thinking y etiquetas think: no declarado en este checkpoint (la variante QwQ de Qwen no es esta).
- Vision y audio: no soportados.

## Casos de uso

- Investigacion comparativa de arquitecturas de atencion: usar la Leaderboard de Attention Zoo para confrontar el rendimiento de `compressed_attention` frente a atencion softmax estandar, atencion lineal u otras variantes sobre el mismo base y el mismo corpus.
- Validacion de metodologias de destilacion: el repositorio sirve para reproducir la receta de destilacion en dos etapas y el cacheado offline de representaciones del profesor con 0 MB de VRAM dedicada al profesor.
- Prototipado en entornos con recursos limitados: al pesar 957 MB en FP16 y cargarse en una RTX 3090, permite experimentos de cirugia de atencion y fine-tuning rapido en GPU de consumo.
- Punto de partida para modelos mayores: la metodologia `hybrid_3_1` con anclas GQA puede escalarse a modelos de 1B-7B; este checkpoint valida el procedimiento a escala 0,5B antes de aplicarlo a modelos mayores.
- Base para benchmarking de kernels CUDA/Triton: las capas `CompressedAttentionLayer` incluyen dispatch a CUDA, Triton y PyTorch, utiles para medir latencia comparativa de implementaciones.
- Evaluacion de degradacion por cirugia: el delta de perplejidad (de 340.984,77 a 95,76 frente a 15,38 del profesor) es un caso de estudio del coste de sustituir atencion en capas con cabezas de induccion criticas.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index de la model card (no verificados, `verified: false`):

| Metrica | Valor | Notas |
|---|---|---|
| Teacher baseline (`Qwen/Qwen2.5-0.5B`) | 15,38 | Perplejidad causal GQA softmax de referencia |
| Student PPL zero-shot (pre-destilacion) | 340.984,77 | Tras transplantar 18/24 capas |
| Student PPL destilado (post-KD) | 95,76 | Tras destilacion en 2 etapas |
| Delta absoluto de perplejidad | -340.889,02 | Mejora lograda por destilacion |
| Reduccion relativa de PPL | 99,97% | Recuperacion tras el pico post-cirugia |

Evaluacion realizada sobre WikiText-2 (`wikitext-2-raw-v1`, split `validation`) a longitud de secuencia 512, `batch_size=8`, `grad_accum=4`, en una NVIDIA GeForce RTX 3090 de 24 GB. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1 GB en FP16 (pesos de 957 MB) mas la cache KV; en la evaluacion se uso una RTX 3090 de 24 GB con secuencia 512 y batch efectivo de 32.
- GPU recomendadas: cualquier GPU de consumo con al menos 2 GB de VRAM libre para FP16 a contexto corto; para fine-tuning o destilacion se uso una NVIDIA GeForce RTX 3090 de 24 GB.
- Cabe en consumer GPU: si, incluida una RTX 3060 de 12 GB o una RTX 4060 de 8 GB a contexto moderado; una GTX 1650 de 4 GB podria no bastar en FP16 a contextos largos.
- Opciones de despliegue: la libreria nativa es `neuralops` (con dispatch CUDA/Triton/PyTorch). vLLM, llama.cpp, Ollama y TGI no tienen soporte nativo para `CompressedAttentionLayer`, por lo que no son opciones directas sin portar el operador; la model card no documenta ningun backend de inferencia adicional.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad WikiText-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Hooshaai/qwen-2.5-0.5b-compressed-attention-wikitext2` | 501,8M | No disponible (evaluado a 512) | 95,76 (destilado) | MIT | Hugging Face (322 descargas) |
| `Qwen/Qwen2.5-0.5B` (profesor) | 494M | 32.768 | 15,38 | Apache 2.0 | Hugging Face y ecosistema transformers/vLLM |
| Otras variantes de Attention Surgery Zoo | No disponible | No disponible | No disponible | MIT | Leaderboard de Hooshaai |

El checkpoint no es competitivo en perplejidad frente a su modelo base (95,76 frente a 15,38), lo que refleja el objetivo experimental de la publicacion y no una mejora de calidad. La comparativa con otras variantes del proyecto requiere consultar la Leaderboard enlazada por el autor.

## Limitaciones y advertencias

- Calidad muy inferior al modelo base: una perplejidad de 95,76 frente a 15,38 implica que no es apto para generacion en produccion con expectativas de calidad; es un artefacto de investigacion.
- No es compatible con el ecosistema `transformers`: requiere la libreria `neuralops` y su operador `CompressedAttentionLayer`, lo que complica el despliegue en vLLM, TGI, llama.cpp u Ollama.
- Solo ingles; no se declaran capacidades multilingues.
- La model card se trunca y no documenta la etapa 2 de la destilacion, por lo que la receta completa no es reproducible a partir de la informacion disponible.
- Riesgo de alucinacion elevado por el modelo base pequeno (0,5B) y agravado por la degradacion de perplejidad.
- Los datos de perplejidad estan marcados como `verified: false` en el model-index; no han sido validados de forma independiente.
- Licencia MIT del checkpoint, pero el modelo base Qwen2.5-0.5B sigue bajo Apache 2.0; verificar el cumplimiento de las condiciones de ambos en uso comercial.
- La topologia hibrida depende de los indices de capa exactos; modificar el checkpoint o fusionarlo con otros pesos puede romper la correspondencia de las capas ancla GQA.

## Enlaces

- Hugging Face: https://huggingface.co/Hooshaai/qwen-2.5-0.5b-compressed-attention-wikitext2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementacion de CompressedAttentionLayer: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/svd/compressed_attention.py
- Licencia MIT: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Leaderboard Attention Zoo: https://huggingface.co/spaces/Hooshaai/Attention-Zoo-Leaderboard
- Metrica cruda: https://huggingface.co/datasets/Hooshaai/neuralops-results
- Dataset WikiText-2: https://huggingface.co/datasets/Salesforce/wikitext
