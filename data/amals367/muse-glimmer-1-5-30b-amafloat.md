# AmaLS367/Muse-Glimmer-1.5-30B-AmaFloat

## Resumen

Muse-Glimmer-1.5-30B-AmaFloat es una redistribución del checkpoint base Muse-Glimmer-1.5-30B (propiedad de meta-models) en un formato propietario denominado AmaFloat, publicado por el usuario AmaLS367. No es un fine-tuning ni una cuantización: los pesos son bit a bit idénticos a los BF16 originales, pero se almacenan con compresión sin pérdida basada en codificación Huffman del byte alto de cada valor BF16, lo que reduce el repositorio de 59,553 GB a 40,126 GB (un 67,4 % del tamaño original).

El objetivo del proyecto es permitir ejecutar el modelo completo sin cuantizar en una GPU de 48 GB (L40S, RTX 6000 Ada, A6000), donde el BF16 estándar no cabe: las matrices del decodificador de texto ocupan 36.343 MiB en VRAM frente a los 53.126 MiB del checkpoint original. El proyecto incluye un runtime propio en Rust con un megakernel CUDA persistente que implementa el decodificador completo (52 capas: 39 con RoPE de ventana deslizante y 13 globales sin RoPE, atención con GQA 32/2, sandwich norms y logits con softcap).

