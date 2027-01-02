# Haverbex/TRON1-PointFoot-P150

## Resumen

TRON1-PointFoot-P150 es un paquete de inferencia offline que porta la politica de locomocion PF_TRON1A del robot cuadrupedo TRON 1 de LimX Dynamics al acelerador Tenstorrent Blackhole P150. El modelo original, publicado en el repositorio `limxdynamics/tron1-rl-locomotion-policies`, procede de un checkpoint entrenado con aprendizaje por refuerzo en Isaac Gym y consta de dos redes: un encoder que resume 10 observaciones de 30 dimensiones en 3 caracteristicas y una politica que predice 6 valores de accion a partir de 3 caracteristicas del encoder, la observacion actual y 3 comandos escalados.

El repositorio no contiene interfaz de robot ni envia comandos a motores: solo evalua las redes sobre arrays preprocesados. Su relevancia reside en que demuestra la portabilidad de una politica RL de control a un acelerador de arquitectura no GPU (Tenstorrent Blackhole) con verificacion numerica frente a ONNX Runtime en CPU, en simulador y en hardware fisico P150B, manteniendo los parametros FP32 originales sin reentrenamiento ni cuantizacion.

El modelo pesa en torno a 1,18 MB de parametros externos (441.424 bytes para el encoder y 735.844 bytes para la politica) y no es un modelo de lenguaje: no tiene ventana de contexto, idiomas ni capacidades generativas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dos redes MLP feedforward en serie: encoder (10x30 aplanado a 3 caracteristicas) y politica (3+30+3 caracteristicas a 6 valores); mapas afines con activacion ELU |
| Parametros totales | No disponible en numero de parametros; 1.177.268 bytes de parametros FP32 en ficheros externos (441.424 encoder + 735.844 politica) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; entrada fija de historial de 10 observaciones de 30 dimensiones |
| Tipos de cuantizacion | Ninguna en los ficheros (FP32 original sin cuantizar); en dispositivo se descompone cada matriz FP32 en valor BF16 mas residuo BF16 |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | Parametros FP32 externos descritos por 7 bytes de instruccion de grafo; runner propio en NumPy/TT-NN; incluye scripts de reconstruccion desde ONNX |

## Arquitectura y entrenamiento

La politica subyacente es el checkpoint PF_TRON1A de Isaac Gym de LimX Dynamics, obtenido mediante aprendizaje por refuerzo para locomocion con pie puntual. El port conserva la topologia: cada letra `E` del programa denota un mapa afine seguido de ELU y `A` el mapa afine final; el programa `EEA` corresponde al encoder y `EEEA` a la politica. El host concatena la salida del encoder, la observacion actual y los comandos escalados en el orden del repositorio oficial `tron1-rl-deploy-python`, y utiliza la fila mas reciente del historial como observacion actual.

No se ha realizado reentrenamiento ni cuantizacion de los ficheros: se almacenan los parametros FP32 originales. La innovacion tecnica del port esta en el runner TT-NN: rellena los bordes de tile, reutiliza los pesos residentes en dispositivo dentro de cada grafo preparado y descompone cada matriz y activacion FP32 en BF16 mas residuo BF16. Descartar el termino residual reduce las multiplicaciones de matrices TT-NN por evaluacion de 28 a 21 (encoder y politica combinados). No se reportan datos sobre tokens de entrenamiento, composicion del dataset, RLHF o DPO, por no ser aplicables a una politica RL de control.

## Capacidades

- Inferencia offline de dos redes neuronales (encoder y politica) sobre arrays preprocesados.
- Prediccion de 6 valores de politica a partir de un historial de 10 observaciones de 30 dimensiones y 3 comandos escalados.
- Ejecucion en tres backends: CPU (NumPy), simulador Blackhole (ttsim) y hardware fisico Tenstorrent P150B (TT-NN).
- Verificacion numerica integrada frente a referencias de ONNX Runtime 1.32.0 en CPU con optimizaciones de grafo desactivadas.
- Repeticion determinista: ejecuciones optimizadas reproducen bytes de salida identicos y los digests de simulador y hardware coinciden por camino.
- No soporta tool calling, agentes, razonamiento multi-paso, vision, audio, generacion de texto ni capacidades multilingues.

## Casos de uso

- Validacion de portabilidad de politicas RL a aceleradores Tenstorrent: el paquete permite comparar la salida de la politica original con la ejecutada en Blackhole P150 mediante los comandos de verificacion incluidos por camino (encoder, politica y combinado).
- Integracion en pipelines de simulacion offline: los arrays preparados pueden alimentarse con `run.py --input sample.json` para reproducir la inferencia de la politica en entornos de prueba sin robot fisico.
- Referencia de regresion numerica: los umbrales documentados (L2 relativo <= 0,01, Pearson >= 0,999, tolerancia absoluta 1e-5 en referencias cercanas a cero) sirven como test de aceptacion al portar la politica a otros backends o versiones de TT-NN.
- Revision de decomposicion BF16 con residuo: el codigo del runner sirve de ejemplo para implementar matrices FP32 emuladas con dos BF16 en TT-NN con recuento de multiplicaciones reducido de 28 a 21.
- Estudio de arquitecturas de control con pie puntual: el checkpoint PF_TRON1A permite analizar la politica de locomocion TRON 1 en aislamiento, sin la capa de sensores ni el control de motores.
- Base para un futuro controlador completo: el contrato de entrada (historial [10, 30] de mas antiguo a mas reciente y comandos escalados [3]) documenta las convenciones de caracteristicas necesarias para conectar el modelo a un pipeline de control.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor publica unicamente verificacion numerica frente a ONNX Runtime 1.32.0 (CPU, optimizaciones de grafo desactivadas) sobre 64 entradas sinteticas deterministas por camino, con peor error en P150B fisico:

