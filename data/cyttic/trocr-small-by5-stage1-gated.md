# cyttic/trocr-small-BY5-stage1-gated

## Resumen

trocr-small-BY5-stage1-gated es un modelo de reconocimiento optico de caracteres (OCR) basado en la arquitectura TrOCR (VisionEncoderDecoder) y publicado por el usuario cyttic en Hugging Face. Se trata de un ajuste fino (fine-tuning) del checkpoint cyttic/trocr-hebrew-small-untrained, que a su vez parte de la familia TrOCR-small de Microsoft. El modelo resuelve la tarea de image-text-to-text, es decir, transcribir texto presente en una imagen a una secuencia de caracteres.

El nombre del repositorio sugiere un entrenamiento por etapas ("stage1") y algun tipo de mecanismo de compuerta ("gated"), aunque la model card no documenta ni el dataset de entrenamiento ni la innovacion asociada a esa denominacion. El modelo tiene 235.097.600 parametros y un tamano de repositorio de 2,8 GB, lo que es coherente con pesos en precision completa para esa cantidad de parametros.

Es relevante ahora unicamente como artefacto experimental: los resultados declarados por el autor son muy pobres (CER de 0,7721 y WER de 1,1924 en el conjunto de evaluacion), lo que indica que el modelo no es utilizable en produccion en su estado actual. Su interes es principalmente como punto de partida reproducible para quien quiera continuar el entrenamiento o estudiar la curva de aprendizaje de un ajuste fino de TrOCR sobre hebreo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VisionEncoderDecoder (TrOCR: encoder de vision + decoder de texto transformer) |
| Parametros totales | 235.097.600 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible (el modelo base se denomina "hebrew", lo que sugiere hebreo, pero la model card no lo confirma) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es la estandar de TrOCR dentro de la clase VisionEncoderDecoder de Transformers: un encoder de vision que procesa la imagen y un decoder autorregresivo basado en transformer que genera la secuencia de texto, conectados por atencion cruzada. El modelo base es cyttic/trocr-hebrew-small-untrained, un TrOCR-small sin entrenar o parcialmente inicializado, segun la denominacion del repositorio. No se dispone de informacion sobre el dataset de entrenamiento: la model card indica "unknown dataset" y deja sin cubrir las secciones de descripcion, usos previstos y datos de entrenamiento.

Los hiperparametros documentados son: learning rate 5e-05, batch size de entrenamiento 8 con acumulacion de gradientes de 2 (batch efectivo 16), optimizador AdamW con betas (0,9; 0,999) y epsilon 1e-08, scheduler lineal con 1550 pasos de warmup, 1 epoch completo, semilla 42 y entrenamiento con AMP nativo. El entrenamiento alcanzo 15.500 pasos. La perdida de validacion descendio de 6,5881 (paso 2000) a 6,1414 (paso 15500), una mejora marginal que, junto con el CER final de 0,7721, sugiere un ajuste insuficiente o un problema de datos. No se documenta RLHF, DPO ni ninguna innovacion tecnica adicional; el termino "gated" del nombre no se explica en la model card.

## Capacidades

- Reconocimiento optico de caracteres: transcripcion de texto en imagenes a secuencias de caracteres mediante el pipeline image-text-to-text.
- Generacion autorregresiva de texto condicionada a la imagen de entrada.
- Compatible con la libreria Transformers (version 5.15.0 en el entrenamiento) y con endpoints de Hugging Face (tag endpoints_compatible).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingues: no documentadas; el nombre del modelo base apunta a hebreo, sin confirmacion en la model card.
- No se documentan capacidades especiales como modo de razonamiento, vision general o audio; la vision se limita al uso como entrada OCR.

## Casos de uso

- Investigacion sobre ajuste fino de TrOCR: el modelo sirve como checkpoint intermedio reproducible (semilla 42, hiperparametros documentados) para estudiar la evolucion de CER y WER durante el entrenamiento en tareas OCR sobre escrituras no latinas.
- Punto de partida para continuar el entrenamiento: dado que solo se completo 1 epoch y la perdida de validacion seguia descendiendo, un investigador puede reanudar el ajuste con mas datos o mas epochs y comparar contra esta linea base.
- Experimentos de ablacion sobre el termino "gated": permite comparar esta variante con el modelo base sin compuerta para aislar el efecto del mecanismo, siempre que el autor lo documente.
- Reproduccion de pipelines de evaluacion OCR: util para validar implementaciones de calculo de CER y WER con un modelo de rendimiento conocido y bajo.
- Docencia y formacion: ejemplo didactico de un fine-tuning de VisionEncoderDecoder con AMP, acumulacion de gradientes y scheduler lineal, con registros de entrenamiento completos.
- Pruebas de integracion con Transformers y endpoints: sirve para verificar que un pipeline image-text-to-text carga y ejecuta correctamente en infraestructura propia antes de sustituir los pesos por un modelo entrenado en serio.

## Benchmarks y rendimiento

