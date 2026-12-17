# cimo001/baai

## Resumen

`cimo001/baai` es una exportación a ONNX del modelo de reranking `bge-reranker-v2-m3` de BAAI, publicada por el usuario cimo001. Se trata de un cross-encoder multilingüe cuya tarea es puntuar pares (consulta, documento) y devolver una probabilidad de relevancia en el rango 0..1, lo que lo sitúa en la fase de reordenación de pipelines de búsqueda y RAG.

El modelo se distribuye en formato ONNX (estructura `.onnx` más pesos en `.onnx_data`) con un tamaño de repositorio de 3,4 GB, lo que corresponde a pesos en FP32. Incluye scripts de ejemplo (`src/helper.py` y `src/example.py`) que construyen la sesión de onnxruntime, tokenizan con SentencePiece y aplican sigmoid a la salida del logit.

Su relevancia actual radica en que permite desplegar el reranker de BAAI sin depender de `transformers` ni `tokenizers`, usando únicamente `onnxruntime`, `sentencepiece` y `numpy`, lo que facilita la integración en entornos de producción con aceleración por GPU o CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cross-encoder transformer (modelo base BAAI bge-reranker-v2-m3) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP32 (única variante publicada en el repo) |
| Idiomas soportados | Multilingüe |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`model.onnx` + `model.onnx_data`) |

## Arquitectura y entrenamiento

El modelo es un cross-encoder de la familia BGE de BAAI, exportado a ONNX. La entrada se construye por pares con el formato `[bos] prompt [eos] [eos] text [eos]`, con padding por lote hasta la secuencia más larga, y la salida es un logit al que se aplica sigmoid para obtener una puntuación de relevancia entre 0 y 1. La tokenización se realiza directamente con `sentencepiece.bpe.model` aplicando un remapeo de IDs estilo fairseq (offset +1, unk = 3, bos = 0, pad = 1, eos = 2), sin dependencias de `transformers` ni `tokenizers`.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La model card únicamente documenta el proceso de exportación a ONNX y el uso mediante `onnxruntime`, recomendando normalización NFKC de la entrada para obtener puntuaciones consistentes en contextos multilingües.

## Capacidades

- Reranking de pares (consulta, documento) con puntuación de relevancia en rango 0..1 mediante sigmoid.
- Procesamiento multilingüe, con ejemplos en la model card en inglés, chino y japonés.
- Ejecución mediante `onnxruntime` (CPU o GPU con `onnxruntime-gpu`), sin dependencias de `transformers`.
- Tokenización SentencePiece integrada con remapeo de IDs fairseq.
- Procesamiento por lotes con padding dinámico al máximo del lote.
- Normalización NFKC de la entrada para consistencia entre idiomas.
- No se documentan capacidades de generación de texto, tool calling, agentes ni visión.

## Casos de uso

- Reordenación en pipelines RAG: tras una recuperación inicial con un modelo bi-encoder, el reranker puntúa cada fragmento recuperado frente a la consulta del usuario y se seleccionan los N mejores antes de pasarlos al LLM generador.
- Búsqueda empresarial multilingüe: al soportar varios idiomas y normalizar con NFKC, permite ordenar resultados de una base documental con contenido en distintos idiomas usando una única consulta.
- Filtrado de resultados en motores de búsqueda internos: se integra como etapa final de ranking para descartar documentos con puntuación inferior a un umbral configurable (por ejemplo, 0,1 o 0,2).
- Sistemas de preguntas y respuestas sobre documentación técnica: se usa para seleccionar el pasaje más relevante antes de la respuesta, reduciendo el contexto enviado al modelo generativo.
- Moderación y deduplicación de contenidos: la puntuación de relevancia permite ordenar candidatos frente a una consulta de referencia y descartar los que no superan el umbral.
- Despliegue en entornos sin stack Python de Hugging Face: al depender solo de `onnxruntime`, `sentencepiece` y `numpy`, se integra en servicios ligeros o contenedores mínimos.
- Evaluación offline de conjuntos de recuperación: permite calcular métricas de ranking (MRR, nDCG) sobre pares consulta-documento anotados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 3,4 GB en FP32, por lo que la inferencia en FP32 requiere del orden de 4 GB de VRAM o RAM, más el espacio para el lote de entrada.
- GPU recomendadas: no se especifican en la model card; cualquier GPU compatible con `onnxruntime-gpu` (por ejemplo, A100, H100, RTX 4090, RTX 3090) puede ejecutar el modelo.
- GPU de consumo: cabe en GPUs de consumo con al menos 6-8 GB de VRAM en FP32; no se publican variantes cuantizadas (INT8, FP16) en el repositorio.
- Opciones de despliegue: `onnxruntime` (CPU) y `onnxruntime-gpu` (GPU), según indica la model card. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Formato |
|---|---|---|---|---|---|
| cimo001/baai (bge-reranker-v2-m3 ONNX) | no disponible | no disponible | Reranking | Apache 2.0 | ONNX |
| BAAI/bge-reranker-v2-m3 (original) | no disponible | no disponible | Reranking | Apache 2.0 | safetensors |
| Alternativas de reranking multilingüe | no disponible | no disponible | Reranking | no disponible | no disponible |

La comparativa con otros rerankers multilingües no está disponible en la información proporcionada. La única diferencia documentada frente al modelo original de BAAI es el formato de exportación (ONNX con scripts de ejemplo propios) y la ausencia de dependencias de `transformers`.

## Limitaciones y advertencias

- No se documentan sesgos conocidos del modelo en la información disponible.
- Riesgo de alucinación no aplicable en sentido estricto al ser un modelo de ranking, pero la puntuación de relevancia puede ser poco fiable fuera de la distribución de entrenamiento.
- La longitud máxima de contexto no está documentada; secuencias más largas pueden truncarse o fallar según la configuración de la sesión ONNX.
- La licencia Apache 2.0 permite uso comercial, pero el autor de la exportación (cimo001) no es el autor original del modelo; conviene verificar la procedencia de los pesos frente al repositorio oficial de BAAI.
- El repositorio tiene 0 descargas y 1 like, lo que indica que no ha sido validado por la comunidad.
- Solo se publica FP32; no hay variantes cuantizadas ni FP16, lo que limita el despliegue en GPUs con poca memoria.
- La tokenización requiere aplicar manualmente el remapeo de IDs fairseq y la normalización NFKC; un error en este paso produce puntuaciones incorrectas.
- El campo `base_model` figura como "BAAI" sin identificador completo, lo que dificulta trazar la versión exacta del modelo original.

## Enlaces

- Hugging Face: https://huggingface.co/cimo001/baai
- Script de ejemplo: https://huggingface.co/cimo001/baai/blob/main/bge-reranker-v2-m3/src/example.py
- Constructor de sesión ONNX: https://huggingface.co/cimo001/baai/blob/main/bge-reranker-v2-m3/src/helper.py
- Modelo original de BAAI (referencia del base_model): no disponible en la información proporcionada.
