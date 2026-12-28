# cyttic/optionb-crnn-lc-hhdonly-aug-n3872-cap240-s44

## Resumen

`optionb-crnn-lc-hhdonly-aug-n3872-cap240-s44` es un modelo de reconocimiento de texto manuscrito en linea basado en una arquitectura CRNN (red convolucional recurrente) con decodificacion CTC, entrenado por el usuario de Hugging Face `cyttic` como parte de un estudio de curvas de aprendizaje sobre un split de datos denominado HHD Option-B (`cyttic/hhd-optionb-split`). El modelo lee lineas de escritura manuscrita (secuencias de trazos con coordenadas temporales) y las transcribe a texto, con un resultado en test de CER 0,0766 y WER 0,3259 mediante decodificacion greedy sobre entrada con contraste estirado.

El modelo se entrena desde cero (no es un fine-tune) con 3.872 lineas de entrenamiento procedentes de 343 escritores, obtenidas mediante subconjuntos anidados de escritores con semilla 42, y un 20 % fijo de escritores reservados para desarrollo. Con 5.329.926 parametros, licencia MIT y pesos en safetensors, es relevante ahora para desarrolladores e investigadores que trabajan en transcripcion de manuscrito historico y en analisis de escalado de datos: la nomenclatura del repositorio (`n3872`, `cap240`, `s44`) documenta las condiciones exactas del experimento, lo que facilita la reproducibilidad y la comparacion con otros puntos de la curva.

El modelo no es de proposito general: no genera texto libre ni responde instrucciones, sino que transcribe lineas manuscritas codificadas como secuencias de trazos. Su utilidad queda restringida a pipelines de OCR de escritura en linea.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN estilo PyLaia: 5 bloques convolucionales + BiLSTM de 3 capas con decodificacion CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos base en safetensors) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (repositorio con model.safetensors, results.json, test_predictions.tsv y logs de entrenamiento) |

## Arquitectura y entrenamiento

La arquitectura es una CNN recurrente: 5 bloques convolucionales que extraen caracteristicas espaciotemporales de la secuencia de entrada, seguidos de un BiLSTM de 3 capas y una capa de salida entrenada con perdida CTC, en linea con el diseño de PyLaia para transcripcion de escritura manuscrita en linea. La decodificacion empleada en evaluacion es greedy sobre entrada con contraste estirado.

El entrenamiento se realizo desde cero sobre el split `cyttic/hhd-optionb-split`, con 3.872 lineas de entrenamiento de 343 escritores (subconjuntos anidados de escritores, `SUBSET_SEED` 42), un 20 % fijo de escritores para desarrollo (la mejor epoca fue la 70) y sin fase 2. Se aplico aumentado de datos durante el entrenamiento (`exp42_pinkas/pinkas_augment.py`). La semilla del run es 44, y el nombre del repositorio codifica las condiciones: `n3872` lineas, `cap240` como cota de secuencia y `s44` como semilla.

## Capacidades

- Reconocimiento de texto manuscrito en linea: transcripcion de lineas codificadas como secuencias de trazos a texto.
- Decodificacion CTC con estrategia greedy sobre entrada preprocesada con contraste estirado.
- Entrenamiento y evaluacion orientados a curvas de aprendizaje: el modelo forma parte de una serie con distintos tamanos de subconjunto de escritores.
- No dispone de generacion de texto abierta, razonamiento, codigo, matematicas, vision sobre imagenes estaticas, tool calling, soporte de agentes ni modo de razonamiento.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Transcripcion de lineas manuscritas en linea: el modelo convierte secuencias de trazos (coordenadas temporales) en texto con una perdida CER de 0,0766 en el conjunto de test, adecuado para digitalizar cuadernos y formularios capturados con tablet o lapiz digital.
- Investigacion sobre escalado de datos: al haberse entrenado con 3.872 lineas de 343 escritores y documentarse el subconjunto, sirve como punto de referencia en estudios de curvas de aprendizaje frente a otros runs de la misma serie.
- Reproduccion de experimentos academicos: la inclusion de `results.json`, `test_predictions.tsv` y logs de entrenamiento permite verificar resultados y comparar configuraciones de aumentado y semillas.
- Prototipado de OCR manuscrito historico: el uso de un CRNN CTC con 5,3 millones de parametros lo hace viable para pruebas rapidas en entornos con recursos limitados (CPU o GPU consumer).
- Evaluacion de aumentado de datos: al documentarse el uso de `pinkas_augment.py`, el modelo permite medir el impacto del aumentado sobre CER y WER en un mismo split de escritores.
- Construccion de conjuntos de validacion de bajo coste: sus predicciones de test (955 lineas) pueden utilizarse para analizar patrones de error por escritor en tareas de control de calidad de datos.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el conjunto de test del split (955 lineas, decodificacion greedy, entrada con contraste estirado):

