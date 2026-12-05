# cyttic/exp42-crnn-p3ft-f0k12p

## Resumen

exp42-crnn-p3ft-f0k12p es un modelo de reconocimiento óptico de caracteres (OCR) especializado en escritura manuscrita hebrea histórica, concretamente en las páginas del *Pinkas* (registros comunitarios judíos de la Edad Moderna). Lo desarrolla el usuario cyttic dentro de la serie experimental "exp42" y se distribuye con licencia MIT. Se trata de un modelo de tipo CRNN (red convolucional recurrente) con decodificación CTC, no un transformer generativo, entrenado para transcribir líneas de texto manuscrito a caracteres.

El modelo es un *fine-tune* del checkpoint previo `cyttic/exp42-crnn-p3pre-pinkasglyph-f0k12p-llmgen-50k`, ajustado sobre 428 líneas reales del Pinkas procedentes de 12 páginas de adaptación, con semilla 42. Su tamaño es muy reducido: 5.329.926 parámetros totales en formato safetensors, lo que lo sitúa en la categoría de modelos ligeros desplegables en CPU o GPU de gama baja.

Su relevancia es acotada y de nicho: no es un modelo de propósito general, sino una pieza de investigación para la transcripción automática de manuscritos hebreos históricos. El rendimiento reportado en el conjunto de desarrollo es de CER 0,1305 y WER 0,4334 sobre 3 páginas (108 líneas), lo que indica un OCR en fase experimental con margen de mejora considerable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (convolucional + recurrente) con decodificacion CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de lineas, no de contexto textual) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (orientado a hebreo manuscrito historico) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es una CRNN con salida CTC, el esquema clasico para reconocimiento de texto en imagen: una pila convolucional extrae rasgos visuales de la imagen de la linea, una capa recurrente modela la secuencia y la decodificacion CTC alinea la salida con la transcripcion sin necesidad de segmentacion explicita por caracter. El modelo es un fine-tune del checkpoint `cyttic/exp42-crnn-p3pre-pinkasglyph-f0k12p-llmgen-50k`, entrenado con semilla 42 sobre 428 lineas reales del Pinkas correspondientes a 12 paginas de adaptacion.

El entrenamiento se realizo sin *augmentation* (desactivada en tiempo de entrenamiento) y con un esquema de validacion por pliegue de rotacion A1: las paginas retenidas para evaluacion fueron pinkas:Page 127_1, 122_2, 113_2, 121_1, 114_2 y 116_1. El conjunto de desarrollo empleado para medir CER y WER consta de 3 paginas (108 lineas) con contraste estirado y decodificacion voraz (*greedy*). Los datos de origen proceden del *Pinkas Dataset* de Rabaev, Kurar Barakat y El-Sana (Zenodo, 2019), publicado bajo CC-BY-4.0.

## Capacidades

- Reconocimiento de texto manuscrito hebreo historico linea a linea (transcripcion a nivel de caracter).
- Decodificacion CTC con alineamiento implicito, sin segmentacion previa por caracter.
- Especializacion en el dominio del *Pinkas*: escritura cursiva hebrea de registros comunitarios de la Edad Moderna.
- Funcionamiento sobre imagenes de linea con contraste estirado (preprocesado empleado en evaluacion).
- No soporta tool calling, function calling ni razonamiento multi-paso: no es un modelo generativo conversacional.
- Capacidades multilingues: no disponible; el modelo esta orientado al hebreo manuscrito del corpus de entrenamiento.
- No dispone de modo *thinking*, vision general, audio ni otras capacidades multimodales mas alla del OCR.

## Casos de uso

