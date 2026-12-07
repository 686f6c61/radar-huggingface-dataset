# dihazkawsar/Ember-1-Preview-GGUF

## Resumen

Ember 1 Preview GGUF es la versión cuantizada del modelo Ember-1-Preview, un modelo de lenguaje de tipo Mixture-of-Experts (MoE) desarrollado desde cero por dihazkawsar. Con aproximadamente 504 millones de parámetros totales, se presenta como una implementación a pequeña escala de la arquitectura DeepSeek-V4.1-Flash, incorporando innovaciones como atención dispersa comprimida (CSA2), memoria condicional de n-gramas (Engram) y un esquema MoE de 63+1 expertos con 4 activos. El modelo es exclusivamente de texto y está entrenado en inglés sobre 1.000 millones de tokens de datasets abiertos como FineWeb-Edu, OpenCoder, CodeParrot, FineMath y Cosmopedia-v2.

El repositorio GGUF ofrece cuantizaciones que van desde 1,5 bits (IQ1_S, 164,9 MiB) hasta BF16 (967,8 MiB), todas compatibles con la arquitectura oficial `deepseek41` de llama.cpp y verificadas en inferencia real sobre CPU con velocidades de entre 50 y 71 tokens por segundo. Esto lo convierte en un modelo especialmente orientado a entornos de recursos limitados, inferencia en CPU, edge computing y experimentación con arquitecturas MoE comprimidas.

La relevancia de esta ficha radica en que Ember 1 Preview representa un caso poco habitual: un modelo MoE con atención comprimida y memoria de n-gramas a escala de 500 millones de parámetros, publicado bajo licencia MIT y con cuantizaciones extremas funcionales. Es útil tanto para investigadores que quieran estudiar estas técnicas en un modelo pequeño como para desarrolladores que necesiten un generador de texto ligero en hardware modesto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con Causal Encoder–Decoder, CSA2 (Compressed Sparse Attention 2), 4-Stream Single-Pass mHC y Engram N-Gram Conditional Memory; arquitectura llama.cpp `deepseek41` |
| Parametros totales | 504.075.292 (~504M) |
| Parametros activos | 4 de 64 expertos (63+1 MoE, 4 activos); cifra exacta de parámetros activos no disponible |
| Longitud de contexto | 2.048 tokens en entrenamiento (Stage 1 Preview); diseñado para 1.048.576 tokens (1M) en Stage 2, no disponible en esta versión |
| Tipos de cuantizacion | BF16, Q8_0, Q6_K, MXFP4_MOE, Q4_K_M, Q3_K_M, Q2_K, IQ2_XXS, IQ1_M, IQ1_S; imatrix para tiers de 1/2/3 bits |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | GGUF (safetensors disponibles en el modelo base `dihazkawsar/Ember-1-Preview`) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de tipo DeepSeek-V4.1-Flash a escala reducida: 12 capas, dimensión de 512, 8 cabezas de atención con `head_dim=64` y `rope_head_dim=32`. Incorpora Compressed Sparse Attention 2 (CSA2) con compresión de KV de 2× y un indexador top-256, un esquema de atención multi-cabeza con Sinkhorn de un solo paso y 4 flujos (mHC), y una capa MoE de 63+1 expertos de la que se activan 4. Además, incluye Engram, una memoria condicional de n-gramas aplicada en las capas 1 y 4 con un vocabulario comprimido de 99.092 entradas, y cuantización FP4 nativa para la caché KV mediante QAT.

El preentrenamiento se realizó sobre 1.000 millones de tokens abiertos con la siguiente composición: FineWeb-Edu (45%), OpenCoder (15%), CodeParrot (10%), FineMath-4+ (15%) y Cosmopedia-v2 (15%). Se ejecutaron 3.815 pasos en 3,53 horas sobre una única GPU H100 de 80 GB, alcanzando una pérdida de validación de 3,0033 y una perplejidad de 21,34. No se menciona en la información disponible el uso de RLHF, DPO ni ajuste por instrucciones; el modelo parece ser un preentrenamiento base. Las cuantizaciones de 1, 2 y 3 bits se generaron con una matriz de importancia (imatrix) calibrada con validación, lo que ayuda a preservar el recuerdo factual en compresiones extremas.

## Capacidades

- Generación de texto en inglés: completado de secuencias, continuación de contexto y generación libre.
- Razonamiento básico y respuesta a preguntas factuales, limitado por el tamaño del modelo y la ventana de contexto de 2.048 tokens.
- Generación de código: el corpus de entrenamiento incluye OpenCoder y CodeParrot, por lo que puede producir fragmentos de código sencillos.
- Matemáticas elementales: FineMath-4+ forma parte del entrenamiento, lo que aporta cierta capacidad en operaciones y problemas básicos.
- Capacidades multilingües: únicamente inglés; no se declaran otros idiomas.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades especiales: memoria condicional de n-gramas (Engram) para recuerdo factual, atención comprimida CSA2 y caché KV en FP4 nativo; no se mencionan visión, audio ni modo de pensamiento explícito.
- Inferencia en CPU y edge: cuantizaciones desde 1,5 bits que permiten ejecución en hardware muy limitado.

## Casos de uso

