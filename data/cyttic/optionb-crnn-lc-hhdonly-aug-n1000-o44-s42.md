# cyttic/optionb-crnn-lc-hhdonly-aug-n1000-o44-s42

## Resumen

`optionb-crnn-lc-hhdonly-aug-n1000-o44-s42` es un modelo de reconocimiento de texto manuscrito (HTR, por sus siglas en ingles) basado en una CRNN con decodificacion CTC, desarrollado por el usuario `cyttic` y publicado bajo licencia MIT. El modelo sigue el estilo de PyLaia: cinco bloques convolucionales seguidos de una BiLSTM de tres capas, y esta entrenado desde cero sobre el split HHD Option-B (`cyttic/hhd-optionb-split`).

Se trata de un experimento de curva de aprendizaje: se entrenaron 1000 lineas de texto procedentes de 94 escritores, con subconjuntos anidados de escritores y semilla de subconjunto 44. El mejor checkpoint corresponde a la epoca 93 sobre el 20 por ciento de escritores de validacion fijo, sin fase 2. En test (955 lineas, decodificacion greedy, entrada con expansion de contraste) obtiene CER 0.1001 y WER 0.4175.

El interes de esta ficha es limitado pero claro: documenta un punto concreto de una curva de aprendizaje con aumento de datos activado, util como referencia para estudiar el efecto del numero de lineas y escritores en un sistema HTR de tamano reducido (5,3 millones de parametros). No es un modelo listo para produccion general, sino una pieza experimental reproducible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN CTC: 5 bloques convolucionales + BiLSTM de 3 capas (estilo PyLaia) |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de lectura de lineas de imagen, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (acompanado de results.json, test_predictions.tsv y logs de entrenamiento) |

## Arquitectura y entrenamiento

El modelo implementa un reconocedor de lineas de texto manuscrito del tipo CRNN con funcion de perdida CTC. La parte convolucional consta de cinco bloques que extraen una secuencia de caracteristicas verticales de la imagen de la linea; sobre esa secuencia opera una BiLSTM de tres capas que modela el contexto secuencial antes de proyectar a logits de caracteres. La decodificacion usada en evaluacion es greedy.

El entrenamiento se realizo desde cero sobre el split `cyttic/hhd-optionb-split`, en la ejecucion `lc_hhdonly_n1000_o44_s42` con semilla 42. El conjunto de entrenamiento comprende 1000 lineas de 94 escritores seleccionados mediante subconjuntos anidados (semilla de subconjunto 44). Se activo aumento de datos en tiempo de entrenamiento mediante `exp42_pinkas/pinkas_augment.py`. El mejor punto fue la epoca 93, evaluada sobre un conjunto de desarrollo fijo del 20 por ciento de escritores, sin ejecutar una fase 2 de ajuste. En test, sobre 955 lineas con entrada sometida a expansion de contraste, se obtuvieron CER 0.1001 y WER 0.4175.

## Capacidades

- Reconocimiento offline de texto manuscrito en lineas de imagen (transcripcion linea a linea).
- Decodificacion CTC greedy en inferencia; no se documenta decodificacion con modelo de lenguaje ni beam search.
- Salida a nivel de caracteres, evaluable mediante CER y WER.
- Robustez parcial frente a variacion de contraste de entrada, ya que la evaluacion reportada aplica expansion de contraste.
- Soporte de tool calling, agentes, razonamiento multietapa y capacidades multilingues: no disponible en la informacion proporcionada.
- Capacidades especiales (modo thinking, vision generativa, audio): no disponibles; se trata exclusivamente de vision de entrada con salida textual transcrita.

## Casos de uso

- Investigacion en curvas de aprendizaje HTR: el modelo sirve como punto de referencia (1000 lineas, 94 escritores, semilla 44) para comparar el efecto del volumen de datos sobre CER y WER en arquitecturas CRNN CTC.
- Transcripcion de documentos historicos de escritura latina: el modelo esta entrenado sobre HHD, un corpus de manuscritos historicos, por lo que puede emplearse en proyectos de digitalizacion archivistica con lineas segmentadas previamente.
- Linea base para comparar tecnicas de aumento de datos: al estar entrenado con `pinkas_augment.py` activado, permite medir la ganancia del aumento frente a ejecuciones sin aumento en la misma curva de aprendizaje.
- Evaluacion reproducible de pipelines PyLaia: los artefactos incluidos (`results.json`, `test_predictions.tsv`) permiten verificar metricas y comparar predicciones linea a linea.
- Componente de un sistema de transcripcion en dos etapas: el modelo puede actuar como lector de lineas delante de un corrector ortografico o de un modelo de lenguaje que reduzca el WER del 41,75 por ciento.
- Docencia y prototipado: con 5,3 millones de parametros es ligero y desplegable en CPU para demostraciones de reconocimiento de escritura manuscrita.
- Generacion de datos sinteticos de entrenamiento: las transcripciones y predicciones pueden usarse para analizar patrones de error por escritor o por linea.