- Transcripcion asistida de manuscritos del Pinkas: el modelo convierte imagenes de lineas en texto hebreo, sirviendo como primer paso de un pipeline de digitalizacion de archivos comunitarios historicos.
- Investigacion en humanidades digitales: permite generar transcripciones borrador que un paleografo revisa y corrige, reduciendo el coste de transcripcion manual de corpus extensos.
- Generacion de datos de entrenamiento: las predicciones del modelo pueden emplearse como pseudoetiquetas para ampliar corpus anotados de escritura hebrea historica.
- Evaluacion de tecnicas de OCR historico: al ser un checkpoint experimental con metricas CER/WER publicadas, sirve como linea base reproducible para comparar arquitecturas CRNN frente a enfoques transformer.
- Indexacion y busqueda en archivos: la transcripcion permite construir indices de texto sobre colecciones de manuscritos digitalizados y habilitar busqueda por contenido.
- Despliegue ligero en entornos con recursos limitados: con 5,3 millones de parametros, puede ejecutarse en CPU o GPU de gama baja para procesar lotes de imagenes de linea sin infraestructura pesada.
- Filtrado y control de calidad de digitalizaciones: comparar la transcripcion generada con metadatos o transcripciones existentes para detectar paginas mal escaneadas o mal recortadas.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto |
|---|---|---|
| CER | 0,1305 | Dev: 3 paginas, 108 lineas, contraste estirado, greedy |
| WER | 0,4334 | Dev: 3 paginas, 108 lineas, contraste estirado, greedy |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que no son aplicables a un modelo de OCR.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 dado el tamano del modelo (5,3 millones de parametros, aproximadamente 21 MB de pesos); en la practica el cuello de botella es la memoria de las activaciones de imagen, no los pesos.
- GPU recomendadas: cualquier GPU moderna sirve; una RTX 4090 o A100 estan sobredimensionadas para este modelo. Una GPU integrada o una GTX 1650 son suficientes.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU de consumo e incluso en CPU.
- Opciones de despliegue: al ser un CRNN con pesos safetensors, requiere un *runtime* compatible con la arquitectura (por ejemplo, PyTorch con el codigo del autor); no es compatible con vLLM, llama.cpp, Ollama ni TGI, que estan orientados a transformers generativos.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| exp42-crnn-p3ft-f0k12p | 5,3 M | no aplica | CER 0,1305 / WER 0,4334 (dev) | MIT | Hugging Face |
| cyttic/exp42-crnn-p3pre-pinkasglyph-f0k12p-llmgen-50k | no disponible | no aplica | no disponible | no disponible | Hugging Face (checkpoint base) |
| Otros modelos de OCR historico | no disponible | no aplica | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para comparar con alternativas de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Rendimiento experimental: un WER de 0,4334 implica que casi la mitad de las palabras del conjunto de desarrollo contienen errores; no es apto para transcripcion automatica sin revision humana.
- Dominio muy restringido: entrenado sobre 428 lineas de 12 paginas del Pinkas; la generalizacion a otras manos, periodos o generos documentales no esta validada.
- Conjunto de evaluacion pequeno: 3 paginas y 108 lineas, lo que hace las metricas sensibles a la variabilidad entre paginas.
- Preprocesado dependiente: las metricas se obtuvieron con contraste estirado; el rendimiento puede degradarse con imagenes sin ese tratamiento.
- Sin *augmentation* en entrenamiento: puede reducir la robustez frente a rotaciones, ruido o variaciones de escaneo.
- Riesgo de alucinacion: como todo modelo CTC, puede emitir caracteres plausibles pero incorrectos en zonas ambiguas o degradadas de la imagen.
- Sesgos conocidos: no documentados en la informacion disponible.
- Licencia MIT: permite uso comercial y modificacion, pero los datos de origen (Pinkas Dataset) estan bajo CC-BY-4.0, por lo que conviene verificar las obligaciones de atribucion al redistribuir derivados.
- Sin garantias de produccion: es un checkpoint de investigacion (run experimental "exp42") sin pipeline declarado en Hugging Face.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p3ft-f0k12p
- Checkpoint base: https://huggingface.co/cyttic/exp42-crnn-p3pre-pinkasglyph-f0k12p-llmgen-50k
- Pinkas Dataset (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019): no disponible el enlace directo en la informacion proporcionada
- Paper, blog, repositorio o demo adicionales: no disponibles en la informacion proporcionada
