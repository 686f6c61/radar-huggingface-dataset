# minagayid/robotic-surgery-kvasir-instrument-unet

## Resumen

`robotic-surgery-kvasir-instrument-unet` es una red U-Net pequena (535.810 parametros) entrenada para segmentar el instrumento quirurgico en fotogramas endoscopicos del conjunto de datos Kvasir-Instrument. La publica el usuario de Hugging Face `minagayid` como checkpoint en punto flotante (`kvasir_unet_small.pt`) de una rama concreta de un entrenamiento de cirugia robotica, reejecutada en una GPU gratuita de Kaggle tras perderse los pesos de la primera ejecucion.

El modelo resuelve una tarea de segmentacion binaria (fondo frente a instrumento) sobre imagenes de 160x160 pixeles. Su relevancia es limitada y muy acotada: es un artefacto de investigacion reproducible, con scripts de verificacion incluidos, cuyo interes principal es documentar la variabilidad entre ejecuciones del mismo receta de entrenamiento (0,6833 frente a 0,7544 mIoU en el mismo split de test de 60 fotogramas).

No es una herramienta clinica ni quirurgica: no tiene validacion regulatoria, no se ha probado en video en directo y no realiza seguimiento ni identificacion del instrumento. Su uso previsto es exclusivamente de investigacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | U-Net (red convolucional encoder-decoder) |
| Parametros totales | 535.810 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada de imagen 160x160) |
| Tipos de cuantizacion | no disponible (solo checkpoint float en PyTorch) |
| Idiomas soportados | no aplica (modelo de vision) |
| Licencia | other (pesos publicados para uso en investigacion en los mismos terminos que los datos) |
| Formato de pesos | PyTorch (`.pt`) |

## Arquitectura y entrenamiento

Se trata de una U-Net convolucional clasica de tamano reducido, con 535.810 parametros y entrada de 160x160 pixeles en tres canales. La salida es una segmentacion de dos clases: fondo e instrumento. La definicion del modelo esta en `unet_small.py`, copiada literalmente del kernel de entrenamiento original.

El entrenamiento se realizo sobre Kvasir-Instrument (590 pares imagen/mascara), con un split 470/60/60 generado mediante `np.random.RandomState(0).permutation` sobre la lista de ficheros ordenada. La mascara se obtiene como nivel de gris superior a 127. El regimen fue de 12 epocas con semilla 0. El checkpoint publicado corresponde a una segunda ejecucion de la misma rama: la primera obtuvo 0,6833 mIoU pero no guardo pesos. La hipotesis del autor (no confirmada) es que la diferencia de resultados se debe a una inicializacion distinta de los pesos, ya que en el kernel original esta rama se ejecutaba despues de la rama de CholecSeg8k y heredaba un estado de RNG avanzado. No se documento uso de RLHF, DPO ni tecnicas de aumento o regularizacion adicionales.

## Capacidades

- Segmentacion binaria de instrumento quirurgico en un unico fotograma endoscopico (fondo frente a instrumento).
- Entrada de imagen RGB de 160x160 pixeles.
- Salida de mascara de segmentacion a la misma resolucion.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues (es un modelo de vision).
- No realiza seguimiento temporal del instrumento entre fotogramas ni identificacion del tipo de instrumento.
- No dispone de modo de razonamiento ni capacidades de audio.

## Casos de uso

- Reproduccion de resultados de investigacion: el repositorio incluye `verify_kvasir.py` y `kvasir_verify_result.json`, de modo que un investigador puede repetir el split exacto (lista ordenada, `RandomState(0).permutation`, ultimos 60 como test) y comprobar las cuatro metricas publicadas sobre el checkpoint.
- Estudio de variabilidad entre ejecuciones: el modelo sirve como caso documentado de como dos ejecuciones de la misma receta con semilla 0 pueden diferir 0,07 mIoU en un test de 60 fotogramas, util para discutir incertidumbre de evaluacion en conjuntos pequenos.
- Linea base de segmentacion de instrumentos: con 535.810 parametros y 160x160 de entrada, es un punto de partida ligero para comparar arquitecturas mayores o tecnicas de aumento sobre Kvasir-Instrument.
- Prototipado de pipelines de vision en endoscopia: permite montar un flujo de carga de imagen, inferencia y postprocesado de mascara en PyTorch sin requisitos de GPU de gama alta.
- Docencia y formacion en segmentacion semantica: su tamano reducido y su codigo de definicion autocontenido (`unet_small.py`) lo hacen adecuado para explicar el flujo encoder-decoder y la metrica mIoU por clase.
- Analisis de desbalance de clases: el modelo ilustra el problema de que la precision por pixel (0,9369) este solo unos tres puntos por encima de predecir siempre fondo (0,9079), lo que resulta util para ensenar por que hay que mirar el IoU de la clase minoritaria (instrumento, 0,5778).

