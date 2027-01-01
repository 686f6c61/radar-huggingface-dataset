# cyttic/exp42-crnn-p3pre-aug-pinkasglyph-cleansep-f0k3p-llmgen-50k-seed44

## Resumen

El modelo `cyttic/exp42-crnn-p3pre-aug-pinkasglyph-cleansep-f0k3p-llmgen-50k-seed44` es un lector OCR basado en una red neuronal convolucional recurrente (CRNN) con cabecera CTC, entrenada desde cero por el usuario `cyttic` en el marco del proyecto experimental "Pinkas pilot" (exp42), run `sep_f0_pre_s44` con semilla 44. No es un modelo de lenguaje generativo pese a la etiqueta "llmgen" en su nombre y dataset: su tarea es el reconocimiento de texto manuscrito sobre imagenes de paginas del corpus historico Pinkas.

El modelo se ha preentrenado sobre un conjunto sintetico de 50.000 muestras (`cyttic/heb-pinkasglyph-cleansep-f0k3p-llmgen-50k`) con aumento de datos activo durante el entrenamiento, y se ha evaluado sobre 3 paginas de desarrollo del corpus Pinkas (108 lineas, con estirado de contraste y decodificacion greedy), obteniendo CER 0,2442 y WER 0,7481. Las paginas de test retenidas son pinkas:Page 127_1, 122_2, 113_2, 121_1, 114_2 y 116_1.

Su relevancia es acotada: se trata de un checkpoint de investigacion con 0 descargas y 0 likes en el Hub, de 5.329.926 parametros, publicado bajo licencia MIT y con pesos en safetensors. Resulta util como referencia reproducible para experimentos de OCR sobre manuscrito historico en hebreo (dataset Pinkas, Zenodo 2019, CC-BY-4.0) y para comparar configuraciones de aumento de datos (A1 rotation, fold 0).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (CNN + RNN) con decodificacion CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision a secuencia, no LLM) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (entrenado sobre corpus Pinkas; presumiblemente hebreo historico, sin confirmar en la model card) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Se trata de un pipeline CRNN-CTC: un extractor de caracteristicas convolucional procesa la imagen de la linea o pagina y una capa recurrente modela la secuencia resultante, que se decodifica mediante CTC. El entrenamiento parte de cero ("pretrain from scratch") con semilla 44 y aumento de datos activado (`exp42_pinkas/pinkas_augment.py`), incluyendo la variante "A1 rotation fold 0". El conjunto de entrenamiento es sintetico, de 50.000 muestras, generado bajo el identificador `cyttic/heb-pinkasglyph-cleansep-f0k3p-llmgen-50k`.

La evaluacion se realiza en modo greedy sobre 3 paginas de desarrollo (108 lineas) con estirado de contraste. No se indica en la informacion disponible el numero de tokens procesados, la composicion exacta del dataset sintetico, ni si se aplicaron tecnicas de RLHF/DPO (improcedentes en un modelo CTC). No se documentan innovaciones tecnicas adicionales mas alla del esquema de aumento de datos y el particionado de paginas retenidas.

## Capacidades

- Reconocimiento de texto manuscrito (OCR) sobre imagenes de paginas y lineas del corpus Pinkas.
- Salida en forma de secuencia de caracteres decodificada por CTC en modo greedy.
- Entrenado con aumento de datos (rotacion A1 fold 0), por lo que muestra cierta robustez a variaciones geometricas.
- Sin soporte documentado de tool calling ni function calling.
- Sin soporte documentado de agentes ni razonamiento multi-paso.
- Capacidades multilingues: no disponibles; el dataset asociado ('heb-pinkasglyph') sugiere hebreo historico, pero no se confirma en la model card.
- No dispone de modo "thinking", vision generativa, audio ni generacion de texto libre: la etiqueta "llmgen" pertenece al nombre del dataset sintetico, no a una capacidad generativa del checkpoint.

## Casos de uso

