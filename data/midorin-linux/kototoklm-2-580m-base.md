# midorin-Linux/KototokLM-2-580M-Base

## Resumen

KototokLM-2-580M-Base es un modelo de lenguaje de 582,7 millones de parámetros entrenado desde cero por el desarrollador independiente midorin-Linux, orientado principalmente al japonés y con capacidad secundaria en inglés, chino y código. Emplea una arquitectura compatible con Qwen3 (`Qwen3ForCausalLM`), lo que permite cargarlo directamente con `transformers` sin código personalizado, y utiliza el tokenizador `kototok_global_264k` con un vocabulario de 267.818 entradas optimizado para japonés.

El modelo es un modelo base: no ha pasado por ajuste de instrucciones (instruction tuning) ni por alineación con RLHF o DPO, por lo que su función es la de completar texto y servir como punto de partida para fine-tuning posterior. Se entrenó con aproximadamente 10.010 millones de tokens procedentes de datasets públicos de japonés, inglés, código, matemáticas y chino, en un único epoch sobre una GPU NVIDIA RTX PRO 6000 Blackwell de 96 GB durante unas 47 horas.

Su relevancia radica en dos factores: por un lado, demuestra que es posible entrenar un modelo de casi 600 millones de parámetros con arquitectura moderna (RMSNorm, SwiGLU, RoPE, QK-Norm) y un tokenizador específico para japonés en hardware de gama profesional con un presupuesto de cómputo modesto; por otro, sirve como referencia reproducible, ya que el autor publica tanto el dataset de preentrenamiento como el código de entrenamiento derivado de nanoGPT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3 compatible (`Qwen3ForCausalLM`): transformer decoder-only, 24 capas, 16 cabezas de atención, head_dim 64, dimensión oculta 1024, sin GQA |
| Parametros totales | 582.668.288 (582,7M); 274,3M en embeddings de vocabulario (compartidos con la capa de salida) y 308,3M en el resto |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16; no se documentan cuantizaciones GGUF/AWQ/GPTQ oficiales) |
| Idiomas soportados | japonés (principal), inglés, chino |
| Licencia | MIT |
| Formato de pesos | safetensors (BF16) |
| Vocabulario | 267.818 entradas (`kototok_global_264k` + `<|endoftext|>`, ID 267817) |
| Componentes | RoPE (theta = 10.000), RMSNorm pre-norm, QK-Norm, SwiGLU (dimensión intermedia 2.816), sin biases |
| Tamaño del repositorio | 1,2 GB |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer decoder-only compatible con la familia Qwen3. Cada bloque usa RMSNorm en configuración pre-norm, atención multi-cabeza con QK-Norm y RoPE con theta 10.000, y una MLP SwiGLU con dimensión intermedia de 2.816. No emplea GQA (las 16 cabezas de atención operan sobre la dimensión completa de 1024). El autor convirtió los pesos de su implementación propia (basada en nanoGPT) al formato Qwen3 únicamente renombrando parámetros, y verificó que los logits en FP32 coinciden antes y después de la conversión.

El preentrenamiento consumió 10,01 mil millones de tokens en un solo epoch, distribuidos en 12 configuraciones de datos: japonés educativo (2,50B), japonés de alta calidad de FineWeb2-HQ (1,70B), inglés educativo (1,40B), DCLM baseline (1,40B), código de Swallow-Code v2 (0,85B) y OpenCoder (0,35B), matemáticas de Swallow-Math v2 (0,50B) y FineMath-4plus (0,30B), y chino de FineWeb2-HQ (0,30B). Los últimos 0,70B tokens corresponden a una fase de decaimiento con datos de mayor calidad (Wikipedia, subconjuntos educativos con umbrales de score más altos, código y matemáticas). El entrenamiento usó AdamW (beta1 0,9, beta2 0,95, weight decay 0,1), learning rate máximo 1,5e-3 con schedule WSD (warmup de 1.000 pasos, fase constante y decaimiento lineal en los últimos 1.336 pasos), z-loss con coeficiente 1e-4 y gradient clipping de 1,0. Se ejecutó en BF16 con pesos, gradientes y estados del optimizador en FP32, con un batch de 524.288 tokens por paso (2.048 tokens × 256 secuencias) durante 19.099 pasos, alcanzando unos 59.000 tokens por segundo y un MFU aproximado del 45 % en una RTX PRO 6000 Blackwell.

## Capacidades

