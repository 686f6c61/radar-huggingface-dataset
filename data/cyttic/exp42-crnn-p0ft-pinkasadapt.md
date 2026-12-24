# cyttic/exp42-crnn-p0ft-pinkasadapt

## Resumen

`exp42-crnn-p0ft-pinkasadapt` es un modelo de reconocimiento de texto en imágenes (OCR de línea) basado en una red neuronal convolucional recurrente (CRNN) con decodificación CTC. Lo publica el usuario `cyttic` dentro de su serie de experimentos `exp42` y corresponde al run `crnn_p0ft_s42`, un ajuste fino (finetune) del checkpoint `cyttic/exp42-crnn-p0pre-human10bi-hhdgeom-llmgen-50k` con semilla 42 sobre 564 líneas reales del manuscrito Pinkas repartidas en 18 páginas de adaptación.

El modelo resuelve la transcripción de líneas manuscritas en hebreo (dataset Pinkas de Rabaev, Kurar Barakat y El-Sana, Zenodo 2019) y reporta en las páginas de desarrollo (3 páginas, 108 líneas, con estirado de contraste y decodificación greedy) un CER de 0,1723 y un WER de 0,5509. Es relevante para la comunidad de HTR (handwritten text recognition) histórica por ser un ejemplo reproducible de adaptación de dominio con pocas líneas etiquetadas y por publicar artefactos de evaluación (`results.json`, `dev_predictions.tsv`, log de entrenamiento) junto a los pesos.

Con 5.329.926 parámetros y un repositorio de tamaño prácticamente nulo (0,0 GB en los metadatos del Hub), es un modelo compacto orientado a inferencia en CPU o GPU de gama baja, no a un asistente generativo. La licencia CC-BY-NC-SA-4.0 restringe el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (CNN + capa recurrente) con decodificacion CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision/OCR por lineas, sin ventana de contexto textual) |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors en precision de entrenamiento) |
| Idiomas soportados | no disponible en metadatos; el dato de entrenamiento son lineas manuscritas del dataset Pinkas (escritura hebrea historica) |
| Licencia | CC-BY-NC-SA-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un CRNN con decodificacion CTC: un extractor convolutional procesa la imagen de la linea de texto y una capa recurrente modela la secuencia antes de la proyeccion a caracteres, que se decodifica con CTC greedy en la evaluacion reportada. No hay datos publicados sobre el numero de capas convolucionales, el tipo de celda recurrente (LSTM/GRU) ni las dimensiones internas.

El entrenamiento es un ajuste fino del checkpoint `cyttic/exp42-crnn-p0pre-human10bi-hhdgeom-llmgen-50k` con semilla 42 sobre 564 lineas reales de 18 paginas de adaptacion del dataset Pinkas (Rabaev, Kurar Barakat y El-Sana, Zenodo 2019, licencia CC-BY-4.0). No se informa del numero de tokens, de si hubo preentrenamiento adicional o de tecnicas de regularizacion; el repositorio incluye el log de entrenamiento, `results.json` y `dev_predictions.tsv` para inspeccion. La evaluacion se hace sobre 3 paginas de desarrollo (108 lineas) con estirado de contraste aplicado y decodificacion greedy.

## Capacidades

- Reconocimiento de texto manuscrito linea a linea (OCR/HTR) sobre imagenes del dataset Pinkas.
- Transcripcion de escritura hebrea historica de libros de actas comunitarios (Pinkas).
- Decodificacion CTC greedy para convertir la salida secuencial del CRNN en cadenas de caracteres.
- Evaluacion reproducible con CER y WER sobre un conjunto de desarrollo publicado.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision general de imagenes, audio ni modo thinking.
- No se documenta capacidad multilingue mas alla del corpus de entrenamiento.

## Casos de uso

- Digitalizacion de libros de actas comunitarios (Pinkas): el modelo transcribe lineas manuscritas en hebreo historico, lo que permite indexar y buscar contenido en archivos judios de la diaspora con un modelo de solo 5,3 M de parametros que cabe en CPU.
- Investigacion en HTR historica: el repositorio incluye `dev_predictions.tsv` y `results.json`, de modo que sirve como linea base reproducible para comparar estrategias de adaptacion de dominio (pocas lineas, contraste estirado) frente a otros runs de la serie `exp42`.
- Pipeline de post-procesado de OCR con LLM: las lineas transcritas por el CRNN pueden pasarse a un modelo de lenguaje para correccion ortografica o normalizacion, aprovechando que la salida es texto plano por linea.
- Etiquetado asistido de nuevos corpus: dado su bajo coste de inferencia, puede preanotar lineas de manuscritos similares antes de la revision humana, reduciendo el esfuerzo de anotacion.
- Despliegue en entornos con recursos limitados: al tener 5,3 M de parametros y pesos safetensors, puede ejecutarse en una CPU domestica o en un portatil sin GPU para procesos por lotes de digitalizacion.
- Educacion y demostracion de OCR con CTC: por su tamano reducido y sus artefactos publicados, es util en materiales docentes para explicar CRNN, CTC y adaptacion de dominio con conjuntos pequenos.

