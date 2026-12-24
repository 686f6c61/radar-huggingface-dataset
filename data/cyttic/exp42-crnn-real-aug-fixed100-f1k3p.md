# cyttic/exp42-crnn-real-aug-fixed100-f1k3p

## Resumen

exp42-crnn-real-aug-fixed100-f1k3p es un modelo de reconocimiento optico de caracteres manuscritos (HTR, *handwritten text recognition*) desarrollado por el usuario cyttic, consistente en un lector CRNN con decodificacion CTC entrenado desde cero sobre lineas manuscritas del Pinkas Dataset. El objetivo es transcribir lineas de texto historiografico manuscrito a secuencias de caracteres; en concreto, la ejecucion se ha entrenado sobre 83 lineas reales del conjunto Pinkas correspondientes a 3 paginas de adaptacion.

El modelo tiene 5.329.926 parametros (pesos completos segun los metadatos del Hub) y su repositorio ocupa menos de 1 GB. Se publica como un experimento concreto (identificador `exp42`, semilla 42) del proyecto Pinkas pilot, con un esquema fijo de 100 epocas y aumento de datos activado en tiempo de entrenamiento (rotacion A1 *fold 1* mediante `exp42_pinkas/pinkas_augment.py`). No se documentan datos de arquitectura detallados en la model card mas alla de la familia CRNN CTC.

Su relevancia es acotada y experimental: no es un modelo generalista de IA, sino un artefacto reproducible de investigacion para reconocimiento de manuscritos historicos sobre un dataset especifico. Los resultados publicados muestran un CER de 0,4446 y un WER de 0,9428 medidos en tres paginas de desarrollo (108 lineas, con contraste estirado y decodificacion greedy), lo que indica un rendimiento bajo y un modelo claramente en fase piloto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (red neuronal convolucional recurrente) con decodificacion CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles (transcripcion de caracteres manuscritos del Pinkas Dataset) |
| Licencia | cc-by-nc-sa-4.0 |
| Formato de pesos | safetensors (tambien se incluyen `results.json`, `dev_predictions.tsv` y el log de entrenamiento) |

## Arquitectura y entrenamiento

El modelo pertenece a la familia CRNN (convolutional recurrent neural network) combinada con loss CTC, una arquitectura estandar en HTR: una pila de capas convolucionales extrae caracteristicas por franja horizontal de la linea de texto, capas recurrentes modelan las dependencias temporales y la salida se decodifica con CTC para obtener la secuencia de caracteres sin necesidad de alinear explicitamente a nivel de pixel. La model card no detalla el numero de capas, el tipo de unidades recurrentes (LSTM/GRU/BiLSTM) ni las dimensiones de las mismas.

El entrenamiento se realizo "from scratch" (sin inicializacion a partir de otros pesos) con semilla 42, sobre 83 lineas reales del Pinkas Dataset procedentes de 3 paginas de adaptacion. Se activo aumento de datos en tiempo de entrenamiento (`exp42_pinkas/pinkas_augment.py`), en concreto rotacion A1 en el *fold* 1. El entrenamiento siguio un calendario fijo de 100 epocas; el modelo final no fue seleccionado mediante ajuste sobre desarrollo ("the dev pages chose nothing"). Las paginas retenidas para la evaluacion fueron pinkas:Page 130_2, pinkas:Page 115_1, pinkas:Page 121_2, pinkas:Page 130_1, pinkas:Page 107_1 y pinkas:Page 122_1. No se informa de numero total de tokens, composicion completa del dataset ni uso de RLHF/DPO.

## Capacidades

- Reconocimiento de texto manuscrito linea a linea mediante CRNN + CTC.
- Decodificacion greedy sobre las salidas del modelo (es el modo empleado en la evaluacion).
- Entrenamiento y evaluacion reproducibles: se publican `results.json`, `dev_predictions.tsv` y el log de entrenamiento.
- No se documenta soporte de tool calling ni de function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta capacidad multilingue especifica; el vocabulario esta acotado al del Pinkas Dataset.
- No se documenta modo de pensamiento (*thinking*), vision, audio ni ninguna otra capacidad especial.

## Casos de uso

