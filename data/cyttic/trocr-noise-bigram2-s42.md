# cyttic/trocr-noise-bigram2-s42

## Resumen

trocr-noise-bigram2-s42 es un modelo de reconocimiento óptico de caracteres (OCR) basado en la arquitectura TrOCR (vision-encoder-decoder) y publicado por el usuario cyttic en Hugging Face. Se trata de un ajuste fino (fine-tuning) del modelo cyttic/exp2-frozen-benyehuda-cont, que a su vez parece derivar de un TrOCR preentrenado adaptado a escritura hebrea (por la referencia "benyehuda" en el nombre del modelo base). El modelo resuelve la tarea de transcripción imagen-a-texto: recibe una imagen de una línea de texto y genera la secuencia de caracteres correspondiente.

El modelo tiene 299.495.168 parámetros (aproximadamente 300 millones) y un tamaño de repositorio de 3,6 GB, lo que sugiere pesos en precisión completa (fp32) o con múltiples ficheros de safetensors. La nomenclatura "noise" y "bigram2" en el identificador indica que el ajuste se realizó sobre datos con ruido y probablemente con una estrategia de decodificación o datos aumentados basada en bigramas; el sufijo "s42" corresponde a la semilla 42 empleada en el entrenamiento.

La relevancia de este modelo es acotada pero concreta: es un checkpoint experimental de OCR con métricas de evaluación publicadas (CER de 0,0215 y WER de 0,0622 sobre el conjunto de validación), licencia MIT y compatibilidad con la librería transformers, lo que facilita su integración en pipelines de digitalización de documentos. No obstante, la model card está generada automáticamente y carece de información sobre el conjunto de datos, los idiomas soportados y los usos previstos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-encoder-decoder (TrOCR, transformer encoder-decoder para OCR) |
| Parametros totales | 299.495.168 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (depende de la longitud máxima de secuencia del decoder de TrOCR; no declarada en la model card) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; cuantización posible vía herramientas externas, no declarada) |
| Idiomas soportados | no disponible (el nombre del modelo base sugiere hebreo, sin confirmación oficial) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es un vision-encoder-decoder de la familia TrOCR: un encoder visual tipo ViT procesa la imagen de la línea de texto y un decoder transformer autorregresivo genera la secuencia de tokens de caracteres. El modelo parte de cyttic/exp2-frozen-benyehuda-cont, un checkpoint intermedio del mismo autor, y se ha ajustado con el Trainer de Hugging Face (tag generated_from_trainer).

El entrenamiento se realizó durante 3 épocas con un total de 46.500 pasos, batch size efectivo de 16 (batch de 8 con 2 pasos de acumulación de gradiente), learning rate de 2e-5 con scheduler lineal y warmup del 10 %, optimizador AdamW fused (betas 0,9/0,999, epsilon 1e-8) y semilla 42. El conjunto de datos no se especifica ("unknown dataset" en la model card), aunque el nombre del modelo indica que se introdujo ruido y que se empleó algún esquema basado en bigramas. No se documenta el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO (poco habitual en OCR). Las versiones de framework declaradas son Transformers 5.9.0, PyTorch 2.11.0+cu128, Datasets 5.0.1 y Tokenizers 0.22.2.

## Capacidades

- Reconocimiento óptico de caracteres (OCR) de líneas de texto a partir de imágenes, con salida de texto plano.
- Pipeline image-text-to-text declarado en Hugging Face, compatible con la API de transformers.
- Entrenado con datos ruidosos ("noise"), lo que puede aportar robustez frente a imágenes degradadas, aunque no se documenta el tipo de ruido aplicado.
- No se declaran capacidades de tool calling ni function calling.
- No se declaran capacidades de agente ni razonamiento multi-paso.
- Capacidades multilingües: no disponibles; el nombre del modelo base apunta a hebreo, sin confirmación.
- No dispone de modo thinking, visión general, audio ni otras capacidades especiales más allá del OCR.

## Casos de uso

- Digitalización de documentos escaneados: el modelo transcribe líneas de texto de imágenes escaneadas con un CER de 0,0215 en validación, adecuado para pipelines de archivo y preservación documental donde se requiera texto plano extraíble.
- Procesamiento de documentos históricos o degradados: el entrenamiento con ruido ("noise" en el identificador) sugiere tolerancia a artefactos de escaneo, útil en digitalización de fondos antiguos.
- Extracción de texto en formularios y facturas: integrado como etapa OCR dentro de un pipeline de extracción de campos, alimentando después un modelo de lenguaje o reglas de negocio.
- Automatización de archivo y gestión documental: conversión masiva de PDFs escaneados a texto indexable, con la ventaja de una licencia MIT que permite uso comercial sin restricciones.
- Preprocesamiento para búsqueda semántica: generar transcripciones que alimenten índices vectoriales o motores de búsqueda sobre corpus de imágenes.
- Investigación en OCR: checkpoint reproducible (semilla 42, hiperparámetros documentados) para experimentos de comparación de estrategias de aumento de datos y decodificación.
- Etiquetado asistido de datos: uso del modelo para preanotar transcripciones que después se corrigen manualmente, reduciendo el coste de creación de datasets OCR.

