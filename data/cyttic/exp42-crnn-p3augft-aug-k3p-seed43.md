# cyttic/exp42-crnn-p3augft-aug-k3p-seed43

## Resumen
`exp42-crnn-p3augft-aug-k3p-seed43` es un modelo de reconocimiento de texto manuscrito basado en una red neuronal convolucional recurrente (CRNN) con decodificacion CTC, desarrollado por el autor `cyttic` dentro del proyecto `exp42` (denominado "Pinkas pilot"). No es un modelo de lenguaje generativo: su tarea es la lectura de lineas manuscritas del corpus Pinkas, un conjunto de documentos historicos hebreos de caracter administrativo-comunitario.

El modelo es un ajuste fino (finetune) del checkpoint previo `cyttic/exp42-crnn-p3pre-aug-pinkasglyph-k3p-llmgen-50k`, entrenado con semilla 43 sobre 83 lineas reales del corpus Pinkas procedentes de 3 paginas de adaptacion, con aumento de datos activado durante el entrenamiento. Cuenta con 5.329.926 parametros totales y pesos en formato `safetensors`.

Su relevancia es acotada y experimental: se trata de un checkpoint de investigacion con 0 descargas y 0 likes en el Hub, pensado para evaluar tecnicas de adaptacion de dominio y aumento de datos sobre documentos manuscritos historicos. El resultado reportado por el autor en el conjunto de desarrollo (3 paginas, 108 lineas, contraste estirado y decodificacion voraz) es CER 0,1710 y WER 0,5207.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (red convolucional recurrente) con decodificacion CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (dataset de escritura hebrea historica del corpus Pinkas) |
| Licencia | CC-BY-NC-SA-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
El modelo sigue la arquitectura CRNN clasica para reconocimiento optico de caracteres manuscritos (HWR): un extractor convolucional procesa la imagen de la linea de texto, una capa recurrente modela la secuencia temporal de caracteristicas y una cabeza de salida emite logits que se decodifican con CTC (Connectionist Temporal Classification), lo que permite alinear imagen y transcripcion sin segmentacion previa a nivel de caracter. No es un transformer ni un modelo MoE, y no dispone de ventana de contexto en el sentido de los modelos de lenguaje.

El entrenamiento consiste en un ajuste fino desde el checkpoint `cyttic/exp42-crnn-p3pre-aug-pinkasglyph-k3p-llmgen-50k` con semilla 43, usando 83 lineas reales del corpus Pinkas repartidas en 3 paginas de adaptacion. Se activo aumento de datos mediante el modulo `exp42_pinkas/pinkas_augment.py`. No se documentan en la model card el numero de tokens o muestras vistas, la composicion completa del dataset de preentrenamiento ni el uso de tecnicas de RLHF o DPO (no aplicables a una tarea CTC supervisada). La evaluacion se realizo con decodificacion voraz sobre 3 paginas de desarrollo (108 lineas) con estirado de contraste.

## Capacidades
- Reconocimiento de texto manuscrito en lineas de imagen del corpus Pinkas (documentos hebreos historicos).
- Transcripcion secuencia-a-secuencia mediante CTC, sin segmentacion previa de caracteres.
- Adaptacion de dominio a un estilo de escritura y a una coleccion documental concretos (Pinkas).
- Salida de predicciones por linea, exportadas por el autor en `dev_predictions.tsv`.
- No soporta generacion de texto libre, razonamiento, codigo, matematicas ni vision general.
- No dispone de tool calling, function calling, capacidades de agente ni razonamiento multi-paso.
- No se documenta soporte multilingue; el autor no declara lista de idiomas en el Hub.

## Casos de uso
- Digitalizacion de registros comunales historicos: aplicación directa a la transcripcion de lineas manuscritas del corpus Pinkas para proyectos de patrimonio documental, que es precisamente la tarea para la que se entreno.
- Extraccion de datos para investigacion historiografica: convertir imagenes de registros administrativos en texto consultable, aprovechando la adaptacion especifica al estilo caligrafico del corpus.
- Transprecision asistida con revision humana: el modelo actua como primera pasada automatica y sirve de apoyo para un transcriptor humano, que corrige los errores que indiquen el CER y WER reportados.
- Generacion de conjuntos de datos etiquetados: uso de las predicciones en `dev_predictions.tsv` y del checkpoint para etiquetado debil previo a revision manual en nuevas paginas del mismo fondo documental.
- Investigacion en adaptacion de dominio HWR: el checkpoint sirve como linea base reproducible (semilla 43, aumento activado) para comparar estrategias de finetuning, aumento de datos o decodificacion sobre el mismo conjunto de desarrollo.
- Benchmark interno de pipelines CTC: como referencia de 5,3 millones de parametros para medir latencias, tasas de error y coste de inferencia en comparacion con otros lectores CRNN.
- Exploracion de OCR de bajo coste: al ser un modelo pequeño en formato `safetensors`, permite experimentos en GPU de gama media o incluso CPU para pruebas de concepto academicas.

