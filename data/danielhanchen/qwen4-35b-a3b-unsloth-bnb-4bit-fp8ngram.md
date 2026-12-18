# danielhanchen/Qwen4-35B-A3B-unsloth-bnb-4bit-fp8ngram

## Resumen

Qwen4-35B-A3B-unsloth-bnb-4bit-fp8ngram es una version pre-cuantizada del modelo Qwen4-35B-A3B (arquitectura MoE, 35B parametros totales y 3B activos segun el nombre del checkpoint), preparada por el usuario danielhanchen para su uso directo con Unsloth mediante `FastLanguageModel.from_pretrained(..., load_in_4bit=True)`. El objetivo es evitar la cuantizacion en tiempo de carga: el checkpoint ya trae los pesos de los expertos en formato bitsandbytes NF4 y permite cargarlo directamente en GPUs de gama baja, incluidas T4 de 16 GB, con tecnicas de offload a RAM del host.

La particularidad de esta variante es que solo cuantiza los expertos enrutados (routed experts) de las 40 capas del decoder, mientras que la tabla n-gram del modulo Engram/PLE se conserva en FP8 (F8_E4M3 con escalas por tensor) tomada del checkpoint FP8 oficial de Qwen. El resto de componentes (atencion completa, indexador QSA, Gated DeltaNet, experto compartido, router, normas, hyper-connections, proyecciones PLE, embeddings, lm_head, torre de vision y capa MTP) permanece en bf16 byte a byte respecto al modelo original.

El resultado es un checkpoint de 45,4 GB que reduce el tamano del modelo bf16 original (113,7 GB) en mas de un 60 %, con una degradacion de perplexidad muy contenida frente al modelo bf16 (PPL 8,5710 frente a 8,5368 en wikitext-2) y una concordancia top-1 del 89,04 %. Es relevante porque demuestra que es viable ajustar por LoRA un MoE de 35B en hardware de consumo o en instancias gratuitas de Kaggle/Colab con T4, algo que con la cuantizacion por defecto de Unsloth (que tambien cuantiza atencion, Gated DeltaNet y experto compartido) empeora la fidelidad de forma notable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Qwen4 MoE) con atencion completa, indexador QSA, Gated DeltaNet, hyper-connections y capa MTP; 40 capas de decoder |
| Parametros totales | 35B (segun el nombre del checkpoint; recuento de parametros sin verificar) |
| Parametros activos | 3B (segun el nombre del checkpoint) |
| Longitud de contexto | no disponible (el ejemplo de uso emplea `max_seq_length = 2048`) |
| Tipos de cuantizacion | Expertos enrutados: bitsandbytes NF4, blocksize 64, double quant; tabla n-gram Engram/PLE: FP8 (F8_E4M3 con `weight_scale` por tensor); resto en bf16 |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria `transformers`, pipeline `image-text-to-text`) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE con 40 capas de decoder. Ademas de la atencion completa, incorpora un indexador QSA, capas Gated DeltaNet (mecanismo de estado lineal), hyper-connections, un experto compartido junto a los expertos enrutados, y un modulo Engram/PLE con una tabla n-gram de embeddings. Tambien incluye una torre de vision, lo que lo habilita para tareas image-text-to-text, y una capa MTP (multi-token prediction).

Esta variante no re-entrena el modelo: es una cuantizacion post-entrenamiento. Los expertos enrutados (`mlp.experts.gate_up_proj` y `mlp.experts.down_proj`) se almacenan como stacks `Params4bit` en NF4 con blocksize 64 y double quant, con codigos bit-identicos a los que produce la cuantizacion on-the-fly de Unsloth. La tabla n-gram se copia verbatim del checkpoint FP8 oficial de Qwen. El resto de pesos se mantiene en bf16 sin cambios. En GPUs float16 (como la T4), Unsloth des-cuantiza los expertos a float16 en tiempo de ejecucion; la activacion maxima medida es 406, muy por debajo del limite de float16.

