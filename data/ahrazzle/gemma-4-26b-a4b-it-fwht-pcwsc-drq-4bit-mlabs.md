# ahrazzle/Gemma-4-26B-A4B-it-FWHT-PCWSC-DRQ-4bit-mlabs

## Resumen

SiliGemma-4-26B-A4B-FWHT-PCWSC-DRQ-4bit es una cuantización de precisión mixta (4 y 5 bits) del modelo multimodal de mezcla de expertos google/gemma-4-26B-A4B-it, publicada por el usuario ahrazzle. El modelo base tiene 26.000 millones de parámetros totales con unos 4.000 millones activos por token y procesa texto e imágenes; esta versión comprime los pesos de 48,07 GiB en BF16 a 14,5902 GiB residentes en VRAM (15,0461 GiB de pico durante decodificación autorregresiva de 64 tokens), lo que permite ejecutar el modelo completo en una única GPU de consumo de 16 GB.

La propuesta técnica combina tres innovaciones: una rotación ortogonal en línea mediante Fast Walsh-Hadamard Transform (FWHT) aplicada en FP32 sobre las activaciones, un blanqueado de pesos condicionado por las estadísticas de entrada (PC-WSC) y un refinamiento de cuantización con amortiguación (DRQ). Los routers MoE, las proyecciones densas MLP, los embeddings y las normas permanecen en BF16/FP32 sin cuantizar para evitar errores de enrutamiento, mientras que los expertos se almacenan a 4 bits y las proyecciones de atención y visión a 5 bits.

Es relevante porque demuestra que un modelo MoE multimodal de 26B puede caber en hardware de consumo con una degradación de calidad medida y acotada (perplejidad de 58,8972 frente a 57,9034 del original en WikiText-2, con 90,82 % de coincidencia top-1), y porque incluye kernels Triton fusionados que multiplican pesos empaquetados sin desempaquetarlos, alcanzando 8,23 tok/s en H200 frente a 3,34 tok/s del fallback en PyTorch.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE) multimodal texto-imagen; 30 capas MoE con 3.840 expertos y 90 proyecciones MLP densas paralelas |
| Parametros totales | 26B (14.159.440.894 según metadatos del Hub para los pesos empaquetados) |
| Parametros activos | Aproximadamente 4B por token |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4 bits (expertos MoE), 5 bits (atención y proyecciones de visión), 16 bits BF16/FP32 (routers, MLP densas, embeddings, normas); tamaños de grupo de 128; formatos FwhtAsymInt4Experts y FwhtAsymInt5Linear |
| Idiomas soportados | Inglés y multilingüe (según etiquetas del modelo) |
| Licencia | Apache 2.0 (Gemma 4 License) |
| Formato de pesos | safetensors con código personalizado (custom_code), requiere trust_remote_code=True |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE multimodal de Google con 30 capas de mezcla de expertos, 3.840 expertos en total y 90 proyecciones MLP densas paralelas. Esta versión cuantizada no reentrena el modelo: parte de los pesos oficiales (commit 4d7ae4984b7db7de8f8457170b3f1a419ee76d52) y aplica compresión post-entrenamiento con calibración en una sola pasada sobre 16 pasajes disjuntos de validación de WikiText-2 (min_chars=900).

La técnica de compresión tiene tres componentes. La rotación FWHT en línea (Kronecker-factored blockwise, con factorizaciones como 2816=[2048,512,256] y 704=[512,128,64]) dispersa los valores atípicos de cada peso entre muchas coordenadas para que 4 bits puedan representarlos; en lugar de rotar los pesos y redondearlos a BF16, se mantienen los pesos rotados y se rota cada activación en FP32 al vuelo, evitando el suelo de divergencia KL de 0,006018 y el 1,641 % de cambios de router que provocaba el enfoque anterior. El blanqueado PC-WSC (a_rel = 0,15) reescala cada matriz de pesos según las estadísticas de sus entradas antes del redondeo. El refinamiento DRQ (beta = 0,10, alpha = 0,30, 2 rondas) ajusta los valores redondeados con un objetivo mixto de error medio y peor caso, reduciendo el error de calibración un 3,87 % en expertos y un 4,18 % en atención y visión.

Los routers MoE (30 lineales), las MLP densas (90 lineales), los embeddings atados y las normas se mantienen en BF16/FP32 sin cuantizar porque un error pequeño ahí puede enviar un token al experto incorrecto. Los kernels Triton fusionados multiplican pesos de 4 y 5 bits contra activaciones sin desempaquetarlos, con un rendimiento 2,46 veces superior al PyTorch plano.

## Capacidades

- Generación de texto conversacional con instrucciones (modelo -it).
- Comprensión de imágenes y texto combinados (pipeline image-text-to-text).
- Razonamiento multimodal y respuesta a consultas visuales.
- Reconocimiento óptico de caracteres (OCR) de alta resolución: 12/12 tareas OCR igualando al modelo original de 16 bits.
- Multilingüe según las etiquetas del modelo (inglés y multilingüe declarados).
- Decodificación rápida mediante kernels Triton fusionados W4A16 y W5A16.
- No se dispone de información sobre soporte de tool calling, function calling, modo de razonamiento extendido ni capacidades de audio en la información proporcionada.

## Casos de uso

