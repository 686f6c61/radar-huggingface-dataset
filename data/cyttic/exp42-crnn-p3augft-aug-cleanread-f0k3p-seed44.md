# cyttic/exp42-crnn-p3augft-aug-cleanread-f0k3p-seed44

## Resumen

`cyttic/exp42-crnn-p3augft-aug-cleanread-f0k3p-seed44` es un checkpoint de reconocimiento de texto manuscrito (HWR/OCR) publicado por el usuario `cyttic`. Se trata de un lector CRNN (red convolucional recurrente) con cabecera CTC, afinado sobre el modelo base `cyttic/exp42-crnn-p3pre-aug-pinkasglyph-cleanread-f0k3p-llmgen-50k-seed44` con la semilla 44. El dominio de aplicacion es el corpus historico Pinkas (registros manuscritos en hebreo de la coleccion Zenodo 2019 de Rabaev, Kurar Barakat y El-Sana).

El modelo pertenece al experimento `exp42` (run `read_f0_ft_s44`) y se ha afinado con 108 lineas reales de Pinkas procedentes de tres paginas de adaptacion, con aumento de datos activado (`exp42_pinkas/pinkas_augment.py`, fold de rotacion A1). Sobre las paginas de desarrollo (3 paginas, 108 lineas, con estirado de contraste y decodificacion greedy) obtiene CER 0,1286 y WER 0,4246, metricas que lo sitúan como un modelo de investigacion para transcripcion de manuscritos historicos mas que como un OCR generalista.

Su relevancia es acotada: es un artefacto de investigacion con 0 descargas y 0 likes en el Hub, con pesos en `safetensors` de aproximadamente 5,33 millones de parametros y licencia MIT. Resulta util como referencia reproducible de un pipeline de fine-tuning OCR sobre un corpus concreto, pero no dispone de model card con arquitectura detallada, idiomas declarados ni benchmarks comparativos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (convolucional + recurrente) con cabeza CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (dominio: manuscrito historico del corpus Pinkas) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La model card identifica el modelo como un "crnn CTC reader", es decir, una red neuronal convolucional recurrente con funcion de perdida Connectionist Temporal Classification para reconocimiento de lineas de texto sin segmentacion previa a nivel de caracter. No se detalla en la informacion disponible el numero de capas convolucionales o recurrentes, el tipo de celda (LSTM/GRU), el vocabulario de salida ni la resolucion de entrada.

El entrenamiento consiste en un fine-tuning desde el checkpoint `cyttic/exp42-crnn-p3pre-aug-pinkasglyph-cleanread-f0k3p-llmgen-50k-seed44`, con semilla 44, sobre 108 lineas reales de Pinkas extraidas de tres paginas de adaptacion. El aumento de datos estaba activado mediante el script `exp42_pinkas/pinkas_augment.py` con el fold de rotacion A1. Las paginas retenidas para evaluacion son `pinkas:Page 127_1`, `pinkas:Page 122_2`, `pinkas:Page 113_2`, `pinkas:Page 121_1`, `pinkas:Page 114_2` y `pinkas:Page 116_1`. No se especifica el numero de tokens, la composicion completa del dataset ni si se aplico RLHF o DPO (no tiene sentido en una tarea CTC de OCR). Tampoco se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Reconocimiento de lineas de texto manuscrito en imagenes, orientado al corpus historico Pinkas.
- Decodificacion CTC con estrategia greedy, segun la evaluacion reportada.
- Fine-tuning especifico sobre escritura manuscrita historica con aumento de datos (rotacion, fold A1).
- Evaluacion reproducible sobre paginas de desarrollo concretas del corpus Pinkas.
- No se documenta soporte de tool calling ni de function calling.
- No se documenta soporte de agentes ni de razonamiento multi-paso.
- No se documenta capacidad multilingue ni lista de idiomas soportados.
- No se documentan capacidades de vision general, audio ni modo de razonamiento extendido.

## Casos de uso

