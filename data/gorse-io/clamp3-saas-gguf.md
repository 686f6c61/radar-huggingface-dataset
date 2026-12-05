# gorse-io/CLaMP3-SAAS-GGUF

## Resumen

CLaMP3-SAAS-GGUF es una distribución en formato GGUF del modelo CLaMP 3 (Universal Music Information Retrieval Across Unaligned Modalities and Unseen Languages), empaquetada por gorse-io para su uso con el runtime clap.cpp. CLaMP 3 es un framework de recuperación de información musical (MIR) desarrollado por el equipo de sander-wood que alinea texto, partituras, audio, MIDI e imágenes en un espacio de representación compartido mediante aprendizaje contrastivo. Este repositorio concreto ofrece los pesos cuantizados listos para inferencia local de embeddings musicales.

El modelo se construye sobre XLM-RoBERTa-base como codificador de texto (soporte de hasta 100 idiomas) y sobre MERT-v1-95M para la extracción de características de audio (hasta 640 segundos por clip). La tarea del pipeline es feature-extraction: no genera texto ni responde preguntas, sino que produce embeddings útiles para búsqueda semántica, clasificación zero-shot y cálculo de similitud entre modalidades musicales.

La relevancia de esta ficha radica en que es una de las pocas distribuciones GGUF de un modelo MIR multimodal, lo que permite ejecutar recuperación texto-a-música o imagen-a-música sin depender de PyTorch en el servidor. El repo ocupa 7,0 GB y acumula 833 descargas. Conviene subrayar que la licencia del bundle es cc-by-nc-4.0 (no comercial) por incluir pesos de MERT-v1-95M, aunque el modelo CLaMP 3 original conserva licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal contrastivo (XLM-RoBERTa-base para texto + MERT-v1-95M para audio) |
| Parametros totales | no disponible (el repo GGUF ocupa 7,0 GB; el modelo base XLM-RoBERTa-base tiene 278M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 barras (partitura ABC), 512 mensajes MIDI, 640 s de audio, texto hasta el límite de XLM-R |
| Tipos de cuantizacion | GGUF (se menciona q4_k_m en el ejemplo de uso) |
| Idiomas soportados | 27 entrenados, generaliza a 100 (multilingüe) |
| Licencia | cc-by-nc-4.0 (bundle); CLaMP 3 original MIT |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

CLaMP 3 emplea aprendizaje contrastivo para proyectar cinco modalidades (texto, partitura en notación ABC, audio, MIDI e imágenes) a un espacio latente común. El codificador de texto es XLM-RoBERTa-base, lo que explica la cobertura de 100 idiomas; el codificador de audio es MERT-v1-95M, un modelo específico de comprensión musical. Las partituras se representan como notación ABC intercalada con hasta 512 compases, las señales de interpretación como MIDI Text Format con 512 mensajes, y el audio se procesa en ventanas de hasta 640 segundos.

El entrenamiento se apoya en el dataset M4-RAG, con 2,31 millones de pares música-texto, y se evalúa sobre el benchmark WikiMT-X (1.000 tripletas musicales). La innovación principal es la alineación de modalidades no alineadas y de idiomas no vistos, lo que permite recuperación cruzada entre cualquier par de las cinco modalidades (25 combinaciones posibles). No se detalla en la información disponible si hubo RLHF o DPO; al tratarse de un modelo de embeddings, el objetivo de entrenamiento es contrastivo, no generativo.

## Capacidades

- Extracción de embeddings multimodales para texto, audio (.mp3, .wav), MIDI (.mid, .midi), partituras (.mxl, .musicxml, .xml) e imágenes (.png, .jpg).
- Recuperación texto-a-música en hasta 100 idiomas.
- Recuperación imagen-a-música mediante semántica visual (por ejemplo, leyendas de imagen).
- Recuperación cruzada entre las cinco modalidades (25 combinaciones).
- Clasificación zero-shot de género, estado de ánimo y estilo.
- Cálculo de similitud semántica entre música generada y de referencia.
- Detección automática de modalidad a partir de la extensión del fichero.
- No soporta tool calling, agentes ni generación de texto: es un modelo de representación.

## Casos de uso

- Buscador musical por descripción textual: el usuario escribe "balada de piano melancólica en español" y el modelo recupera pistas del catálogo gracias a la alineación texto-audio en 100 idiomas.
- Catalogación automática de archivos de audio: se extraen embeddings de una biblioteca y se agrupan por similitud para etiquetar género o mood sin entrenamiento supervisado.
- Sincronización música-imagen en producción audiovisual: dada una imagen o fotograma, el modelo propone bandas sonoras coherentes mediante recuperación imagen-a-música.
- Deduplicación y detección de plagio musical: se comparan embeddings de pistas o partituras para medir similitud semántica y detectar versiones cercanas.
- Evaluación de modelos generativos de música: se calcula la similitud entre la música generada y una referencia para medir fidelidad semántica en pipelines de investigación.
- Búsqueda dentro de DAWs o plataformas de sample libraries: integración vía clap.cpp para consultar por texto o tarareo sin salir de la herramienta.
- Enriquecimiento de metadatos en streaming: clasificación zero-shot de estilo y estado de ánimo para recomendar contenido a partir de embeddings.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona que CLaMP 3 supera a las líneas base anteriores (CLAP, MuLan) en múltiples modalidades e idiomas, pero no incluye cifras concretas en la información proporcionada.

## Requisitos de hardware

- VRAM estimada: el repo GGUF ocupa 7,0 GB; con cuantización q4_k_m el peso en memoria ronda los 3-4 GB, más overhead del runtime.
- GPU recomendadas: cualquier GPU con 8 GB o más para q4_k_m; A100/H100 solo necesarias para procesar lotes grandes de audio de 640 s.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4060 Ti 16 GB o RTX 4090.
- Despliegue: clap.cpp (runtime oficial del bundle); el modelo original se ejecuta con PyTorch y los scripts clamp3_*.py del repo sanderwood/clamp3.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidades | Idiomas | Licencia |
|---|---|---|---|---|---|
| CLaMP3-SAAS-GGUF | no disponible (7,0 GB) | 512 barras / 512 MIDI / 640 s audio | texto, audio, MIDI, partitura, imagen | 27 entrenados, 100 soportados | cc-by-nc-4.0 |
| CLAP | no disponible | no disponible | texto, audio | principalmente inglés | MIT/Apache según variante |
| MuLan | no disponible | no disponible | texto, audio | inglés | propietaria (Google) |

CLaMP 3 amplía la cobertura multimodal e idiomática frente a CLAP y MuLan, que se limitan a texto y audio y a un rango de idiomas mucho menor. La comparación cuantitativa de rendimiento no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Licencia no comercial (cc-by-nc-4.0) para el bundle por incluir MERT-v1-95M; el uso comercial requiere revisar la licencia del modelo original CLaMP 3 (MIT) y sustituir el codificador de audio.
- Modelo de embeddings, no generativo: no produce texto ni responde preguntas.
- Riesgo de alucinación no aplica en el sentido generativo, pero la recuperación puede devolver resultados semánticamente próximos pero incorrectos en catálogos muy heterogéneos.
- Límites de longitud: 512 compases, 512 mensajes MIDI y 640 s de audio por clip; audios más largos requieren segmentación.
- Todos los ficheros de una carpeta deben pertenecer a la misma modalidad para el procesamiento por lotes.
- Cobertura idiomática desigual: 27 idiomas entrenados frente a 100 soportados; el rendimiento en idiomas no entrenados puede degradarse.
- Sesgos potenciales en el dataset M4-RAG (2,31M pares música-texto) no documentados en la información disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/gorse-io/CLaMP3-SAAS-GGUF
- Runtime clap.cpp: https://github.com/gorse-io/clap.cpp
- Página del proyecto CLaMP 3: https://sanderwood.github.io/clamp3/
- Paper (arXiv 2502.10362): https://arxiv.org/abs/2502.10362
- Código: https://github.com/sanderwood/clamp3
- Demo Gradio: https://huggingface.co/spaces/sander-wood/clamp3
- Pesos originales: https://huggingface.co/sander-wood/clamp3/tree/main
- Dataset M4-RAG: https://huggingface.co/datasets/sander-wood/m4-rag
- Benchmark WikiMT-X: https://huggingface.co/datasets/sander-wood/wikimt-x
- Paper MERT (arXiv 2306.00107): https://arxiv.org/abs/2306.00107
- Paper XLM-R (arXiv 1911.02116): https://arxiv.org/abs/1911.02116