- Digitalizacion de manuscritos historicos en hebreo: el modelo puede procesar lineas de paginas escaneadas del corpus Pinkas y devolver transcripciones CTC, util como linea base en proyectos de humanidades digitales.
- Reproduccion de experimentos de OCR: al incluir `results.json`, `dev_predictions.tsv` y el log de entrenamiento, permite replicar la configuracion `sep_f0_pre_s44` y comparar con otras semillas o folds.
- Evaluacion comparativa de tecnicas de aumento de datos: sirve como punto de partida para medir el impacto del aumento A1 rotation frente a configuraciones sin aumento.
- Generacion de datos sinteticos para OCR: el checkpoint puede emplearse para validar la calidad de transcripcion del set sintetico `cyttic/heb-pinkasglyph-cleansep-f0k3p-llmgen-50k` frente a paginas reales.
- Prototipado de pipelines de lectura de documentos: por su tamano reducido (5,3 M de parametros) es viable integrarlo en scripts de preprocesado y transcripcion en CPU.
- Investigacion en reconocimiento de escritura historica: util para analizar tasas de error (CER 0,2442 / WER 0,7481) en un subconjunto controlado de 108 lineas.

## Benchmarks y rendimiento

Los unicos datos publicados en la model card corresponden a la evaluacion de desarrollo (3 paginas, 108 lineas, estirado de contraste, decodificacion greedy):

| Metrica | Valor |
|---|---|
| CER (dev) | 0,2442 |
| WER (dev) | 0,7481 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un CRNN de 5,3 M de parametros, la huella en memoria es muy reducida (del orden de decenas de MB en float32), aunque no se proporciona una cifra oficial.
- GPU recomendadas: no disponibles; el tamano permite ejecucion en CPU y en cualquier GPU consumer.
- Cabe en GPU consumer: si, con margen amplio (RTX 4090, RTX 3060, etc.).
- Opciones de despliegue: no se documentan; al estar en safetensors, requiere cargar los pesos en el codigo del autor (no se publica repositorio de inferencia en la informacion disponible). No consta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cyttic/exp42-crnn-p3pre-aug-pinkasglyph-cleansep-f0k3p-llmgen-50k-seed44 | 5.329.926 | no disponible | CER 0,2442 / WER 0,7481 (dev) | MIT | Hugging Face, 0 descargas |
| Alternativas publicas de CRNN-CTC para manuscrito historico | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de resultados comparables con otros checkpoints dentro de la informacion proporcionada.

## Limitaciones y advertencias

- El checkpoint tiene 0 descargas y 0 likes en el Hub; no hay evidencia de uso externo ni validacion independiente.
- El tamano del repo es 0.0 GB segun metadatos, lo que puede indicar un empaquetado incompleto o pesos de muy bajo peso; conviene verificar la integridad de `model.safetensors` antes de usarlo en produccion.
- La evaluacion se limita a 3 paginas de desarrollo (108 lineas) con estirado de contraste y decodificacion greedy; el WER de 0,7481 indica una tasa de error elevada en transcripcion de palabras.
- Sesgos conocidos: no disponibles; el sesgo estara determinado por el dataset sintetico y el corpus Pinkas empleados.
- Riesgo de alucinacion: en un modelo CTC el riesgo se manifiesta como sustituciones e inserciones de caracteres, no como texto inventado libremente; aun asi, el CER del 24 % implica errores frecuentes.
- Limitaciones de idioma: no confirmadas; la model card no declara oficialmente los idiomas soportados.
- Licencia MIT en el modelo, pero el dataset Pinkas subyacente es CC-BY-4.0 y exige atribucion (Rabaev, Kurar Barakat, El-Sana, *The Pinkas Dataset*, Zenodo 2019).
- Uso comercial: permitido por MIT en lo relativo al checkpoint, sujeto a las condiciones CC-BY-4.0 del corpus Pinkas y del dataset sintetico si se redistribuye.
- Es un artefacto de investigacion experimental ("Pinkas pilot"); no se ofrece soporte ni garantias de mantenimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p3pre-aug-pinkasglyph-cleansep-f0k3p-llmgen-50k-seed44
- Dataset sintetico asociado: https://huggingface.co/datasets/cyttic/heb-pinkasglyph-cleansep-f0k3p-llmgen-50k
- The Pinkas Dataset (Zenodo 2019, Rabaev, Kurar Barakat, El-Sana, CC-BY-4.0): no disponible en la informacion proporcionada (referencia en la model card sin URL directa)
- Paper, blog o demo: no disponibles
