# AtomicChat/DeepSeek-V4.1-Flash-1214-GSQ-RCO-GGUF

## Resumen

DeepSeek-V4.1-Flash-1214-GSQ-RCO-GGUF es una cuantización comunitaria en formato GGUF del modelo DeepSeek-V4.1-Flash-1214, publicada por AtomicChat el 14 de diciembre de 2026. Se trata de un modelo multimodal de tipo image-text-to-text con arquitectura MoE (mixture of experts) y 748.494.643.824 parámetros totales según los metadatos del Hub, orientado a ejecución local con llama.cpp y la aplicación Atomic Chat. El repositorio ocupa 902,1 GB e incluye múltiples recetas de cuantización (GSQ-RCO) con tablas Engram de precisión variable y un proyector de visión opcional.

La relevancia de esta publicación radica en que permite ejecutar localmente un modelo de casi 750.000 millones de parámetros mediante cuantizaciones agresivas de 2 a 3 bits por peso, con variantes que van de 222,88 GB a 303,70 GB en siete shards. El autor reporta métricas de acuerdo top-1 frente al modelo original en texto y código, así como pruebas de generación de texto en 8 × A100 80 GB con llama.cpp. La licencia declarada es MIT.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts), multimodal image-text-to-text |
| Parámetros totales | 748.494.643.824 (metadatos del Hub) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible (el ejemplo de ejecución usa -c 8192) |
| Tipos de cuantización | GSQ-RCO: IQ1_M, IQ2_XXS, IQ2_XS, Q2_K-Fast, con tablas Engram IQ4_NL, Q3_K y Q2_K; backbone entre 1,752 y 2,799 bits/peso |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (7 shards por variante) |

## Arquitectura y entrenamiento

El modelo base es deepseek-ai/DeepSeek-V4.1-Flash-1214, de arquitectura MoE según las etiquetas del repositorio, con capacidad multimodal image-text-to-text. La cuantización GSQ-RCO de AtomicChat separa el backbone del modelo de unas tablas denominadas Engram, que se cuantizan con precisión independiente (IQ4_NL, Q3_K o Q2_K). Cada descarga incluye su tabla Engram y consta de siete ficheros GGUF; el proyector de visión en BF16 y el modelo borrador DSpark son descargas opcionales separadas.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base empleó RLHF o DPO. El autor tampoco documenta innovaciones de inferencia más allá de la compatibilidad con decodificación especulativa mediante el borrador DSpark y el soporte de tablas Engram IQ4_NL en Maya DS4 r7. Las pruebas de generación de texto se realizaron con llama.cpp en el commit a1029209 sobre 8 × A100 80 GB.

## Capacidades

- Generación de texto conversacional en formato chat, con plantilla Jinja (--jinja en llama-server).
- Entrada de imágenes junto con texto (pipeline image-text-to-text), mediante el proyector de visión BF16 opcional.
- Generación de código, con métricas de acuerdo top-1 reportadas específicamente para código.
- Ejecución local en llama.cpp y en la aplicación Atomic Chat.
- Compatibilidad con endpoints (etiqueta endpoints_compatible).
- Decodificación especulativa opcional con el modelo borrador DSpark.
- No se documentan capacidades de tool calling, agentes, modo de razonamiento con etiquetas think, audio ni multilingüismo.

## Casos de uso

- Asistente conversacional local con imágenes: el modelo acepta texto e imágenes en el mismo turno, por lo que puede describir capturas, diagramas o documentos escaneados sin salir del equipo, usando el proyector de visión BF16 junto con la cuantización elegida.
- Generación de código en estaciones de trabajo con múltiples GPU: la variante IQ2_XS con Engram IQ4_NL obtiene el mayor acuerdo top-1 en código reportado (93,372 %), lo que la hace adecuada para autocompletado y revisión de código en entornos con 8 × A100 80 GB.
- Despliegue en clústeres con VRAM limitada: la variante IQ2_XXS-Engram-Q3_K ocupa 222,88 GB, la más pequeña del repositorio, y permite servir el modelo en configuraciones de 4 a 8 GPU de 80 GB con cuantización de 2,382 bits/peso globales.
- Procesamiento de documentos con texto e imagen: al combinar entrada multimodal y contexto configurable (el ejemplo usa 8192 tokens), puede extraer información de PDFs con gráficos o tablas en flujos internos de análisis documental.
- Experimentación en investigación sobre cuantización extrema: las seis recetas publicadas con métricas de top-1 en texto y código y KL p99 permiten estudiar el compromiso entre tamaño, precisión de expertos y precisión de tablas Engram.
- Servidor HTTP local compatible con API: llama-server expone el modelo en 127.0.0.1:8956 con --jinja, de modo que puede integrarse como backend de aplicaciones internas sin depender de servicios en la nube.

## Benchmarks y rendimiento

El autor no publica benchmarks estándar (MMLU, HumanEval, GSM8K), sino métricas de acuerdo top-1 frente al modelo original por variante de cuantización:

