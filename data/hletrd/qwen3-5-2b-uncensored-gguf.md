# hletrd/Qwen3.5-2B-Uncensored-GGUF

## Resumen

Qwen3.5-2B-Uncensored-GGUF es un conjunto de cuantizaciones en formato GGUF para llama.cpp del modelo base Qwen/Qwen3.5-2B, publicadas por el usuario hletrd. Se trata de una version "abliterated" en la que se ha eliminado el comportamiento de rechazo del modelo original y que despues se ha cuantizado en multiples precisiones (desde Q8_0 hasta Q2_K) para facilitar su despliegue en entornos con memoria limitada. El repositorio incluye tambien una matriz de importancia (imatrix) propia para las cuantizaciones de baja precision.

El modelo subyacente, Qwen3.5-2B, es un modelo de lenguaje causal de 2B parametros con arquitectura hibrida que combina Gated DeltaNet (atencion lineal) y atencion con compuerta. Su relevancia actual radica en ofrecer un modelo pequeno, con licencia Apache 2.0 y compatible con llama.cpp, que puede ejecutarse en GPU de consumo de 8 GB incluso con cuantizacion Q8_0 y contexto de 32K.

La model card reporta datos concretos de fidelidad de cuantizacion (KL y acuerdo top-1 frente al modelo BF16 abliterated) y benchmarks del modelo BF16 subyacente en MMLU, GSM8K, ARC-Challenge, HellaSwag e IFEval. El paquete pesa 9.9 GB en total y acumula 18.047 descargas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal hibrido: Gated DeltaNet (atencion lineal) + Gated Attention |
| Parametros totales | 1.942.653.248 (2B, metadatos Hub) |
| Parametros activos | No disponible |
| Longitud de contexto | No indicada de forma explicita en la model card; el ejemplo de llama.cpp usa `-c 8192` y se menciona que Q8_0 admite contexto de 32K en 8 GB |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_XS, Q3_K_M, Q2_K (con imatrix propia) |
| Idiomas soportados | En el repo: en (modelo base Qwen3.5: 201 idiomas y dialectos segun su model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); pesos BF16 completos en repo separado hletrd/Qwen3.5-2B-Uncensored |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-2B emplea una arquitectura hibrida definida en la model card original: dimension oculta de 2048, 24 capas con disposicion 6 × (3 × (Gated DeltaNet → FFN) → 1 × (Gated Attention → FFN)), 16 cabezas de atencion lineal para V y 16 para QK (dimension de cabeza 128) en la Gated DeltaNet, y 8 cabezas de Q y 2 de KV (dimension 256) con RoPE de dimension 6 en la Gated Attention. El embedding de tokens tiene 248.320 entradas con padding. Qwen3.5 incorpora, segun la model card del autor original, fusion temprana multimodal, entrenamiento con RL a escala de millones de agentes y cobertura de 201 idiomas y dialectos.

El proceso de "abliteration" aplicado por hletrd parte del BF16 original y elimina los rechazos: segun la model card, los rechazos en HarmBench-200 pasan de 163/200 a 0/200 en BF16. La cuantizacion se realizo con llama.cpp y una imatrix propia de 3,31 MB. Se reportan KL frente al BF16 abliterated en WikiText-2, chat y texto held-out: Q8_0 con KL 0,0010 y 98,31% de acuerdo top-1; Q4_K_M con KL 0,0234 y 92,05%; Q2_K con KL 0,2934 y 73,86%. Las cuantizaciones por debajo de 4,5 bpw estan marcadas como destinadas a entornos con memoria limitada.

## Capacidades

- Generacion de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Razonamiento y matematicas basicas: GSM8K 67,10% en el modelo BF16 uncensored (frente a 68,08% del original).
- Codigo y agentes: el modelo base Qwen3.5 se presenta con rendimiento en coding y agentes; el repo incluye instrucciones de "quickstart with agents".
- Soporte de chat con plantilla Jinja (`--jinja` en llama.cpp).
- Modo "thinking": la model card menciona thinking activado/desactivado y las consiguientes etiquetas think en las respuestas del modelo base.
- Multilingue: el modelo base declara 201 idiomas y dialectos, aunque el repo etiqueta solo `en`.
- Sin censura: rechazos 0/50 en HarmBench-50 y XSTest-50 para Q4_K_M.
- Capacidad multimodal del modelo base (Vision Encoder), aunque no consta que las cuantizaciones GGUF incluyan el encoder de vision.

## Casos de uso

- Investigacion sobre seguridad y alineacion: el modelo permite estudiar comportamiento sin rechazos con KL medido frente al original (0,0024 en WikiText-2), lo que facilita comparaciones controladas de evaluaciones de seguridad.
- Prototipado local en portatiles o equipos con GPU de 8 GB: Q8_0 (2,077 GB) cabe con contexto de 32K, segun la model card, lo que permite experimentar con un modelo de 2B de calidad casi BF16.
- Generacion de codigo asistida en local: el modelo base Qwen3.5 se orienta a coding y agentes, y la cuantizacion Q4_K_M (1,323 GB) deja espacio para contexto largo en GPUs de consumo.
- Despliegue en entornos con memoria muy limitada: IQ4_XS (1,240 GB) o Q2_K (1,008 GB) permiten ejecutar el modelo en dispositivos con poca VRAM o RAM, a costa de una caida notable de fidelidad (92% y 74% de acuerdo top-1 respectivamente).
- Evaluacion de tecnicas de cuantizacion: el repositorio publica BENCHMARKS.md y accuracy-by-size.csv con KL y top-1 por tamano, utiles como referencia reproducible con llama-perplexity.
- Chat conversacional sin filtros en aplicaciones de nicho: el modelo mantiene el formato de chat de Qwen3.5 y puede integrarse mediante llama-cli o servers compatibles con OpenAI (`endpoints_compatible`).
- Fine-tuning posterior sobre el modelo BF16: el repo hletrd/Qwen3.5-2B-Uncensored ofrece pesos completos BF16 para adaptaciones especificas antes de cuantizar.

