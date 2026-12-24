# cyttic/exp42-crnn-p3augft-aug-k6p-seed43

## Resumen

exp42-crnn-p3augft-aug-k6p-seed43 es un modelo de reconocimiento de texto manuscrito (OCR/HWR) basado en una red convolucional recurrente (CRNN) con decodificacion CTC, ajustado por el autor cyttic dentro de la serie experimental "exp42" (piloto Pinkas). Se trata de un finetune del checkpoint `cyttic/exp42-crnn-p3pre-aug-pinkasglyph-k6p-llmgen-50k` con semilla 43, entrenado sobre 136 lineas reales del corpus Pinkas correspondientes a 6 paginas de adaptacion.

El problema que resuelve es la transcripcion de lineas manuscritas en documentos historicos del dominio Pinkas, un conjunto de registros manuscritos hebreos publicados por Rabaev, Kurar Barakat y El-Sana (Zenodo, 2019). El modelo emplea aumento de datos en tiempo de entrenamiento para mejorar la robustez frente a la variabilidad caligrafica.

Es relevante como pieza reproducible de una linea de experimentacion (finetune + augmentation + control de semilla) sobre un corpus reducido, con metricas publicadas en paginas de desarrollo (CER 0.1436, WER 0.4768, decodificacion greedy). El modelo es pequeno (5,3 M de parametros) y su licencia CC-BY-NC-SA-4.0 restringe el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (red convolucional recurrente) con decodificacion CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de reconocimiento de lineas, no de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; sin cuantizaciones publicadas) |
| Idiomas soportados | no disponibles en metadatos; dominio Pinkas (manuscrito historico hebreo) |
| Licencia | cc-by-nc-sa-4.0 |
| Formato de pesos | safetensors |
| Pipeline | no disponible |
| Tamano del repo | 0.0 GB (aproximado por el Hub) |
| Descargas / likes | 0 / 0 |
| Creado / actualizado | 2026-12-04 / 2026-12-17 |

## Arquitectura y entrenamiento

La arquitectura es una CRNN con salida CTC: un extractor convolucional procesa la imagen de la linea manuscrita, una capa recurrente modela la secuencia de caracteristicas y la cabeza CTC produce la transcripcion sin necesidad de alineamiento previo. El checkpoint parte del modelo `exp42-crnn-p3pre-aug-pinkasglyph-k6p-llmgen-50k` y se ajusta con semilla 43 sobre 136 lineas reales del corpus Pinkas pertenecientes a 6 paginas de adaptacion.

El entrenamiento aplica aumento de datos en tiempo de ejecucion (`exp42_pinkas/pinkas_augment.py`), lo que introduce variabilidad controlada en las muestras de entrada. No se detalla en la model card el numero de tokens, la composicion exacta del dataset, el numero de epocas ni el uso de tecnicas como RLHF o DPO (no aplicables a un modelo de OCR). Los datos subyacentes provienen de *The Pinkas Dataset* (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019, CC-BY-4.0).

## Capacidades

- Reconocimiento de texto manuscrito por lineas (OCR/HWR) sobre documentos del dominio Pinkas.
- Transcripcion con decodificacion CTC greedy.
- Aumento de datos integrado en el proceso de finetune (no como capacidad de inferencia).
- No dispone de generacion de texto libre ni capacidades de razonamiento linguistico general.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidades multilingues: no disponibles/limitadas al dominio manuscrito entrenado.
- Sin capacidades de vision general, audio o thinking mode.

## Casos de uso

- Digitalizacion de registros manuscritos historicos: el modelo transcribe lineas de paginas del corpus Pinkas, util en proyectos de preservacion documental donde se requiere un lector especializado en ese estilo caligrafico.
- Linea base para experimentos de OCR comparado: al estar vinculado a una serie experimental con semilla fija, sirve como referencia reproducible para medir el efecto del augmentation y del finetune.
- Evaluacion de tecnicas de data augmentation en OCR: permite contrastar el impacto de `pinkas_augment.py` frente a checkpoints sin aumento.
- Pipeline de transcripcion asistida en archivos: combinado con un detector de lineas, se puede usar para generar transcripciones preliminares que luego un humano revisa (WER 0.4768 indica que la revision humana es necesaria).
- Investigacion en reconocimiento de escritura historica hebrea: util como componente en estudios sobre caligrafia y corpus especificos.
- Reentrenamiento y transferencia a otros dominios de manuscritos: el checkpoint puede servir de punto de partida para finetunes sobre corpus similares gracias a su tamano reducido (5,3 M de parametros).

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto |
|---|---|---|
| CER | 0.1436 | Dev, 3 paginas, 108 lineas, contrast-stretched, greedy |
| WER | 0.4768 | Dev, 3 paginas, 108 lineas, contrast-stretched, greedy |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible, por no ser aplicables al tipo de modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja dado el tamano (5,3 M de parametros; el peso en safetensors ocupa unos pocos MB). No hay datos oficiales de VRAM; estimacion orientativa por debajo de 1 GB incluyendo activaciones de imagen.
- GPU recomendadas: cualquier GPU consumer moderna (GTX 1080 Ti, RTX 2060 o superiores) es sobrada; tambien es viable en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con soporte CUDA, e incluso en CPU.
- Opciones de despliegue: no disponible informacion oficial sobre vLLM, llama.cpp, Ollama o TGI (no son formatos estandar para este tipo de modelo); probablemente se sirve con el propio codigo de inferencia del autor.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| exp42-crnn-p3augft-aug-k6p-seed43 | 5,3 M | no aplica | CER 0.1436 / WER 0.4768 (dev, 108 lineas) | CC-BY-NC-SA-4.0 | Hugging Face (cyttic) |
| exp42-crnn-p3pre-aug-pinkasglyph-k6p-llmgen-50k | no disponible | no aplica | no disponible | no disponible | Hugging Face (cyttic, checkpoint base) |
| Otros lectores CRNN/HTR genericos | no disponible | no aplica | no disponible | variable | no disponible |

No se dispone de una comparativa cuantitativa con modelos equivalentes de HTR publicados en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia CC-BY-NC-SA-4.0: prohibido el uso comercial y obligatoria la atribucion y el compartir igual.
- El modelo se ha entrenado sobre solo 136 lineas reales de 6 paginas de adaptacion, lo que limita su generalizacion fuera del dominio Pinkas.
- WER alto (0.4768) en el conjunto de desarrollo: no es apto para transcripcion sin revision humana.
- Sesgos conocidos: dependiente del estilo caligrafico y de las condiciones de imagen del corpus Pinkas; sin evaluacion de robustez fuera de ese dominio.
- Riesgo de alucinacion: en OCR se manifiesta como caracteres o palabras inexistentes; sin cuantificacion adicional.
- Idiomas soportados no declarados explicitamente en los metadatos del Hub.
- No hay informacion sobre cuantizaciones ni sobre latencia en produccion.
- Metadatos pobres (0 descargas, 0 likes, pipeline no disponible): sin senales de validacion externa de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p3augft-aug-k6p-seed43
- Checkpoint base (referenciado en la model card): https://huggingface.co/cyttic/exp42-crnn-p3pre-aug-pinkasglyph-k6p-llmgen-50k
- Dataset Pinkas (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019, CC-BY-4.0): enlace Zenodo no disponible en la informacion proporcionada
- Paper *The Pinkas Dataset*: enlace no disponible en la informacion proporcionada
