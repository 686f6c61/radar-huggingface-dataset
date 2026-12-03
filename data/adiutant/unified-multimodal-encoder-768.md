# Adiutant/unified-multimodal-encoder-768

## Resumen

Unified multimodal encoder es un modelo de embeddings desarrollado por el usuario Adiutant que proyecta texto, imagenes, documentos y audio a un unico espacio vectorial de 768 dimensiones, normalizado en L2. El objetivo es que una base de datos vectorial necesite un solo indice y una sola metrica (coseno o busqueda ANN) para recuperar objetos de cualquier modalidad. La propuesta es un analogo arquitectonico de `google/embeddinggemma-2`, pero construido a partir de encoders abiertos mas pequenos y cabezas de proyeccion entrenadas por regresion ridge.

La arquitectura combina tres torres: `Alibaba-NLP/gte-multilingual-base` (305M parametros) para texto, `google/siglip2-so400m-patch14-384` (877M) con un LoRA de rango 8 para imagenes, y `laion/clap-htsat-unfused` para audio. Cada torre tiene una cabeza lineal que la proyecta al espacio comun de 768 dimensiones definido por el profesor (EmbeddingGemma 2), que no se necesita en inferencia. El modelo esta pensado para recuperacion multimodal en un solo salto y para escenarios donde el almacenamiento y la latencia de indexacion son criticos.

