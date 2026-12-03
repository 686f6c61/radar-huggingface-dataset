# chrs-005/imtotex-vit

## Resumen

ImToTeX es un modelo de visión-lenguaje especializado en una única tarea: convertir la imagen de una fórmula matemática impresa en su representación LaTeX. Lo desarrolla el usuario independiente chrs-005 y se publica bajo licencia MIT en Hugging Face. Se trata de un `VisionEncoderDecoderModel` de la librería Transformers que combina un encoder ViT-B/16 con un decoder transformer de 4 capas, sumando 104.743.936 parámetros (unos 105 millones).

El problema que aborda es concreto y bien delimitado: el reconocimiento óptico de fórmulas matemáticas (mathematical OCR) para digitalizar expresiones en LaTeX, un paso habitual en la conversión de artículos científicos, apuntes o documentación técnica a formatos editables. Frente a soluciones de OCR generalistas, el modelo restringe su vocabulario de salida a 511 tokens LaTeX, lo que reduce el espacio de búsqueda y simplifica la decodificación.

Es relevante por su tamaño reducido (repo de 0,4 GB), su licencia permisiva y su enfoque de extremo a extremo, que permite ejecutarlo en hardware modesto. No obstante, es un modelo de nicho, con solo 40 descargas en el momento de la consulta y entrenado exclusivamente sobre fórmulas renderizadas de arXiv, lo que limita su alcance fuera de ese dominio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-encoder-decoder: ViT-B/16 (encoder) + transformer de 4 capas (decoder) |
| Parametros totales | 104.743.936 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (decoder sobre vocabulario LaTeX de 511 tokens; canvas de entrada 128x640) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible (la salida es LaTeX, independiente del idioma natural) |
| Licencia | MIT |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo sigue un esquema clásico de encoder-decoder para visión: un encoder ViT-B/16 preentrenado (`google/vit-base-patch16-224-in21k`) cuyas embeddings posicionales se interpolan a un lienzo de 128x640 píxeles, acoplado a un decoder transformer de 4 capas con dimensión de modelo 512 que genera secuencias sobre un vocabulario LaTeX de 511 tokens (0 pad, 1 bos, 2 eos, 3 unk). La preprocesado canónico consiste en recortar a la tinta de la fórmula, ajustar al lienzo de 128x640 y normalizar a [-1, 1].

El entrenamiento se realizó durante 5 épocas sobre 55.033 pares del dataset `yuntian-deng/im2latex-100k`, en una NVIDIA GeForce RTX 5070 Laptop GPU con un tiempo total de 2,9 horas. No se documenta el uso de RLHF, DPO ni técnicas de alineación; tampoco se especifica el número de tokens de entrenamiento ni innovaciones como decodificación especulativa o atención lineal. El modelo se apoya en la decodificación greedy o beam search estándar.

## Capacidades

- Conversión de imágenes de fórmulas matemáticas impresas a LaTeX.
- Reconocimiento de expresiones matemáticas renderizadas procedentes de arXiv.
- Generación de secuencias LaTeX acotadas a un vocabulario especializado de 511 tokens.
- Decodificación configurable: greedy o beam search (tamaño 4).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta capacidad multilingüe en lenguaje natural; la salida es código LaTeX.
- No dispone de modo de razonamiento (thinking mode), visión general, audio ni otras modalidades.

## Casos de uso

- Digitalización de artículos científicos: dado un PDF renderizado a imágenes, el modelo extrae fórmulas aisladas y las convierte a LaTeX para reconstruir el documento en un editor como Overleaf, aprovechando su entrenamiento sobre fórmulas de arXiv.
- Construcción de bases de datos de fórmulas: procesar lotes de imágenes de ecuaciones y almacenar el LaTeX resultante en un repositorio indexable, usando beam search para maximizar la coincidencia exacta (41,0 % en el conjunto de test del autor).
- Asistencia en la toma de apuntes: integrar el modelo en una aplicación que fotografíe fórmulas de pizarra o libro impreso y devuelva LaTeX editable, siempre que la entrada sea texto impreso y no manuscrito.
- Generación de documentación técnica: convertir capturas de ecuaciones de manuales o papers en fragmentos LaTeX para incluirlos en documentación interna o en publicaciones.
- Preprocesado en pipelines de publicación: automatizar la conversión de fórmulas en flujos editoriales donde se reciben imágenes y se necesita salida LaTeX consistente, con un modelo ligero (0,4 GB) desplegable en CPU o GPU modesta.
- Filtrado y verificación de calidad: usar el modelo como primer paso de un sistema de OCR más amplio, donde las fórmulas detectadas por un detector de regiones se envían a ImToTeX y el resultado se valida posteriormente con un compilador LaTeX.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre 6.810 fórmulas del conjunto de test (nivel de token):

| Decodificacion | Exact match | BLEU-4 | Distancia de edicion |
|---|---|---|---|
| Greedy | 39,8 % | 0,886 | 0,071 |
| Beam search (4) | 41,0 % | 0,892 | 0,067 |

No se han publicado comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 para 105 M de parámetros; aproximadamente 0,5 GB en fp16.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el autor entrenó en una RTX 5070 Laptop, por lo que una RTX 3060 o superior es suficiente.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna e incluso en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: transformers (nativo), con posibilidad de exportación a ONNX; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles; el entrenamiento de 5 épocas sobre 55.033 pares en 2,9 horas sugiere un coste de inferencia bajo, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ImToTeX (chrs-005) | 105 M | no disponible | ViT + decoder LaTeX | MIT | Hugging Face |
| Nougat (Meta) | ~350 M | no disponible | OCR científico completo | MIT | Hugging Face |
| pix2tex / LaTeX-OCR | ~no disponible | no disponible | OCR de fórmulas | MIT | GitHub / Hugging Face |

No se dispone de datos de benchmarks comparativos en la información proporcionada; la comparación se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- Entrenado solo con fórmulas impresas de arXiv; la escritura manual queda fuera de distribución y se reconocerá mal hasta un ajuste fino con datos manuscritos (MathWriting, CROHME).
- El preprocesado es obligatorio y específico: recorte a la tinta, lienzo 128x640 y normalización a [-1, 1]; usar otra preparación degrada la salida.
- La salida está restringida a un vocabulario de 511 tokens LaTeX, lo que limita la expresividad a fórmulas dentro de ese conjunto.
- Riesgo de alucinación en fórmulas ambiguas o con símbolos poco frecuentes; la coincidencia exacta en test es del 41,0 %, por lo que se recomienda validación posterior.
- No se documentan sesgos específicos, pero al entrenarse solo con fórmulas de arXiv puede tener peor rendimiento en notación de otras disciplinas o estilos tipográficos.
- Licencia MIT: permite uso comercial, pero conviene revisar las condiciones del dataset de entrenamiento (`yuntian-deng/im2latex-100k`) por si impone restricciones adicionales.
- Modelo de nicho con muy poca adopción (40 descargas, 0 likes) y sin mantenimiento documentado; no se garantiza soporte ni actualizaciones.

## Enlaces

- Hugging Face: https://huggingface.co/chrs-005/imtotex-vit
- Dataset de entrenamiento: https://huggingface.co/datasets/yuntian-deng/im2latex-100k
- Encoder base: https://huggingface.co/google/vit-base-patch16-224-in21k
- Repositorio fuente (referenciado en la model card): `backend/app/preprocess.py` en el repositorio del proyecto (URL no disponible)