- Transcripcion de registros manuscritos historicos del corpus Pinkas: el modelo esta afinado sobre 108 lineas reales de este corpus, por lo que es adecuado para experimentar con lineas del mismo estilo y dominio.
- Investigacion en reconocimiento de escritura historica: sirve como punto de partida reproducible (semilla 44, hyperparametros y aumento documentados en el repositorio) para comparar variantes de CRNN+CTC.
- Reproduccion de resultados academicos: los ficheros `results.json`, `dev_predictions.tsv` y el log de entrenamiento permiten verificar el CER 0,1286 y el WER 0,4246 en las paginas de desarrollo indicadas.
- Fine-tuning posterior con datos propios: al estar en `safetensors` y con licencia MIT, puede reutilizarse como inicializacion para adaptar el lector a otras colecciones manuscritas.
- Evaluacion de tecnicas de aumento de datos: el uso del fold de rotacion A1 y del script de aumento permite aislar el efecto de la augmentation sobre el CER/WER.
- Prototipado de pipelines OCR para archivos historicos: el modelo puede integrarse en un pipeline de deteccion de lineas seguida de reconocimiento, aunque no se documenta el preprocesado exacto salvo el estirado de contraste empleado en evaluacion.
- Generacion de un baseline para comparativas: util como referencia de partida al evaluar modelos OCR mas grandes o generalistas en el mismo conjunto de paginas retenidas.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto |
|---|---|---|
| CER | 0,1286 | 3 paginas de desarrollo (108 lineas, contraste estirado, greedy) |
| WER | 0,4246 | 3 paginas de desarrollo (108 lineas, contraste estirado, greedy) |

No se han publicado resultados adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, dado que el modelo es un OCR especializado y no un modelo de lenguaje general.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible como dato explicito; con 5,33 millones de parametros el checkpoint ocupa del orden de decenas de megabytes en `safetensors`, por lo que cabria en cualquier GPU de consumo, pero no se documenta el pico de memoria durante la inferencia.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Compatibilidad con GPU de consumo: previsiblemente si, dado el tamano (5,33 M de parametros), aunque no esta confirmado con metricas.
- Opciones de despliegue: no se documentan (ni vLLM, ni llama.cpp, ni Ollama, ni TGI, ni un script de inferencia en el repo). El unico artefacto de inferencia citado es `dev_predictions.tsv`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables con los que contrastar parametros, contexto, rendimiento, licencia y disponibilidad. Como referencia interna del propio autor, existe el checkpoint base `cyttic/exp42-crnn-p3pre-aug-pinkasglyph-cleanread-f0k3p-llmgen-50k-seed44`, del que este modelo es un fine-tuning, pero no se dispone de sus metricas para comparar.

## Limitaciones y advertencias

- Modelo de investigacion con 0 descargas y 0 likes en el Hub: sin validacion externa ni uso en produccion documentado.
- Rendimiento limitado: WER de 0,4246 (casi la mitad de las palabras con error) sobre las paginas de desarrollo, por lo que no es apto para transcripcion automatica sin revision humana.
- Las metricas se reportan solo en 3 paginas y 108 lineas con preprocesado especifico (estirado de contraste) y decodificacion greedy; no hay evaluacion en condiciones distintas.
- No se declara la lista de idiomas soportados en los metadatos del Hub; el dialogo de la model card sugiere hebreo historico del corpus Pinkas.
- Riesgo de alucinacion en el sentido de inserciones y sustituciones de caracteres propias de un decodificador CTC sin modelo de lenguaje de rescoring; el WER elevado es indicativo.
- Sesgos: no documentados, pero el modelo esta entrenado sobre un corpus muy especifico y podria degradarse fuera del dominio Pinkas.
- Licencia MIT declarada; el corpus de origen Pinkas se distribuye bajo CC-BY-4.0, por lo que procede revisar las condiciones de atribucion del dataset de entrenamiento.
- No hay informacion sobre sesiones de contexto: el modelo procesa lineas, no documentos completos.
- No se documentos requisitos de preprocesado en inferencia distintos del estirado de contraste usado en la evaluacion.
- Repositorio con tamano 0,0 GB segun el Hub, pero los ficheros citados (`model.safetensors`, `results.json`, `dev_predictions.tsv`, log de entrenamiento) estan listados en la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p3augft-aug-cleanread-f0k3p-seed44
- Checkpoint base: https://huggingface.co/cyttic/exp42-crnn-p3pre-aug-pinkasglyph-cleanread-f0k3p-llmgen-50k-seed44
- Dataset Pinkas (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019, CC-BY-4.0): no se proporciona URL concreta en la informacion disponible.
- No se aportan enlaces adicionales a papers, blogs, repositorios de codigo ni demos.
