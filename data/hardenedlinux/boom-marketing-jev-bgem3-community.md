# HardenedLinux/Boom-Marketing-Jev-BGEM3-Community

## Resumen

Boom-Marketing-Jev-BGEM3-Community es un modelo de clasificación de texto multietiqueta desarrollado por HardenedLinux (donado por HardenedVault Zero Lab) a partir del encoder BAAI/bge-m3, que a su vez se basa en la arquitectura XLM-RoBERTa Large. El modelo añade cuatro cabeceras de clasificación calibradas —dominio (`matrix`), sentimiento con detección de ironía (`sentiment`), intención del usuario (`intent`) y mención de producto (`product`)— y emite un único registro S-expression plano por elemento de texto, con opción de generar embeddings CLS de 1024 dimensiones en float32.

Su relevancia radica más en el stack de ejecución que en el propio modelo: ha sido entrenado, cuantizado y servido de forma nativa con SonicBoom, un motor CUDA sin Python ni PyTorch, y cuantizado determinísticamente a GGUF `q5_k_m` (490,7 MiB) y `q4_k_m` (432,7 MiB). El repositorio ocupa 5,5 GB y el modelo acumula 566.721.552 parámetros según los metadatos del Hub. Se trata de una edición comunitaria de arranque en frío (cold-start), publicada en diciembre de 2026, orientada a validación de pipelines y flujos experimentales más que a decisiones críticas en producción.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa Large / BAAI/bge-m3) con 4 cabeceras de clasificación |
| Parametros totales | 566.721.552 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (`max-tokens 512` en `labels.scm`) |
| Tipos de cuantizacion | F32 (safetensors), GGUF `q5_k_m` y `q4_k_m` |
| Idiomas soportados | inglés y multilingüe (etiquetas `en`, `multilingual`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (F32, 2,27 GB), GGUF (`q5_k_m` 490,7 MiB, `q4_k_m` 432,7 MiB) |

## Arquitectura y entrenamiento

El modelo parte del encoder BAAI/bge-m3 y le superpone cuatro cabeceras calibradas cuyas clases y temperaturas de release están definidas en `labels.scm` (esquema 1, build 2027.01): `matrix` (pets, tech-ent, none; T = 1,821182691), `sentiment` (pos, neg, neutral, mixed, sarcastic; T = 1,471967552), `intent` (ask-rec, complaint, review, news, discussion, other; T = 1,505026376) y `product` (yes, no; T = 1,0). La salida es un registro S-expression plano que cubre la matriz de tema, sentimiento con ironía, intención del usuario y mención de producto, más embeddings pooled opcionales de 1024 dimensiones float32 (representación CLS).

El entrenamiento se realizó íntegramente en SonicBoom 0.1.4 (motor CUDA nativo sin Python) sobre una única NVIDIA GeForce RTX 3050 de 8 GB, con un tiempo total de 78 minutos y 3 segundos (4.683,32 s) y un pico de VRAM de 3.766,1 MiB. Los pesos se fusionaron en un único `model.safetensors` F32 (2,27 GB) y se cuantizaron de forma determinista con `boom quant`. Los conjuntos de datos declarados son `cardiffnlp/tweet_eval`, `stanfordnlp/SHP`, `Kgoss/hacker-news` y `McAuley-Lab/Amazon-Reviews-2023`; no se indica el número total de tokens ni si hubo fases de RLHF o DPO.

## Capacidades

- Clasificación de dominio en tres clases (`pets`, `tech-ent`, `none`).
- Clasificación de sentimiento en cinco clases, incluyendo polaridad mixta y detección de sarcasmo.
- Clasificación de intención del usuario en seis clases (`ask-rec`, `complaint`, `review`, `news`, `discussion`, `other`).
- Detección binaria de mención de producto o marca.
- Generación opcional de embeddings CLS de 1024 dimensiones en float32.
- Salida estructurada en S-expressions con validación de esquema (500/500 en el conjunto de evaluación).
- Inferencia determinista byte a byte en CUDA (SHA256 idénticos entre ejecuciones repetidas).
- Procesamiento de textos cortos con contexto opcional (por ejemplo, el título de un post).
- Soporte de ejecución sin Python ni PyTorch mediante SonicBoom, con fallback verificado en CPU.
- Capacidades multilingües heredadas del encoder bge-m3, aunque el conjunto de evaluación es en inglés.

## Casos de uso

- Moderación y triaje de comunidades técnicas: clasificar posts de Hacker News o foros con las cabeceras `matrix` e `intent` para separar noticias, discusiones y quejas antes de la revisión humana, aprovechando el límite de 512 tokens adecuado para titulares y comentarios cortos.
- Monitorización de marca y producto en redes sociales: la cabecera `product` (100 % de exactitud en el benchmark) permite filtrar menciones de marcas o productos comprables en flujos de tweets y reseñas.
- Análisis de sentimiento con detección de ironía: la clase `sarcastic` de la cabecera `sentiment` resulta útil en paneles de reputación donde el sarcasmo distorsiona las métricas de polaridad.
- Enrutamiento de intención en atención al cliente: la cabecera `intent` (`ask-rec`, `complaint`, `review`, `news`, `discussion`, `other`) sirve para dirigir tickets hacia recomendación, reclamaciones o revisión manual.
- Deduplicación y búsqueda semántica sobre reseñas de Amazon: el modo `--embed` genera vectores CLS de 1024 dimensiones que alimentan índices vectoriales para agrupar reseñas similares o detectar duplicados.
- Validación de pipelines de clasificación en entornos sin Python: la salida S-expression con validación de esquema al 100 % y la determinismo byte a byte permiten usar el modelo como referencia reproducible en pruebas de integración.
- Despliegue en hardware de gama baja: con `q4_k_m` (432,7 MiB y 736,7 MiB de pico de VRAM) cabe en GPUs consumer modestas como la RTX 3050, lo que facilita prototipos locales de análisis de marketing.

## Benchmarks y rendimiento

Evaluación sobre un conjunto de retención de 500 elementos en frío (`max-tokens 512`, RTX 3050 8 GB, CUDA, batch 32). Los tres paquetes alcanzan 500/500 (100 %) de validez de esquema S-expr, cero errores de parseo y determinismo byte a byte.

| Paquete | Tamano | `matrix` Acc / F1 | `sentiment` Acc / F1 | `intent` Acc / F1 | `product` Acc / F1 | Acuerdo Top-1 vs F32 |
|---|---|---|---|---|---|---|
| `safetensors/` (F32) | 2,27 GB | 99,40 % / 0,9929 | 85,40 % / 0,7930 | 98,60 % / 0,6583 | 100,00 % / 1,0000 | 2000 / 2000 (100,00 %) |
| `q5_k_m/` (GGUF) | 490,7 MiB | 99,40 % / 0,9929 | 84,40 % / 0,7836 | 98,60 % / 0,6583 | 100,00 % / 1,0000 | 1989 / 2000 (99,45 %) |
| `q4_k_m/` (GGUF) | 432,7 MiB | 99,40 % / 0,9929 | 84,80 % / 0,7798 | 98,60 % / 0,6583 | 100,00 % / 1,0000 | 1992 / 2000 (99,60 %) |

Error de calibración esperado (ECE, 15 bins) con `labels.scm` de release:

| Paquete | `matrix` | `sentiment` | `intent` | `product` |
|---|---|---|---|---|
| `safetensors/` (F32) | 0,0046 | 0,0311 | 0,0089 | 0,0001 |
| `q5_k_m/` | 0,0055 | 0,0326 | 0,0053 | 0,0002 |
| `q4_k_m/` | 0,0050 | 0,0287 | 0,0052 | 0,0000 |

Benchmark de inferencia SonicBoom frente a PyTorch 2.14.1+cu130 (mismo hardware RTX 3050 8 GB, mismo conjunto de 500 elementos, batch 32, pasada en frío sin warmup; el acuerdo top-1 de PyTorch frente a SonicBoom F32 es 2000/2000):

| Runtime / paquete | Tamano | Wall total (frío) | Tiempo de inferencia | Throughput | Pico VRAM CUDA | Dependencias |
|---|---|---|---|---|---|---|
| SonicBoom `q4_k_m/` | 432,7 MiB | 35,961 s | 34,977 s | 14,3 items/s | 736,7 MiB | Sin Python |
| SonicBoom `q5_k_m/` | 490,7 MiB | 35,786 s | 34,800 s | 14,4 items/s | 794,7 MiB | Sin Python |
| SonicBoom `safetensors/` (F32) | 2,27 GB | 52,172 s | 50,711 s | 9,9 items/s | 2.465,9 MiB | Sin Python |
| PyTorch 2.14.1+cu130 (F32) | 2,27 GB | 42,013 s | 35,996 s | 13,9 items/s | 2.950,4 MiB asignados / 3.624,0 MiB reservados | Python + PyTorch + Transformers |

SHA256 de salida determinista en ejecuciones CUDA repetidas: `safetensors/` 9060d8c9…b7bb9c0; `q5_k_m/` c0fcf1cd…bcd4e59; `q4_k_m/` d95754ed…dda0c0c. El fallback en CPU está verificado en los tres paquetes (10/10 válidos, 40/40 coincidencias de cabecera frente a CUDA F32).

## Requisitos de hardware

- VRAM estimada para inferencia: 736,7 MiB de pico con `q4_k_m`, 794,7 MiB con `q5_k_m` y 2.465,9 MiB con F32 en SonicBoom (batch 32, 512 tokens).
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM libre funciona para las cuantizaciones GGUF; la referencia del autor es una NVIDIA GeForce RTX 3050 de 8 GB, que también alojó el entrenamiento completo (pico de 3.766,1 MiB).
- Cabe en GPU consumer: sí, en gamas tan modestas como la RTX 3050 8 GB; el paquete F32 requiere unos 2,5 GB de VRAM.
- Opciones de despliegue: SonicBoom (runtime nativo del autor, con CUDA y fallback CPU), safetensors y GGUF; para GGUF no se detalla compatibilidad explícita con llama.cpp u Ollama en la información disponible.
- Latencia y throughput: 14,3 items/s con `q4_k_m` y 14,4 items/s con `q5_k_m` en la RTX 3050 (batch 32); 9,9 items/s con F32 en SonicBoom y 13,9 items/s en PyTorch F32.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Boom-Marketing-Jev-BGEM3-Community | 566,7 M | 512 tokens | Clasificación multietiqueta (4 cabeceras) + embeddings | Apache 2.0 | Hugging Face (safetensors + GGUF) |
| BAAI/bge-m3 (modelo base) | no disponible | hasta 8192 tokens | Embeddings multilingües y retrieval | MIT (según su model card; no verificado en la información proporcionada) | Hugging Face |
| Encoders de clasificación sobre tweet_eval (familia RoBERTa/XLM-R) | rango 125 M – 560 M según variante | 512 tokens | Clasificación de sentimiento/tema | variable según variante | Hugging Face |

No se dispone de una comparativa numérica directa frente a alternativas sobre el mismo conjunto de evaluación; los únicos datos disponibles son los del propio modelo y el acuerdo con su implementación de referencia en PyTorch.

## Limitaciones y advertencias

- Edición comunitaria de arranque en frío (cold-start): el autor indica explícitamente que no está ajustada para decisiones críticas en producción.
- Las clases raras de `intent` (`complaint`, `other`) y la clase `mixed` de `sentiment` tienen representación limitada en el conjunto de benchmark en frío, lo que explica el Macro-F1 bajo de `intent` (0,6583 pese a 98,60 % de exactitud).
- El sentimiento es la cabecera más débil: 84,4–85,4 % de exactitud y F1 en torno a 0,78–0,79.
- Evaluación realizada únicamente con textos en inglés, aunque el modelo declara idiomas multilingües; el rendimiento fuera del inglés no está medido.
- Ventana de contexto de 512 tokens, insuficiente para documentos largos; las entradas deben ser textos cortos o pares texto-contexto.
- Riesgo de alucinación no aplicable como tal al ser un clasificador, pero sí existe riesgo de falsos positivos y negativos en las cabeceras, especialmente en `sentiment` y en las clases raras de `intent`.
- Sesgos desconocidos: no se documenta análisis de sesgos en la información disponible; los datasets de origen (tweets, reseñas de Amazon, Hacker News) introducen sesgos de dominio y plataforma.
- Licencia Apache 2.0, permisiva para uso comercial, pero conviene verificar las condiciones del modelo base BAAI/bge-m3 (no detalladas en la información proporcionada).
- El runtime nativo SonicBoom es reciente (versión 0.1.4) y de nicho; la portabilidad a otros ecosistemas se limita a safetensors y GGUF, sin documentación de integración con servidores de inferencia estándar.

## Enlaces

- Hugging Face: https://huggingface.co/HardenedLinux/Boom-Marketing-Jev-BGEM3-Community
- Repositorio SonicBoom: https://github.com/hardenedlinux/SonicBoom
- Modelo base BAAI/bge-m3: https://huggingface.co/BAAI/bge-m3
- Datasets citados: `cardiffnlp/tweet_eval`, `stanfordnlp/SHP`, `Kgoss/hacker-news`, `McAuley-Lab/Amazon-Reviews-2023` (en Hugging Face)