Resultados declarados por el autor en el conjunto de evaluacion (no verificados de forma independiente):

| Metrica | Valor |
|---|---|
| Loss (evaluacion) | 6,1414 |
| CER | 0,7721 |
| WER | 1,1924 |

Evolucion durante el entrenamiento:

| Paso | Epoch | Validation loss | CER | WER |
|---|---|---|---|---|
| 2000 | 0,1290 | 6,5881 | 0,8174 | 1,3414 |
| 4000 | 0,2581 | 6,3714 | 0,7781 | 1,1430 |
| 6000 | 0,3871 | 6,3217 | 0,8099 | 1,2750 |
| 8000 | 0,5161 | 6,2336 | 0,7737 | 1,1304 |
| 10000 | 0,6452 | 6,1967 | 0,7865 | 1,1806 |
| 12000 | 0,7742 | 6,1668 | 0,7863 | 1,1763 |
| 14000 | 0,9032 | 6,1480 | 0,7714 | 1,1946 |
| 15500 | 1,0 | 6,1414 | 0,7721 | 1,1924 |

No se han publicado comparaciones con MMLU, HumanEval, GSM8K ni otros benchmarks estandar, que no aplican a un modelo OCR. Un CER de 0,7721 implica que aproximadamente el 77 % de los caracteres se transcriben de forma incorrecta; un WER superior a 1 indica que el numero de errores a nivel de palabra supera el numero de palabras de referencia.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: en torno a 1 GB para los pesos (235 M de parametros) mas el overhead de activaciones y del encoder de vision; en la practica, 2-3 GB es un margen razonable.
- En fp16/bf16: aproximadamente 0,5 GB de pesos, con un pico de memoria total inferior a 2 GB para imagenes de resolucion moderada.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; una RTX 3060 de 12 GB, RTX 4060 Ti o RTX 4090 cubren el modelo con holgura. Para entrenamiento, una A100 o H100 acelera el proceso, pero no es necesaria por tamano.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con 4 GB o mas de VRAM.
- Opciones de despliegue: Transformers con el pipeline image-text-to-text, y servidores compatibles con endpoints de Hugging Face. No se documentan pesos GGUF, por lo que llama.cpp u Ollama requeririan conversion previa y no estan validados por el autor. vLLM y TGI no estan documentados para esta arquitectura en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | CER/WER publicados | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cyttic/trocr-small-BY5-stage1-gated | 235,1 M | no disponible | CER 0,7721 / WER 1,1924 | MIT | Hugging Face |
| microsoft/trocr-small-printed | ~334 M (TrOCR-small) | no disponible | no disponible en esta ficha | MIT | Hugging Face |
| microsoft/trocr-base-printed | ~558 M (TrOCR-base) | no disponible | no disponible en esta ficha | MIT | Hugging Face |
| cyttic/trocr-hebrew-small-untrained | no disponible | no disponible | no disponible (modelo base sin entrenar) | no disponible | Hugging Face |

La comparacion cuantitativa con los TrOCR de Microsoft no puede establecerse con los datos disponibles, ya que esta ficha no incluye sus resultados de CER/WER. Cualquier modelo TrOCR entrenado con un dataset real y varias epochs deberia superar ampliamente el CER de 0,7721 reportado aqui.

## Limitaciones y advertencias

- Rendimiento insuficiente para uso real: CER de 0,7721 y WER de 1,1924 implican que la mayoria de los caracteres se transcriben mal; el modelo no debe desplegarse en produccion.
- Entrenamiento incompleto: solo 1 epoch y una mejora marginal de la perdida de validacion (de 6,5881 a 6,1414), lo que sugiere que el ajuste esta lejos de converger o que el dataset es inadecuado.
- Dataset de entrenamiento no documentado ("unknown dataset"), lo que impide evaluar sesgos, cobertura de dominios y calidad de las anotaciones.
- Idiomas no confirmados: el nombre del modelo base indica hebreo, pero la model card no especifica el idioma ni la escritura soportada.
- Model card incompleta: las secciones de descripcion, usos previstos y datos de entrenamiento estan sin rellenar; el propio autor indica que deberia revisarse.
- El termino "gated" del nombre no esta explicado, por lo que no puede evaluarse su efecto ni su comportamiento en inferencia.
- Riesgo de alucinacion: como todo decoder autorregresivo, puede generar secuencias plausibles que no correspondan al contenido de la imagen, especialmente con entradas fuera de distribucion.
- Licencia MIT: permite uso comercial y modificacion, pero el autor no ofrece garantias sobre el rendimiento ni sobre los derechos del dataset de entrenamiento, que no se especifica.
- Sin resultados de benchmarks estandar ni validacion independiente; los unicos datos son los declarados por el autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/trocr-small-BY5-stage1-gated
- Modelo base: https://huggingface.co/cyttic/trocr-hebrew-small-untrained
- No se han encontrado en la informacion proporcionada papers, blogs, repositorios ni demos adicionales.
