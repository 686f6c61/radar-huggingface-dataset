# cyttic/exp45-vit-pinkas-ft-k3p-p3-old-seed43

## Resumen

`exp45-vit-pinkas-ft-k3p-p3-old-seed43` es un modelo de reconocimiento de texto manuscrito (OCR de línea completa, lectura CTC) afinado por el usuario cyttic a partir de su propio checkpoint base `cyttic/exp45-vit-pinkas-pre-k3p-p3`, con semilla 43. El modelo parte de una arquitectura ViT (Vision Transformer) con cabeza CTC y se ha especializado en transcribir manuscrito histórico del corpus Pinkas, un conjunto de manuscritos hebreos de la colección Pinkas de la Universidad Ben-Gurion.

La relevancia del modelo es acotada pero clara: es un experimento de investigación sobre lectura automática de manuscritos hebreos históricos, un dominio con muy pocos modelos públicos de línea completa. El entrenamiento se realizó con técnicas de aumento de datos propias del autor (`pinkas_augment.py`) sobre tan solo 83 líneas reales de 3 páginas, lo que configura un escenario de fine-tuning de bajo recurso y alto riesgo de sobreajuste.

El checkpoint declara 88.496.664 parámetros en `model.safetensors`, un tamaño de repositorio de 0,4 GB, licencia MIT y cero descargas en el momento de la consulta. No hay pipeline declarado en el Hub, y la model card no especifica idiomas, cuantizaciones ni detalles de contexto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT) con cabeza CTC para transcripcion de lineas manuscritas |
| Parametros totales | 88.496.664 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision por imagen de linea, sin ventana de contexto textual) |
| Tipos de cuantizacion | no disponible (solo se distribuyen pesos en safetensors; no hay GGUF ni cuantizaciones publicadas) |
| Idiomas soportados | no disponibles en la model card (los datos de entrenamiento son manuscrito historico del corpus Pinkas, presumiblemente hebreo) |
| Licencia | MIT |
| Formato de pesos | safetensors (`model.safetensors`), acompanado de `results.json`, `dev_predictions.tsv` y log de entrenamiento |

## Arquitectura y entrenamiento

El modelo es un ViT para OCR de linea con decodificacion CTC. La rama de vision procesa una imagen de linea de texto manuscrito y la cabeza CTC emite la secuencia de caracteres sin necesidad de segmentacion previa. No se documenta en la model card el numero de capas, dimensiones del patch ni tamaño de la secuencia de salida, solo el total de parámetros (88,5 M).

El entrenamiento consistió en un fine-tuning del checkpoint `cyttic/exp45-vit-pinkas-pre-k3p-p3` sobre 83 líneas reales procedentes de 3 páginas del corpus Pinkas, con semilla 43 y prefix del experimento `ft_k3p_P3_old_s43`. Se aplicó aumento de datos definido en `exp42_pinkas/pinkas_augment.py`. La partición de validación es de 3 páginas (108 líneas), con contraste estirado y decodificacion codiciosa (greedy). No se menciona RLHF, DPO ni otros métodos de alineación (no proceden en OCR). El dato de entrenamiento original procede del Pinkas Dataset (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019, CC-BY-4.0).

## Capacidades

- Reconocimiento de texto manuscrito a nivel de linea (OCR de linea completa) con decodificacion CTC.
- Generacion directa de transcripciones sin segmentacion explícita de caracteres o palabras.
- Especializacion en escritura manuscrita histórica hebrea del corpus Pinkas.
- Soporte de tool calling / function calling: no disponible (no es un modelo de lenguaje generativo).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles.
- Cualquier capacidad especial (modo pensamiento, vision general, audio): no disponible; la vision se limita a lectura de linea manuscrita.

## Casos de uso

- Digitalizacion de archivos Pinkas en proyectos de humanidades digitales: el modelo transcribe lineas manuscritas directamente a texto, lo que permite llenar metadatos sin transcripcion manual linea a linea. Su ajuste al dominio Pinkas y la baja sobrecarga de imagen-a-texto lo hacen util para lotes homogeneos.
- Investigación de reconocimiento de manuscrito hebreo de bajo recurso: sirve como referencia para experimentos de fine-tuning con pocas líneas (83 en este caso) y aumento de datos, con la reproductibilidad que dan la semilla y los logs incluidos.
- Construccion de un pipeline OCR de linea para manuscritos historicos: al procesar imagenes de linea en lotes, puede integrarse en un pipeline con deteccion previa de lineas (por ejemplo, segmentacion de pagina) y postprocesado de transcripcion.
- Analisis de calidad de datos mediante `dev_predictions.tsv` y `results.json`: permite auditar exactamente qué lineas fallan y comparar con modelos base o configuraciones alternativas de augmentacion.
- Evaluacion comparativa de checkpoints: el autor mantiene una familia de experimentos (exp42/exp45, prefijos `ft_k3p_*`, semillas), por lo que se puede usar este checkpoint como punto de comparacion reproducible frente a `cyttic/exp45-vit-pinkas-pre-k3p-p3`.
- Prototipado de lectura de documentos para manuscritos de tipo Pinkas: util en entornos de investigación donde se necesita un modelo pequeño (88,5 M parámetros) y de licencia permisiva (MIT) para ejecutar en hardware modesto.