La relevancia es fundamentalmente de infraestructura: demuestra que es posible reducir el coste de memoria de un modelo de 30B en BF16 sin pérdida alguna de precisión, a cambio de un ecosistema de ejecución restringido (no compatible con `transformers`, vLLM ni llama.cpp).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con 52 capas (39 sliding-window RoPE + 13 global NoPE), gated attention con GQA 32/2, sandwich norms, embeddings normalizados, softcapped logits (softcap 20) |
| Parametros totales | 30B (según el nombre del modelo base; no se detalla el desglose exacto) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 32.768 tokens (flag `--ctx 32768` en el servidor); KV cache de 4.096 tokens usada en los benchmarks |
| Tipos de cuantizacion | No es cuantización: compresión sin pérdida de BF16 (formato `.amaf`, Huffman sobre el byte alto + byte bajo crudo). Opciones `--hz` (pesos comprimidos en VRAM) y `--kvz` (KV cache comprimida sin pérdida) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.amaf` (formato propietario AmaFloat, 12 shards, 40,126 GB); requiere el runtime AmaFloat, no compatible con `transformers` |

## Arquitectura y entrenamiento

El modelo base Muse-Glimmer-1.5-30B es un transformer decoder-only de 52 capas con una mezcla de capas de atención: 39 capas con RoPE y ventana deslizante, y 13 capas globales sin RoPE (NoPE). Usa gated attention con Grouped-Query Attention de ratio 32/2, sandwich norms (normalización antes y después de cada subcapa), embeddings normalizados y logits con softcap de 20. El checkpoint AmaFloat no modifica esta arquitectura: el megakernel CUDA reproduce exactamente el cómputo de `modeling_muse_glimmer` de `transformers`, incluyendo el mismo orden de evaluación FMA que el kernel BF16 estándar.

La innovación técnica del proyecto es la compresión de pesos: en redes entrenadas, el byte alto de un valor BF16 (signo, exponente y bit superior de mantisa) tiene una entropía de aproximadamente 2,6 bits y está fuertemente sesgado, mientras que el byte bajo es casi uniforme. AmaFloat codifica el byte alto con un código canónico de Huffman con longitud limitada y almacena el byte bajo sin comprimir, decodificando en registros dentro del GEMV. No requiere datos de calibración ni introduce error de cuantización. La herramienta `amafloat verify` decodifica los 12 shards a los bytes originales (59,6 GB en 9,9 s). No se dispone de información sobre el dataset de entrenamiento del modelo base, el número de tokens ni si se aplicó RLHF o DPO.

## Capacidades

- Generación de texto conversacional y de uso general (pipeline `text-generation`).
- Razonamiento con modo de esfuerzo configurable: el runtime soporta `--chat` con el template del modelo y un nivel de esfuerzo de razonamiento `xhigh`, con etiquetas think privadas antes de la respuesta final.
- Capacidad de explicación de conceptos científicos: en la model card se muestra una respuesta correcta sobre dispersión de Rayleigh para explicar por qué el cielo es azul.
- Ejecución de la arquitectura completa del decodificador en un único kernel CUDA persistente (megakernel), lo que reduce la sobrecarga de lanzamiento de kernels.
- Servidor compatible con la API de OpenAI (`amafloat-serve`), lo que permite conectarlo a clientes como Open WebUI, SillyTavern o Unsloth Studio.
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio ni multilingüismo. No disponible.

## Casos de uso

- Inferencia de precisión completa en GPU de 48 GB: el caso principal del proyecto. Un equipo con L40S, RTX 6000 Ada o A6000 puede ejecutar el modelo de 30B en BF16 sin cuantizar, algo imposible con el checkpoint estándar, manteniendo logits bit a bit idénticos y una perplexidad de 4,8882 en WikiText-2.
- Servicio de chat local con API compatible con OpenAI: mediante `amafloat-serve --ctx 32768` se expone un endpoint que clientes como Open WebUI o SillyTavern pueden consumir, útil para despliegues on-premise donde no se quiere depender de servicios en la nube.
- Evaluación reproducible de modelos: al conservar los pesos exactos y verificar la decodificación byte a byte, el formato sirve para archivar y distribuir checkpoints con un 32,6 % menos de almacenamiento sin perder fidelidad, útil en pipelines de evaluación comparativa.
- Investigación sobre compresión de pesos en inferencia: el código y los benchmarks permiten estudiar el compromiso entre ahorro de memoria y coste de decodificación Huffman en distintos anchos de banda de HBM (en la A100 el modo `--hz` es un 4 % más lento que BF16; en la L40S es la única forma de que el modelo quepa).
- Despliegue en estaciones de trabajo con una sola GPU: para prototipado de aplicaciones de razonamiento con prompts largos (hasta 32K tokens) sin infraestructura multi-GPU.
- Integración en entornos con restricciones de memoria: el flag `--kvz` reduce la KV cache de 208,0 MiB a 175,5 MiB a 4.096 tokens, útil cuando el margen de VRAM es ajustado.

## Benchmarks y rendimiento

Datos publicados en la model card (Modal, NVIDIA A100-SXM4 80 GB y L40S 48 GB, driver 620.70, CUDA 12.8, decodificación batch 1, greedy, prompt por defecto, 400 tokens, 3 rondas intercaladas):

| GPU | Pesos → kernel | VRAM | Decode (tok/s) | PPL (WikiText-2) | Logits vs BF16 |
|---|---|---|---|---|---|
| A100 80 GB | safetensors → BF16 | 54.747 MiB | 25,82 | 4,8861 | — |
| A100 80 GB | `.amaf` → BF16 | 54.747 MiB | 25,82 | — | idénticos |
| A100 80 GB | safetensors → `--hz` | 38.683 MiB | 24,69 | — | idénticos |
| A100 80 GB | `.amaf` → `--hz` | 38.683 MiB | 24,70 | 4,8861 | idénticos |
| A100 80 GB | `.amaf` → `--hz --kvz` | 38.683 MiB | 22,53 (1 ronda) | — | idénticos |
| L40S 48 GB | `.amaf` → `--hz` | 38.551 MiB | 17,59 | 4,8882 | — |
| L40S 48 GB | safetensors → BF16 | no cabe | — | — | — |

La VRAM indicada es la memoria en uso tras la ejecución, incluyendo el contexto CUDA y una KV cache de 4.096 tokens. La PPL se mide sobre WikiText-2 test (`wiki.test.raw`), 1.023 tokens. La diferencia entre 4,8861 y 4,8882 se atribuye al cambio en el orden de suma entre GPUs. La verificación frente a `transformers` (5.28.0.dev0, BF16, A100) da una perplejidad de 4,8935 frente a 4,8861 (0,1 % de NLL) y logits en la última posición con una diferencia media de 0,02 y máxima de 0,19. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 38.683 MiB en A100 con `--hz`; 38.551 MiB en L40S 48 GB con `--hz`. En BF16 estándar, 54.747 MiB (solo cabe en GPU de 80 GB).
- GPU recomendadas: NVIDIA A100-SXM4 80 GB (25,82 tok/s en BF16, 24,70 tok/s con `--hz`) y L40S 48 GB (17,59 tok/s con `--hz`). El proyecto menciona también RTX 6000 Ada y A6000 como tarjetas de 48 GB donde el modelo cabe.
- GPU de consumo: no hay datos publicados para RTX 4090 (24 GB) ni tarjetas similares; con ~38,5 GB de VRAM necesaria, no cabe en una GPU de consumo de 24 GB.
- Requisito de CUDA: sm_75 o superior.
- Opciones de despliegue: exclusivamente el runtime AmaFloat (`amafloat-run` para CLI y `amafloat-serve` para servidor compatible con OpenAI), compilado con Cargo/Rust. No es compatible con vLLM, llama.cpp, Ollama, TGI ni `transformers` (aunque `amafloat verify` permite restaurar el checkpoint original byte a byte para usar en otros runtimes).
- Latencia y throughput: 17,59 tok/s en L40S 48 GB y 24,70 tok/s en A100 80 GB con `--hz`; 22,53 tok/s en A100 con `--hz --kvz` (una ronda). En la A100 el modo `--hz` es aproximadamente un 4 % más lento que BF16 porque el ancho de banda de 2 TB/s hace que decodificar Huffman cueste más que los bytes ahorrados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B (original, BF16) | 30B | No disponible | safetensors, `transformers` | Apache 2.0 (según este repo) | Requiere GPU de 80 GB |
| Muse-Glimmer-1.5-30B-AmaFloat | 30B | Hasta 32.768 tokens | `.amaf`, runtime AmaFloat | Apache 2.0 | Cabe en GPU de 48 GB, sin pérdida |
| Alternativas de 30B cuantizadas (p. ej. GGUF Q4/Q8) | 30B | Variable | GGUF, llama.cpp | Variable | No disponible en la información proporcionada |

La comparación directa más relevante es con el checkpoint BF16 original: mismos pesos y mismos logits, pero 40,126 GB en disco frente a 59,553 GB y 36.343 MiB de matrices en VRAM frente a 53.126 MiB. Frente a cuantizaciones de 4 u 8 bits, AmaFloat no sacrifica precisión, pero exige un runtime específico. No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- El formato `.amaf` es propietario y no lo carga `transformers`; cualquier uso requiere compilar el runtime AmaFloat desde el repositorio de GitHub.
- No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, lo que limita la integración en infraestructuras existentes.
- El modelo base es propiedad de meta-models; la licencia Apache 2.0 declarada en este repositorio debe verificarse contra la licencia del checkpoint original antes de uso comercial.
- No se documentan idiomas soportados, sesgos conocidos ni tasas de alucinación.
- El rendimiento en A100 con `--hz` es ligeramente inferior al BF16 (24,70 frente a 25,82 tok/s); la ganancia es de memoria, no de velocidad.
- La VRAM de ~38,5 GB impide ejecutar el modelo en GPUs de consumo de 24 GB.
- El proyecto tiene 104 descargas y 0 likes en Hugging Face; es un proyecto reciente (creado el 19 de diciembre de 2026) sin adopción significativa ni validación externa.
- El servidor `amafloat-serve` se ha probado con clientes de terceros, pero no hay datos publicados de estabilidad en producción ni de concurrencia.
- La longitud de contexto máxima real (32.768 tokens) no está verificada con benchmarks de calidad en contextos largos.

## Enlaces

- Hugging Face: https://huggingface.co/AmaLS367/Muse-Glimmer-1.5-30B-AmaFloat
- Repositorio GitHub del proyecto: https://github.com/AmaLS367/AmaFloat
- Benchmarks comparativos de modelos: https://github.com/AmaLS367/AmaFloat/blob/master/docs/model-benchmarks.md
- Modelo base: meta-models/Muse-Glimmer-1.5-30B (no se proporciona URL directa en la información disponible)