- Digitalizacion de archivos historicos en hebreo/Pinkas: el modelo transcribe lineas manuscritas a texto, util como linea base experimental para comparar con modelos HTR mas grandes en el proyecto Pinkas pilot.
- Reproduccion de experimentos de la linea `exp42`: al publicarse semilla, esquema de aumento de datos y calendario de 100 epocas, sirve para replicar resultados y como referencia de los efectos de la rotacion A1 *fold 1*.
- Investigacion sobre aumento de datos en HTR de baja资源: permite comparar el impacto del aumento con respecto a otros runs `crnn_real_aug_fixed100` del mismo autor.
- Prueba de pipeline HTR completo: el repositorio incluye `dev_predictions.tsv`, lo que facilita la verificacion del formato de salida y de la metrica CER/WER antes de escalar a modelos mayores.
- Generacion de lineas base (baseline) para conjunto de desarrollo: util como referencia negativa o punto de partida al evaluar modelos de HTR generalistas sobre el mismo conjunto de paginas retenidas.
- Analisis de errores: al tener CER/WER publicados y predicciones por pagina (`dev_predictions.tsv`), se puede estudiar el patron de confusiones en particular sobre manuscrito con contraste estirado.

## Benchmarks y rendimiento

Los unicos datos publicados en la model card son la evaluacion sobre las paginas de desarrollo:

| Metrica | Valor |
|---|---|
| CER (character error rate) | 0,4446 |
| WER (word error rate) | 0,9428 |
| Conjunto de evaluacion | 3 paginas de desarrollo, 108 lineas, contraste estirado, decodificacion greedy |

No se han publicado resultados de benchmarks en la informacion disponible para comparativas tipo MMLU, HumanEval, GSM8K ni otros benchmarks estandar de LLM (no son aplicables a un modelo HTR de 5,3 M de parametros).

## Requisitos de hardware

- VRAM estimada: no disponible en la model card. Con 5,3 M de parametros, la inferencia en punto flotante de 32 bits ocuparia del orden de 21 MB de pesos, por lo que cabe con holgura en GPU consumer.
- GPU recomendadas: cualquier GPU consumer moderna (GTX 1080, RTX 2080, RTX 3070, RTX 4090, etc.) por el reducido tamano del modelo; tambien es viable ejecutar en CPU.
- Cabe en GPU consumer: si, por tamano.
- Opciones de despliegue: no se documenta ningun framework especifico (vLLM, llama.cpp, Ollama, TGI no son aplicables; es un CRNN personalizado).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se identifican modelos equivalentes publicados con datos comparables en la informacion disponible. El modelo convive con otros runs de la misma serie del autor, pero no se aportan cifras de esos runs en la model card.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| exp42-crnn-real-aug-fixed100-f1k3p | 5,33 M | no disponible | CER 0,4446 / WER 0,9428 (3 paginas de desarrollo) | cc-by-nc-sa-4.0 | Hugging Face |
| Otros runs `exp42-crnn-real-aug-fixed100` del mismo autor | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Rendimiento bajo: CER de 0,4446 y WER de 0,9428 indican que aproximadamente el 44% de los caracteres y mas del 94% de las palabras se transcriben con errores; no es un modelo apto para produccion.
- Entrenado sobre un conjunto muy pequeno (83 lineas reales de 3 paginas del Pinkas Dataset); la generalizacion a otras paginas, estilos calibration o dominios es dudosa.
- No se documentan sesgos especificos, pero al estar limitado al Pinkas Dataset su comportamiento fuera de ese corpus y de esa caligrafia no esta caracterizado.
- Riesgo de alucinacion de caracteres: en HTR CTC con decodificacion greedy, las salidas pueden incluir caracteres espurios o perdidas, especialmente con contraste estirado.
- La evaluacion se realizo sobre paginas de desarrollo con preprocesado concreto (contraste estirado) y decodificacion greedy; no se han publicado resultados con otros preprocesados ni otro decodificador.
- La licencia CC-BY-NC-SA-4.0 prohibe el uso comercial y exige atribucion y compartir igual; no es valida para productos comerciales.
- El modelo fue entrenado "from scratch" sin seleccion de modelo sobre desarrollo ("the dev pages chose nothing"), lo que limita su calidad final.
- No se han documentado idiomas soportados ni tipo de cuantizacion; el autor no publica una pipeline de inferencia ni demos.
- El modelo se creo el 2026-12-15, es muy reciente (0 descargas, 0 likes) y no ha sido validado por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-crnn-real-aug-fixed100-f1k3p
- Pinkas Dataset (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019, CC-BY-4.0): no disponible en la informacion proporcionada; no se incluye URL concreta.
- No se han encontrado otros enlaces (paper, blog, demo) en la informacion proporcionada.
