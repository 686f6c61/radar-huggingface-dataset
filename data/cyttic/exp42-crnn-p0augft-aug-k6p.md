# cyttic/exp42-crnn-p0augft-aug-k6p

## Resumen

exp42-crnn-p0augft-aug-k6p es un modelo CRNN (red neuronal convolucional recurrente) con cabecera CTC para reconocimiento de texto manuscrito en linea, desarrollado por cyttic dentro del proyecto experimental exp42 (denominado "Pinkas pilot"). Se trata de un fine-tuning del modelo cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k, entrenado especificamente sobre 136 lineas reales del dataset Pinkas correspondientes a 6 paginas adaptadas. El modelo resuelve el problema de transcripcion automatica de manuscrito historico, un dominio donde los modelos genericos de vision-lenguaje rinden peor por la variabilidad caligrafica y la baja disponibilidad de datos etiquetados.

Con 5.329.926 parametros totales, es un modelo muy compacto orientado a despliegue ligero y a experimentacion rapida. No se trata de un transformer generativo ni de un modelo de lenguaje: es un lector OCR/HTR especializado que produce secuencias de caracteres a partir de imagenes de lineas de texto. Su relevancia actual reside en que demuestra que el fine-tuning con aumentacion de datos sobre corpus historicos pequenos permite obtener tasas de error competitivas con una huella computacional minima.

La model card reporta un CER de 0.1623 y un WER de 0.5176 sobre el conjunto de desarrollo (3 paginas, 108 lineas, con contraste estirado y decodificacion greedy). Estos resultados deben interpretarse con cautela dado el reducido tamano del conjunto de evaluacion y su procedencia del mismo corpus que el entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (convolucional + recurrente) con cabecera CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de reconocimiento de lineas, no generativo) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (entrenado sobre manuscrito del corpus Pinkas) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es una CRNN con decodificacion CTC, el diseno clasico para reconocimiento de texto en imagen: capas convolucionales que extraen caracteristicas visuales de la linea de texto, seguidas de capas recurrentes que modelan la secuencia temporal y una cabecera CTC que alinea sin necesidad de segmentacion previa a nivel de caracter. El modelo parte del checkpoint cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k y se afina con semilla 42 sobre 136 lineas reales del corpus Pinkas distribuidas en 6 paginas adaptadas. La aumentacion de datos en tiempo de entrenamiento esta activada mediante el script exp42_pinkas/pinkas_augment.py.

El corpus Pinkas procede del dataset publicado por Rabaev, Kurar Barakat y El-Sana (Zenodo, 2019, licencia CC-BY-4.0), compuesto por manuscritos historicos en hebreo. El entrenamiento combina, por tanto, un preentrenamiento previo (cuyo detalle no se especifica en la informacion disponible) con un ajuste fino sobre un subconjunto muy reducido de lineas reales, apoyado en aumentacion para mitigar el sobreajuste. No se documentan en la informacion proporcionada detalles sobre numero total de tokens, composicion exacta del dataset de pretraining ni uso de RLHF o DPO, tecnicas por otra parte ajenas a este tipo de modelo discriminativo.

## Capacidades

- Reconocimiento de texto manuscrito en imagenes de lineas completas (HTR/OCR) mediante decodificacion CTC.
- Transcripcion de manuscritos historicos del corpus Pinkas, con caligrafia y geometria de pagina especificas.
- Salida de secuencias de caracteres alineadas con la imagen de entrada, sin necesidad de segmentacion manual previa.
- Robustez parcial a variaciones de contraste, dado que el conjunto de desarrollo se evaluo con contraste estirado.
- No soporta tool calling ni function calling: no es un modelo generativo conversacional.
- No soporta agentes ni razonamiento multi-paso.
- Capacidades multilingues no documentadas; el entrenamiento se circunscribe al corpus Pinkas.
- No dispone de modo thinking, vision general, audio ni otras capacidades multimodales mas alla de la lectura de imagen a texto.

## Casos de uso

