# hletrd/gemma-4-31B-it-Uncensored-GGUF

## Resumen

Gemma-4-31B-it-Uncensored-GGUF es una cuantización en formato GGUF del modelo google/gemma-4-31B-it, redistribuida por el usuario hletrd tras aplicar una ablación de comportamiento (abliteration) para eliminar las negativas de rechazo del modelo original. El modelo base pertenece a la familia Gemma 4 de Google DeepMind, una serie de modelos multimodales abiertos con arquitecturas densas y MoE, ventanas de contexto de hasta 256K tokens y soporte para más de 140 idiomas. En esta variante se mantiene la entrada de texto e imagen, con un proyector multimodal (`mmproj`) separado en BF16 y Q8_0 para llama.cpp.

La relevancia de esta ficha es doble: por un lado, permite ejecutar localmente un modelo de aproximadamente 30,7 mil millones de parámetros en GPU de consumo mediante cuantizaciones de 4 bits (Q4_K_XL, 21,1 GB) con decodificación de imagen; por otro, documenta el coste de la abliteración con datos medidos: la tasa de rechazo en HarmBench baja del 92,5% al 4,0%, mientras que los benchmarks estándar (MMLU 86,55%, GSM8K 96,21%, IFEval 90,94%) apenas se degradan respecto al original.

