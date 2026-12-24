# cyttic/exp42-crnn-real-aug-k1p-seed44

## Resumen

`exp42-crnn-real-aug-k1p-seed44` es un modelo de reconocimiento de texto manuscrito basado en CRNN (red neuronal convolucional recurrente) con decodificacion CTC, desarrollado por el usuario `cyttic` como parte de una serie de experimentos («Pinkas pilot», exp42). El modelo se ha entrenado desde cero con la semilla 44 sobre 12 lineas reales del dataset Pinkas, correspondientes a 1 pagina adaptada, aplicando aumentacion de datos en tiempo de entrenamiento.

El objetivo del modelo es el reconocimiento de lineas de texto manuscrito historico (lectura OCR/HWR linea a linea). Su relevancia es acotada: se trata de un experimento piloto de investigacion con un conjunto de entrenamiento muy reducido, no de un modelo generalista. Con 5.329.926 parametros, es un modelo pequeno orientado a tareas especificas de lectura de manuscritos.

Los resultados reportados por el autor en el conjunto de desarrollo (3 paginas, 108 lineas, con estirado de contraste y decodificacion voraz) son un CER de 0,7085 y un WER de 1,0358, lo que indica un rendimiento bajo y propio de una prueba de concepto con muy pocos datos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN con decodificacion CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de lectura de lineas de imagen, sin ventana de contexto textual) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | CC-BY-NC-SA-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura CRNN (Convolutional Recurrent Neural Network) con cabeza de decodificacion CTC, disenada para transcribir imagenes de lineas de texto manuscrito en secuencias de caracteres. La combinacion de capas convolucionales para extraer rasgos visuales y capas recurrentes para modelar la secuencia, junto con CTC para alinear sin segmentacion previa, es el esquema clasico de lectura de texto en imagen.

El entrenamiento se realizo desde cero (*finetune from scratch*) con la semilla 44 sobre un conjunto minimo de 12 lineas reales del dataset Pinkas, procedente de 1 pagina adaptada. Se activo aumentacion de datos en tiempo de entrenamiento mediante el modulo `exp42_pinkas/pinkas_augment.py`. El dataset Pinkas (Rabaev, Kurar Barakat y El-Sana, Zenodo 2019, CC-BY-4.0) contiene manuscritos historicos. No se dispone de informacion sobre el numero de tokens, la composicion completa del dataset ni el uso de tecnicas de RLHF o DPO, que no aplican a un modelo de reconocimiento de texto.

## Capacidades

- Reconocimiento de texto manuscrito linea a linea (HWR/OCR) mediante transcripcion a nivel de caracter.
- Decodificacion CTC voraz sobre imagenes de lineas preprocesadas.
- Tratamiento de imagenes con contraste estirado (el autor evalua con esta transformacion).
- No dispone de generacion de texto libre, razonamiento, codigo, matematicas ni vision generalista.
- No soporta tool calling, function calling ni comportamiento de agente.
- No se documentan capacidades multilingues.
- No se documenta modo de razonamiento ni etiquetas think.

## Casos de uso

- Transcripcion de manuscritos historicos: el modelo puede usarse como base experimental para leer lineas de documentos del dataset Pinkas, aunque el CER reportado (0,7085) limita su utilidad a investigacion y pruebas.
- Linea base en experimentos de HWR: sirve como punto de comparacion para medir el efecto de la aumentacion de datos y del numero de lineas de entrenamiento en arquitecturas CRNN-CTC.
- Prototipado de pipelines OCR: permite validar el flujo completo (recorte de lineas, preprocesado con estirado de contraste, decodificacion CTC) antes de entrenar modelos con mas datos.
- Estudio de sobreajuste con datos escasos: con solo 12 lineas de entrenamiento, el modelo es un caso de estudio sobre generalizacion y aumentacion en lectura de manuscritos.
- Docencia e investigacion en reconocimiento de texto: ejemplo reproducible (semilla 44, resultados en `results.json` y `dev_predictions.tsv`) para ensenar entrenamiento de CRNN con CTC.
- Evaluacion de tecnicas de preprocesado: la evaluacion con estirado de contraste permite comparar el impacto de transformaciones de imagen en el CER y el WER.

## Benchmarks y rendimiento

| Metrica | Valor | Condiciones |
|---|---|---|
| CER | 0,7085 | Conjunto dev: 3 paginas, 108 lineas, estirado de contraste, greedy |
| WER | 1,0358 | Conjunto dev: 3 paginas, 108 lineas, estirado de contraste, greedy |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en detalle; con 5,33 M de parametros, el modelo cabe holgadamente en cualquier GPU consumer e incluso en CPU (del orden de decenas de MB en float32, sin dato oficial).
- GPU recomendadas: no disponible; cualquier GPU con al menos unos cientos de MB libres es suficiente por el tamano del modelo.
- Cabe en GPU consumer: si, por su reducido numero de parametros; no se especifican modelos concretos.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI; el repo incluye `model.safetensors` y scripts de evaluacion del autor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (CER dev) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| exp42-crnn-real-aug-k1p-seed44 | 5.329.926 | no disponible | 0,7085 | CC-BY-NC-SA-4.0 | Hugging Face (0 descargas) |
| Alternativas CRNN-CTC para HWR | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Rendimiento muy bajo en desarrollo: CER de 0,7085 y WER de 1,0358 indican errores elevados en la transcripcion.
- Entrenado solo con 12 lineas reales de 1 pagina, lo que implica una capacidad de generalizacion muy limitada y alto riesgo de sobreajuste.
- Sesgos conocidos: sesgo hacia el estilo, la caligrafia y el contenido del dataset Pinkas; no se documentan otros sesgos.
- Riesgo de alucinacion: no aplica en el sentido de generacion libre, aunque el decodificador CTC puede producir transcripciones incorrectas o caracteres espurios.
- Restricciones de licencia: CC-BY-NC-SA-4.0 prohibe el uso comercial y exige compartir igual; ademas, el dataset fuente Pinkas es CC-BY-4.0.
- Uso en produccion no recomendado por el reducido conjunto de entrenamiento y el rendimiento reportado.
- No se documentan idiomas soportados ni capacidad de contexto textual.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-crnn-real-aug-k1p-seed44
- Dataset Pinkas (Zenodo 2019, Rabaev, Kurar Barakat, El-Sana): no disponible el enlace directo en la informacion proporcionada
- Paper del dataset Pinkas: no disponible
- Repositorio de codigo: no disponible