- Digitalizacion de archivos historicos: el modelo puede transcribir lineas de manuscritos del corpus Pinkas para proyectos de preservacion documental, aprovechando su entrenamiento especifico sobre esa caligrafia y su bajo coste computacional.
- Investigacion en HTR: sirve como linea base reproducible (semilla 42, checkpoint publico) para comparar tecnicas de aumentacion o arquitecturas alternativas en reconocimiento de manuscrito historico.
- Preprocesado de corpus para humanidades digitales: transcripcion automatica de lineas que despues se corrigen manualmente, reduciendo el esfuerzo de tecleo en proyectos de edicion critica.
- Despliegue en entornos con recursos limitados: con 5,3 millones de parametros, puede ejecutarse en CPU o en GPU de gama baja para tareas de transcripcion por lotes sin infraestructura dedicada.
- Fine-tuning sobre nuevas colecciones: al estar liberado con licencia MIT y en safetensors, puede reutilizarse como punto de partida para adaptar el lector a otros corpus manuscritos con pocas lineas etiquetadas.
- Evaluacion de pipelines de OCR en produccion: integrable como componente de lectura de lineas dentro de un sistema mayor de digitalizacion, midiendo CER y WER sobre lotes controlados.
- Docencia y experimentacion: ejemplo compacto y reproducible de CRNN con CTC para cursos de vision por computador o aprendizaje profundo aplicado a documentos.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto |
|---|---|---|
| CER | 0.1623 | Dev: 3 paginas, 108 lineas, contraste estirado, greedy |
| WER | 0.5176 | Dev: 3 paginas, 108 lineas, contraste estirado, greedy |

No se han publicado en la informacion disponible resultados comparativos con otros modelos (MMLU, HumanEval, GSM8K u otros) por tratarse de un modelo de reconocimiento y no de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa, dado el tamano de 5,3 millones de parametros (aproximadamente 21 MB en fp32).
- GPU recomendadas: cualquier GPU moderna es suficiente; no requiere A100 ni H100. Una RTX 4090 o incluso una GTX 1650 sobran para inferencia.
- Cabe holgadamente en GPU de consumo e incluso en CPU para transcripcion por lotes.
- Opciones de despliegue: al ser un checkpoint PyTorch en safetensors sin pipeline declarado, requiere cargar la arquitectura CRNN del proyecto exp42; no es directamente compatible con vLLM, llama.cpp, Ollama ni TGI, orientados a modelos de lenguaje.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo se espera latencia de milisegundos por linea en GPU y de decenas de milisegundos en CPU.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye resultados de modelos comparables de HTR sobre el corpus Pinkas ni especificaciones de alternativas con las que contrastar parametros, contexto o licencia.

## Limitaciones y advertencias

- El conjunto de evaluacion es muy reducido (108 lineas de 3 paginas) y procede del mismo corpus que el entrenamiento, por lo que el CER y el WER reportados pueden no generalizar a otras colecciones.
- El WER de 0.5176 indica que aproximadamente la mitad de las palabras se transcriben con algun error; el modelo no es apto para transcripcion sin revision humana.
- Entrenado sobre un subconjunto minimo (136 lineas reales), con riesgo alto de sobreajuste a la caligrafia y geometria de las paginas adaptadas.
- No hay informacion sobre sesgos; al operar sobre manuscrito historico, puede heredar sesgos de la coleccion Pinkas y de su periodo historico.
- Riesgo de alucinacion en el sentido de sustituciones o inserciones de caracteres plausibles pero incorrectos, inherente a la decodificacion CTC.
- Limitaciones de idioma y dominio: no se documenta soporte para otras lenguas o sistemas de escritura distintos del corpus de entrenamiento.
- Licencia MIT permite uso comercial, pero el corpus Pinkas subyacente esta bajo CC-BY-4.0, lo que exige atribucion en los productos derivados.
- No es un modelo de lenguaje: no admite prompts, instrucciones en lenguaje natural ni integracion en pipelines de agentes.
- Para produccion se recomienda validar sobre un conjunto externo y aplicar correccion humana o un modelo de lenguaje para postprocesado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p0augft-aug-k6p
- Checkpoint base del fine-tuning: https://huggingface.co/cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k
- Dataset Pinkas (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019, CC-BY-4.0): no se proporciona URL directa en la informacion disponible; referencia bibliografica citada en la model card.
