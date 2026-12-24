# cyttic/exp42-crnn-p0ft-k3p-seed43

## Resumen

`cyttic/exp42-crnn-p0ft-k3p-seed43` es un modelo CRNN (red neuronal convolucional recurrente) especializado en reconocimiento de texto manuscrito histórico, concretamente en líneas de los manuscritos denominados "Pinkas", un corpus de registros comunitarios judíos históricos. Lo desarrolla el usuario `cyttic` como parte de una serie experimental de dominio público bajo la nomenclatura "exp42", y esta ejecución concreta corresponde al experimento `crnn_p0ft_k3_s43` con semilla 43.

El modelo parte de un ajuste fino (*fine-tuning*) sobre `cyttic/exp42-crnn-p0pre-human10bi-hhdgeom-llmgen-50k` y se ha afilado con 83 líneas reales de Pinkas procedentes de 3 páginas de adaptación. Utiliza una cabeza de decodificación CTC (*Connectionist Temporal Classification*) y decodificación voraz (*greedy*) para transcribir imágenes de líneas manuscritas a texto.

Es relevante porque los modelos OCR genéricos rinden mal sobre escritura histórica manuscrita con grafías y soportes particulares; un CRNN ajustado con un conjunto mínimo de 83 líneas (del orden de unos cientos de caracteres) sobre un modelo base ya entrenado demuestra que es viable adaptar rápidamente un lector a un dominio específico. Su tamaño de ~5,3 millones de parámetros lo hace extremadamente ligero, apto para CPU, y su licencia CC-BY-NC-SA-4.0 restringe el uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CRNN (CNN + RNN) con cabeza CTC |
| Parámetros totales | 5.329.926 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, no de lenguaje) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | CC-BY-NC-SA-4.0 |
| Formato de pesos | safetensors |
| Tamaño del repositorio | 0.0 GB (según metadatos del Hub) |
| Semilla de entrenamiento | 43 |
| Conjunto de ajuste | 83 líneas reales de Pinkas, 3 páginas de adaptación |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura CRNN clásica para OCR de líneas: un extractor convolucional procesa la imagen de la línea manuscrita y una capa recurrente (RNN, típicamente LSTM o GRU bidireccional) modela la secuencia de rasgos, que se decodifica mediante CTC sin necesidad de alineaciones carácter a carácter. Con 5.329.926 parámetros, se sitúa en la gama ligera de los lectores OCR de líneas.

El entrenamiento es un ajuste fino (*fine-tune*) desde `cyttic/exp42-crnn-p0pre-human10bi-hhdgeom-llmgen-50k` (que a su vez indica un preentrenamiento con datos generados y geometría específica, según el nombre). Sobre esa base se añaden 83 líneas reales de 3 páginas de adaptación del corpus Pinkas y se entrena con semilla 43. No se especifica el número de épocas, la tasa de aprendizaje ni si hubo aumento de datos; el repositorio contiene `model.safetensors`, `results.json`, `dev_predictions.tsv` y el registro de entrenamiento.

## Capacidades

- Reconocimiento de texto manuscrito (HTR) sobre imágenes de líneas de manuscritos históricos del corpus Pinkas.
- Decodificación CTC en modo voraz (*greedy*) para generar la transcripción.
- Adaptación rápida a dominio mediante ajuste fino con muy pocos datos (83 líneas).
- Inferencia ligera (~5,3 M de parámetros) apta para CPU y dispositivos sin GPU dedicada.
- No dispone de generación de texto conversacional, razonamiento, código ni matemáticas: es un modelo de visión especializado en OCR.
- No hay soporte documentado de *tool calling*, agentes ni modo de razonamiento.
- Capacidades multilingües: no disponibles de forma explícita, limitado al alfabeto y estilo presentes en el corpus de ajuste (manuscritos Pinkas).

## Casos de uso

- Digitalización de archivos comunitarios históricos: el modelo transcribe líneas manuscritas de libros de registro (*pinkasim*) parcialmente, sirviendo como primer paso de un flujo de humanización por transcripción asistida (HTR + corrección humana).
- Corrección asistida de transcripciones: con un CER de 0,3303 se puede usar como capa de propuesta en interfaces de transcripción, donde un investigador corrige el etiquetado. No es apto para transcripción automática sin revisión dado su WER de 0,8335.
- *Pre-anotación* para entrenar modelos mayores: generar transcripciones iniciales para activar una revisión humana y acumular datos etiquetados que retroalimenten un lector mayor.
- Investigación en HTR de bajos recursos: como referencia reproducible (semilla 43, resultados en `results.json`) para comparar estrategias de ajuste fino con 83 líneas frente a otros experimentos de la serie exp42.
- Despliegue en dispositivos de bajo consumo: por su tamaño (5,3 M de parámetros), puede ejecutarse en CPU o en portátiles para procesar lotes de líneas sin GPU.
- Catalogación bibliotecaria en bibliotecas con colecciones judaicas: para la indización aproximada de registros que luego validan paleógrafos, acelerando búsquedas por keyword en **campos de metadatos** derivados de la transcripción parcial.
- Validación de pipelines OCR generalistas: usar la salida de un OCR comercial frente a este CRNN específico para detectar líneas donde los modelos genéricos fallan y canalizarlas a revisión.