- Asistente multimodal local en estación de trabajo: ejecutar un modelo de 26B con visión en una GPU de 16 GB permite procesar imágenes y texto sin depender de la nube, útil para prototipos y entornos con requisitos de privacidad.
- OCR y extracción de documentos: el modelo mantiene 12/12 en tareas OCR de alta resolución respecto al original, por lo que sirve para digitalizar facturas, formularios o capturas de pantalla en local.
- Investigación sobre cuantización: el checkpoint incluye métricas reproducibles (perplejidad, KL, Jaccard de routers) y kernels Triton, lo que lo convierte en referencia para estudiar técnicas FWHT, PC-WSC y DRQ.
- Evaluación de modelos MoE en hardware de consumo: permite medir latencia y throughput de un MoE de 4B activos en GPUs de 16 GB antes de invertir en hardware de datacenter.
- Generación de descripciones de imágenes para catálogos: con 14,59 GiB residentes se puede desplegar en un servidor con una sola GPU consumer para etiquetado automático de productos.
- Desarrollo de aplicaciones conversacionales con imágenes: al cargarse con transformers y trust_remote_code=True, se integra en pipelines Python existentes para prototipado rápido de asistentes visuales.
- Benchmarking de kernels: los kernels Triton fusionados permiten comparar el rendimiento de multiplicaciones W4A16/W5A16 frente a fallbacks en PyTorch en entornos de investigación.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Perplejidad WikiText-2 (cuantizado) | 58,8972 |
| Perplejidad WikiText-2 (original 16 bits) | 57,9034 |
| Divergencia KL | 0,064847 |
| Coincidencia top-1 de tokens | 90,82 % |
| Reemplazo de router (mean top-8 Jaccard) | 0,03828 (0,9329) |
| Suite de 12 prompts exactos | 12/12 (igual que 16 bits) |
| Tareas OCR de alta resolución (12) | 12/12 (igual que 16 bits) |
| Velocidad de decodificación en H200 (Triton) | 8,23 tok/s |
| Velocidad de decodificación en H200 (PyTorch fallback) | 3,34 tok/s |
| Velocidad del original 16 bits en H200 | 8,76 tok/s (el cuantizado alcanza el 94,0 %) |
| VRAM residente | 14,5902 GiB |
| VRAM pico (decodificación de 64 tokens) | 15,0461 GiB |
| Reducción de memoria | 3,29x respecto a 48,07 GiB en BF16 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 14,5902 GiB residentes y 15,0461 GiB de pico durante decodificación autorregresiva de 64 tokens.
- GPU recomendadas: una GPU de consumo de 16 GB es el objetivo declarado; en H200 se midieron 8,23 tok/s con kernels Triton.
- Cabe en GPU de consumo: sí, en tarjetas de 16 GB (por ejemplo, RTX 4060 Ti 16 GB, RTX 4070 Ti Super 16 GB o RTX 4080 16 GB), siempre que el sistema operativo y el resto de procesos no consuman el margen restante.
- Opciones de despliegue: transformers con trust_remote_code=True y el kernel Triton incluido; no se mencionan soportes para vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: 8,23 tok/s en H200 con Triton frente a 3,34 tok/s con el fallback de PyTorch; el modelo original de 16 bits alcanza 8,76 tok/s en el mismo hardware.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SiliGemma-4-26B-A4B-FWHT-PCWSC-DRQ-4bit | 26B totales, ~4B activos | No disponible | Perplejidad WikiText-2 58,8972; 8,23 tok/s en H200 | Apache 2.0 (Gemma 4 License) | Hugging Face (49 descargas) |
| google/gemma-4-26B-A4B-it (original BF16) | 26B totales, ~4B activos | No disponible | Perplejidad WikiText-2 57,9034; 8,76 tok/s en H200; 48,07 GiB | Gemma 4 License | Hugging Face (modelo oficial de Google) |
| Otras cuantizaciones de Gemma 4 26B-A4B | 26B totales, ~4B activos | No disponible | No disponible | Apache 2.0 / Gemma 4 License | No disponible en la información proporcionada |

No se dispone de datos de benchmarks ni de especificaciones de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- La cuantización introduce una degradación medible: la perplejidad en WikiText-2 sube de 57,9034 a 58,8972 y solo el 90,82 % de los tokens coinciden con el original en top-1.
- El 0,03828 de reemplazo de router (Jaccard 0,9329) implica que algunos tokens pueden enrutarse a expertos distintos al original, con impacto potencial en tareas sensibles.
- Requiere trust_remote_code=True y kernels Triton personalizados; sin ellos se usa el fallback de PyTorch, con una caída de rendimiento de 8,23 a 3,34 tok/s.
- La licencia Apache 2.0 remite a la Gemma 4 License, que puede imponer restricciones adicionales de uso comercial; conviene revisar el enlace de licencia antes de desplegar en producción.
- El margen de VRAM en GPU de 16 GB es ajustado (15,0461 GiB de pico), por lo que procesos concurrentes o drivers pueden provocar errores de memoria.
- No se dispone de información sobre longitud de contexto máxima, sesgos conocidos ni comportamiento en idiomas distintos del inglés.
- El autor declara explícitamente que el modelo no es una referencia de razonamiento ni un modelo nuevo, sino una copia comprimida del original.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ahrazzle/Gemma-4-26B-A4B-it-FWHT-PCWSC-DRQ-4bit-mlabs
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