## Benchmarks y rendimiento
Datos de evaluacion reportados por el autor en el conjunto de desarrollo (3 paginas, 108 lineas, contraste estirado, decodificacion voraz):

| Metrica | Valor |
|---|---|
| CER (Character Error Rate) | 0,1710 |
| WER (Word Error Rate) | 0,5207 |

No se han publicado resultados de benchmarks en la informacion disponible para comparaciones con otros modelos (no se proporcionan MMLU, HumanEval, GSM8K ni metricas equivalentes, que por otra parte no aplican a una tarea HWR).

## Requisitos de hardware
- VRAM estimada de inferencia: no disponible en la informacion proporcionada. Con 5.329.926 parametros, la huella de pesos en precision completa es aproximadamente 21 MB (unos 10 MB en FP16), a lo que se sumaria la memoria de activaciones de la CRNN.
- GPU recomendadas: no disponible. Por el tamano de parametros, cabe en GPU de consumo como RTX 3060, RTX 4060 o RTX 4090; es plausible su ejecucion en CPU para lotes pequenos, aunque no hay medidas publicadas.
- Ejecucion en GPU de consumo: si, por dimension; los requisitos concretos de memoria de activaciones no estan documentados.
- Opciones de despliegue: no disponible. El repo solo contiene `model.safetensors`, `results.json`, `dev_predictions.tsv` y el log de entrenamiento; no se indican integraciones con vLLM, llama.cpp, Ollama o TGI (y estos motores, orientados a modelos de lenguaje, no son aplicables a una CRNN salvo adaptacion ad hoc).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
No disponible. La informacion proporcionada no incluye modelos comparables de reconocimiento de escritura manuscrita hebrea historica ni resultados de referencia para el corpus Pinkas.

## Limitaciones y advertencias
- Licencia CC-BY-NC-SA-4.0: prohibido el uso comercial y obligacion de compartir derivados bajo la misma licencia. Incompatible con despliegues comerciales sin autorizacion expresa.
- CER alto (0,1710) en el propio conjunto de desarrollo: el modelo comete aproximadamente uno de cada seis caracteres; requiere revision humana en cualquier uso real.
- WER muy alto (0,5207): la mitad de las palabras evaluadas contienen al menos un error; no es apto para transcripcion automatica sin supervision.
- Conjunto de evaluacion minimo (3 paginas, 108 lineas) y entrenamiento de adaptacion de solo 83 lineas: las metricas tienen alta varianza y baja generalizacion esperable.
- Dominio muy restringido: no hay evidencia de funcionamiento fuera del corpus Pinkas ni de otras colecciones, lenguas o estilos caligraficos.
- Posible sesgo hacia las caracteristicas visuales de las paginas de adaptacion y hacia los efectos del aumento de datos activado en entrenamiento.
- No se declaran idiomas soportados en el Hub, lo que complica la incorporacion a pipelines multilingues documentados.
- Estado experimental de investigacion (0 descargas, 0 likes, pipeline no disponible): sin soporte, sin versionado estable y sin garantias de mantenimiento.
- El repositorio ocupa 0.0 GB segun el Hub, en coherencia con el tamano de los pesos; conviene verificar la integridad de los ficheros al descargar.

## Enlaces
- Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p3augft-aug-k3p-seed43
- Checkpoint base: https://huggingface.co/cyttic/exp42-crnn-p3pre-aug-pinkasglyph-k3p-llmgen-50k
- Dataset Pinkas: Rabaev, Kurar Barakat y El-Sana, "The Pinkas Dataset", Zenodo 2019 (CC-BY-4.0); el enlace directo no se proporciona en la informacion disponible.
- Repositorio de codigo: no disponible.
- Paper / blog: no disponible.
- Demo: no disponible.
