# cyttic/optionb-crnn-lc-hhdonly-aug-n100-s44

## Resumen

`optionb-crnn-lc-hhdonly-aug-n100-s44` es un modelo de reconocimiento optico de escritura manuscrita (HTR, *handwritten text recognition*) desarrollado por el usuario `cyttic`. Se trata de una CRNN (red neuronal convolucional recurrente) con cabecera CTC, compuesta por 5 bloques convolucionales y una BiLSTM de 3 capas, siguiendo el estilo de la libreria PyLaia. El modelo se entrena desde cero sobre el split `cyttic/hhd-optionb-split`, en la ejecucion `lc_hhdonly_n100_s44` con semilla 44.

El modelo forma parte de un experimento de curva de aprendizaje (*learning curve*): se entrena con solo 100 lineas de texto procedentes de 11 escritores, usando subconjuntos anidados de escritores con semilla de subconjunto 42. El checkpoint publicado corresponde a la mejor epoca (epoca 1) evaluada sobre el 20 % fijo de escritores de desarrollo, sin fase 2 de entrenamiento.

Su relevancia es acotada y experimental: con solo 5.329.926 parametros y un regimen de datos extremadamente reducido, el resultado en test (955 lineas, decodificacion greedy) es CER 1.0000 y WER 1.0000, es decir, el modelo no produce ninguna transcripcion correcta. Resulta util como referencia negativa y como pieza de un estudio sobre el efecto del tamano del conjunto de entrenamiento en HTR, no como modelo desplegable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN con cabecera CTC: 5 bloques convolucionales + BiLSTM de 3 capas (estilo PyLaia) |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de lineas de imagen, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (`model.safetensors`), acompanado de `results.json`, `test_predictions.tsv` y logs de entrenamiento |

## Arquitectura y entrenamiento

La arquitectura es una CRNN clasica para HTR: una pila de 5 bloques convolucionales que extraen caracteristicas de la imagen de la linea manuscrita, seguida de una BiLSTM de 3 capas que modela la secuencia temporal y una capa de salida con funcion de perdida CTC para alinear caracteres sin segmentacion previa. El diseno replica el esquema de PyLaia, habitual en competiciones de transcripcion de manuscritos.

El entrenamiento se realiza desde cero sobre el split HHD Option-B (`cyttic/hhd-optionb-split`), en la ejecucion `lc_hhdonly_n100_s44` con semilla 44. Se usan 100 lineas de entrenamiento de 11 escritores (subconjuntos anidados de escritores con SUBSET_SEED 42) y un 20 % fijo de escritores como conjunto de desarrollo. Se aplica aumento de datos en tiempo de entrenamiento (`exp42_pinkas/pinkas_augment.py`) y la entrada de test se procesa con estiramiento de contraste (*contrast-stretched*). No se ejecuta fase 2 y el mejor checkpoint es el de la epoca 1. No se dispone de informacion sobre numero total de tokens, composicion del dataset ni uso de RLHF o DPO, que no aplican a este tipo de modelo.

## Capacidades

- Reconocimiento de texto manuscrito en imagenes de linea (transcripcion a nivel de linea, no de pagina completa).
- Decodificacion CTC con estrategia greedy.
- Funcionamiento con imagenes preprocesadas con estiramiento de contraste.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidades multilingues: no disponible; el experimento se limita al corpus HHD.
- No dispone de modo thinking, vision general, audio ni otras capacidades especiales.
- En la practica, con el checkpoint publicado, la salida no acierta ningun caracter (CER 1.0000 en test).

## Casos de uso

- Referencia negativa en estudios de curvas de aprendizaje: sirve para documentar el comportamiento de una CRNN cuando el conjunto de entrenamiento es de solo 100 lineas, comparando su CER con el de ejecuciones con mas datos.
- Reproduccion de experimentos de HTR: el repositorio incluye `results.json`, `test_predictions.tsv` y logs, lo que permite auditar la ejecucion `lc_hhdonly_n100_s44` paso a paso.
- Validacion de pipelines de evaluacion: util para comprobar que el codigo de decodificacion greedy, calculo de CER/WER y preprocesado de contraste funciona correctamente sobre un caso conocido de fallo total.
- Base para ablation studies: al fijar semilla 44 y 11 escritores, permite aislar el efecto del aumento de datos (`pinkas_augment.py`) frente a ejecuciones sin aumento.
- Docencia y divulgacion: ejemplo didactico de arquitectura CRNN+CTC y de como interpretar metricas CER/WER en el limite inferior de datos.
- Punto de partida para fine-tuning controlado: aunque el checkpoint no transcribe, su estructura PyLaia permite inicializar experimentos con mas lineas y comparar la mejora frente a este regimen de 100 lineas.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto |
|---|---|---|
| CER | 1.0000 | Test HHD Option-B, 955 lineas, greedy, entrada con estiramiento de contraste |
| WER | 1.0000 | Test HHD Option-B, 955 lineas, greedy, entrada con estiramiento de contraste |

No se han publicado resultados adicionales de benchmarks (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ni son aplicables a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa, dado el tamano de 5,3 M de parametros; no se dispone de mediciones publicadas.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el modelo cabe en CPU para inferencia por linea.
- Cabe en GPU consumer: si, sin restricciones practicas de memoria.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que no son adecuadas para una CRNN+CTC; el despliegue natural seria via PyTorch o el ecosistema PyLaia.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | CER en test | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| optionb-crnn-lc-hhdonly-aug-n100-s44 | 5.329.926 | no aplica | 1.0000 | MIT | Hugging Face |
| Otras ejecuciones de la misma curva de aprendizaje (`lc_*`) | no disponible | no aplica | no disponible | no disponible | no disponible |
| CRNN PyLaia de referencia sobre corpus completos | no disponible | no aplica | no disponible | no disponible | no disponible |

No se dispone de datos publicados de modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El checkpoint publicado no transcribe correctamente ninguna linea: CER y WER de 1.0000 sobre las 955 lineas de test.
- Entrenado con solo 100 lineas de 11 escritores; la generalizacion a escritores no vistos es nula en la practica.
- El mejor checkpoint corresponde a la epoca 1, sin fase 2, lo que sugiere un regimen de entrenamiento incompleto.
- No hay informacion sobre sesgos, pero el corpus HHD y el reducido numero de escritores pueden introducir sesgos de estilo y de dominio.
- Riesgo de alucinacion: en modelos CTC no aplica en el sentido de los LLM, pero la decodificacion puede producir secuencias espurias; en este caso la salida es directamente erronea.
- Limitaciones de contexto e idioma: no disponible; el modelo trabaja a nivel de linea y no de pagina.
- Licencia MIT: permite uso comercial y modificacion, pero el estado del modelo hace inviable su uso en produccion.
- No debe emplearse como componente de un sistema real de transcripcion sin reentrenamiento con un volumen de datos adecuado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/optionb-crnn-lc-hhdonly-aug-n100-s44
- Split de datos referenciado: https://huggingface.co/datasets/cyttic/hhd-optionb-split
- Repositorio PyLaia (arquitectura de referencia): https://github.com/jpuigcerver/PyLaia
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion disponible.