## Benchmarks y rendimiento

Los únicos resultados disponibles son las métricas declaradas por el autor en la model card sobre el conjunto de evaluación. No se han publicado resultados comparativos con otros modelos en la información disponible.

| Metrica | Valor (conjunto de evaluacion) |
|---|---|
| Loss | 0,4117 |
| CER (character error rate) | 0,0215 |
| WER (word error rate) | 0,0622 |

Evolución del entrenamiento (selección de hitos):

| Epoca | Paso | Validation loss | CER | WER |
|---|---|---|---|---|
| 0,1290 | 2000 | 2,2867 | 0,2197 | 0,4316 |
| 1,0323 | 16000 | 0,6948 | 0,0461 | 0,1197 |
| 2,0645 | 32000 | 0,4640 | 0,0266 | 0,0736 |
| 3,0 | 46500 | 0,4117 | 0,0215 | 0,0622 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, ya que no aplican a un modelo OCR.

## Requisitos de hardware

- VRAM estimada para inferencia: con 299,5 M de parámetros, en fp32 los pesos ocupan aproximadamente 1,2 GB; en fp16 unos 0,6 GB; en int8 unos 0,3 GB. A ello hay que sumar la memoria del encoder visual y de las activaciones, por lo que en la práctica se recomienda al menos 2-4 GB de VRAM en fp32.
- GPU recomendadas: cualquier GPU con 4 GB o más de VRAM es suficiente; una NVIDIA T4, RTX 3060, RTX 4090 o A100 funcionan sin problema. El modelo es pequeño para los estándares actuales.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer con 4 GB o más (GTX 1650, RTX 3050, RTX 4060, etc.).
- Opciones de despliegue: transformers (pipeline image-to-text), TGI (Text Generation Inference) si se adapta la tarea, y exportación a ONNX para inferencia optimizada. llama.cpp y Ollama no son aplicables directamente por tratarse de un modelo vision-encoder-decoder con encoder visual.
- Latencia y throughput: no disponibles en la información proporcionada. Por el tamaño del modelo, se espera una latencia de decenas de milisegundos por línea de texto en GPU moderna, pero no hay mediciones publicadas.

## Comparativa con modelos similares

No se dispone de datos de rendimiento comparativos en la información proporcionada. La siguiente tabla recoge únicamente datos estructurales conocidos de alternativas de la misma categoría; los campos no confirmados se marcan como no disponibles.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| cyttic/trocr-noise-bigram2-s42 | 299,5 M | no disponible | MIT | Hugging Face |
| microsoft/trocr-base-printed | ~334 M | no disponible | MIT | Hugging Face |
| microsoft/trocr-large-printed | ~558 M | no disponible | MIT | Hugging Face |
| TrOCR-small (variantes) | ~62 M | no disponible | MIT | Hugging Face |

La comparación de rendimiento (CER/WER) entre estos modelos no está disponible en la información proporcionada; no se deben asumir cifras.

## Limitaciones y advertencias

- La model card está generada automáticamente y no documenta el conjunto de datos de entrenamiento ni de evaluación ("unknown dataset"), lo que impide evaluar la representatividad del modelo.
- El idioma y el dominio de aplicación no están confirmados oficialmente; el nombre del modelo base sugiere hebreo, por lo que su uso en castellano u otros idiomas requeriría validación previa.
- Riesgo de alucinación y de errores de transcripción en imágenes de baja calidad, manuscritos o tipografías no vistas durante el entrenamiento.
- No se documentan sesgos conocidos, pero al ser un modelo OCR los sesgos se manifestarían como diferencias de precisión entre tipos de letra, idiomas o calidades de escaneo.
- La licencia MIT permite uso comercial sin restricciones, pero el autor no ofrece garantías ni soporte; el modelo se distribuye "tal cual".
- El tamaño del repositorio (3,6 GB) es desproporcionado para 300 M de parámetros, lo que sugiere pesos redundantes o en fp32; conviene verificar los ficheros antes de desplegar.
- No hay información sobre la longitud máxima de secuencia soportada, lo que limita la planificación de pipelines con líneas de texto muy largas.
- Solo 14 descargas y 0 likes en el momento de la consulta: es un checkpoint experimental de baja adopción, sin validación independiente por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/trocr-noise-bigram2-s42
- Modelo base: https://huggingface.co/cyttic/exp2-frozen-benyehuda-cont
- Repositorio de TrOCR (referencia de arquitectura): https://github.com/microsoft/unilm/tree/master/trocr
- Paper de TrOCR: https://arxiv.org/abs/2109.10282