## Benchmarks y rendimiento

Evaluacion sobre el split de test de 60 fotogramas (de 590 pares imagen/mascara), resolucion 160, mascara = nivel de gris superior a 127.

| Metrica | Valor |
|---|---|
| mIoU de test | 0,7544 |
| Precision por pixel | 0,9369 |
| IoU clase fondo | 0,9310 |
| IoU clase instrumento | 0,5778 |
| Dice de instrumento | 0,7324 |
| Precision por pixel mayoritaria (predecir fondo siempre) | 0,9079 |

Historial de las dos ejecuciones de la misma rama (mismos 60 fotogramas de test):

| | Primera ejecucion (pesos perdidos) | Esta ejecucion |
|---|---|---|
| mIoU de validacion, epoca 1 | 0,2759 | 0,3671 |
| Perdida de entrenamiento, epoca 1 | 0,6846 | 0,5862 |
| mIoU de validacion, epoca 12 | 0,6672 | 0,7270 |
| mIoU de test | 0,6833 | 0,7544 |

No se han publicado resultados comparativos frente a otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 535.810 parametros en float32 el checkpoint ocupa del orden de 2 MB, por lo que cabe holgadamente en cualquier GPU consumer y tambien en CPU.
- GPU recomendadas: no se requieren GPU de datacenter; cualquier GPU consumer (por ejemplo, series RTX 20/30/40) o incluso CPU es suficiente para inferencia a 160x160.
- Cabe en GPU consumer: si, en practicamente cualquier modelo.
- Opciones de despliegue: el artefacto es un checkpoint PyTorch (`.pt`) con definicion en `unet_small.py`; no se documentan exportaciones a ONNX, TorchScript, GGUF ni integraciones con vLLM, llama.cpp, Ollama o TGI (no aplicables a este tipo de modelo).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se han proporcionado datos de benchmarks ni especificaciones de modelos comparables en la informacion disponible. Como referencia interna, la unica comparacion documentada es entre las dos ejecuciones de la misma rama (0,6833 frente a 0,7544 mIoU de test), no frente a terceros.

| Modelo | Parametros | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| robotic-surgery-kvasir-instrument-unet | 535.810 | imagen 160x160 | 0,7544 mIoU (test de 60 fotogramas) | other | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No es una herramienta clinica ni quirurgica: ningun cirujano lo ha revisado, carece de aprobacion regulatoria y no se ha probado en video en directo.
- No realiza seguimiento del instrumento entre fotogramas ni identifica que instrumento es; solo marca pixeles de instrumento en un fotograma aislado.
- No esta validado mas alla de este conjunto: 590 fotogramas de una unica coleccion publica, a 160 px, sin conjunto de test externo y con un split de test de solo 60 fotogramas.
- El IoU de la clase instrumento es 0,5778, muy inferior al del fondo (0,9310); la precision por pixel (0,9369) esta solo unos tres puntos por encima de predecir fondo siempre (0,9079), por lo que no debe citarse como indicador de calidad de la segmentacion.
- La diferencia de 0,07 mIoU entre las dos ejecuciones de la misma receta, evaluadas sobre los mismos 60 fotogramas, indica una incertidumbre amplia: debe tratarse el rendimiento como aproximadamente 0,7 con un margen amplio, no como 0,7544 con cuatro decimales.
- La causa de esa diferencia (inicializacion distinta de pesos) es una hipotesis del autor no confirmada experimentalmente.
- Restricciones de licencia: la licencia es "other"; los pesos se publican para uso en investigacion en los mismos terminos que los datos. Los ficheros del conjunto Kvasir-Instrument siguen siendo propiedad de sus autores originales (Debesh Jha et al., SimulaMet) y la model card no reclama licencia sobre ellos. No se autoriza explicitamente el uso comercial.
- No debe usarse como base para nada que afecte a un paciente.
- Sesgos conocidos: no disponibles en la informacion proporcionada; por el tamano y origen del conjunto (una unica coleccion publica), cabe esperar baja generalizacion a otros centros, equipos o condiciones de imagen.

## Enlaces

- Hugging Face: https://huggingface.co/minagayid/robotic-surgery-kvasir-instrument-unet
- Conjunto de datos original Kvasir-Instrument: https://datasets.simula.no/kvasir-instrument/
- Copia en Kaggle del conjunto: https://www.kaggle.com/datasets/debeshjha1/kvasirinstrument
