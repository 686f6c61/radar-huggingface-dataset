# Daecore/embeddinggemma-300m-memory-ft-v2

## Resumen

`Daecore/embeddinggemma-300m-memory-ft-v2` es un modelo de embeddings densos en ingles derivado de `google/embeddinggemma-300m`, afinado por Daecore para recuperacion de pasajes en notas, procedimientos, registros de decisiones y documentacion tecnica. Es un ajuste fino sobre la arquitectura `gemma3_text` de 300M de parametros, orientado a sistemas RAG y busqueda semantica, y se distribuye como un unico grafo ONNX con pooling y normalizacion integrados, lo que permite inferencia local sin PyTorch.

El modelo produce vectores normalizados de 768 dimensiones y admite reduccion matrioshka de la anchura del vector. Sus limites de entrada son 128 tokens para consultas y 1024 para pasajes. Sobre un conjunto experimental de 925 preguntas y 82.719 pasajes, mejora al modelo base en nDCG@10 (de 0,4418 a 0,5621) y precision@10 (del 49,71% al 64,16%), a costa de ligeras perdidas en cinco conjuntos publicos de recuperacion general.

El autor lo marca explicitamente como experimental: es un ajuste temprano de una linea de experimentos en curso y es probable que una version posterior lo sustituya. Se publica bajo licencia Gemma Terms of Use y su relevancia actual radica en ser una alternativa ligera (unos 0,42 GB) y portable (ONNX Runtime en CPU, CUDA y Vulkan/WebGPU) para pipelines de recuperacion documental en entornos locales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer `gemma3_text` (familia EmbeddingGemma), empaquetado como grafo ONNX con pooling y normalizacion |
| Parametros totales | 300M |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 128 tokens por consulta y 1024 tokens por pasaje (incluyendo prefijos y tokens especiales) |
| Tipos de cuantizacion | Tabla de vocabulario almacenada en 8 bits por numero; resto de pesos en 16 bits; computo en FP32 |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Gemma Terms of Use |
| Formato de pesos | ONNX (`model.onnx` + `model.onnx.data`); tamano del repo 1,7 GB |

## Arquitectura y entrenamiento

El modelo parte de `google/embeddinggemma-300m`, un encoder de la familia Gemma 3 con 300M de parametros. El autor empaqueta el encoder en un unico grafo ONNX que incluye el pooling y la normalizacion L2, de modo que la salida ya es un vector de 768 dimensiones listo para similitud coseno. El modelo es compatible con dimensiones matrioshka, de manera que es posible reducir la anchura del embedding asumiendo una perdida de calidad medida por el autor. El almacenamiento comprime la tabla de tokens a 8 bits y el resto de la matriz de pesos a 16 bits, aunque la inferencia se ejecuta en FP32.

El ajuste fino se realizo sobre datos del dominio de memoria y documentacion tecnica del propio proyecto Daecore (notas, procedimientos, registros de decisiones, documentacion), y se evaluo con un conjunto de referencia de 925 preguntas con al menos un pasaje util y 122.231 pares pregunta-pasaje etiquetados manualmente sobre 82.719 pasajes. La model card no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO; solo se indica que es una linea de experimentos de entrenamiento en curso. Existen dos revisiones publicadas: la original a precision completa (`6ca39f1`) y una version reducida posterior, y el autor verifico compatibilidad de vectores entre ambas.

## Capacidades

- Generacion de embeddings densos normalizados de 768 dimensiones para consultas y pasajes (pipeline `sentence-similarity`).
- Recuperacion densa (dense retrieval) y busqueda semantica de documentos, notas y procedimientos.
- Soporte de dimensiones matrioshka para reducir el almacenamiento vectorial.
- Prefijos de tarea especificos: `task: search result | query: ` para consultas y `title: none | text: ` para pasajes.
- Integrable en sistemas RAG y pipelines h bridos (BM25 + fusion reciproca + reranker tipo Ettin).
- Ejecucion local sin PyTorch mediante ONNX Runtime 1.24.4 en CPU, CUDA y Vulkan (via plugin WebGPU).
- Capacidad exclusivamente monolingue en ingles: no esta entrenado ni evaluado para otros idiomas.