| Camino | Entradas | Max L2 relativo | Min Pearson | Max error absoluto |
|---|---:|---:|---:|---:|
| Encoder de historial | 64 | 0,0063170 | 0,99997677 | 0,0013188 |
| Red de politica | 64 | 0,0020033 | 0,99999736 | 0,0572987 |
| Encoder a politica | 64 | 0,0024319 | 0,99999769 | 0,0556669 |

No se ofrecen medidas de latencia ni de speedup; el autor indica expresamente que los recuentos de multiplicaciones no miden rendimiento temporal.

## Requisitos de hardware

- CPU: ruta de referencia con Python 3.10+ y NumPy, sin necesidad de ONNX Runtime ni conversion de modelo; el hardware de verificacion uso PyTorch 2.11.0+cpu y NumPy 1.26.4.
- Acelerador Tenstorrent Blackhole P150B fisico: probado con TT-NN 0.81.1 y Linux; el runner exige un dispositivo accesible y desactiva el fallback automatico.
- Simulador: Blackhole ttsim con TT-NN 0.85.0, variable `TT_METAL_SIMULATOR` apuntando a la ruta absoluta de `libttsim_bh.so`, y `TT_METAL_SLOW_DISPATCH_MODE=1` mas `TT_METAL_DISABLE_SFPLOADMACRO=1`.
- GPU dedicada: no disponible; el paquete no esta dirigido a GPU convencionales, con un total de 1.177.268 bytes de parametros que cabe ampliamente en memoria de dispositivo.
- Despliegue: runner propio `run.py` con backends `cpu`, `sim` y `hardware`, mas `verify_bundle.py`; en entorno TT-Metal limpio deben limpiarse `TT_METAL_SIMULATOR`, `TT_METAL_SLOW_DISPATCH_MODE` y `TT_METAL_DISABLE_SFPLOADMACRO`.
- Latencia y throughput: no disponibles; no se reportan cifras temporales.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye resultados de otros modelos comparables. Como referencia estructural, el modelo base `limxdynamics/tron1-rl-locomotion-policies` contiene el checkpoint original PF_TRON1A de Isaac Gym, del que este paquete es una reimplementacion para Blackhole P150; los datos detallados de ese repositorio no se han proporcionado.

## Limitaciones y advertencias

- No hay interfaz de robot, controlador, bucle en tiempo real ni comportamiento de seguridad probado; el repositorio solo evalua inferencia de redes sobre arrays preprocesados.
- El host no reconstruye sensores, no escala datos de joystick, no aplica recorte de acciones ni control de motores; las caracteristicas deben llegar ya normalizadas y recortadas upstream.
- Las verificaciones miden acuerdo numerico sobre entradas sinteticas: no prueban equilibrio, temporizacion ni generalizacion de la politica.
- El polarizado autor advierte explicitamente que los resultados no establecen que la politica sea segura de desplegar en un robot real.
- Riesgo de alucinacion y sesgos: no aplica en sentido LLM, pero no se documentan sesgos ni pruebas fuera de la distribucion sintetica de entrada.
- Sin datos de cuantizacion de los ficheros; en dispositivo se usa BF16 con residuo, lo que introduce los errores maximos absolutos de la tabla (hasta 0,0573 en la politica).
- Licencia Apache 2.0: permite uso comercial con atribucion y aviso de licencia, sin garantias; los terminos del modelo base de LimX Dynamics deben verificarse por separado, ya que la informacion disponible no los detalla.
- Tamaño del repo de 0,0 GB en Hugging Face y 0 descargas en el momento de la consulta: proyecto practicamente sin adopcion publica.

## Enlaces

- Hugging Face: https://huggingface.co/Haverbex/TRON1-PointFoot-P150
- Modelo base: https://huggingface.co/limxdynamics/tron1-rl-locomotion-policies
- Checkpoint PF_TRON1A (revision fijada): https://huggingface.co/limxdynamics/tron1-rl-locomotion-policies/tree/263a6da1fb7242f3b0c500bd797308315fb36424/PF_TRON1A
- Controlador de referencia PointfootController.py: https://github.com/limxdynamics/tron1-rl-deploy-python/blob/f15f78343a6ac0e908720a26b3dc4d8a5efc6843/controllers/PointfootController.py#L357
- Simulador Tenstorrent ttsim: https://github.com/tenstorrent/ttsim