| Descarga | Engram | Tamaño | Shards | Bits/peso backbone | Bits/peso global | Texto top-1 | Código top-1 |
|---|---|---:|---:|---:|---:|---:|---:|
| IQ2_XXS-Engram-Q3_K | Q3_K | 222,88 GB | 7 | 2,006 | 2,382 | 85,153 % | 90,063 % |
| IQ1_M | IQ4_NL | 231,47 GB | 7 | 1,752 | 2,474 | 81,957 % | 88,662 % |
| IQ2_XS-Engram-Q2_K | Q2_K | 246,09 GB | 7 | 2,632 | 2,630 | 88,536 % | 91,300 % |
| IQ2_XXS | IQ4_NL | 248,99 GB | 7 | 2,006 | 2,661 | 85,202 % | 90,258 % |
| IQ2_XS | IQ4_NL | 292,17 GB | 7 | 2,632 | 3,123 | 88,980 % | 93,372 % |
| Q2_K-Fast | IQ4_NL | 303,70 GB | 7 | 2,799 | 3,246 | 89,611 % | 93,344 % |

El autor señala que IQ2_XXS con Engram Q3_K ahorra 8,60 GB frente a IQ1_M y mejora el acuerdo top-1 en 3,196 puntos en texto y 1,401 en código. La variante de 246,09 GB (IQ2_XS-Engram-Q2_K) ahorra 2,91 GB frente a IQ2_XXS con Engram IQ4_NL, con una mejora de 3,334 puntos en texto y 1,042 en código (intervalo de confianza pareado al 95 % de −0,554 a +2,614 puntos); el KL p99 en código sube de 1,775 a 1,857. No se han publicado resultados de benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el tamaño de los pesos va de 222,88 GB a 303,70 GB, a lo que hay que sumar el contexto KV y el proyector de visión opcional. El autor indica que la RAM y VRAM en ejecución dependen del contexto y de las opciones de offload.
- GPU recomendadas: el autor probó generación de texto en 8 × A100 80 GB (640 GB de VRAM agregada) con llama.cpp.
- GPU de consumo: no cabe en ninguna GPU consumer individual; la variante más pequeña (222,88 GB) requiere repartir los shards entre varias GPU o usar offload a RAM del sistema.
- Opciones de despliegue: llama.cpp (llama-server, probado en el commit a1029209), aplicación Atomic Chat y Maya DS4 r7 (con soporte de tablas Engram IQ4_NL). No se documentan vLLM, Ollama ni TGI.
- Latencia y throughput: no se han publicado; el autor indica explícitamente que la velocidad de inferencia no se ha medido y que "Fast" describe la receta de cuantización, no el rendimiento.
- Comando de ejemplo del autor: llama-server -m ...-00001-of-00007.gguf -ngl 99 -fa on -c 8192 -np 1 --jinja.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214 (base) | 748,5 B | no disponible | referencia para las métricas top-1 | no disponible en esta ficha | Hugging Face (deepseek-ai) |
| DeepSeek-V4.1-Flash-1214-GSQ-RCO-GGUF (este) | 748,5 B | no disponible | 81,957–89,611 % texto top-1; 88,662–93,372 % código top-1 | MIT | Hugging Face, 36.553 descargas |
| DeepSeek-V4.1-Flash-1017-Uncensored-GSQ-RCO-GGUF | no disponible | no disponible | no disponible | no disponible | Hugging Face (AtomicChat) |
| DeepSeek V4.1 Flash 1214 Uncensored vía API | no disponible | no disponible | no disponible | no disponible | aimlapi.com |

No se dispone de datos de modelos de otros fabricantes para una comparativa homogénea; la comparación se limita a variantes del mismo modelo base y a la versión uncensored del mismo autor.

## Limitaciones y advertencias

- Las cuantizaciones de 2 a 3 bits por peso implican pérdida de precisión: incluso la mejor variante en texto (Q2_K-Fast, 89,611 %) y en código (IQ2_XS, 93,372 %) se aleja del modelo original, y IQ1_M cae a 81,957 % en texto.
- El autor no ha probado de extremo a extremo en Maya las carpetas con tablas Engram Q3_K y Q2_K, aunque verificó las cabeceras GGUF.
- No hay datos sobre sesgos, idiomas soportados, riesgo de alucinación ni longitud de contexto máxima; la model card no los documenta.
- La licencia MIT se declara en el repositorio de cuantización, pero no consta la licencia del modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214 en la información disponible; conviene verificarla antes de uso comercial.
- El tamaño del repositorio (902,1 GB) y de cada descarga (222,88–303,70 GB) exige almacenamiento y ancho de banda considerables; cada variante requiere descargar los siete shards de una misma carpeta.
- El proyector de visión y el borrador DSpark son descargas opcionales separadas; sin el proyector no hay capacidad de imagen.
- No se han publicado mediciones de latencia ni throughput, por lo que no es posible estimar costes de producción a partir de la información disponible.
- Existe una versión uncensored del mismo modelo publicada por el mismo autor; no debe confundirse con este repositorio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/AtomicChat/DeepSeek-V4.1-Flash-1214-GSQ-RCO-GGUF
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Guía de ejecución local: https://atomic.chat/blog/guides/how-to-run-deepseek-locally
- Aplicación Atomic Chat: https://atomic.chat/
- Discord de Atomic Chat: https://discord.gg/8wGSsvmg4V
- GitHub de Atomic Chat: https://github.com/AtomicBot-ai/Atomic-Chat
- X de Atomic Chat: https://x.com/atomic_chat_hq
- Variante uncensored en Hugging Face: https://huggingface.co/AtomicChat/DeepSeek-V4.1-Flash-1017-Uncensored-GSQ-RCO-GGUF
- API de la variante uncensored: https://aimlapi.com/deepseek-v4-1-flash-1214-uncensored
- llama.cpp (commit de referencia): https://github.com/ggml-org/llama.cpp/tree/a10292098171621ff1daae85e880f6db0c0aeea4
