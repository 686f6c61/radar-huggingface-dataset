# cyttic/exp42-crnn-p3pre-aug-pinkasglyph-cleanread-f2k3p-llmgen-50k-seed44

## Resumen

El modelo `exp42-crnn-p3pre-aug-pinkasglyph-cleanread-f2k3p-llmgen-50k-seed44`, publicado por el usuario `cyttic` en Hugging Face, es un modelo de reconocimiento optico de caracteres (OCR) basado en una red neuronal recurrente convolucional (CRNN) con funcion de perdida CTC. Se ha entrenado desde cero sobre un conjunto sintetico de glifos denominado `cyttic/heb-pinkasglyph-cleanread-f2k3p-llmgen-50k`, generado a partir de datos del Pinkas Dataset (manuscritos hebreos historicos), y se evalua sobre paginas reservadas del citado corpus.

Aunque la ficha se solicita con el formato generico de modelos de lenguaje, este artefacto no es un LLM: no genera texto libre, no admite chat ni tool calling y no tiene ventana de contexto conversacional. Su proposito es la transcripcion linea a linea de imagenes de manuscritos. El repositorio pesa 0.0 GB y contiene `model.safetensors` junto con ficheros de resultados y predicciones de validacion.

Los metadatos del Hub indican 5.329.926 parametros en los pesos. Con 0 descargas y 0 likes en el momento de la consulta y una licencia MIT, resulta relevante como experimento reproducible de investigacion en OCR de escritura historica, no como componente listo para produccion. El rendimiento reportado en dev es CER 0.2321 y WER 0.7010 sobre 3 paginas (108 lineas), lo que indica un margen amplio de mejora.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (convolucional + recurrente) con decodificacion CTC |
| Parametros totales | 5.329.926 (segun metadatos del Hub) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (no aplica: modelo de vision por linea de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible en la model card; el dataset de origen es de manuscritos hebreos (Pinkas Dataset) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La model card describe el modelo como un "crnn CTC reader" entrenado "from scratch" (pretrain desde cero), con semilla 44, dentro de una tanda de experimentos denominada Pinkas pilot (exp42) y una ejecucion identificada como `read_f2_pre_s44`. El entrenamiento utiliza el conjunto sintetico `cyttic/heb-pinkasglyph-cleanread-f2k3p-llmgen-50k`, con aumentado de datos activado en tiempo de entrenamiento (modulo `exp42_pinkas/pinkas_augment.py`). El detalle activado de la augmentation es una rotacion configurada como "A1 rotation fold 2".

La validacion se realiza sobre paginas reservadas (held-out) del corpus: pinkas:Page 112_2, pinkas:Page 127_2, pinkas:Page 131_1, pinkas:Page 116_2, pinkas:Page 105_2 y pinkas:Page 113_1. El split de desarrollo consta de 3 paginas y 108 lineas, con preprocesado de estirado de contraste y decodificacion greedy. No se detallan en la informacion disponible el numero de tokens (en el sentido de muestras/pasos), la composicion del dataset sintetico, la profundidad de las capas convolucionales o recurrentes, ni si hubo etapas de ajuste fino o RL. Tampoco se indica si existe un tokenizador o alfabeto de caracteres explicitamente documentado.

## Capacidades

- Reconocimiento de texto en imagenes (OCR) de lineas de manuscritos, mediante decodificacion CTC con estrategia greedy en la evaluacion reportada.
- Transcripcion de escritura historica de estilo Pinkas (manuscritos hebreos), segun el dataset de entrenamiento.
- Procesamiento de paginas con preprocesado de imagen (estirado de contraste documentado en la evaluacion).
- Aumentado de datos en entrenamiento como mecanismo de robustez frente a variaciones geometricas (rotacion).
- No se documentan otras capacidades: no hay soporte de tool calling, agentes, multi-step reasoning, vision de proposito general, audio ni modo de razonamiento.

## Casos de uso

- Digitalizacion de registros manuscritos historicos: el modelo puede integrarse en una pipeline de escaneo y segmentacion por lineas para transcribir registros de libros Pinkas, con la advertencia de que la tasa de error reportada (CER 0.2321) exige revision humana posterior.
- Investigacion en OCR de escritura semitica: sirve como linea base reproducible (CRNN + CTC, semilla y dataset documentados) para comparar estrategias de augmentation y generacion sintetica de glifos.
- Generacion de predicciones de validacion para auditoria: el repositorio incluye `dev_predictions.tsv`, que permite analizar errores por linea y calibrar umbrales de confianza en un flujo de post-procesado.
- Etapas de pre-anotacion en proyectos de archivado: se puede usar para proponer transcripciones iniciales que luego un paleografo valida, reduciendo el coste frente a la transcripcion manual completa.
- Experimentos de transferencia y fine-tuning: al ser un modelo pequeno (5.3 M de parametros) y con licencia MIT, es adecuado para ajuste especifico sobre nuevas colecciones documentales de un archivo concreto.
- Pruebas sinteticas de estres: al haberse entrenado con glifos generados (dataset sintetico con nombre `llmgen`), permite estudiar la brecha entre datos sinteticos y manuscritos reales en un caso controlado.
- Benchmark interno de segmentacion previa: puede emplearse para evaluar si una mejora en la deteccion de lineas se traduce en reduccion de CER/WER bajo un lector fijo.

## Benchmarks y rendimiento

| Conjunto | Metrica | Valor |
|---|---|---|
| Dev (3 paginas, 108 lineas, contraste estirado, decodificacion greedy) | CER | 0.2321 |
| Dev (3 paginas, 108 lineas, contraste estirado, decodificacion greedy) | WER | 0.7010 |

No se han publicado resultados de benchmarks adicionales (por ejemplo, comparativas con modelos similares de OCR) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Con 5.329.926 parametros en precision de 32 bits el peso bruto seria de unos 21 MB, y de unos 11 MB en fp16; el consumo real lo determinaria la resolucion de entrada de las imagenes, que no se documenta.
- GPU recomendadas: no disponible. Por tamano, cabe en cualquier GPU consumer actual; incluso es viable en CPU.
- Compatibilidad con GPU consumer: practicamente cualquier tarjeta consumer reciente (por encima de 4 GB de VRAM) deberia ser suficiente, aunque no hay mediciones publicadas que lo confirmen.
- Opciones de despliegue: no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI; al no ser un modelo de lenguaje, estas herramientas no aplican. El formato `safetensors` permite carga con las librerias estandar de aprendizaje profundo (PyTorch, entre otras), aunque el codigo de inferencia del CRNN no se incluye en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `cyttic/exp42-crnn-p3pre-aug-pinkasglyph-cleanread-f2k3p-llmgen-50k-seed44` | 5.329.926 | no disponible (no aplica) | CER 0.2321 / WER 0.7010 en dev (3 paginas) | MIT | Hugging Face, 0 descargas |
| Alternativas de OCR historico | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han identificado en la informacion proporcionada modelos comparables de la misma categoria (lectores CRNN-CTC para escritura Pinkas) con metricas publicadas.

## Limitaciones y advertencias

- Rendimiento limitado: el CER de 0.2321 y el WER de 0.7010 sobre 108 lineas indican que cerca de una de cada cuatro letras y mas de dos de cada tres palabras presentan error; no es apto para produccion sin revision humana.
- Evaluacion reducida: la validacion se hace sobre 3 paginas y 108 lineas, con estirado de contraste y decodificacion greedy; la generalizacion a otras colecciones, resoluciones o condiciones de escaneo no esta contrastada.
- Sesgo de dominio: entrenado con un dataset sintetico de glifos (`heb-pinkasglyph-cleanread`) y con augmentation de rotacion concreta; el comportamiento fuera de ese dominio (otras manos, tintas, idiomas o tipos de letra) no se ha medido.
- Idiomas no declarados: el campo de idiomas figura como no disponible; la procedencia del corpus sugiere hebreo historico, pero no hay confirmacion en metadatos.
- Ausencia de documentacion tecnica: no se publican la arquitectura detallada, el alfabeto de salida ni el codigo de inferencia completo en la informacion disponible.
- Riesgo de alucinacion: en OCR, el equivalente son errores de sustitucion de caracteres; no hay estudios de calibracion de confianza documentados.
- Repositorio con 0 descargas y 0 likes y actualizacion inmediata tras la creacion: estado experimental; no parece un artefacto estable.
- Licencia MIT sin restricciones comerciales aparentes, pero el dataset fuente (Pinkas Dataset, Zenodo 2019, CC-BY-4.0) exige atribucion; conviene revisar las condiciones del corpus original antes de uso derivado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p3pre-aug-pinkasglyph-cleanread-f2k3p-llmgen-50k-seed44
- Dataset sintetico citado: `cyttic/heb-pinkasglyph-cleanread-f2k3p-llmgen-50k` (referencia en la model card; no se proporciona URL)
- Pinkas Dataset (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019, CC-BY-4.0): referenciado en la model card, sin URL en la informacion disponible
- Ficheros en el repositorio: `model.safetensors`, `results.json`, `dev_predictions.tsv`, train log (sin URL directa en la informacion disponible)
