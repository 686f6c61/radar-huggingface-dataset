# cyttic/exp42-crnn-p3augft-aug-letters12-f1k3p-seed43

## Resumen

`exp42-crnn-p3augft-aug-letters12-f1k3p-seed43` es un modelo de reconocimiento óptico de caracteres para escritura hebrea histórica, concretamente sobre el corpus documental Pinkas, desarrollado por el autor de Hugging Face `cyttic`. Se trata de un lector CRNN (red neuronal convolucional recurrente) con capa de salida CTC, pensado para transcribir líneas de manuscritos hebreos de distinta naturaleza (registros comunitarios, anotaciones y textos históricos escaneados).

El modelo no es un modelo de lenguaje generativo: es un sistema de visión artificial especializado en lectura de texto en imagen (OCR de línea), afinado a partir del checkpoint `cyttic/exp42-crnn-p3pre-aug-pinkasglyph-f1k12p-llmgen-50k` con 83 líneas reales del corpus Pinkas procedentes de 3 páginas de adaptación. El checkpoint se entrenó con aumentación de datos propia del autor (`exp42_pinkas/pinkas_augment.py`, rotación fold 1) y semilla 43.

Su relevancia es limitada pero concreta: ocupa el hueco de los modelos experimentales de OCR para hebreo histórico, un dominio con pocos modelos públicos y donde el corpus Pinkas (Rabaev et al., Zenodo 2019, licencia CC-BY-4.0) es una referencia habitual. Se distribuye en `safetensors` con licencia MIT y un tamaño real de pesos muy pequeño, lo que permite ejecutarlo en hardware doméstico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (red convolucional recurrente) con decodificacion CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision/OCR; decodificacion CTC de secuencia de caracteres) |
| Tipos de cuantizacion | no disponible (los pesos se publican en safetensors sin cuantizar de forma explicita) |
| Idiomas soportados | hebreo (corpus Pinkas); no se declaran otros idiomas en los metadatos |
| Licencia | MIT (datos de entrenamiento Pinkas: CC-BY-4.0) |
| Formato de pesos | safetensors (`model.safetensors`) |

## Arquitectura y entrenamiento

El modelo sigue un esquema CRNN clásico para OCR de línea: extractor de características convolucional sobre la imagen de línea, capa recurrente (LSTM/GRU bidireccional, según la arquitectura base del proyecto) y cabeza CTC que predice la secuencia de caracteres sin necesidad de segmentación previa. El checkpoint es un ajuste fino (`finetune`) del modelo `cyttic/exp42-crnn-p3pre-aug-pinkasglyph-f1k12p-llmgen-50k` con 83 líneas reales de Pinkas procedentes de 3 páginas de adaptación.

El entrenamiento usa aumentación de datos activada en tiempo de entrenamiento (`exp42_pinkas/pinkas_augment.py`), con rotación fold 1. Las páginas retenidas como held-out son `pinkas:Page 130_2`, `pinkas:Page 115_1`, `pinkas:Page 121_2`, `pinkas:Page 130_1`, `pinkas:Page 107_1` y `pinkas:Page 122_1`. La semilla empleada es 43. No se proporcionan datos sobre número total de tokens/imágenes de entrenamiento, composición completa del dataset, ni uso de RLHF/DPO (no aplica a un modelo CTC).

## Capacidades

- Reconocimiento de texto hebreo en imágenes de línea manuscrita, con decodificación greedy (configuración indicada por el autor para el conjunto de evaluación).
- Transcripción de secuencias de caracteres sin segmentación previa de palabras o glifos (decodificación CTC).
- Ajuste y adaptación a estilo de escritura: el checkpoint está afinado sobre líneas reales del corpus Pinkas.
- Robustez a variaciones de rotación, gracias al esquema de aumentación con rotación fold 1.
- Capacidad multi-página: soporta workflow de proceso por líneas, alimentando páginas segmentadas previamente.
- No dispone de tool calling, function calling, soporte de agentes ni razonamiento multi-turno.
- No dispone de capacidades de visión generalista (no es un modelo de lenguaje multimodal, sino un OCR especializado).
- Sin capacidades multilingües declaradas más allá del hebreo del corpus.

## Casos de uso

- Digitalización de registros comunitarios hebreos: el modelo transcribe líneas de manuscritos escaneados de los archivos Pinkas; su entrenamiento sobre ese corpus lo hace especialmente adecuado para registros con anotaciones administrativas y caligrafía histórica.
- Procesamiento de archivos históricos con OCR parcial: se puede integrar como componente en pipelines que segmentan la página en líneas y luego pasan cada recorte al CRNN; el CER 0.1469 en dev indica un rendimiento útil para tareas de búsqueda sobre texto y no para transcripción literal perfecta.
- Indexación y búsqueda full-text sobre documentos hebreos antiguos: los errores de OCR toleran una búsqueda aproximada o con corrección ortográfica, permitiendo localizar entradas concretas en colecciones digitales.
- Investigación en paleografía cuantitativa: el modelo permite obtener transcripciones masivas sobre un conjunto de páginas retenidas para alimentar análisis estadísticos de vocabulario o estilometría.
- Entrenamiento incremental en dominios cercanos: al ser un checkpoint pequeño y afinable, funciona como base para adaptaciones a otros corpus hebreos históricos con pocas decenas de líneas nuevas, como en este propio experimento con 83 líneas.
- Evaluación comparativa de modelos OCR históricos: sirve como baseline reproducible (semilla 43 y páginas dev explícitas) para medir mejoras de augmentación, arquitectura o técnicas de preprocesado.
- Integración con visores de archivos: al ser un modelo ligero, puede desplegarse en servicios modestos para mostrar transcripciones preliminares al investigador, con la advertencia de error moderado en WER (0.4843).