## Benchmarks y rendimiento

Datos publicados en la model card para las 3 paginas de desarrollo (108 lineas, estirado de contraste, decodificacion greedy):

| Metrica | Valor |
|---|---|
| CER | 0,1723 |
| WER | 0,5509 |
| Lineas de desarrollo | 108 |
| Paginas de desarrollo | 3 |
| Lineas de adaptacion | 564 (18 paginas) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u equivalentes) en la informacion disponible, ni comparaciones con otros sistemas HTR.

## Requisitos de hardware

- VRAM estimada: no disponible; con 5,3 M de parametros en safetensors, los pesos ocupan del orden de decenas de MB, por lo que la memoria necesaria para pesos es minima y el grueso del consumo depende del tamano del lote y de las imagenes de entrada.
- GPU recomendadas: no se especifica ninguna; el modelo es lo bastante pequeno para ejecutarse en cualquier GPU consumer o incluso en CPU.
- Cabe en GPU consumer: si, por tamano de parametros; no hay cifras publicadas de VRAM ni de latencia.
- Opciones de despliegue: no se documenta ninguna en la model card; al ser un CRNN con pesos safetensors, el despliegue dependera del codigo de entrenamiento del autor, que no se detalla. No hay ficheros GGUF ni integracion declarada con llama.cpp, Ollama, vLLM o TGI (estas herramientas no estan orientadas a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos de modelos comparables de la misma categoria (CRNN CTC para Pinkas/HTR hebrea) ni de sus metricas. La unica referencia directa es el checkpoint del que deriva este ajuste fino:

| Modelo | Parametros | Contexto | Licencia | Uso como base |
|---|---|---|---|---|
| `cyttic/exp42-crnn-p0pre-human10bi-hhdgeom-llmgen-50k` | no disponible | no disponible | no disponible | Checkpoint de partida del finetune |
| `cyttic/exp42-crnn-p0ft-pinkasadapt` | 5.329.926 | no disponible | CC-BY-NC-SA-4.0 | Modelo adaptado a Pinkas |

Alternativas de la misma tarea no disponibles en la busqueda.

## Limitaciones y advertencias

- Licencia CC-BY-NC-SA-4.0: prohibido el uso comercial y obligacion de compartir bajo la misma licencia las obras derivadas; ademas exige atribucion.
- El conjunto de evaluacion es muy pequeno (3 paginas, 108 lineas) y con preprocesado especifico (estirado de contraste) y decodificacion greedy, por lo que el CER de 0,1723 y el WER de 0,5509 pueden no trasladarse a otros manuscritos o condiciones de imagen.
- El WER de 0,5509 indica que aproximadamente la mitad de las palabras presentan al menos un error; no es adecuado como transcripcion final sin revision humana.
- Riesgo de alucinacion y confusion de caracteres en escritura historica hebrea: el modelo genera secuencias incluso ante lineas degradadas, sin mecanismo de abstenccion.
- Solo se documenta entrenamiento/adaptacion sobre el dataset Pinkas; no hay evidencia de generalizacion a otros idiomas, tipografias impresas, documentos modernos ni a otras colecciones manuscritas.
- El repositorio de metadatos del Hub indica un tamano de 0,0 GB, lo que sugiere que la informacion de tamano real puede no estar actualizada.
- No se publican datos de sesgo, composicion demografica del corpus ni evaluacion de robustez.
- Ausencia de documentacion de despliegue: no hay instrucciones de inferencia en la model card, por lo que integrarlo en produccion requiere reconstruir el pipeline de preprocesado y decodificacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p0ft-pinkasadapt
- Checkpoint base: https://huggingface.co/cyttic/exp42-crnn-p0pre-human10bi-hhdgeom-llmgen-50k
- Dataset Pinkas: Rabaev, Kurar Barakat, El-Sana, *The Pinkas Dataset*, Zenodo 2019 (CC-BY-4.0); no se proporciona URL directa en la informacion disponible.
- PDF y demos: no disponibles.
