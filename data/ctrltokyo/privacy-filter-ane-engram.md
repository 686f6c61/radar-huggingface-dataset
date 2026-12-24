# ctrltokyo/privacy-filter-ane-engram

## Resumen

`privacy-filter-ane-engram` es un paquete de pesos de destilación para el sistema piifilterc (`pf`), desarrollado por el usuario ctrltokyo a partir del modelo `openai/privacy-filter` (MoE de 1,5B parámetros, licencia Apache 2.0). Su función es actuar como vía rápida (fast-path) de detección y redacción de información personal identificable (PII) sobre la Apple Neural Engine (ANE) de los chips Apple Silicon, sin necesidad de ejecutar el modelo profesor completo en GPU o CPU.

El modelo destilado tiene 69,4 millones de parámetros totales, de los que solo 2,33 millones están activos en el backbone FP16 de la ANE; el resto corresponde a una tabla de memoria Engram de 67,1 millones de parámetros cuantizada a INT8 por fila. Clasifica 33 estados BIOES sobre 8 categorías de PII (`account_number`, `private_address`, `private_date`, `private_email`, `private_person`, `private_phone`, `private_url`, `secret`) y usa un mecanismo de conformal prediction para derivar al profesor de 1,5B los casos ambiguos, manteniendo un F1 de cascada del 99,956 % en modo `strict`.

Es relevante porque demuestra una arquitectura híbrida de destilación con memoria Engram y control de recall conformal que permite filtrar PII a latencias de 0,5 ms por petición HTTP y hasta 277k tok/s sin caché en un Apple M4 Max, lo que lo hace adecuado para proxies de LLM y pipelines de registro en dispositivos Apple Silicon.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | 4 capas ALiBi-CCAA (2 LocalConv + 2 ALiBi-Attention apiladas, C=256, FF=512, 4 cabezas, ventana 256, FP16) + 2 gates contextuales FactorEngram por base (D_mem=64) + cabeza BIOES de 33 clases + canal 34 Feeling-of-Knowing (FoK) tipo 2 desacoplado multiescala |
| Parametros totales | 69,4 M (2,33 M activos en backbone ANE FP16 + 67,1 M en tabla de memoria Engram de 8 cabezas) |
| Parametros activos | No es MoE; 2,33 M activos en el backbone ANE FP16 |
| Longitud de contexto | No disponible (ventana de atención 256; contexto de 17 tokens para el canal FoK; slices ambiguos de ±256 tokens derivados al profesor) |
| Tipos de cuantizacion | FP16 (backbone y embeddings) e INT8 por fila con escala FP16 (tabla Engram) |
| Idiomas soportados | Inglés, japonés y multilingüe |
| Licencia | Apache 2.0 |
| Formato de pesos | CoreML (`pf_screener_b1.mlmodelc`, `pf_screener_b16.mlmodelc`), FP16 (`pf_screener_emb.f16`), INT8 (`pf_screener_engram.q8`), uint32 (`pf_screener_canon.u32`) y JSON de metadatos (`pf_screener.json`) |

## Arquitectura y entrenamiento

El modelo es un destilado del profesor `openai/privacy-filter` (MoE de 1,5B parámetros con 33 estados BIOES sobre 8 categorías de PII). La arquitectura destilada combina cuatro capas ALiBi-CCAA con dos capas LocalConv y dos capas de atención ALiBi con ventana de 256 tokens, dimensión C=256 y feed-forward de 512, más dos gates contextuales FactorEngram por base con D_mem=64. Sobre esa columna se sitúa una cabeza de clasificación BIOES de 33 clases y un canal adicional de Feeling-of-Knowing (FoK) tipo 2 desacoplado multiescala con contexto de 17 tokens, que proporciona señales de entropía y logsumexp estabilizado en FP16 para decidir si una secuencia puede resolverse directamente en la ANE o debe derivarse al profesor.

La memoria Engram consta de ocho cabezas sobre una tabla única de 2^20 × 64 cuantizada a INT8 por fila: seis cabezas canónicas de n-gramas de tokens (h0..h5), una cabeza de hash polinómico de bytes 3+3 que cruza fronteras de BPE (h6, arXiv:2607.29065) y una cabeza de trigramas estructurales de forma de byte (h7). El tokenizador es `o200k_base` con compresión canónica NFKC y minúsculas, y se incluye una proyección de embeddings del profesor de tamaño [200064, 256] en FP16 más un prior ortográfico de 24 dimensiones (byte, carácter, escritura, entropía) plegado sin coste en tiempo de ejecución.