## Benchmarks y rendimiento

Los únicos resultados publicados por el autor son sobre el conjunto de validación (3 páginas, 108 líneas, contraste estirado, decodificación greedy):

| Conjunto | Métrica | Valor |
|---|---|---|
| Dev (3 páginas, 108 líneas) | CER | 0.1469 |
| Dev (3 páginas, 108 líneas) | WER | 0.4843 |

No se han publicado resultados comparativos con otros modelos OCR (por ejemplo, modelos de OCR para hebreo o modelos generalistas) en la información disponible. El autor no reporta cifras de benchmarks estándar tipo MMLU, HumanEval o GSM8K, que no aplican a un OCR.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB para pesos en fp32 (5,3 M parámetros); con procesamiento por línea, el freeing de tensores intermedios es reducido, del orden de unos pocos cientos de MB si el batch es pequeño.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU sin problema dado el tamaño del modelo. En GPU convencional, cualquier tarjeta con al menos 2 GB de memoria es suficiente (GTX 1650, RTX 3060, etc.), así como NVIDIA T4, L4, A100 o H100 si ya forman parte de la infraestructura existente.
- Cabe en consumer GPU: sí, holgadamente, en cualquier GPU doméstica contemporánea.
- Opciones de despliegue: el formato safetensors se puede cargar con PyTorch; no se documenta exportación a GGUF, ni integración específica con vLLM, TGI, Ollama o llama.cpp, dado que es un modelo OCR y no un LLM.
- Latencia y throughput estimados: no disponibles; el autor no publica medidas. Dada la naturaleza secuencial CTC y el tamaño del modelo, la latencia esperada por línea es baja, pero no hay cifra oficial.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `cyttic/exp42-crnn-p3augft-aug-letters12-f1k3p-seed43` | CRNN CTC OCR hebreo | 5,3 M | no aplica | MIT | Hugging Face, repo pequeño (0,0 GB informado) |
| `cyttic/exp42-crnn-p3pre-aug-pinkasglyph-f1k12p-llmgen-50k` (checkpoint base citado por el autor) | CRNN CTC OCR hebreo preentrenado | no disponible | no aplica | no disponible en la información dada | citado como origen del finetune |
| Otros modelos OCR para hebreo histórico | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información de modelos comparables adicionales en el material proporcionado; se recomienda consultar la model card del checkpoint base para comparar el efecto del finetune y de la aumentación.

## Limitaciones y advertencias

- Es un modelo experimental (identificado como "pinkas pilot exp42"), sin usuarios ni descargas registradas en el momento de la consulta: no hay validación comunitaria de su comportamiento.
- El ajuste fino se hizo sobre solo 83 líneas reales de 3 páginas; la transferencia a otras páginas del corpus Pinkas o a otros corpus hebreos no está validada más allá del conjunto dev.
- El WER de 0.4843 es alto: la transcripción a nivel de palabra contiene errores significativos, por lo que no es apto para tareas que requieran transcripción literal exacta (edición crítica, publicación facsimilar).
- Riesgo de alucinación en sentido OCR: el modelo pueden emitir caracteres o secuencias plausibles pero incorrectas en pasajes degradados, manchas o caligrafía atípica; con CTC no existe mecanismo de abstención.
- Sesgos de dominio: el modelo está sesgado a la caligrafía y a las convenciones ortográficas del corpus Pinkas de entrenamiento.
- Restricción de licencia: los pesos usan MIT, pero los datos Pinkas se distribuyen bajo CC-BY-4.0 y requieren atribución a Rabaev, Kurar Barakat, El-Sana (Zenodo 2019) en cualquier trabajo derivado o publicación que use el modelo.
- No hay información sobre el tratamiento de páginas no hebreas o multilingües; no se puede asumir comportamiento correcto fuera del dominio hebreo histórico.
- El tamaño del repo reportado es 0,0 GB, lo que sugiere que los artefactos pueden estar referenciados mediante LFS o que el contenido es mínimo; conviene verificar la descarga completa antes de usarlo en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p3augft-aug-letters12-f1k3p-seed43
- Checkpoint base citado por el autor: https://huggingface.co/cyttic/exp42-crnn-p3pre-aug-pinkasglyph-f1k12p-llmgen-50k
- Corpus Pinkas (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019, CC-BY-4.0): enlace no disponible en la información proporcionada; localizable en Zenodo con el título *The Pinkas Dataset*.
- Repositorio o código de aumentación `exp42_pinkas/pinkas_augment.py`: no disponible como URL en la información proporcionada.
