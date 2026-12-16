# cyttic/exp42-crnn-real-aug-fixed100-f1k3p

## Resumen

`exp42-crnn-real-aug-fixed100-f1k3p` es un modelo de reconocimiento óptico de caracteres manuscritos (OCR/HTR) basado en una red neuronal convolucional recurrente (CRNN) con decodificación CTC, publicado por el usuario `cyttic` en Hugging Face. Forma parte de una serie de experimentos ("Pinkas pilot", experimento 42) orientados al reconocimiento de texto manuscrito histórico en documentos del corpus Pinkas. El modelo se ha entrenado desde cero (finetune from scratch) con semilla 42 sobre 83 líneas reales procedentes de 3 páginas de adaptación.

El modelo ocupa 5.329.926 parámetros (aproximadamente 5,3 millones) y se distribuye en formato `safetensors` bajo licencia MIT. Su relevancia es limitada y experimental: se trata de un artefacto de investigación con métricas de desarrollo muy pobres (CER 0,4446 y WER 0,9428 sobre 108 líneas de 3 páginas de dev), lo que indica que aún no está listo para uso en producción. No obstante, resulta útil como referencia reproducible de un pipeline de HTR con aumento de datos y para estudiar el comportamiento de arquitecturas CRNN+CTC en dominios de manuscrito histórico con pocos datos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (Convolutional Recurrent Neural Network) con decodificacion CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision/OCR, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (entrenado sobre lineas manuscritas del corpus Pinkas) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura CRNN con decodificacion CTC, un esquema clasico para reconocimiento de texto en imagen: una pila convolucional extrae caracteristicas de la imagen de la linea manuscrita, una capa recurrente modela la secuencia y la salida se decodifica mediante CTC greedy. El entrenamiento se realizo desde cero (no es un finetune de un modelo preentrenado) con semilla 42 y un esquema fijo de 100 epocas, sin seleccion de checkpoint basada en el conjunto de desarrollo ("the dev pages chose nothing").

Los datos de entrenamiento son 83 lineas reales procedentes de 3 paginas de adaptacion del corpus Pinkas (Rabaev, Kurar Barakat, El-Sana, *The Pinkas Dataset*, Zenodo 2019, CC-BY-4.0). Se aplico aumento de datos en tiempo de entrenamiento mediante el modulo `exp42_pinkas/pinkas_augment.py`, con una transformacion de rotacion A1 (fold 1). Las paginas reservadas para evaluacion fueron `pinkas:Page 130_2`, `pinkas:Page 115_1`, `pinkas:Page 121_2`, `pinkas:Page 130_1`, `pinkas:Page 107_1` y `pinkas:Page 122_1`. No se documenta el uso de RLHF, DPO ni tecnicas de alineacion, algo esperable en un modelo de OCR.

## Capacidades

- Reconocimiento de texto manuscrito en imagenes de lineas (HTR/OCR) mediante decodificacion CTC greedy.
- Generacion de transcripciones a nivel de linea, no de documento completo.
- Capacidad multilingue: no disponible; el entrenamiento se limita a lineas del corpus Pinkas.
- Soporte de tool calling / function calling: no disponible (no es un modelo de lenguaje).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo thinking, vision general, audio: no disponible; la unica modalidad de entrada es imagen de linea manuscrita.

## Casos de uso

- Investigacion academica en HTR historico: el modelo sirve como linea base reproducible (semilla 42, esquema fijo de 100 epocas) para comparar el efecto del aumento de datos y de distintas configuraciones CRNN+CTC sobre el corpus Pinkas.
- Prototipado de pipelines de transcripcion de manuscritos: puede integrarse en un pipeline que segmente paginas en lineas y aplique el CRNN linea a linea para obtener transcripciones preliminares, aunque la calidad actual (CER 0,4446) exige revision humana.
- Estudio del impacto del data augmentation: al documentar explicitamente la transformacion A1 (rotacion fold 1), permite aislar su contribucion frente a runs sin aumento.
- Generacion de predicciones de desarrollo para analisis de errores: el repo incluye `dev_predictions.tsv`, util para inspeccionar confusiones caracter a caracter y guiar mejoras del modelo.
- Benchmark interno de series experimentales: al pertenecer a una serie `exp42`, permite comparar variantes (distintos seeds, schedules, aumentos) dentro del mismo marco de evaluacion.
- Docencia y formacion en OCR/HTR: ejemplo compacto (5,3 M de parametros) y de bajo coste computacional para ilustrar el funcionamiento de CRNN+CTC con decodificacion greedy.
- Reproducibilidad de experimentos: la inclusion de `results.json`, log de entrenamiento y predicciones de dev facilita replicar y auditar el run.

## Benchmarks y rendimiento

Los unicos resultados publicados en la informacion disponible corresponden al conjunto de desarrollo (3 paginas, 108 lineas, contraste estirado, decodificacion greedy):

| Metrica | Valor |
|---|---|
| CER (dev) | 0,4446 |
| WER (dev) | 0,9428 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible, algo esperable dado que se trata de un modelo de OCR y no de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 5,3 M de parametros en `safetensors` (precision no especificada), la huella en memoria es del orden de decenas de MB, muy por debajo de cualquier GPU consumer.
- GPU recomendadas: cualquier GPU moderna es suficiente; el modelo cabe holgadamente en tarjetas consumer como RTX 3060, RTX 4090 o incluso en CPU.
- Cabe en consumer GPU: si, en practicamente cualquier GPU consumer e incluso en CPU.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un CRNN de OCR). El despliegue natural seria mediante PyTorch/safetensors en un script propio.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de comparativas publicadas en la informacion proporcionada. Como referencia cualitativa, los modelos de HTR para manuscritos historicos suelen basarse en arquitecturas CRNN+CTC o en transformadores de vision (p. ej. enfoques tipo TrOCR), pero no se han facilitado datos de rendimiento de alternativas para establecer una comparacion numerica. Por tanto, la comparativa se considera no disponible.

## Limitaciones y advertencias

- Rendimiento muy bajo en desarrollo (CER 0,4446, WER 0,9428): no es apto para uso en produccion sin revision humana intensiva.
- Entrenado con solo 83 lineas reales de 3 paginas: riesgo alto de sobreajuste y de generalizacion pobre a otras paginas, escribas o dominios.
- La seleccion de checkpoint no se baso en el conjunto de desarrollo ("the dev pages chose nothing"), por lo que no hay garantia de que el modelo final sea el mejor en terminos de CER.
- Sesgos conocidos: no disponibles; al estar restringido al corpus Pinkas, su comportamiento fuera de ese dominio es incierto.
- Riesgo de alucinacion: en OCR se manifiesta como sustituciones, omisiones e inserciones de caracteres; con WER 0,9428 el riesgo es elevado.
- Limitaciones de idioma y contexto: no se documentan idiomas soportados ni longitud de contexto (es un modelo de linea, no de documento).
- Restricciones de licencia: licencia MIT para el modelo; el corpus Pinkas subyacente es CC-BY-4.0, por lo que debe respetarse la atribucion correspondiente al usar datos derivados.
- Caveat para produccion: el tamano del repo es 0.0 GB y las descargas/likes son 0, lo que sugiere un artefacto experimental sin validacion externa.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-crnn-real-aug-fixed100-f1k3p
- Corpus Pinkas (referencia citada en la model card): Rabaev, Kurar Barakat, El-Sana, *The Pinkas Dataset*, Zenodo 2019 (CC-BY-4.0). No se proporciona URL directa en la informacion disponible.
