# Helios-Live/tiny-ro-diacritics

## Resumen

tiny-ro-diacritics es un modelo de clasificación de tokens a nivel de carácter, desarrollado por Helios-Live, que restaura las diacríticas del rumano en textos escritos sin ellas (por ejemplo, `Sedinta de sambata` → `Ședința de sâmbătă`). Con solo 2.769.030 parámetros, es un transformer de 6 capas y anchura 192 que procesa ventanas de 256 caracteres en ambas direcciones y, para cada `a`, `i`, `s` o `t`, decide si mantener el carácter o sustituirlo por `ă`/`â`, `î`, `ș` o `ț`.

El modelo se entrenó desde cero como proyecto de aprendizaje y está pensado para ejecutarse en CPU, lo que lo hace atractivo para tareas de normalización de texto a gran escala donde el coste computacional importa. Su principal reclamo es la eficiencia: es unas 140 veces más pequeño que mt5-base-romanian-diacritics (390M) y aproximadamente 18 veces más rápido en CPU y 60 veces en GPU, con una precisión de palabras del 98,44% en Wikipedia rumana.

Es relevante ahora porque demuestra que una arquitectura minúscula y especializada puede competir con modelos de cientos de millones de parámetros en una tarea concreta de restauración de texto, siempre que se combine con comprobaciones de diccionario para los casos ambiguos. La ficha se basa exclusivamente en la model card y los metadatos disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de caracteres, 6 capas, anchura 192, 6 cabezas, ventana de 256 caracteres |
| Parametros totales | 2.769.030 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 caracteres por ventana (procesa texto de cualquier longitud mediante ventaneo) |
| Tipos de cuantizacion | no disponible (pesos en float32, ~11 MB) |
| Idiomas soportados | rumano (ro) |
| Licencia | CC BY-SA 4.0 (pesos); MIT (código `tiny_diacritics.py`) |
| Formato de pesos | safetensors (float32) |

## Arquitectura y entrenamiento

El modelo es un transformer de caracteres de 6 capas con anchura 192 y 6 cabezas de atención, que opera sobre ventanas de 256 caracteres en ambas direcciones. Para cada carácter candidato (`a`, `i`, `s`, `t`) emite una etiqueta entre mantener, `ă`/`â`, `î`, `ș` o `ț`; el resto de caracteres se copian tal cual. El vocabulario cubre los 255 caracteres más frecuentes, con el id 0 reservado para desconocidos. Los pesos están en float32 y ocupan aproximadamente 11 MB.

El entrenamiento se realizó desde cero con una mezcla de Wikipedia rumana (40%), subtítulos de películas del corpus OPUS OpenSubtitles (40%) y formas léxicas de dexonline (20%), con un peso de pérdida extra sobre palabras dependientes del contexto (`ca`/`că`, `sa`/`să`, etc.). Se entrenaron 12.000 pasos y después un ajuste fino corto de 1.500 pasos sobre la misma mezcla más algo de texto legal. No se menciona uso de RLHF ni DPO. La innovación principal es la eficiencia extrema: un modelo de 2,8M de parámetros que iguala o supera a mt5-base en varios conjuntos de prueba.

## Capacidades

- Restauración de diacríticas en rumano: convierte texto sin diacríticas en texto con `ă`, `â`, `î`, `ș` y `ț`.
- Clasificación de tokens a nivel de carácter con ventana bidireccional de 256 caracteres.
- Procesamiento de texto de cualquier longitud mediante ventaneo automático en el script de inferencia.
- Normalización de formas antiguas con cedilla (`ş`, `ţ`) a coma inferior (`ș`, `ț`).
- Ejecución en CPU sin GPU.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües más allá del rumano.
- No dispone de modo de razonamiento (thinking mode), visión ni audio.

## Casos de uso

- Normalización de corpus rumanos: limpiar grandes volúmenes de texto sin diacríticas (por ejemplo, de redes sociales o foros) antes de indexarlos o entrenar otros modelos, aprovechando su velocidad en CPU.
- Preprocesado para pipelines de NLP en rumano: restaurar diacríticas antes de pasar el texto a un modelo de análisis sintáctico o de traducción, mejorando la calidad de las entradas.
- Corrección de subtítulos: procesar archivos de subtítulos del corpus OpenSubtitles o de otras fuentes para recuperar diacríticas perdidas, con la ventaja de que el modelo fue entrenado parcialmente con ese tipo de texto.
- Limpieza de textos legales o administrativos: aunque el modelo rinde peor en términos legales dependientes del contexto (93% frente a 97% de mt5), puede usarse como primera pasada combinada con un diccionario.
- Herramientas de escritura para usuarios rumanos: integrar el modelo en un corrector ortográfico ligero que sugiera diacríticas en tiempo real en aplicaciones de chat o edición de texto.
- Investigación en modelos de caracteres: servir como referencia de bajo coste para experimentos de restauración de texto o de arquitecturas minúsculas, dado su tamaño y su licencia permisiva (CC BY-SA 4.0).