No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens, ni sobre si el modelo base uso RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento (modelo base de tipo Qwen4 MoE).
- Capacidades multimodales image-text-to-text (torre de vision incluida en el checkpoint).
- Soporte de ajuste fino por LoRA, incluido LoRA sobre los stacks de expertos enrutados (`gate_proj`, `up_proj`, `down_proj`), aunque en GPUs de 16 GB se recomienda limitarlo a `q_proj`, `k_proj`, `v_proj`, `o_proj`.
- Carga directa con Unsloth sin cuantizacion en tiempo de carga (`load_in_4bit=True`).
- Offload automatico de capas del decoder a RAM del host (`offload_layers="auto"`) para GPUs pequenas.
- Capacidades de tool calling, agentes, multi-step reasoning y multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Ajuste fino por LoRA de un MoE de 35B en GPUs de consumo: el checkpoint permite cargar el modelo en una T4 de 16 GB con offload de capas a RAM del host y entrenar adaptadores LoRA sobre atencion y expertos, algo inviable con el modelo bf16 de 113,7 GB.
- Experimentacion en notebooks gratuitos (Kaggle 2x T4, Colab T4 high-RAM): el build de 45,4 GB cabe en el limite de escritura en disco de Kaggle (~50 GB), mientras que el build con tabla bf16 (65,9 GB) no cabe. Util para prototipado rapido de tecnicas de cuantizacion y LoRA.
- Evaluacion de fidelidad de cuantizacion: el checkpoint sirve como referencia para medir KLD y concordancia top-1 frente al modelo bf16 en wikitext-2, con datos publicados en la model card.
- Investigacion sobre arquitecturas MoE hibridas: permite estudiar el comportamiento de Gated DeltaNet, QSA y hyper-connections en un modelo de 35B con solo 3B parametros activos, en hardware limitado.
- Desarrollo de pipelines multimodales de bajo presupuesto: al incluir la torre de vision y el pipeline image-text-to-text, se pueden probar tareas de descripcion de imagenes o VQA en GPUs pequenas antes de escalar a hardware mayor.
- Formacion y docencia: el checkpoint y las metricas publicadas (PPL, KLD, perdidas de LoRA) permiten ilustrar el impacto de cuantizar solo expertos frente a cuantizar toda la red, con cifras reproducibles.

## Benchmarks y rendimiento

Resultados publicados en la model card (wikitext-2 test, 64 x 1024 tokens, KLD de distribuciones next-token frente a bf16):

| Modelo | Tamano | PPL | KLD mean | KLD p99 | Concordancia top-1 |
|---|---|---|---|---|---|
| Fuente bf16 | 113,7 GB | 8,5368 | - | - | - |
| Solo expertos NF4, tabla n-gram bf16 | 65,9 GB | 8,5764 | 0,0777 | 0,875 | 88,95 % |
| Solo expertos NF4, tabla n-gram FP8 (este checkpoint) | 45,4 GB | 8,5710 | 0,0777 | 0,849 | 89,04 % |
| `load_in_4bit` on-the-fly por defecto de Unsloth | - | 8,7840 | 0,1467 | 1,432 | 84,33 % |

Con computo en float16 (como en T4): PPL 8,582 con la tabla FP8 y 8,584 con la tabla bf16. En un ajuste LoRA de 10 pasos (atencion + experto compartido + expertos enrutados, misma semilla y datos), la perdida final es 1,300 en este checkpoint, 1,278 en el modelo bf16 y 1,363 con la carga 4-bit on-the-fly por defecto.

Resultados en T4 (fp16, 10 pasos LoRA sobre q/k/v/o y generacion):