- Generación de texto en japonés, inglés y chino, con especial énfasis en japonés por la composición del corpus y el tokenizador.
- Modelo base sin ajuste de instrucciones: no responde de forma fiable a instrucciones conversacionales ni sigue formatos de chat; su uso natural es la continuación de texto y el fine-tuning.
- Capacidad de modelado de código (Python y otros lenguajes presentes en Swallow-Code v2 y OpenCoder) en modo de completado.
- Capacidad de razonamiento matemático básico, entrenado con Swallow-Math v2 y FineMath-4plus.
- Sin soporte de tool calling ni function calling (no es un modelo instruido ni alineado para ello).
- Sin capacidades de agente ni razonamiento multi-paso orquestado.
- Sin visión, audio ni otras modalidades.
- Sin modo de razonamiento extendido (no hay etiquetas think ni thinking mode).
- Contexto limitado a 2.048 tokens, suficiente para completados cortos pero no para documentos largos.

## Casos de uso

- Fine-tuning para tareas japonesas específicas: al ser un modelo base pequeño con licencia MIT, se puede ajustar con SFT o LoRA para clasificación de texto, extracción de entidades o generación de resúmenes en japonés con presupuestos de cómputo reducidos.
- Completado de texto japonés en producción: con 582,7M de parámetros y pesos BF16 de 1,2 GB, puede servirse en una GPU de consumo para autocompletado de formularios, sugerencias de escritura o generación de descripciones cortas.
- Generación de código asistida en entornos con recursos limitados: el modelo ha visto 1,2B tokens de código y puede emplearse como base para autocompletado de líneas o bloques en editores, previo fine-tuning sobre el lenguaje objetivo.
- Investigación y docencia sobre entrenamiento de LLM: el autor publica dataset, código y curvas de entrenamiento, lo que permite reproducir el pipeline completo (tokenización, schedule WSD, decaimiento con datos de calidad) como caso de estudio.
- Experimentación con tokenizadores específicos para japonés: permite comparar el impacto de `kototok_global_264k` frente a tokenizadores multilingües genéricos en tareas de modelado del japonés.
- Base para modelos de dominio vertical en japonés (legal, médico, atención al cliente) mediante continued pretraining sobre corpus especializados, dado el bajo coste de reentrenamiento y la licencia permisiva.
- Prototipado rápido de pipelines de generación en CPU o GPU modesta mediante conversión a GGUF y llama.cpp, aunque no se publican cuantizaciones oficiales.

## Benchmarks y rendimiento

El autor reporta evaluación sobre JCommonsenseQA en estilo de complementación 0-shot (se elige la opción con menor pérdida), un protocolo distinto al de llm-jp-eval, por lo que los valores no son directamente comparables con los publicados en otras suites.

| Modelo | Parámetros | JCommonsenseQA acc_norm | JCommonsenseQA acc_sum |
|---|---|---|---|
| sarashina2.2-0.5b | 793M | 0,735 | 0,721 |
| japanese-gpt2-medium | 336M | 0,594 | 0,610 |
| **KototokLM-2-580M-Base** | **583M** | **0,591** | **0,626** |
| japanese-gpt2-small | 110M | 0,535 | 0,561 |
| llm-jp-3-980m | 990M | 0,515 | 0,677 |
| KototokLM-300M-Base | 292M | 0,464 | 0,506 |
| llm-jp-3-440m | 447M | 0,446 | 0,614 |
| japanese-gpt2-xsmall | 37M | 0,437 | 0,453 |

Además, el autor reporta una pérdida de validación de 2,536 nats/token sobre un conjunto mixto de japonés web, Wikipedia japonesa, inglés web, código y matemáticas (163.840 tokens). La evolución durante el entrenamiento muestra una caída pronunciada de la pérdida en la fase de decaimiento (de 2,833 en el paso 17.500 a 2,536 en el paso 19.098). No se han publicado resultados de MMLU, HumanEval, GSM8K ni otras suites estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 1,2 GB de pesos más caché KV y activaciones; en la práctica, menos de 2 GB para contextos de 2.048 tokens con batch pequeño.
- VRAM estimada en FP32: unos 2,4 GB de pesos.
- Cabe holgadamente en cualquier GPU de consumo: RTX 3060 12 GB, RTX 4060 Ti 8 GB, RTX 4090, así como en GPUs de 4 GB o incluso en CPU.
- GPU profesionales: A100, H100, L40S o RTX PRO 6000 son sobredimensionadas para inferencia; el modelo se entrenó en una RTX PRO 6000 Blackwell 96 GB durante 47 horas.
- Opciones de despliegue: `transformers` (verificado con las versiones 4.57 y 5.27), text-generation-inference (etiqueta `text-generation-inference` en el repo) y endpoints compatibles. No se publican conversiones oficiales a GGUF, por lo que llama.cpp u Ollama requerirían conversión manual.
- Latencia y throughput: no disponibles. Como referencia, el entrenamiento alcanzó unos 59.000 tokens por segundo con MFU del 45 % en una RTX PRO 6000; la inferencia en GPUs de consumo debería ser de varios cientos a miles de tokens por segundo con batch pequeño, aunque no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | JCommonsenseQA acc_norm | Disponibilidad |
|---|---|---|---|---|---|---|
| **KototokLM-2-580M-Base** | 583M | 2.048 | ja, en, zh | MIT | 0,591 | Hugging Face |
| sarashina2.2-0.5b | 793M | no disponible | ja | no disponible | 0,735 | Hugging Face |
| llm-jp-3-440m | 447M | no disponible | ja, en | no disponible | 0,446 | Hugging Face |
| llm-jp-3-980m | 990M | no disponible | ja, en | no disponible | 0,515 | Hugging Face |
| japanese-gpt2-medium | 336M | 1.024 (típico GPT-2) | ja | no disponible | 0,594 | Hugging Face |