El corpus de destilación comprende 45,4 millones de tokens etiquetados por el profesor (Wikipedia EN/JA, FineWeb-Edu, ai4privacy, logs, SQL, código y haystacks) y 60.000 documentos contrafactuales de fronteras duras generados con ArtDistill. No se menciona en la información disponible el uso de RLHF o DPO.

## Capacidades

- Detección y clasificación de PII con etiquetado BIOES en 33 estados sobre 8 categorías: `account_number`, `private_address`, `private_date`, `private_email`, `private_person`, `private_phone`, `private_url` y `secret`.
- Redacción directa de entidades detectadas en texto, con salida del tipo `<PRIVATE_PERSON>`, `<PRIVATE_PHONE>`, `<PRIVATE_EMAIL>`.
- Mecanismo de cascada con control de recall conformal: decide en la ANE los documentos limpios y los casos de PII de alta confianza, y deriva al profesor de 1,5B los tramos ambiguos de ±256 tokens.
- Cuatro modos de cribado configurables (`strict`, `fast`, `turbo`, `ultra`) que ajustan el compromiso entre F1 de cascada, recall de tramos y porcentaje de documentos resueltos íntegramente en la ANE.
- Capacidad multilingüe con soporte explícito de inglés y japonés.
- Ejecución nativa en Apple Neural Engine mediante `AppleNeuralEngine.framework` con doble búfer `IOSurface` y micro-batching B=16 entre peticiones.
- No se menciona soporte de tool calling, function calling, agentes, visión ni audio en la información disponible.

## Casos de uso

- Proxy de LLM con redacción previa de PII: el modelo actúa como primera barrera en el camino de la petición y redacta nombres, correos, teléfonos y secretos antes de que el texto llegue al modelo grande; en modo `strict` mantiene un F1 de cascada del 99,956 % frente al profesor de 1,5B.
- Depuración de registros de aplicación: los pipelines de logs con datos de usuarios pueden cribarse en la ANE a 277k tok/s sin caché, resolviendo el 74,4 % de los documentos limpios directamente en el chip y derivando solo los tramos ambiguos.
- Guardarraíles de baja latencia en aplicaciones de escritorio para macOS: con 0,50 ms por petición HTTP en C=1 y 0,41 ms en el grafo B=1, la detección puede ejecutarse en línea mientras el usuario escribe o envía un formulario.
- Cumplimiento normativo en proceso por lotes: el modo `ultra` (F1 99,99 %+) está orientado a escenarios de máxima conservación donde solo se descartan documentos limpios en la ANE y todo lo demás se valida con el profesor.
- Detección de secretos en código y SQL: el corpus de destilación incluye logs, código y consultas SQL, y la categoría `secret` está cubierta de forma explícita, lo que permite cribar repositorios o volcados antes de compartirlos.
- Enmascarado de documentos multilingües inglés-japonés: el soporte declarado de EN y JA permite aplicar la misma cascada a contenidos mixtos sin cambiar de modelo.
- Micro-batching en servidores de desarrollo locales con Apple Silicon: el grafo B=16 (6,59 ms, 621k tok/s en bruto en la ANE) y el modo `turbo` con SegCache a C=256 (2,71M tok/s, 15.140 req/s) permiten servir cargas de trabajo de oficina o CI en un único Mac.

## Benchmarks y rendimiento

Evaluación fuera de muestra sobre el conjunto congelado `test.bin` de 8.183 documentos y 21.733 tramos, comparada con el profesor de 1,5B `openai/privacy-filter`:

| Modo | F1 de cascada frente al profesor | Recall de tramos | Documentos limpios en ANE | PII directa en ANE (FoK) | Documentos 100 % en ANE (con 55 % de PII) |
|---|---:|---:|---:|---:|---:|
| `strict` (por defecto) | 99,956 % | 99,936 % | 74,4 % | 11,5 % | 39,7 % |
| `fast` | 99,894 % | 99,848 % | 80,1 % | 18,6 % | 46,2 % |
| `turbo` | 99,818 % | 99,770 % | 82,2 % | 25,0 % | 50,8 % |
| `ultra` | 99,99 %+ | 99,99 %+ | Solo limpios | 0,0 % | Solo limpios |

F1 exacto por tramo de la ANE en solitario (sin profesor), 33 clases: 89,68 % global; por categoría, `private_email` 96,39 %, `private_phone` 93,16 %, `private_date` 92,94 %, `private_url` 92,85 %, `account_number` 91,91 %, `private_address` 87,76 %, `private_person` 87,38 % y `secret` 74,22 %.

Rendimiento medido en Apple M4 Max con modo de alta potencia, peticiones HTTP únicas sin caché (`--no-seg-cache`, ~71 tokens por petición):

