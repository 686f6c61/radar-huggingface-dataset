# ahrazzle/SiliGemma-4-26B-A4B-FWHT-PCWSC-DRQ-4bit

## Resumen

SiliGemma-4-26B-A4B-FWHT-PCWSC-DRQ-4bit es un checkpoint cuantizado del modelo multimodal google/gemma-4-26B-A4B-it, desarrollado por el usuario ahrazzle dentro de la serie SiliGemma. Se trata de una compresión bit-packed que reduce el modelo original de 48,07 GiB en BF16 a 14,5902 GiB de VRAM residente (15,0461 GiB en pico durante decodificación autorregresiva de 64 tokens), permitiendo ejecutar un modelo MoE de visión-lenguaje de 26B parámetros totales y 4B activos en una única GPU de consumo de 16 GB.

La innovación técnica principal es la aplicación de una transformada de Walsh-Hadamard rápida factorizada por Kronecker (Online-FWHT) en FP32 directamente sobre las activaciones, combinada con blanqueamiento en espacio de pesos precondicionado (PC-WSC, con a_rel = 0,15) y cuantización refinada por amortiguamiento (DRQ, con beta = 0,10, alfa = 0,30 y 2 rondas). Este enfoque evita doblar la rotación ortogonal de vuelta a BF16 antes de cuantizar, lo que en ablaciones previas introducía un suelo de divergencia KL de 0,006018 y alteraba el 1,641% de las selecciones del router MoE.