La comparación con sarashina2.2-0.5b y llm-jp-3 debe tomarse con cautela: el protocolo de evaluación del autor (complementación 0-shot) difiere del usado por llm-jp-eval, por lo que los números no son directamente equiparables. En términos de licencia, KototokLM-2-580M-Base destaca por ser MIT explícita, lo que facilita uso comercial sin restricciones adicionales conocidas.

## Limitaciones y advertencias

- Modelo base sin instruction tuning: no sigue instrucciones, no mantiene conversaciones y puede producir continuaciones incoherentes si se le presenta un formato de chat.
- Riesgo elevado de alucinación en tareas factuales, especialmente fuera de los dominios del corpus de entrenamiento; no debe usarse como fuente de verdad sin verificación.
- Contexto limitado a 2.048 tokens, insuficiente para documentos largos, resúmenes extensos o conversaciones multi-turno.
- Cobertura multilingüe desigual: el japonés domina el corpus (más de 4B tokens), mientras que el chino solo aporta 0,30B tokens y el inglés se reparte entre fuentes educativas y DCLM; el rendimiento en idiomas distintos del japonés será previsiblemente inferior.
- Sesgos potenciales heredados de los datasets de origen (FineWeb2, FineWeb-Edu, DCLM, Swallow): sesgos de género, culturales y de representación propios de corpus web filtrados automáticamente.
- Sin evaluación de seguridad ni alineación: no se han aplicado técnicas de RLHF, DPO ni filtros de contenido, por lo que puede generar texto tóxico, sesgado o inapropiado.
- Licencia MIT permite uso comercial, modificación y redistribución, pero conviene revisar las licencias de los datasets de origen (algunos, como Swallow-Code v2, se filtraron por licencia permisiva, pero otros como FineWeb2 o DCLM tienen sus propias condiciones).
- Modelo de nicho con 0 descargas y 0 likes en el momento de la consulta: no hay validación independiente de la comunidad, ni cuantizaciones oficiales, ni soporte documentado más allá de la model card.
- El repositorio ocupa 1,2 GB, coherente con pesos BF16 de 582,7M de parámetros; el tamaño del vocabulario (267.818 entradas) incrementa el peso de los embeddings y puede penalizar el rendimiento en tareas de generación corta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/midorin-Linux/KototokLM-2-580M-Base
- Dataset de preentrenamiento: https://huggingface.co/datasets/midorin-Linux/kototoklm-pretrain-10B
- Código de entrenamiento: https://github.com/midorin-Linux/KototokLM-2-580M
- Tokenizador kototok: https://github.com/sahenjp/kototok
- Base del código (nanoGPT): https://github.com/karpathy/build-nanogpt
- Modelo anterior: https://huggingface.co/midorin-Linux/KototokLM-300M-Base
- Dataset ja_edu: https://huggingface.co/datasets/hotchpotch/fineweb-2-edu-japanese
- Dataset FineWeb2-HQ: https://huggingface.co/datasets/epfml/FineWeb2-HQ
- Dataset fineweb-edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset DCLM: https://huggingface.co/datasets/mlfoundations/dclm-baseline-1.0-parquet
- Dataset Swallow-Code v2: https://huggingface.co/datasets/tokyotech-llm/swallow-code-v2
- Dataset OpenCoder annealing: https://huggingface.co/datasets/OpenCoder-LLM/opc-annealing-corpus
- Dataset Swallow-Math v2: https://huggingface.co/datasets/tokyotech-llm/swallow-math-v2
- Dataset FineMath: https://huggingface.co/datasets/HuggingFaceTB/finemath
- Dataset Wikipedia: https://huggingface.co/datasets/wikimedia/wikipedia
