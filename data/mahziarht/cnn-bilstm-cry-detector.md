# MahziarHT/CNN-BiLSTM-cry-detector

## Resumen

El modelo CNN-BiLSTM-cry-detector, publicado por MahziarHT en Hugging Face, es un clasificador de audio binario que distingue entre llanto de bebe y sonidos que no son llanto. Se basa en la arquitectura CNN-BiLSTM de DeepInfant (Apache-2.0) sobre espectrogramas log-mel de 80 bandas, pero fue reentrenado desde cero con el conjunto de datos publico Baby Crying Sounds de Kaggle, tras eliminar 456 clips duplicados y conservar 857 clips unicos.

El repositorio distribuye el mismo modelo en dos precisiones: un ONNX en FP32 de 75,6 MB y un ONNX cuantizado en INT8 de 20,0 MB, este ultimo orientado a dispositivos embebidos. La evaluacion se realizo con una particion subject-wise (ningun bebe ni fuente aparece a ambos lados) y tres semillas, documentando una precision de test principal del 88,7% en la semilla 42 (media de 80,0% ± 8,8 entre semillas).

Su relevancia practica reside en la reproducibilidad del protocolo de evaluacion, la validacion numerica de la exportacion INT8 (99,3% de acuerdo de argmax con el modelo PyTorch original) y la definicion de un punto de operacion de alarma con sensibilidad del 97,3% y tasa de falsas alarmas del 6,8% a umbral 0,6.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN + BiLSTM sobre espectrogramas log-mel de 80 bandas |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de audio; ventana deslizante de 7 s) |
| Tipos de cuantizacion | FP32 e INT8 (ONNX) |
| Idiomas soportados | no disponible (clasificacion de audio, no de texto) |
| Licencia | MIT |
| Formato de pesos | ONNX (`model_int8.onnx` 20,0 MB, `model_fp32.onnx` 75,6 MB), mas `labels.json` como metadatos |

## Arquitectura y entrenamiento

El modelo procesa espectrogramas log-mel de 80 bandas (n_mels=80, logaritmo natural, fmax=8000 Hz, htk=False, estandarizacion por archivo) mediante un bloque convolucional CNN seguido de una BiLSTM, segun la arquitectura DeepInfant de Skytells AI Research. La inferencia se realiza con ventanas deslizantes de 7 segundos, combinando las probabilidades mediante su media.

El entrenamiento se rehizo desde cero con el conjunto Baby Crying Sounds de Kaggle (mennaahmed23), deduplicado: se eliminaron 456 clips aumentados y quedaron 857 clips unicos. La evaluacion usa una particion subject-wise con 177 clips de test, sin ajuste sobre test, y se repite con tres semillas. No se informa del numero de tokens ni de un proceso de RLHF/DPO, al tratarse de un modelo de clasificacion de audio supervisado.

## Capacidades

- Deteccion binaria de llanto de bebe frente a sonidos que no son llanto.
- Salida de probabilidad por ventana con umbral de alarma configurable (0,6 por defecto, documentado en `labels.json`).
- Inferencia en streaming mediante ventanas deslizantes de 7 segundos, con modo CLI de archivo y modo microfono en el repositorio de GitHub.
- Exportacion ONNX multiplataforma, con version INT8 numericamente validada frente al modelo original (99,3% de acuerdo de argmax, diferencia maxima de logits de 3,3e-06).
- Clasificacion de tipo de llanto en 6 clases (belly_pain, burping, cold_hot, discomfort, hungry, noise), marcada como solo de investigacion.
- No soporta tool calling, agentes, vision ni audio generativo.

## Casos de uso

- Monitor de bebe en dispositivos embebidos: el modelo INT8 de 20 MB y 23,6 ms de latencia por ventana de 7 s en CPU de escritorio permite ejecutar deteccion continua en hardware con recursos limitados, con una sensibilidad del 97,3% y una tasa de falsas alarmas del 6,8% a umbral 0,6.
- Alertas en aplicaciones moviles o domoticas: integracion via ONNX Runtime en Android, iOS o Linux para notificar llanto en una habitacion y activar acciones de domotica.
- Filtrado de audio en grabaciones de guarderia o monitorizacion remota: el modo CLI de archivo permite procesar grabaciones y etiquetar segmentos con llanto para revision posterior.
- Investigacion en clasificacion de audio: el protocolo subject-wise con tres semillas y los ficheros de resultados en `eval_results.json` sirven como referencia reproducible para comparar nuevos modelos.
- Prototipado de sistemas de alarma con umbral ajustable: el punto de operacion documentado (sensibilidad, precision y falsas alarmas) facilita calibrar el umbral segun el coste de cada tipo de error.
- Clasificacion de tipo de llanto en estudios exploratorios: la version de 6 clases (43,2% de precision, 39,7% macro-F1, frente a una linea base mayoritaria del 19,3%) puede usarse para analisis preliminares, no para produccion.