| Metrica | Valor |
|---|---|
| CER (test, 955 lineas) | 0,0766 |
| WER (test, 955 lineas) | 0,3259 |
| Mejor epoca (dev) | 70 |
| Lineas de entrenamiento | 3.872 (343 escritores) |

No se han publicado resultados comparativos con MMLU, HumanEval ni GSM8K, ya que el modelo no realiza esas tareas.

## Requisitos de hardware

- VRAM estimada: con 5.329.926 parametros, los pesos en fp32 ocupan aproximadamente 21 MB y en fp16 alrededor de 11 MB; la VRAM real depende de la longitud de secuencia y del tama\u00f1o de batch, pero es compatible con CPU y con cualquier GPU de gama baja.
- GPU recomendadas: cualquier GPU consumer moderna (GTX 1060, RTX 2060, RTX 3090, RTX 4090) o, incluso, ejecucion en CPU para inferencia por lotes peque\u00f1os.
- Cabe en GPU consumer: si, de forma ampliamente holgada.
- Opciones de despliegue: formato safetensors; el codigo de referencia asociado al autor (`exp42_pinkas`) permite cargar los pesos en PyTorch. No hay informacion sobre exportacion a GGUF, vLLM, TGI u Ollama.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No disponible: la informacion proporcionada no incluye modelos comparables de la misma tarea (CRNN CTC para escritura manuscrita en linea) con datos de parametros, contexto y rendimiento.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| optionb-crnn-lc-hhdonly-aug-n3872-cap240-s44 | 5.329.926 | no disponible | MIT | Hugging Face (cyttic) |
| Alternativas CRNN/PyLaia | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos: el entrenamiento se realiza con 343 escritores de un split especifico (`hhd-optionb-split`); el rendimiento puede degradarse ante escritores, estilos o sistemas de captura distintos.
- Riesgo de error de transcripcion: con WER 0,3259, aproximadamente un tercio de las palabras presentan algun error en test, por lo que no es adecuado para transcripciones sin revision humana.
- Dependencia de preprocesado: los resultados se han obtenido con entrada de contraste estirado y decodificacion greedy; cambiar el preprocesado puede alterar CER y WER.
- Limitaciones de idioma: no hay datos sobre idiomas soportados; el vocabulario de salida esta determinado por los datos de entrenamiento.
- Restricciones de licencia: MIT permite uso comercial, pero conviene verificar las condiciones de los datos originales del split HHD.
- Uso en produccion: no dispone de soporte documentado para API, tool calling ni despliegue estandar; se requiere integrar codigo de inferencia propio.
- Informacion incompleta: la model card no documenta cuantizaciones, latencias, throughput ni la composicion exacta de los datos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/cyttic/optionb-crnn-lc-hhdonly-aug-n3872-cap240-s44
- Split de datos citado: `cyttic/hhd-optionb-split` (repo de Hugging Face de cyttic)
- No se han encontrado en la busqueda web otros enlaces (papers, blogs, repos o demos) en la informacion disponible.