| Entorno | Modelo | Colocacion | VRAM pico | RAM del host | s/paso tras warm-up | Perdidas frente a bf16 |
|---|---|---|---|---|---|---|
| Kaggle 2x T4 (31 GB RAM) | Build tabla FP8 | 2 GPUs, 4 de 40 capas en RAM | 12,3 / 13,3 GiB | 19,0 GiB pico | 8,5 a 9,9 | dentro de 0,03 por paso |
| Colab T4 high-RAM (51 GB RAM) | Build tabla bf16 | 1 GPU, 25 de 40 capas en RAM | 12,6 GiB | 35,5 GiB pico | 9,1 a 10,5 | dentro de 0,034 por paso |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 12,3 a 13,3 GiB pico en configuracion de 2x T4 con 4 capas en RAM; 12,6 GiB en una T4 con 25 capas en RAM. En un despliegue sin offload, el checkpoint de 45,4 GB no cabe en GPUs de consumo.
- GPUs recomendadas: T4 (16 GB) como minimo viable con `offload_layers="auto"`; para inferencia sin offload se necesita hardware con al menos ~46 GB de VRAM (A100 80 GB, H100, o reparto multi-GPU).
- Cabe en GPU de consumo: si, en T4 de 16 GB con offload a RAM del host; en GPUs de 16 GB no hay espacio para LoRA sobre los stacks de expertos.
- Opciones de despliegue: Unsloth (`FastLanguageModel.from_pretrained` con `load_in_4bit=True` y `offload_layers="auto"`, Unsloth 2026.12.9 o superior). `transformers` + `bitsandbytes` estandar no puede cargar los stacks de expertos 4-bit (error de shape mismatch). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 8,5 a 9,9 s/paso tras warm-up en Kaggle 2x T4; 9,1 a 10,5 s/paso en Colab T4 high-RAM. No hay datos de throughput de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | PPL wikitext-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (FP8 n-gram table) | 35B totales / 3B activos | no disponible | 8,5710 | no disponible | Hugging Face, 45,4 GB |
| `danielhanchen/Qwen4-35B-A3B-unsloth-bnb-4bit-bf16ngram` | 35B / 3B | no disponible | 8,5764 | no disponible | Hugging Face, 65,9 GB |
| `unsloth/Qwen4-35B-A3B` (bf16) | 35B / 3B | no disponible | 8,5368 | no disponible | Hugging Face, 113,7 GB |
| Carga 4-bit on-the-fly por defecto de Unsloth | 35B / 3B | no disponible | 8,7840 | no disponible | Generada en tiempo de carga |

## Limitaciones y advertencias

- Build de pruebas ("Testing build") segun la model card; no apto para produccion sin validacion previa.
- `transformers` + `bitsandbytes` estandar no carga los stacks de expertos 4-bit; es obligatorio usar Unsloth.
- En GPUs de 16 GB no hay espacio para LoRA sobre los stacks de expertos; hay que limitar `target_modules` a `q_proj`, `k_proj`, `v_proj`, `o_proj`.
- El limite de escritura en disco de Kaggle (~50 GB) impide descargar el build con tabla bf16 (65,9 GB); solo cabe el de 45,4 GB.
- Riesgo de alucinacion, sesgos conocidos y limitaciones de idioma: no disponibles en la informacion proporcionada.
- Licencia no disponible: no se puede confirmar el uso comercial.
- La cuantizacion NF4 de los expertos introduce degradacion medible (KLD mean 0,0777, concordancia top-1 89,04 % frente a bf16); en tareas sensibles a la precision conviene validar frente al modelo bf16.
- El recuento de parametros (35B/3B) procede del nombre del checkpoint y no esta verificado.

## Enlaces

- Hugging Face: https://huggingface.co/danielhanchen/Qwen4-35B-A3B-unsloth-bnb-4bit-fp8ngram
- Modelo base: https://huggingface.co/unsloth/Qwen4-35B-A3B
- Variante con tabla n-gram bf16: https://huggingface.co/danielhanchen/Qwen4-35B-A3B-unsloth-bnb-4bit-bf16ngram
- Variante sin sufijo (referenciada en el ejemplo de uso): https://huggingface.co/danielhanchen/Qwen4-35B-A3B-unsloth-bnb-4bit
- Repositorio Unsloth: no disponible en la informacion proporcionada
- Paper, blog o demo: no disponibles en la informacion proporcionada