El modelo es relevante por su enfoque de bajo coste: las cabezas se ajustan en segundos mediante solucion cerrada ridge, y solo el LoRA requiere entrenamiento con GPU. Sin embargo, la calidad en documentos es claramente inferior a la del profesor (44% de su rendimiento en ViDoRe v3), por lo que su uso en produccion debe limitarse a las modalidades donde las metricas publicadas son competitivas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ensemble de tres torres (transformer de texto, ViT SigLIP2 con LoRA, CLAP) con cabezas lineales ridge a un espacio comun de 768d |
| Parametros totales | No disponible como cifra agregada; torres base: 305M (texto) + 877M (vision) + CLAP (tamano no indicado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (se menciona almacenamiento en fp16: 1536 B por objeto) |
| Idiomas soportados | Ruso (ru) e ingles (en) |
| Licencia | Apache-2.0 (codigo y cabezas); los modelos base conservan sus licencias Apache-2.0 |
| Formato de pesos | safetensors (LoRA y cabezas en `artifacts/`); requiere los pesos de los modelos base por separado |

## Arquitectura y entrenamiento

El modelo no es un transformer unico, sino un sistema de tres torres independientes que convergen en un espacio de embeddings compartido de 768 dimensiones. La torre de texto es `gte-multilingual-base`; la de vision es `siglip2-so400m-patch14-384` con un adaptador LoRA de rango 8 entrenado sobre MSCOCO; la de audio es `clap-htsat-unfused`. Cada torre tiene una cabeza de proyeccion lineal ajustada por regresion ridge: `1152→768` para vision, `768→768` para texto y `CLAP→768` para audio. El espacio objetivo lo define `google/embeddinggemma-2`, usado solo como profesor durante el entrenamiento; no se distribuyen pesos de Gemma.

El entrenamiento de las cabezas es analitico (solucion cerrada ridge), lo que permite ajustarlas en segundos. La cabeza de imagen se ajusto sobre 30 282 pares de paginas ColPali, 6 000 pares imagen-caption de MSCOCO y 96 formularios escaneados internos. La cabeza de texto se ajusto sobre preguntas ColPali, valores de campos internos y nombres de clases de ESC-50. La cabeza de audio se ajusto sobre clips de ESC-50. Solo el LoRA de vision (r=8) requirio entrenamiento con GPU, y se entreno exclusivamente sobre MSCOCO. No se menciona RLHF, DPO ni entrenamiento contrastivo desde cero; el autor indica que un espacio totalmente independiente requeriria entrenamiento contrastivo propio.

## Capacidades

- Generacion de embeddings de texto en 768 dimensiones, normalizados en L2, para recuperacion semantica.
- Generacion de embeddings de imagen en el mismo espacio, lo que permite busqueda texto-a-imagen y imagen-a-imagen.
- Generacion de embeddings de audio (clips) en el mismo espacio, con recuperacion texto-audio.
- Recuperacion multimodal unificada: una consulta de texto puede recuperar paginas, fotos y clips de audio a traves de un unico indice ANN.
- Soporte de recuperacion de documentos escaneados y formularios (con calidad limitada, ver limitaciones).
- Capacidades multilingues limitadas a ruso e ingles.
- No se menciona soporte de tool calling, function calling, agentes ni razonamiento multi-paso; es un modelo de representacion, no generativo.
- No se menciona modo thinking, vision generativa ni audio generativo.

## Casos de uso

- Busqueda unificada en bases de conocimiento corporativas: indexar texto, imagenes y clips de audio en un solo indice vectorial de 768d y permitir consultas de texto que recuperen cualquiera de las tres modalidades, reduciendo la infraestructura a un unico motor ANN.
- Recuperacion de imagenes por descripcion textual: en catalogos de producto o archivos fotograficos, usar la torre de texto como consulta y la de imagen como indice; el rendimiento publicado en COCO (R@10 de 0.715) es adecuado para busqueda exploratoria.
- Recuperacion de audio por etiqueta o descripcion: en archivos de sonido ambiental o clasificacion de clips, el modelo permite consultas textuales sobre un indice de audio (R@10 de 0.580 en ESC-50, pilot de 50 clases).
- Deduplicacion y clustering multimodal: proyectar textos, imagenes y audio al mismo espacio para agrupar objetos semanticamente similares con una sola metrica de distancia.
- Sistemas de recomendacion de bajo coste de almacenamiento: con 1536 B por objeto en fp16, el indice escala a millones de elementos con un footprint reducido frente a enfoques multi-vector.
- Filtrado previo en pipelines RAG multimodales: usar el encoder de texto como primera etapa de recuperacion (sub-10 ms en CPU para consultas cortas) antes de un reranker mas costoso.
- Indexacion masiva de paginas escaneadas: con un throughput de ~15 paginas/s en V100 (SigLIP2-so400m, batch 8), adecuado para volcados iniciales, aunque la calidad en documentos es limitada.

## Benchmarks y rendimiento

| Modalidad / benchmark | Este modelo | Gemma 2 (profesor) | Porcentaje |
|---|---:|---:|---:|
| Texto: SciFact nDCG@10 | 0.734 | 0.851 | 86% |
| Texto: NFCorpus nDCG@10 | 0.368 | 0.370 | 99% |
| Texto: Arguana nDCG@10 | 0.426 | 0.432 | 99% |
| Texto: MIRACL-ru nDCG@10 | 0.942 | 0.965 | 98% |
| Texto: media | — | — | 95.5% |
| Imagenes: COCO texto→imagen R@10 (20% held-out) | 0.715 | 0.791 | 90% |
| Documentos: ViDoRe v3 industrial R@10 | 0.296 | 0.678 | 44% |
| Escaneos (dominio interno) R@10, canal visual unico | 0.375 | 0.417 | 90% |
| Audio: ESC-50 texto→audio R@10 | 0.580 | 0.620 | 94% |

Datos adicionales aportados por el autor: el resultado de un solo vector en ViDoRe es estadisticamente equivalente al de ColSmol-256M multi-vector (0.343) segun bootstrap pareado (diferencia −0.027, intervalo de confianza que cubre 0), con 145 veces menos almacenamiento y 14 veces mas rapidez de indexacion. La cabeza de texto compartida sacrifica aproximadamente un 5% de calidad documental (0.296 frente a 0.312 con una cabeza especifica de documentos).

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. La torre de vision SigLIP2-so400m (877M) es la mas pesada; en fp16 requiere del orden de 1.8 GB solo para pesos, mas activaciones y el modelo de texto y audio.
- GPU recomendadas: el autor reporta ~15 paginas/s en una V100 con batch 8 para indexacion de imagenes. GPU con al menos 16 GB de VRAM son razonables para ejecutar las tres torres en fp16.
- Cabe en GPU de consumo: previsiblemente si en GPUs con 16-24 GB (RTX 4090, RTX 3090) al ejecutar las torres en fp16 o cuantizadas, aunque no se publican cifras exactas.
- Opciones de despliegue: la model card proporciona un script `usage.py` con la clase `UnifiedEncoder`; se apoya en `sentence-transformers` y los modelos base. No se menciona soporte nativo de vLLM, llama.cpp, Ollama ni TGI (no son aplicables a un encoder de este tipo).
- Latencia: codificacion de consultas de texto por debajo de 10 ms en CPU para consultas cortas. Throughput de indexacion de imagenes: ~15 paginas/s en V100 (batch 8).
- Almacenamiento: 1536 B por objeto (768d en fp16).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Unified multimodal encoder (este) | Torres de 305M + 877M + CLAP | No disponible | Un vector 768d para texto, imagen, documento y audio | Apache-2.0 | Hugging Face (37 descargas) |
| google/embeddinggemma-2 (profesor) | No disponible | No disponible | Embeddings multimodales de referencia | No indicada en la informacion | No se distribuye en este repo |
| ColSmol-256M | 256M | No disponible | Recuperacion documental multi-vector | No indicada en la informacion | Referenciado en la model card |
| ColPali | No disponible | No disponible | Recuperacion de paginas con multi-vector | No indicada en la informacion | Usado como fuente de datos de entrenamiento |

No se dispone de datos comparativos adicionales de benchmarks frente a alternativas fuera de los ya citados en la tabla de rendimiento.

## Limitaciones y advertencias

- Documentos: la calidad es solo el 46% del profesor en ViDoRe v3 industrial (R@10 de 0.296 frente a 0.678). Cerrar esta brecha requiere entrenar la torre de vision con datos documentales, trabajo en curso segun el autor.
- Audio: la evidencia se limita a un pilot de 50 clases sobre ESC-50; no es un benchmark completo de recuperacion de audio.
- Dependencia del profesor: el espacio deriva de EmbeddingGemma 2; para un espacio totalmente independiente haria falta entrenamiento contrastivo desde cero.
- Formularios manuscritos o escaneados en ruso: recall@10 de 0.375 en un solo canal visual; configuraciones anteriores de dos canales alcanzaban 0.719 pero incumplian el requisito de un unico canal.
- Cabeza de texto compartida: sacrifica aproximadamente un 5% de calidad documental para cubrir simultaneamente captions, valores de campos y nombres de clases de audio.
- Idiomas: solo ruso e ingles; no hay soporte declarado para castellano ni otras lenguas.
- Riesgo de alucinacion: no aplica en sentido generativo, pero la recuperacion puede devolver resultados irrelevantes en documentos y audio dada la calidad medida.
- Licencia: el codigo y las cabezas son Apache-2.0, pero el uso comercial exige verificar las licencias de los modelos base (gte-multilingual-base, siglip2-so400m-patch14-384 y clap-htsat-unfused, todas Apache-2.0 segun la model card).
- Madurez: 37 descargas y 1 like en el momento de la consulta; proyecto de un unico autor, sin validacion externa.

## Enlaces

- Hugging Face: https://huggingface.co/Adiutant/unified-multimodal-encoder-768
- Repositorio relacionado: https://huggingface.co/Adiutant/colsmol-printfix-lora
- Modelo base de texto: https://huggingface.co/Alibaba-NLP/gte-multilingual-base
- Modelo base de vision: https://huggingface.co/google/siglip2-so400m-patch14-384
- Modelo base de audio: https://huggingface.co/laion/clap-htsat-unfused
- Profesor del espacio de embeddings: https://huggingface.co/google/embeddinggemma-2