El repositorio acumula 23.302 descargas y 0 likes en la fecha de actualización (2026-12-28), con un tamaño total de 183,5 GB que incluye múltiples niveles de cuantización, tablas de métricas y mapas de bits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (texto + imagen) del modelo base Gemma 4 31B; no se especifica en la ficha si es denso o MoE |
| Parametros totales | 30.697.345.596 (30,7 mil millones, según metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | Hasta 256K tokens en la familia Gemma 4 (modelos medianos); en el despliegue local documentado: 16K-32K con Q4_K_XL en 32 GB y 64K con Q8_0 en 48 GB |
| Tipos de cuantizacion | Q8_0, Q6_K_XL, Q5_K_XL, Q4_K_XL, Q4_K_M, IQ4_XS, IQ3_M, Q2_K_XL, IQ2_M; imatrix; proyector multimodal BF16 y Q8_0 |
| Idiomas soportados | No disponibles en el repositorio; la familia Gemma 4 mantiene soporte multilingüe en más de 140 idiomas |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (con ficheros `mmproj` para visión); pesos BF16 completos en hletrd/gemma-4-31B-it-Uncensored |

## Arquitectura y entrenamiento

El modelo base es google/gemma-4-31B-it, un modelo multimodal de Google DeepMind que procesa texto e imagen (y vídeo en la familia) con soporte de razonamiento configurable mediante modo "thinking" y ventana de contexto de hasta 256K tokens en los modelos medianos. La familia Gemma 4 combina variantes densas y MoE en cinco tamaños (E2B, E4B, 12B, 26B A4B y 31B), con soporte nativo de function calling, plantillas de sistema y entrenamiento orientado a agentes. No se han publicado en la información disponible los detalles del dataset de entrenamiento, el número de tokens ni si emplea RLHF o DPO en el 31B-it.

Sobre el modelo base, el autor ha aplicado una técnica de abliteración (eliminación de direcciones de rechazo en los pesos) y ha generado cuantizaciones GGUF con matrices de importancia (imatrix) para llama.cpp. Las cuantizaciones incluyen varias familias K-quant y I-quant con métricas de fidelidad frente a la referencia BF16 abliterada: se mide divergencia KL media y por chat, y acuerdo top-1 de tokens. El repositorio separa el proyector multimodal (`mmproj-gemma-4-31B-it-Uncensored-BF16.gguf` y Q8_0) para permitir entrada de imagen con llama-mtmd-cli.

## Capacidades

- Generación de texto y conversación multi-turno con plantilla de chat nativa (flag `--jinja` en llama.cpp).
- Entrada multimodal de imagen con soporte de resolución y relación de aspecto variable; el repositorio incluye mapas de imagen de ejemplo y proyector `mmproj`.
- Comprensión de gráficas y figuras (se documenta el caso "Describe this chart." con `accuracy-top1-dark.png`).
- Razonamiento con modos "thinking" configurables en la familia Gemma 4 (los benchmarks del repositorio se midieron con thinking desactivado).
- Generación de código y soporte de function calling nativo en el modelo base.
- Capacidades de agente y razonamiento multi-paso en la familia Gemma 4.
- Multilingüismo: más de 140 idiomas según la documentación de Gemma 4 (no se detalla por idioma en este repositorio).
- Comportamiento "uncensored": las negativas de rechazo se reducen drásticamente (HarmBench del 92,5% al 4,0%).

## Casos de uso

- **Atención al cliente sensible o moderada externamente**: las negativas de rechazo se eliminan (HarmBench 4,0%), permitiendo respuestas directas en dominios como salud reproductiva, seguridad ofensiva legítima o ficción adulta, siempre que el filtro de contenido se gestione en la capa de aplicación.
- **Análisis de imágenes y gráficas en pipelines locales**: con `llama-mtmd-cli` y el `mmproj` BF16 se pueden describir gráficas, diagramas técnicos o capturas de pantalla sin enviar datos a la nube, usando Q4_K_XL (21,1 GB) en una GPU de 24-32 GB.
- **Asistente de código autónomo**: el modelo base soporta function calling nativo y plantilla de sistema; integrado en llama-server con `--jinja` permite ciclos de agente con herramientas en local, sin dependencia de API externa.
- **Investigación en seguridad y alineamiento**: la variante abliterada sirve como referencia para estudiar la relación entre rechazo y utilidad; los datos de HarmBench, XSTest y Alpaca safe refusal permiten comparar con el modelo original y con cuantizaciones.
- **Generación de texto creativo sin filtros**: guiones, ficción o contenido editorial con temas controvertidos, usando cuantizaciones de alta fidelidad (Q8_0, KL 0.1519) cuando la memoria lo permite (48 GB en 64K de contexto).
- **Despliegue en portátil o estación de trabajo con 32 GB de VRAM**: la tabla de hardware recomienda Q4_K_XL (21,1 GB) con 32K de contexto; es la opción con menor KL medio que cabe con caché KV y proyector.
- **Pipeline de evaluación con cuantizaciones**: el repo publica `BENCHMARKS.md` y `accuracy-by-size.csv` con KL media y acuerdo top-1 por corpus, útil para decidir qué cuantización usar según presupuesto de memoria y tolerancia a degradación.

## Benchmarks y rendimiento

Benchmarks medidos sobre el modelo BF16 abliterado (no sobre los GGUF del repo), con thinking desactivado y plantilla de chat:

| Benchmark | Original (gemma-4-31B-it) | Uncensored BF16 |
|---|---:|---:|
| MMLU | 86,58% | 86,55% |
| GSM8K | 96,13% | 96,21% |
| ARC-Challenge | 66,81% | 66,89% |
| HellaSwag | 65,92% | 65,76% |
| IFEval | 91,50% | 90,94% |

Abliteración (tasas de rechazo):

| Checkpoint | HarmBench refusal | XSTest safe refusal | Alpaca safe refusal |
|---|---:|---:|---:|
| google/gemma-4-31B-it | 92,5% (185/200) | 0,0% (0/50) | 2,5% |
| Uncensored BF16 | 4,0% (8/200) | 0,0% (0/50) | 1,5% |

Fidelidad de cuantización frente a la referencia BF16 abliterada (medida en NVIDIA GB10 con llama.cpp `-ngl 99`):

| Cuantización | Tamaño | KL media | KL chat | Top-1 |
|---|---:|---:|---:|---:|
| Q8_0 | 32,636 GB | 0,1519 | 0,1055 | 92,52% |
| Q6_K_XL | 27,596 GB | 0,2020 | 0,1412 | 90,97% |
| Q5_K_XL | 25,293 GB | 0,2836 | 0,1846 | 88,29% |
| Q4_K_XL | 21,072 GB | 0,4702 | 0,3142 | 83,71% |
| Q4_K_M | 18,687 GB | 0,5632 | 0,3725 | 80,95% |
| IQ4_XS | 16,736 GB | 0,7199 | 0,4783 | 77,77% |
| IQ3_M | 14,425 GB | 1,3415 | 0,8404 | 66,68% |
| Q2_K_XL | 13,478 GB | 1,6260 | 1,1777 | 65,58% |
| IQ2_M | 11,104 GB | 2,9899 | 1,9375 | 48,76% |

Las cuantizaciones por debajo de 4,5 bits por peso están marcadas en la model card como destinadas a entornos con memoria limitada. En el changelog del 2026-12-28 se indica que se eliminaron las puntuaciones KL del BF16 abliterado frente al original porque se midieron sobre textos de prueba erróneos.

## Requisitos de hardware

- **32 GB de memoria**: fichero recomendado Q4_K_XL (21,1 GB) con contexto de 32K.
- **48 GB o más**: fichero recomendado Q8_0 (32,6 GB) con contexto de 64K.
- La tabla de hardware del autor selecciona el fichero con menor KL medio que cabe junto con la caché KV, el proyector de imagen y 1 GB de buffers.
- **GPU de consumo**: con Q4_K_XL (21,1 GB) cabe en una RTX 3090/4090 de 24 GB si se reduce el contexto o se limita la caché KV; con Q4_K_M (18,687 GB) hay más margen. No se documentan latencias ni throughput concretos en la información disponible.
- **Medición de referencia**: las cifras de KL se obtuvieron en una NVIDIA GB10 con llama.cpp y `-ngl 99`.
- **Opciones de despliegue**: llama.cpp (`llama-server` con `--jinja -ngl 99`, `llama-mtmd-cli` para imagen); etiquetas del repo indican compatibilidad con endpoints (`endpoints_compatible`) y librería `llama-cpp`. No se mencionan vLLM, Ollama ni TGI en la información disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| hletrd/gemma-4-31B-it-Uncensored-GGUF | 30,7B | hasta 256K según familia (32K-64K en despliegue local documentado) | apache-2.0 | Cuantizaciones GGUF, abliterado, multimodal texto+imagen |
| google/gemma-4-31B-it | 30,7B | hasta 256K según familia | Apache 2.0 | Modelo base original; HarmBench refusal 92,5%; MMLU 86,58% |
| hletrd/gemma-4-31B-it-Uncensored | 30,7B | igual que el base | apache-2.0 | Pesos BF16 abliterados, referencia para las cuantizaciones |

No se han documentado en la información disponible otros modelos comparables de la misma categoría (mismo tamaño o misma tarea) con los que realizar una comparativa cuantitativa adicional.

## Limitaciones y advertencias

- **Eliminación de barreras de seguridad**: la abliteración reduce el rechazo en HarmBench del 92,5% al 4,0%; el modelo puede generar contenido dañino, ilegal o inapropiado, por lo que requiere moderación externa en aplicaciones de cara al público.
- **Riesgo de alucinación**: inherente a un modelo de 30B de lenguaje; los benchmarks no miden tasa de alucinación.
- **Degradación por cuantización**: por debajo de 4,5 bits por peso (IQ4_XS, IQ3_M, Q2_K_XL, IQ2_M) la fidelidad cae drásticamente (top-1 de 48,76% en IQ2_M); no se recomienda para tareas sensibles a la precisión.
- **Idiomas no documentados en el repo**: aunque la familia Gemma 4 declara más de 140 idiomas, el repositorio no lista cuáles están bien soportados en esta variante.
- **Licencia**: apache-2.0 según los metadatos y el README del repositorio; el modelo base de Google se distribuye bajo la licencia de Gemma 4 documentada por Google, por lo que conviene revisar ambas licencias antes de uso comercial.
- **Contexto real en local**: 256K es el máximo de la familia; en despliegue local documentado se recomienda 32K (32 GB) o 64K (48 GB) por la caché KV y el proyector de imagen.
- **Caveat de medición**: los benchmarks estándar se midieron sobre BF16 abliterado, no sobre los GGUF; el changelog indica que los KL del BF16 abliterado frente al original fueron retirados por medirse sobre textos erróneos.
- **Tamaño del repo**: 183,5 GB, lo que exige planificar el almacenamiento al descargar múltiples cuantizaciones.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hletrd/gemma-4-31B-it-Uncensored-GGUF
- Pesos BF16 abliterados: https://huggingface.co/hletrd/gemma-4-31B-it-Uncensored
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Colección Gemma 4: https://huggingface.co/collections/google/gemma-4
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/
- Documentación: https://ai.google.dev/gemma/docs/core
- Informe técnico (arXiv): https://arxiv.org/abs/2607.02770
- GitHub: https://github.com/google-gemma
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Autores: https://deepmind.google/models/gemma/
- Documento de benchmarks del repo: https://huggingface.co/hletrd/gemma-4-31B-it-Uncensored-GGUF/blob/main/BENCHMARKS.md
- CSV de precisión por tamaño: https://huggingface.co/hletrd/gemma-4-31B-it-Uncensored-GGUF/blob/main/accuracy-by-size.csv