- Generación de texto ligera en CPU: con cuantizaciones Q4_K_M (313,8 MiB) o Q3_K_M (259,6 MiB), el modelo puede ejecutarse en portátiles sin GPU a velocidades de 50–65 tok/s, adecuado para autocompletado y borradores.
- Prototipado rápido de aplicaciones de texto: al cargarse con Ollama en un solo comando (`ollama run hf.co/dihazkawsar/Ember-1-Preview-GGUF:Q4_K_M`), sirve para validar pipelines de generación antes de migrar a modelos mayores.
- Experimentación con arquitecturas MoE comprimidas: investigadores pueden estudiar el comportamiento de CSA2, Engram y mHC en un modelo de 504M parámetros sin necesidad de clústeres GPU.
- Asistentes de texto en dispositivos edge: la cuantización IQ1_S (164,9 MiB) y su velocidad de ~71 tok/s en CPU lo hacen viable en entornos con memoria y cómputo restringidos, como Raspberry Pi o mini-PC.
- Generación de fragmentos de código sencillos: gracias a la inclusión de OpenCoder y CodeParrot en el entrenamiento, puede emplearse para sugerencias de código en editores ligeros, siempre con revisión humana.
- Enseñanza y demostraciones de cuantización: el repositorio incluye todos los tiers (1,5 a 16 bits) y la imatrix, lo que permite comparar calidad y rendimiento entre cuantizaciones en un mismo modelo.
- Servicio de API compatible con OpenAI: mediante `llama-server` se puede exponer el modelo en el puerto 8080 con una interfaz compatible, útil para pruebas de integración en aplicaciones existentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Los únicos datos de rendimiento reportados son de inferencia y de validación:

| Metrica | Valor |
|---|---|
| Perplejidad de validación (BF16) | 21,34 |
| Pérdida de validación | 3,0033 |
| Velocidad en CPU (rango general) | 50–71 tok/s |
| Velocidad en CPU (Q3_K_M) | ~65 tok/s |
| Velocidad en CPU (IQ1_S) | ~71 tok/s |
| Pasos de entrenamiento | 3.815 |
| Tiempo de entrenamiento | 3,53 h en 1× H100 80GB |

## Requisitos de hardware

- VRAM estimada para inferencia: desde ~165 MiB (IQ1_S) hasta ~968 MiB (BF16); las cuantizaciones de 4 bits rondan los 314–367 MiB.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM para BF16; H100 o A100 no son necesarias, el modelo está pensado para hardware modesto.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`), Ollama, Unsloth Studio, LM Studio; se requiere una build reciente de llama.cpp con soporte para la arquitectura `deepseek41`.
- Latencia y throughput estimados: 50–71 tok/s en CPU según cuantización; no se dispone de datos de throughput en GPU.
- Almacenamiento: el repositorio completo ocupa 3,8 GB, aunque cada archivo individual es de tamaño reducido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Ember-1-Preview-GGUF | ~504M (MoE, 4 activos) | 2.048 (entrenado) | MIT | Hugging Face, GGUF | Arquitectura DeepSeek-V4.1-Flash a escala pequeña, cuantizaciones desde 1,5 bits |
| SmolLM2-360M | ~360M | 8.192 | Apache 2.0 | Hugging Face | Modelo denso, sin MoE; contexto mayor |
| Qwen2.5-0.5B | ~494M | 32.768 | Apache 2.0 | Hugging Face | Modelo denso multilingüe, contexto mucho mayor |
| DeepSeek-V4.1-Flash | no disponible | no disponible | no disponible | no disponible | Modelo de referencia en el que se inspira la arquitectura; escala muy superior |

La comparación con modelos densos de tamaño similar muestra que Ember 1 Preview ofrece una ventana de contexto mucho más reducida (2.048 tokens) y solo inglés, pero incorpora técnicas MoE y de memoria de n-gramas poco habituales en esta escala, además de cuantizaciones extremas funcionales.

## Limitaciones y advertencias

- Ventana de contexto muy limitada: 2.048 tokens en esta versión Preview, insuficiente para conversaciones largas o documentos extensos; el diseño para 1M de tokens corresponde a una Stage 2 no disponible.
- Solo inglés: no se declaran capacidades multilingües; el rendimiento en castellano u otros idiomas será deficiente.
- Modelo base de preentrenamiento: no se menciona ajuste por instrucciones (RLHF/DPO), por lo que puede no seguir instrucciones de forma fiable y requerir prompting de completado.
- Riesgo de alucinación: con 504M parámetros y 1.000 millones de tokens de entrenamiento, la precisión factual es limitada; la memoria Engram ayuda al recuerdo de n-gramas pero no garantiza veracidad.
- Sesgos: los datasets de entrenamiento (FineWeb-Edu, OpenCoder, etc.) pueden contener sesgos de género, culturales y de dominio; no se documentan evaluaciones de sesgo.
- Licencia MIT: permite uso comercial y modificación, pero el autor no ofrece garantías; conviene revisar la model card del modelo base para condiciones adicionales.
- Requiere una build reciente de llama.cpp con soporte `deepseek41`; versiones antiguas no cargarán el modelo.
- Las cuantizaciones de 1,5 y 1,75 bits son experimentales y pueden degradar la coherencia; se recomienda Q4_K_M o superior para producción.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, lo que indica escasa validación comunitaria.

## Enlaces

- Repositorio GGUF: https://huggingface.co/dihazkawsar/Ember-1-Preview-GGUF
- Modelo base: https://huggingface.co/dihazkawsar/Ember-1-Preview
- llama.cpp (repositorio oficial): https://github.com/ggml-org/llama.cpp
- Datasets de entrenamiento: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu, https://huggingface.co/datasets/OpenCoder-LLM/opc-fineweb-code-corpus, https://huggingface.co/datasets/codeparrot/codeparrot-clean, https://huggingface.co/datasets/HuggingFaceTB/finemath, https://huggingface.co/datasets/HuggingFaceTB/smollm-corpus
- Modelfile para Ollama: incluido en el repositorio (./Modelfile)