## Casos de uso

- Recuperacion de decisiones tecnicas: indexar registros de decisiones de arquitectura (ADRs) y recuperar la justificacion y el contexto de una decision a partir de una pregunta en lenguaje natural. El limite de 1024 tokens por pasaje cubre documentos de estas caracteristicas.
- Busqueda en manuales de operaciones: ingerenciar procedimientos operativos y runbooks para que un tecnico consulte "que hay que hacer antes de una migracion" y obtenga el pasaje con el paso concreto. Su mejora en precision@10 (64,16 % frente a 49,71 % del modelo base) aporta mas senal util en el top 10, que es donde el revisor humano mira primero.
- Memoria documental en asistentes locales: como componente de recuperacion en un asistente sobre notas personales o corporativas con inferencia en maquina local gracias al empaquetado ONNX.
- Pipelines RAG h bridos: combinado con BM25 y un reranker (por ejemplo Ettin) mediante fusion reciproca de rangos; el autor documenta que el modelo se usa como etapa de candidatos semanticos en este esquema.
- Indexacion embebida en aplicaciones de escritorio: su grafo ONNX unico con pooling y normalizacion integrados permite distribuirlo en aplicaciones sin dependencia de Python ni de PyTorch; los 0,42 GB del modelo comprimido son manejables.
- Busqueda semantica en GPU integradas o sistemas con Vulkan: su compatibilidad con ONNX Runtime WebGPU y Vulkan lo hace adecuado para entornos con GPU no NVIDIA o sin CUDA, y para aplicaciones web con aceleracion grafica.
- Filtrado rapido de corpus documentales: almacenar embeddings de todas las notas con reduccion matrioshka y un reranker posterior, por ejemplo Ettin, para recuperar los 50 mejores candidatos antes de reordenar.

## Benchmarks y rendimiento

Evaluacion del autor sobre datos experimentales: 82.719 pasajes, 925 preguntas, 122.231 pares etiquetados; recuperacion densa exacta en FP32 con la misma formulacion de consultas y los mismos limites (128/1024 tokens) para ambos modelos. Cada celda es `modelo base → Daecore v2`.

| Corte | Hit@k | Precision@k | Recall de positivos conocidos@k | nDCG@k |
|---|---|---|---|---|
| 1 | 56,00% → 67,89% | 56,00% → 67,89% | 1,44% → 1,79% | 0,4621 → 0,5366 |
| 3 | 76,54% → 83,24% | 53,30% → 66,15% | 3,94% → 5,03% | 0,4466 → 0,5440 |
| 5 | 83,35% → 88,86% | 52,38% → 65,71% | 6,17% → 8,06% | 0,4398 → 0,5486 |
| 10 | 88,97% → 92,43% | 49,71% → 64,16% | 11,18% → 15,07% | 0,4418 → 0,5621 |
| 20 | 93,08% → 94,92% | 46,08% → 60,94% | 19,61% → 27,56% | 0,4580 → 0,5888 |
| 50 | 97,xx% → no disponible | no disponible | no disponible | no disponible |

Sobre cinco conjuntos publicos de recuperacion general, el modelo queda ligeramente por debajo del modelo base entre 0,0042 y 0,0273 puntos de nDCG@10. El autor no proporciona resultados de MMLU, HumanEval ni GSM8K, por no tratarse de un modelo generativo. El autor tambien reporta mediciones de cobertura de los 50 candidatos con Hit@50 y recall@50, aunque el texto completo de esa seccion no estaba disponible en la informacion proporcionada.

## Requisitos de hardware