## Benchmarks y rendimiento

Los únicos datos disponibles provienen de la model card del autor, medidos en 3 páginas de desarrollo (108 líneas) con imágenes contrastadas (*contrast-stretched*) y decodificación voraz:

| Métrica | Valor | Condiciones |
|---|---|---|
| CER (Character Error Rate) | 0,3303 | 108 líneas de 3 páginas dev, greedy, contrast-stretched |
| WER (Word Error Rate) | 0,8335 | 108 líneas de 3 páginas dev, greedy, contrast-stretched |

No se han publicado resultados comparativos con otros modelos en la información disponible. No se han publicado datos de MMLU, HumanEval u otros benchmarks de lenguaje: el modelo es un CRNN OCR y no un LLM.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 100 MB en fp32 para 5,3 M de parámetros; no se ha comunicado cuantización, pero el modelo cabe sobradamente en CPU y en tarjetas muy modestas.
- GPU recomendadas: no es necesario GPU; cualquiera (RTX 3060, T4, A100) acelera la inferencia.
- ¿Cabe en GPU de consumo? Sí, en cualquier GPU, incluso en iGPU o CPU.
- Opciones de despliegue: no se documentan integraciones específicas (vLLM, llama.cpp, Ollama no son aplicables a este formato CRNN); su despliegue se realiza normalmente con PyTorch y un cargador safetensors, o mediante exportación a ONNX.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No hay modelos directamente comparables disponibles en la información proporcionada. Como referencias conceptuales de la categoría OCR/HTR:

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cyttic/exp42-crnn-p0ft-k3p-seed43 | 5,3 M | no aplica (OCR) | CER 0,3303 / WER 0,8335 en dev Pinkas | CC-BY-NC-SA-4.0 | Hugging Face |
| cyttic/exp42-crnn-p0pre-human10bi-hhdgeom-llmgen-50k | no disponible | no aplica | no disponible | no disponible | Hugging Face (base) |
| Otros lectores HTR (Kraken, Calamari, Transkribus) | no disponible | no aplica | no disponible | variables | herramientas externas |

## Limitaciones y advertencias

- Rendimiento todavía bajo: CER de 0,3303 y WER de 0,8335 sobre 108 líneas de desarrollo; en la práctica requiere siempre revisión humana.
- Sesgo de dominio: entrenado exclusivamente sobre escritura manuscrita del corpus Pinkas; no debe esperarse buen rendimiento sobre texto impreso o manuscritos de otras tradiciones.
- Riesgo de alucinación en el sentido de errores de transcripción plausibles: el CTC puede insertar, omitir o confundir caracteres en caligrafías poco vistas.
- Ajuste con muy pocos datos (83 líneas, 3 páginas): alta varianza entre ejecuciones; por eso el autor publica varias semillas.
- Licencia CC-BY-NC-SA-4.0: prohíbe el uso comercial sin permiso y exige compartir bajo la misma licencia (*share-alike*). No apta para productos comerciales de digitalización.
- Idiomas no declarados: al no figurar el campo de idiomas, no se garantiza la cobertura de otros alfabetos.
- Corpus subyacente: los datos de Pinkas provienen de Rabaev, Kurar Barakat y El-Sana (*The Pinkas Dataset*, Zenodo 2019, CC-BY-4.0), lo que añade otra licencia al uso de los datos de entrenamiento.
- Tamaño de repositorio reportado como 0.0 GB en metadatos del Hub: posible problema de empaquetado o subida incompleta de los ficheros, a verificar antes de descargar.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p0ft-k3p-seed43
- Modelo base de ajuste: https://huggingface.co/cyttic/exp42-crnn-p0pre-human10bi-hhdgeom-llmgen-50k
- Dataset Pinkas (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019): Zenodo 2019 (CC-BY-4.0); URL exacta no disponible
- Paper *The Pinkas Dataset*: no disponible
- Repositorio de código / demo: no disponible