## Benchmarks y rendimiento

Precisión de palabras sobre texto reservado (todas las palabras), según la model card:

| Conjunto de prueba | Solo este modelo | Híbrido (modelo + diccionario) | mt5-base-romanian-diacritics (390M) |
|---|---|---|---|
| Wikipedia rumana | 98,44% | 99,29% | 98,67% |
| Subtítulos de películas | 98,82% | 98,77% | 98,65% |
| Texto legal | 98,62% | 99,23% | 99,36% |

Tiempos para 26.000 palabras:

| Plataforma | Solo este modelo | Híbrido | mt5-base |
|---|---|---|---|
| CPU (Apple M1 Max, 10 núcleos) | ~4 s | ~5 s | no ejecutado |
| GPU | ~1 s | ~1,5 s | 73 s |

La columna híbrida proviene del sistema más amplio del autor (comprobación con dexonline y tabla de formas), no forma parte de este repositorio. El modelo es unas 140 veces más pequeño que mt5 y aproximadamente 18 veces más rápido en CPU y 60 veces en GPU que mt5 en GPU (medición única en un Mac y un conjunto de prueba).

## Requisitos de hardware

- VRAM estimada para inferencia: mínima, los pesos en float32 ocupan ~11 MB; cabe en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: no requiere GPU; funciona en CPU. Cualquier GPU moderna (RTX 4090, A100, H100) puede ejecutarlo, pero no es necesario.
- Cabe en GPU consumer: sí, en cualquier modelo (incluso integradas).
- Opciones de despliegue: script standalone `tiny_diacritics.py` con PyTorch, NumPy y safetensors; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: ~4 s para 26.000 palabras en CPU (Apple M1 Max) y ~1 s en GPU; el modelo procesa ventanas de 256 caracteres.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Precisión (Wikipedia) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tiny-ro-diacritics | 2,8M | 256 caracteres | 98,44% | CC BY-SA 4.0 | Hugging Face |
| mt5-base-romanian-diacritics | 390M | no disponible | 98,67% | no disponible | no disponible |
| Otros modelos de restauración de diacríticas en rumano | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita a mt5-base-romanian-diacritics, el único modelo alternativo citado en la model card. No se dispone de datos de otros modelos comparables.

## Limitaciones y advertencias

- Entrenado principalmente con texto enciclopédico y subtítulos; el argot conversacional, los nombres propios y los términos especializados fallan más de lo que sugieren las puntuaciones.
- Se asume que la entrada no tiene diacríticas en absoluto; las formas antiguas con cedilla se normalizan a coma inferior.
- La salida no está garantizada como palabra rumana válida; puede producir no-palabras o perder diacríticas en palabras raras (por ejemplo, `sâmbăta`, `amanată`).
- Su punto débil son los pares genuinamente ambiguos que requieren significado o nombres propios para resolverse (`ca`/`că`, `fata`/`fată`, entidades y términos legales); en texto legal va por detrás de mt5 en palabras dependientes del contexto (93% frente a 97%).
- La licencia CC BY-SA 4.0 de los pesos implica compartir igual; se solicita atribución a las fuentes de datos. La fuente de subtítulos indica términos no comerciales en su propio sitio, por lo que conviene verificarlo si se usa comercialmente.
- El código es MIT, pero los pesos tienen la licencia share-alike.
- No se han publicado datos sobre sesgos específicos más allá de las limitaciones de dominio y contexto mencionadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Helios-Live/tiny-ro-diacritics
- Corpus Wikipedia rumana: https://huggingface.co/datasets/wikimedia/wikipedia
- Corpus OPUS OpenSubtitles: https://opus.nlpl.eu/OpenSubtitles
- OpenSubtitles: https://www.opensubtitles.org/
- dexonline: https://dexonline.ro
- Cita de OpenSubtitles2016: P. Lison y J. Tiedemann, 2016, *OpenSubtitles2016: Extracting Large Parallel Corpora from Movie and TV Subtitles*, LREC 2016.