- Inferencia en CPU: viable con ONNX Runtime 1.24.4, sin dependencia de PyTorch; el modelo ocupa aproximadamente 0,42 GB en la version comprimida.
- VRAM estimada: al ser 300M de parametros y aceptar pasajes de 1024 tokens, la huella de memoria es baja; no se han publicado mediciones de VRAM concretas por el autor. Cabe con comodidad en cualquier GPU consumer con 4 GB o mas.
- GPU recomendadas: cualquier GPU con soporte CUDA o Vulkan; modelos como RTX 4090 o A100 no aportan ventaja proporcional al ser el modelo tan pequeno, mientras que GPU integradas o placas de bajo consumo con Vulkan son mas apropiadas para entornos de escritorio.
- Despliegue: ONNX Runtime 1.24.4 (CPU/CUDA), plugin ONNX Runtime WebGPU con backend Vulkan; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en la informacion disponible, dado que no es un modelo generativo.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (nDCG@10) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Daecore/embeddinggemma-300m-memory-ft-v2` | 300M | 128/1024 tokens | 0,5621 en el dominio de memoria del autor; 0,0042–0,0273 por debajo del base en 5 conjuntos generales | Gemma Terms of Use | Hugging Face, ONNX |
| `google/embeddinggemma-300m` | 300M | 128/1024 tokens | 0,4418 en el dominio de memoria del autor | Gemma Terms of Use | Hugging Face |
| `intfloat/e5-small-v2` | 33M | 512 tokens | No disponible en la informacion proporcionada | MIT | Hugging Face |
| `BAAI/bge-small-en-v1.5` | 33M | 512 tokens | No disponible en la informacion proporcionada | MIT | Hugging Face |
| `sentence-transformers/all-MiniLM-L6-v2` | 22M | 256 tokens | No disponible en la informacion proporcionada | Apache 2.0 | Hugging Face |

Los modelos alternativos se citan como categorias comparables de embedding en ingles, pero el autor no ofrece datos cruzados frente a ellos; cualquier comparacion numerica debe verificarse externamente.

## Limitaciones y advertencias

- Modelo experimental: el autor indica que es un ajuste temprano de una linea de experimentos en curso y que una version posterior probablemente lo sustituya.
- Rendimiento degradado fuera de dominio: sobre cinco conjuntos publicos de recuperacion general, el nDCG@10 cae entre 0,0042 y 0,0273 puntos respecto al modelo base, por lo que no mejora en terminos generales.
- Solo ingles: no soporta multilenguaje, lo que invalida su uso directo en corpus en castellano u otros idiomas.
- Longitud de contexto limitada (128/1024 tokens): pasajes mas largos se truncan y pueden perder la informacion relevante; las consultas deben formularse de forma concisa.
- Dependencia de prefijos de tarea: el uso de los prefijos `task: search result | query: ` y `title: none | text: ` es obligatorio; omitirlos degrada la recuperacion.
- Riesgo de alucinacion no aplica en el sentido generativo (es un encoder de embeddings), pero la recuperacion puede devolver pasajes semantcamente proximos no relevantes, especialmente en dominios distintos a los documentos de Daecore.
- Reindexacion al actualizar a v2: si se cambia de version hay que reempaquetar los vectores almacenados; solo son compatibles los generados con la revision `6ca39f1`.
- Licencia: se rige por Gemma Terms of Use, no por una licencia permisiva tipo MIT o Apache 2.0; hay que revisar sus restricciones antes de un uso comercial en produccion.
- Sesgos: no se documentan evaluaciones de sesgo o toxicidad; al ser monolingue en ingles, puede presentar un rendimiento inferior con variedades dialectales del idioma.
- El repo de 1,7 GB incluye el paquete completo; conviene descargar solo `model.onnx`, `model.onnx.data` y el tokenizer de la misma version.
- Compatibilidad de runtime fijada a ONNX Runtime 1.24.4; versiones distintas no estan verificadas.

## Enlaces

- Hugging Face: https://huggingface.co/Daecore/embeddinggemma-300m-memory-ft-v2
- Modelo base: https://huggingface.co/google/embeddinggemma-300m
- Licencia (Gemma Terms of Use): https://ai.google.dev/gemma/terms
- Repositorio del modelo: no disponible
- Demo online: no disponible
- Paper o blog del autor: no disponible