## Benchmarks y rendimiento

| Modelo / particion | Precision de test | Macro-F1 de test |
|---|---|---|
| Binario (semilla 42) | 88,7% | 88,6% |
| Binario (semilla 1) | 80,2% | 80,2% |
| Binario (semilla 2) | 71,2% | 70,8% |
| Binario, media ± desviacion (3 semillas) | 80,0% ± 8,8 | 79,9% ± 8,9 |
| Clasificacion de 6 clases (semilla 3) | 43,2% | 39,7% |

Datos adicionales: sensibilidad del 97,3%, precision al alarmar del 91,1% y tasa de falsas alarmas del 6,8% con umbral 0,6; precision de 90,0% (INT8) y 89,3% (FP32) en la comprobacion de exportacion sobre 150 clips; latencia en CPU de escritorio de 23,6 ms (INT8) y 44,2 ms (FP32) por ventana de 7 s. La comparacion con un Audio Spectrogram Transformer alcanzo 47,7% / 44,0% en la tarea de 6 clases, pero no se publica en este repositorio.

## Requisitos de hardware

- VRAM estimada: no disponible; el modelo esta pensado para CPU y dispositivos embebidos.
- GPU recomendadas: no se especifican; al ser ONNX de 20-75 MB, cualquier GPU o CPU moderna es suficiente.
- Cabe en GPU de consumo: si, en cualquier GPU de consumo, aunque no es el escenario objetivo.
- Opciones de despliegue: ONNX Runtime (Python, C++, movil), modo CLI y streaming por microfono del repositorio de GitHub.
- Latencia estimada: 23,6 ms (INT8) y 44,2 ms (FP32) por ventana de 7 s en CPU de escritorio.
- La validacion en dispositivo (clase Raspberry Pi) queda como trabajo futuro segun el autor.

## Comparativa con modelos similares

| Modelo | Arquitectura | Precision | Licencia | Disponibilidad |
|---|---|---|---|---|
| CNN-BiLSTM-cry-detector (este) | CNN + BiLSTM, ONNX | 88,7% (semilla 42); 80,0% ± 8,8 media | MIT | ONNX FP32 e INT8, multiplataforma |
| DeepInfant V2 | CNN-BiLSTM | 89% (particion no documentada) | Apache-2.0 | Pesos CoreML solo para Apple |
| Audio Spectrogram Transformer (comparacion del autor) | Transformer sobre espectrograma | 47,7% en 6 clases (no publicado) | no disponible | no disponible |

## Limitaciones y advertencias

- La precision varia notablemente entre semillas (88,7%, 80,2% y 71,2%), con una desviacion de 8,8 puntos; conviene tenerlo en cuenta al fijar expectativas.
- La clasificacion de tipo de llanto (6 clases) no esta lista para despliegue; la clase `cold_hot` tiene un recall casi nulo y la limitacion principal es la falta de datos etiquetados por motivo de llanto.
- La cuantizacion INT8 solo se ha validado en CPU de escritorio; falta validacion en dispositivos embebidos.
- El modelo es binario por diseno: responde "es un llanto?", no "por que llora".
- No es un dispositivo medico y no debe usarse como unico medio de supervision de un bebe.
- La licencia del conjunto de datos de Kaggle no esta declarada en la pagina (CC BY-NC 4.0 segun Heritier et al. 2025; "unspecified" en arXiv:2608.08989), lo que puede afectar a usos comerciales del modelo entrenado aunque la licencia del codigo sea MIT.
- El audio del conjunto de datos se enlaza, no se redistribuye.
- Riesgo de alucinacion: no aplica directamente, pero hay riesgo de falsos positivos y falsos negativos en condiciones acusticas distintas de las del conjunto de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/MahziarHT/CNN-BiLSTM-cry-detector
- Repositorio GitHub: https://github.com/MahziarHT/baby-cry-detector
- Resultados de evaluacion: https://github.com/MahziarHT/baby-cry-detector/blob/main/results/eval_results.json
- DeepInfant (arquitectura base): https://github.com/skytells-research/DeepInfant
- Conjunto de datos: https://www.kaggle.com/datasets/mennaahmed23/baby-crying-sounds-dataset/data
- Articulo citado: arXiv:2608.08989