| Carga | Resultado |
|---|---|
| Latencia directa en ANE (HTTP C=1) | 0,50 ms (grafo B=1: 0,41 ms) |
| Throughput sin caché | 277k tok/s y 3.912 req/s |
| OpenAI Decision API `tier="decision_only"` | 329k tok/s y 4.556 req/s |
| C=256 con SegCache | 2,71M tok/s y 15.140 req/s |
| Grafo B=16 en bruto en ANE | 6,59 ms y 621k tok/s |

La tabla comparativa de rendimiento frente a la línea base `pf_orig` (SME2+int8 en CPU) y `./pf --no-screen` (Metal+SME2) aparece incompleta en la información disponible, por lo que no se reproducen esos valores.

## Requisitos de hardware

- Ejecución principal en Apple Neural Engine (Apple Silicon) mediante `AppleNeuralEngine.framework`; los grafos están compilados en CoreML en FP16 para B=1 y B=16.
- Huella en disco de ~176 MiB: `pf_screener_emb.f16` 98 MiB, `pf_screener_engram.q8` 66 MiB, `pf_screener_b1.mlmodelc` y `pf_screener_b16.mlmodelc` 9,2 MiB en total, `pf_screener_canon.u32` 3,1 MiB y `pf_screener.json`. El repositorio ocupa 0,4 GB.
- Rendimiento de referencia en Apple M4 Max en modo de alta potencia; no se especifican mínimos de chip para el resto de la gama Apple Silicon.
- No se indica uso alternativo en GPU NVIDIA ni AMD; el paquete está orientado a ANE. La cascada completa requiere `pf` con su motor Metal GPU + CPU SME2 de 1,5B para el profesor y el tokenizador `o200k_base.tiktoken`.
- El despliegue se realiza con `pf` (repositorio `alexandernicholson/pf`): `make setup` descarga el profesor, el tokenizador y estos pesos, y `./pf --serve 8080` expone el servicio HTTP. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- VRAM estimada, GPU recomendadas y latencia/throughput fuera del M4 Max: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ctrltokyo/privacy-filter-ane-engram` | 69,4 M totales (2,33 M activos en ANE) | Ventana 256; cascada sobre profesor de 1,5B | F1 de cascada 99,956 % en `strict`; F1 propio 89,68 % | Apache 2.0 | Hugging Face, 0 descargas, 0 likes en el momento de la consulta |
| `openai/privacy-filter` (profesor) | 1,5B (MoE) | No disponible | Referencia de la cascada | Apache 2.0 | Hugging Face; requiere Motor Metal GPU + CPU SME2 en `pf` |
| Otros modelos de PII o redacción | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El F1 propio del modelo destilado sin profesor es de 89,68 % global y cae al 74,22 % en la categoría `secret`; para producción debe usarse dentro de la cascada con el profesor, no de forma aislada.
- El modelo no está pensado para ejecutarse fuera de Apple Silicon: los pesos son CoreML y tablas optimizadas para la ANE, y no se documenta compatibilidad con GPU NVIDIA u otros aceleradores.
- La ventana de atención es de 256 tokens y el canal FoK usa 17 tokens de contexto; las secuencias más largas dependen de la segmentación y de la derivación de tramos ambiguos de ±256 tokens al profesor.
- Los idiomas declarados son inglés, japonés y multilingüe, pero el corpus de destilación descrito está dominado por Wikipedia EN/JA, FineWeb-Edu, ai4privacy y logs; no se documenta evaluación por idioma fuera de esa mezcla.
- No se publican métricas de sesgo ni de tasa de falsos positivos por categoría más allá del F1 por tramo; las categorías `private_person`, `private_address` y `secret` presentan los F1 más bajos.
- La licencia Apache 2.0 permite uso comercial, pero el paquete depende de `pf` y del modelo base `openai/privacy-filter`; conviene verificar las condiciones de esos componentes antes de integrarlo en producción.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que reduce la validación comunitaria disponible; parte de los datos de rendimiento proceden de la propia model card y de un benchmark en un único equipo (M4 Max en modo de alta potencia).
- La licencia se declara como Apache 2.0 en los metadatos de Hugging Face, sin otros términos adicionales en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ctrltokyo/privacy-filter-ane-engram
- Modelo base `openai/privacy-filter`: https://huggingface.co/openai/privacy-filter
- Repositorio de piifilterc (`pf`): https://github.com/alexandernicholson/pf
- Artículo referenciado (arXiv:2607.29065): https://arxiv.org/abs/2607.29065
- Demos, papers adicionales y blogs: no disponible