## Benchmarks y rendimiento

| Metrica | Valor | Condiciones |
|---|---|---|
| CER (test) | 0.1001 | 955 lineas, decodificacion greedy, entrada con expansion de contraste |
| WER (test) | 0.4175 | 955 lineas, decodificacion greedy, entrada con expansion de contraste |
| Mejor epoca | 93 | Desarrollo fijo del 20 por ciento de escritores, sin fase 2 |

No se han publicado en la informacion disponible resultados comparativos con otros modelos (MMLU, HumanEval, GSM8K u otros no son aplicables a esta tarea).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 5,33 millones de parametros en fp32 el peso ocupa aproximadamente 21 MB, y en fp16 unos 11 MB, por lo que la memoria dominante sera la de las activaciones de la CNN sobre imagenes de linea.
- GPU recomendadas: no disponibles; cualquier GPU consumer moderna (por ejemplo, GTX 1660, RTX 3060, RTX 4090) es sobradamente capaz para un modelo de este tamano.
- Cabe en GPU consumer: si, con amplio margen, y tambien en CPU.
- Opciones de despliegue: no se documentan; al usar pesos safetensors y arquitectura estilo PyLaia, el despliegue natural seria via PyLaia o un cargador PyTorch propio. No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI (no aplicables a una CRNN de vision).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Metricas publicadas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `optionb-crnn-lc-hhdonly-aug-n1000-o44-s42` | 5.329.926 | HTR linea CRNN CTC | CER 0.1001, WER 0.4175 (955 lineas) | MIT | Hugging Face (`cyttic`) |
| Otros modelos de la familia de curvas de aprendizaje de `cyttic` | no disponible en la informacion | HTR linea CRNN CTC | no disponible | no disponible | presumiblemente en el mismo Hub |
| Modelos PyLaia/HHD publicos | no disponible | HTR linea | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la informacion proporcionada para establecer una comparativa numerica fiable con alternativas concretas.

## Limitaciones y advertencias

- Entrenado con solo 1000 lineas y 94 escritores: la generalizacion a escritores y dominios no vistos es limitada, como refleja el WER del 41,75 por ciento.
- El CER del 10 por ciento implica errores de caracter frecuentes; no es apto para transcripcion automatica sin revision humana.
- El resultado de test se obtuvo con expansion de contraste en la entrada; sin ese preprocesado el rendimiento puede degradarse y no esta documentado.
- No hay informacion sobre idiomas, alfabeto o conjunto de caracteres soportado; se asume el del corpus HHD, pero no esta confirmado en los metadatos.
- No se documentan sesgos; al tratarse de un corpus historico, es esperable sesgo hacia la escritura y la ortografia de ese corpus.
- Riesgo de alucinacion textual: en CRNN CTC la salida esta restringida al vocabulario de caracteres aprendido, pero puede producir transcripciones plausibles incorrectas en lineas deterioradas.
- Licencia MIT: permite uso comercial y modificacion con atribucion; no obstante, el modelo es un artefacto experimental y no se ofrece garantia de idoneidad.
- El repositorio figura con 0.0 GB y 0 descargas; conviene verificar la integridad de los ficheros antes de reutilizarlo.
- No se especifica el pipeline en el Hub, por lo que no hay integracion directa con `transformers`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/optionb-crnn-lc-hhdonly-aug-n1000-o44-s42
- Split de datos referenciado: https://huggingface.co/cyttic/hhd-optionb-split
- Repositorio y paper de PyLaia (arquitectura de referencia): no disponible en la informacion proporcionada
- Script de aumento de datos `exp42_pinkas/pinkas_augment.py`: no disponible como enlace publico en la informacion proporcionada