El modelo conserva en BF16/FP32 sin cuantizar todos los componentes estructuralmente sensibles: los 30 routers MoE, las 90 proyecciones MLP densas paralelas, los embeddings atados y las normas. La licencia es Apache 2.0, lo que facilita su uso comercial, aunque hereda las condiciones del modelo base Gemma 4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (visión-lenguaje), 128 expertos por capa, 30 capas |
| Parametros totales | 14.159.440.894 (según metadatos del Hub); el modelo base declara 26B totales |
| Parametros activos | 4B (A4B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit en expertos MoE (W4A16), 5-bit en atención y proyecciones de visión (W5A16), BF16/FP32 en routers, MLP densas, embeddings y normas |
| Idiomas soportados | inglés y multilingüe |
| Licencia | Apache 2.0 (con license_link a la licencia de Gemma 4) |
| Formato de pesos | safetensors (4 shards), con código custom (trust_remote_code) |
| Grupo de cuantización | 128 |
| Tamaño del repo | 15,7 GB |
| VRAM residente | 14,5902 GiB (pico 15,0461 GiB en decode de 64 tokens) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE multimodal con 30 capas y 128 expertos por capa (3.840 expertos en total), con enrutamiento disperso que activa aproximadamente 4B parámetros por token. La arquitectura combina atención de texto, proyecciones de visión y capas MoE con MLP densas paralelas. El checkpoint cuantizado mantiene los 30 routers MoE y las 90 proyecciones MLP densas en BF16 nativo, así como los embeddings atados (embed_tokens/lm_head con max_diff = 0,0) y las normas en BF16/FP32.

La cuantización emplea tres técnicas combinadas. Online-FWHT aplica una transformada de Walsh-Hadamard factorizada por Kronecker (con descomposiciones 2816=[2048,512,256] y 704=[512,128,64]) en FP32 sobre las activaciones, evitando el problema de swamping de mantisa BF16 de 7 bits cuando los canales outlier de Gemma-4 se distribuyen entre coordenadas. PC-WSC realiza blanqueamiento en espacio de pesos con a_rel = 0,15. DRQ refina la cuantización con beta = 0,10, alfa = 0,30 y 2 rondas, reduciendo el objetivo de curvatura surrogate un 3,87% (MSE de calibración medio -2,91%) en expertos y un 4,18% (MSE -4,23%) en atención y visión. La calibración se ejecutó en un único forward pass sobre 16 pasajes disjuntos de WikiText-2 validation (min_chars=900, SHA-256 6f5a04fa721d1344...) y 16 imágenes sintéticas de estadística natural sin solapamiento con el split test ni con las 12 tareas de OCR/gráficos/tablas de alta resolución.

Los kernels de inferencia son GEMV fusionados en Triton: W4A16 para expertos y W5A16 para atención y visión. Los pesos se almacenan como uint8 con nibbles/octetos empaquetados, escalas fp16, ceros uint8 y signos int8. La verificación se realizó en un subproceso Python fresco tras liberar el modelo de construcción (32,0 MiB residuales) y recargar los 4 shards desde disco.

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno (pipeline image-text-to-text).
- Procesamiento multimodal de imagen y texto: OCR, gráficos, tablas y tareas de alta resolución.
- Razonamiento matemático y generación de código (heredado del modelo base instruct).
- Capacidades multilingües (etiqueta multilingual, aunque la model card solo declara inglés explícitamente).
- Soporte de tool calling y function calling: no confirmado en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la información disponible.
- Modo thinking: no disponible en la información proporcionada.
- Extracción de características (feature-extraction) según los tags del Hub.

## Casos de uso

- Despliegue de un modelo multimodal de 26B en una única GPU de 16 GB: el checkpoint cabe en VRAM residente (14,59 GiB), lo que permite ejecutar visión-lenguaje de gama alta en hardware de consumo como RTX 4080/4090 de 16 GB o superiores.
- Procesamiento de documentos con OCR y tablas: las 12 tareas de OCR/gráficos/tablas de alta resolución usadas en la evaluación indican idoneidad para extracción de información estructurada de imágenes, con las proyecciones de visión en 5-bit para preservar calidad.
- Asistentes conversacionales con contexto de imagen: el pipeline image-text-to-text y las capacidades multilingües permiten atención al cliente que recibe capturas o documentos y responde en varios idiomas.
- Investigación en cuantización extrema: la combinación Online-FWHT + PC-WSC + DRQ con kernels Triton W4A16/W5A16 sirve como referencia reproducible para estudiar el impacto de rotaciones en FP32 sobre modelos MoE con canales outlier.
- Prototipado en estaciones de trabajo con una sola GPU: al reducir de 48 GiB a 14,6 GiB, permite iterar sobre tareas de visión-lenguaje sin infraestructura multi-GPU.
- Evaluación comparativa de técnicas de cuantización: la model card documenta ablaciones con métricas de divergencia KL y flipping de router, útil para replicar experimentos en entornos académicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card incluye métricas internas de calibración (reducción del 3,87% en curvatura surrogate para expertos y 4,18% para atención/visión, con MSE de calibración de -2,91% y -4,23% respectivamente) y referencias a una suite de ablación previa (Moissanite-Labs/siliquant), pero la tabla comparativa de benchmarks quedó truncada en la información proporcionada. No se inventan cifras de MMLU, HumanEval, GSM8K ni similares.

## Requisitos de hardware

- VRAM estimada: 14,5902 GiB residentes; 15,0461 GiB en pico durante decodificación de 64 tokens.
- GPU recomendadas: cualquier GPU con al menos 16 GB de VRAM. Cabe en RTX 4080 (16 GB), RTX 4090 (24 GB), RTX 5080/5090, A100 (40/80 GB) y H100 (80 GB).
- Cabe en GPU de consumo: sí, en modelos de 16 GB o más; no cabe en GPUs de 8 o 12 GB.
- Opciones de despliegue: transformers con trust_remote_code=True y kernels Triton personalizados (W4A16/W5A16). No se confirma compatibilidad con vLLM, llama.cpp, Ollama o TGI en la información disponible; el formato bit-packed uint8 con escalas fp16 y código custom probablemente requiere el runtime específico del autor.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Cuantizacion | VRAM | Licencia |
|---|---|---|---|---|---|---|
| SiliGemma-4-26B-A4B-FWHT-PCWSC-DRQ-4bit | 26B (14,16B en metadatos) | 4B | no disponible | 4-bit/5-bit + BF16 selectivo | 14,59 GiB | Apache 2.0 |
| google/gemma-4-26B-A4B-it (base) | 26B | 4B | no disponible | BF16 | 48,07 GiB | Gemma 4 license |
| ahrazzle/siligemma4-31b-v2 | 31B denso | 31B | no disponible | cuantizado v2 | no disponible | Apache 2.0 |
| ahrazzle/SiliGemma-4-E4B-E8Y-PCWSC-C2-4.5bpw | 4B edge | 4B | no disponible | 4,5 bpw E8 lattice | no disponible | Apache 2.0 |

La comparativa con alternativas de otros autores de la misma categoría (MoE multimodal de ~26B con 4B activos) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Alucinación: riesgo inherente al modelo base; la cuantización a 4-bit en expertos y 5-bit en atención puede ampliar la degradación en tareas de razonamiento largo.
- Sesgos: no documentados en la información disponible; se heredan los del modelo base Gemma 4.
- Idiomas: la model card declara inglés y multilingüe, pero no se especifica la lista completa de idiomas soportados ni la calidad por idioma.
- Licencia: Apache 2.0 en el checkpoint, pero el license_link apunta a la licencia de Gemma 4, que puede imponer restricciones adicionales de uso comercial sobre el modelo base; conviene revisar ambas.
- Dependencia de código custom: requiere trust_remote_code=True y kernels Triton específicos; no es un checkpoint estándar de transformers y puede no funcionar en runtimes genéricos (vLLM, llama.cpp).
- Componentes sensibles sin cuantizar: routers, MLP densas, embeddings y normas en BF16/FP32, por lo que el ahorro de VRAM depende de mantener esos tensores en el dispositivo.
- Contexto: la longitud de contexto no está especificada; no se puede garantizar comportamiento en ventanas largas.
- Madurez: 0 descargas y 0 likes en el Hub, creado el 2026-12-14; sin validación externa de la comunidad.
- Verificación: las métricas de la model card son internas del autor (divergencia KL, flipping de router, MSE de calibración) y no benchmarks estándar independientes.

## Enlaces

- Hugging Face: https://huggingface.co/ahrazzle/SiliGemma-4-26B-A4B-FWHT-PCWSC-DRQ-4bit
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Serie SiliGemma: https://huggingface.co/ahrazzle
- SiliGemma-4-E4B-E8Y-PCWSC-C2-4.5bpw: https://huggingface.co/ahrazzle/SiliGemma-4-E4B-E8Y-PCWSC-C2-4.5bpw
- SiliGemma-4-E2B-FormB-Native: https://huggingface.co/ahrazzle/SiliGemma-4-E2B-FormB-Native
- SiliGemma-4-E2B-FormA: https://huggingface.co/ahrazzle/SiliGemma-4-E2B-FormA
- siligemma4-31b-v2: https://huggingface.co/ahrazzle/siligemma4-31b-v2
- gemma-4-31b-it-orthtriad-lora: https://huggingface.co/ahrazzle/gemma-4-31b-it-orthtriad-lora
- Gemma-3-27B-it-Siliquant-hA16BG128-b560s16-4.5bpw: https://huggingface.co/ahrazzle/Gemma-3-27B-it-Siliquant-hA16BG128-b560s16-4.5bpw
- SiliGemma-3.0: https://huggingface.co/ahrazzle/SiliGemma-3.0
- SiliGemma-2.0: https://huggingface.co/ahrazzle/SiliGemma-2.0
- SiliGemma-1.0: https://huggingface.co/ahrazzle/SiliGemma-1.0