## Benchmarks y rendimiento

La model card reporta metricas de validacion sobre 3 paginas (108 lineas), con contraste estirado y decodificacion greedy:

| Metrica | Valor | Configuracion |
|---|---|---|
| CER (Character Error Rate) | 0.2121 | 3 paginas / 108 lineas, contraste estirado, greedy |
| WER (Word Error Rate) | 0.6432 | 3 paginas / 108 lineas, contraste estirado, greedy |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El unico resultado cuantitativo es la metrica de validacion anterior.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; con 88,5 M parámetros y pesos en safetensors (repo de 0,4 GB, incluyendo ficheros no-pesos), la inferencia en float32 ronda ~0,35 GB de pesos; en float16 ~0,18 GB. No hay cuantizaciones publicadas.
- GPU recomendadas: ninguna indicada. Por tamano, cualquier GPU con >=1 GB de VRAM libre es suficiente para el modelo en float16; no se confirma la recomendacion del autor.
- Cabe en GPU consumer: si, por tamano; no hay confirmacion oficial de compatibilidad con GPU concretas.
- Opciones de despliegue: no disponibles; no se distribuyen ficheros GGUF ni configuraciones para vLLM, llama.cpp, Ollama o TGI. Al ser un ViT de vision, requeriria un backend de vision de PyTorch/transformers específico.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se conocen modelos comparables publicados en la informacion proporcionada. El propio autor tiene el checkpoint base (`cyttic/exp45-vit-pinkas-pre-k3p-p3`) del que deriva esta version, pero no se han obtenido datos de benchmark de ese modelo en la informacion disponible.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| exp45-vit-pinkas-ft-k3p-p3-old-seed43 | 88.496.664 | no disponible | MIT | Hugging Face, 0 descargas |
| cyttic/exp45-vit-pinkas-pre-k3p-p3 (base del que parte) | no disponible | no disponible | no disponible | Hugging Face |
| Otros modelos similares | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El fine-tuning se realizo sobre solo 83 lineas reales de 3 paginas: el riesgo de sobreajuste es alto y la generalizacion a paginas, estilos de escritura o documentos distintos del corpus Pinkas no esta validada.
- Las metricas reportadas (CER 0.21, WER 0.64) son altas para uso productivo: el WER de 0.64 implica que casi dos tercios de las palabras salen mal transcritas en el conjunto de validacion, y el conjunto de validacion tiene solo 108 lineas.
- La evaluacion se hizo con contraste estirado y decodificacion greedy; no hay datos para otras condiciones de imagen (rotacion, ruido, deterioro) ni con beam search.
- No se documentan sesgos, aunque el corpus fuente (Pinkas Dataset, CC-BY-4.0) condiciona el dominio linguistico e historico del modelo.
- Riesgo de alucinacion en OCR: con CTC y pocas líneas de entrenamiento, el modelo puede producir caracteres o palabras plausibles no presentes en la imagen; no hay datos sobre tasas especificas.
- Restricciones de licencia: MIT, permisiva para uso comercial, pero los datos de entrenamiento proceden del Pinkas Dataset bajo CC-BY-4.0, que exige atribucion; ademas, el propio corpus pueda tener condiciones de uso adicionales no analizadas.
- No hay pipeline ni cuantizaciones en el Hub, lo que complica el despliegue directo con backends estandar (vLLM, llama.cpp, Ollama).
- Advertencia de reproducibilidad: la model card no documenta hiperparametros del fine-tuning ni la configuracion de augmentacion, solo referencia el script `exp42_pinkas/pinkas_augment.py`.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp45-vit-pinkas-ft-k3p-p3-old-seed43
- Checkpoint base: https://huggingface.co/cyttic/exp45-vit-pinkas-pre-k3p-p3
- Corpus Pinkas (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019, CC-BY-4.0): no disponible el enlace directo en la informacion proporcionada
- Paper: no disponible
- Repositorio de codigo: no disponible
- Demo: no disponible