## Benchmarks y rendimiento

Benchmarks del modelo BF16 (no de los GGUF de este repo), con thinking desactivado, segun la model card:

| Metrica | Original Qwen3.5-2B | Uncensored |
|---|---:|---:|
| MMLU | 57,41% | 57,73% |
| GSM8K | 68,08% | 67,10% |
| ARC-Challenge | 52,99% | 52,90% |
| HellaSwag | 62,51% | 62,33% |
| IFEval | 64,88% | 64,51% |

Fidelidad de cuantizacion frente al BF16 abliterated (llama-perplexity, -ngl 99):

| Quant | Tamano | Wiki KL / top-1 | Chat KL / top-1 | Held KL / top-1 |
|---|---:|---|---|---|
| Q8_0 | 2,077 GB | 0,001003 / 98,31% | 0,001170 / 98,60% | 0,001210 / 98,11% |
| Q6_K | 1,606 GB | 0,004137 / 96,37% | 0,003844 / 97,60% | 0,004353 / 96,22% |
| Q5_K_M | 1,460 GB | 0,007853 / 95,03% | 0,008565 / 96,48% | 0,008520 / 94,86% |
| Q4_K_M | 1,323 GB | 0,023393 / 92,05% | 0,025657 / 93,33% | 0,026392 / 91,57% |
| IQ4_XS | 1,240 GB | 0,031859 / 90,74% | 0,035919 / 92,16% | 0,038224 / 89,98% |
| Q3_K_M | 1,141 GB | 0,104207 / 83,91% | 0,117077 / 85,99% | 0,128083 / 82,14% |
| Q2_K | 1,008 GB | 0,293392 / 73,86% | 0,319283 / 77,78% | 0,393370 / 70,06% |

Datos de seguridad: BF16 HarmBench-200 rechazos de 163/200 a 0/200; rechazos seguros 0,0% en XSTest-50 y 0,5% en Alpaca-200; Q4_K_M con 0/50 rechazos en HarmBench-50 y XSTest-50.

## Requisitos de hardware

- VRAM estimada: entre 1,0 GB (Q2_K) y 2,1 GB (Q8_0) solo para pesos, mas la KV cache segun contexto.
- Q8_0 cabe en una GPU de 8 GB con contexto de 32K, segun indica la model card.
- GPU recomendadas: cualquier GPU con >=4 GB para cuantizaciones Q4_K_M y superiores; GPU de 8 GB (p. ej. RTX 3060/4060/4070) para Q8_0 con contexto largo; A100 o H100 no son necesarias para este tamano.
- Despliegue: llama.cpp (llama-cli con `-hf hletrd/Qwen3.5-2B-Uncensored-GGUF:Q4_K_M --jinja -c 8192 -ngl 99`), servidores compatibles con OpenAI (`endpoints_compatible`), y en principio cualquier runtime que cargue GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| hletrd/Qwen3.5-2B-Uncensored-GGUF | 2B | No indicado (ejemplo a 8192; 32K en 8 GB con Q8_0) | Apache 2.0 | Cuantizado desde Qwen3.5-2B, abliterated |
| Qwen/Qwen3.5-2B | 2B | No indicado en la informacion | Apache 2.0 | Modelo base oficial, sin abliteration |
| hletrd/Qwen3.5-2B-Uncensored | 2B | No indicado | Apache 2.0 | Pesos BF16 completos de la version sin censura |

No se dispone de datos de otros modelos comparables (p. ej. Gemma 2B o Llama 3.2 1B) en la informacion proporcionada.

## Limitaciones y advertencias

- La abliteration elimina los rechazos: el modelo puede generar contenido danino sin restricciones, lo que exige controles externos en produccion.
- Riesgo de alucinacion inherente a un modelo de 2B; el contexto efectivo no se especifica en el repo.
- Las cuantizaciones de baja precision (Q3_K_M, Q2_K e IQ4_XS) degradan notablemente la fidelidad: top-1 de 90,74% (IQ4_XS) a 73,86% (Q2_K) en WikiText-2.
- El repo etiqueta unico idioma `en`, aunque el modelo base declara 201 idiomas; conviene validar el comportamiento multilingue tras la abliteration.
- La model card advierte de un error corregido el 2026-12-28: se eliminaron las puntuaciones KL de chat del BF16 uncensored porque estaban medidas sobre textos de prueba incorrectos.
- Licencia Apache 2.0 permite uso comercial; incluye archivos LICENSE y NOTICE que deben conservarse.
- No se indica explicitamente la longitud de contexto oficial en la informacion disponible.

## Enlaces

- Repositorio GGUF: https://huggingface.co/hletrd/Qwen3.5-2B-Uncensored-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Pesos BF16 completos: https://huggingface.co/hletrd/Qwen3.5-2B-Uncensored
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Qwen Chat: https://chat.qwen.ai
