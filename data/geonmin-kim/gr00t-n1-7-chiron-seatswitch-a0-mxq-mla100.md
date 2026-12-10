# geonmin-kim/GR00T-N1.7-chiron-seatswitch-A0-mxq-mla100

## Resumen

GR00T-N1.7-chiron-seatswitch-A0-mxq-mla100 es un paquete de artefactos compilados MXQ derivados del modelo vision-lenguaje-accion (VLA) geonmin-kim/GR00T-N1.7-chiron-seatswitch-frozenVLM-step13000, que a su vez es un ajuste fino de GR00T N1.7 de NVIDIA orientado a la manipulacion de interruptores de asientos de silla (seat switch). El autor, geonmin-kim, ha congelado el VLM y entrenado unicamente la cabeza de accion durante 13.000 pasos sobre el dataset chiron-seat-switch-duco-gcr7, y despues ha compilado el resultado con qbcompiler 1.4.1 para el acelerador NPU MLA100 (Aries) de Mobilint.

El interes de esta publicacion no reside en el modelo en si, sino en el proceso de despliegue: demuestra como dividir un VLA de tipo GR00T en cuatro bloques (vision, language, encode y denoise_step) y compilar cada uno a MXQ para ejecucion en NPU, siguiendo la guia LIBERO del repositorio nota-github/xpu-vla-for-mla100. El paquete incluye los cuatro ficheros MXQ, los artefactos de calibracion y verificacion, los scripts de conversion y compilacion, y los resultados de evaluacion del modelo original en bf16 sobre GPU B300.

La relevancia actual es doble: por un lado, ilustra el estado del arte en portabilidad de VLA a hardware NPU no NVIDIA; por otro, publica una evaluacion cuantitativa detallada de precision de localizacion (error de pocos milimetros) y latencia por etapa, lo que permite juzgar la viabilidad de un pipeline robotico de tres etapas con realimentacion visual. La licencia es la NVIDIA Open Model License, no la licencia "other" que figura en los tags de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA derivada de GR00T N1.7 (transformer con VLM congelado y cabeza de difusion para acciones); compilada en 4 bloques MXQ: vision, language, encode, denoise_step |
| Parametros totales | no disponible (el repo ocupa 2,8 GB en total, con MXQ de 398 MB + 781 MB + 196 MB + 1.165 MB) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible como ventana de texto; la entrada de language admite longitud dinamica (shape [1, 1, -1, 2048]) y en la practica se usan 140-153 tokens de imagen mas instruccion en coreano |
| Tipos de cuantizacion | MXQ (formato propietario de Mobilint) con informes de error de cuantizacion por bloque (`*_quant_error_report.pdf`), matrices de rotacion y overrides de bits; se verifica que las activaciones son de 16 bits (`activation_16bits_verified`) |
| Idiomas soportados | no disponible de forma general; las instrucciones de entrenamiento y evaluacion estan en coreano |
| Licencia | nvidia-open-model-license |
| Formato de pesos | MXQ (4 ficheros), mas configuracion Isaac (`isaac_config/config.json`), manifiesto y artefactos de verificacion (`reference.npz`, `job.json`, `artifact.json`) |

## Arquitectura y entrenamiento

El modelo base es GR00T N1.7, un VLA que combina un backbone vision-lenguaje con una cabeza de accion generativa. En este ajuste fino el VLM se congela y solo se entrena la cabeza de accion durante 13.000 pasos, lo que reduce el coste de adaptacion al dominio especifico de interruptores de asiento. La compilacion a MXQ divide el grafo en cuatro bloques con shapes de entrada fijos o dinamicos: vision con entrada [1, 1, 256, 1536] (dos camaras, 256 tokens cada una, rejilla 1x16x16), language con cuatro entradas [1, 1, -1, 2048], encode con [1, 1, -1, 2048] y estado [1, 1, 1, 132], y denoise_step con siete entradas que incluyen el chunk de 40 pasos y 132 dimensiones de accion.

El proceso de conversion parte de un checkpoint LeRobot GrootPolicy y se transforma a la clase Isaac Gr00tN1d7 mediante `code/convert_ckpt.py`. La calibracion usa 32 fotogramas por tarea a partir de los episodios de entrenamiento (320 observaciones en total, repartidas como {119, 93, 108} entre las etapas 1, 2 y 3), y el numero de muestras de calibracion por bloque coincide con la guia LIBERO: vision 640, language 320, encode 320 y denoise 1.280 (320 x 4 pasos Euler). La paridad entre el modelo Isaac convertido y la politica LeRobot original, medida sobre 320 observaciones con el mismo ruido, arroja una similitud coseno minima de 0,9780 en los embeddings vision-lenguaje, 0,99978 en las acciones y un error absoluto maximo de 0,055 en accion.

Una diferencia importante respecto a la guia LIBERO es el embodiment: se usa `new_embodiment` (id 10) en lugar de `libero_panda`, con un estado de 6 articulaciones rellenado a 132 dimensiones con ceros y un vector de accion de 15 campos tambien rellenado a 132, con chunk de 40 pasos. Los tiempos de compilacion en una GPU B300 fueron de 11m46s (vision), 10m56s (language), 3m4s (encode) y 41m53s (denoise_step).

## Capacidades

- Percepcion visual multi-camara: procesa dos camaras (color de muneca y mapa de profundidad) con 256 tokens cada una en rejilla 1x16x16.
- Comprension de instrucciones en lenguaje natural: el bloque language acepta instrucciones en coreano junto con tokens visuales, con longitud dinamica.
- Prediccion de acciones de robot en espacio cartesiano: genera un chunk de 40 pasos con 15 campos utiles (posicion XYZ, ejes, direccion, velocidad, fuerza, timeout y switch objetivo).
- Razonamiento iterativo de tres etapas: refinamiento progresivo de la posicion objetivo mediante recortes de imagen de 0,2 m y 0,1 m reescalados a 640x480.
- Seleccion de objetivo discreto: clasificacion por argmax sobre cinco interruptores (slide, recliner, tilt, height, legrest).
- Estimacion de direccion, eje de giro, velocidad y timeout de la accion.
- No se documenta soporte de tool calling, function calling, agentes multi-paso genericos ni modo thinking; es un modelo de robotica, no un LLM conversacional.
- Capacidades multilingues no documentadas mas alla del coreano de las instrucciones de entrenamiento.

## Casos de uso

- Automatizacion de pruebas de asientos en fabricacion: el modelo localiza el interruptor correcto y estima la direccion y velocidad de accion con errores medianos de 3-5 mm, suficiente para un banco de pruebas robotico que valide el funcionamiento de cada asiento sin operador humano.
- Robot de asistencia domestica para ajuste de mobiliario: un brazo robotico equipado con camara de color y profundidad puede recibir una instruccion como "sube el respaldo" y ejecutar el accionamiento del interruptor correspondiente, usando el chunk de 40 pasos para planificar el movimiento.
- Despliegue en hardware NPU de bajo consumo: los cuatro bloques MXQ estan pensados para el acelerador MLA100 (Aries) de Mobilint, lo que permite integrar el VLA en controladores empotrados sin GPU dedicada, con un total de 2,54 GB de pesos compilados.
- Inspeccion visual con refinamiento iterativo: el pipeline de tres etapas (vista completa, recorte de 0,2 m, recorte de 0,1 m) sirve como patron para tareas de localizacion precisa de puntos de contacto en entornos industriales donde la camara esta lejos del objetivo.
- Generacion de datos sinteticos de accion para entrenamiento: el modelo puede ejecutarse en bf16 sobre GPU para producir etiquetas de posicion, direccion y velocidad sobre nuevos episodios, que luego alimenten tecnicas de imitacion o RL.
- Investigacion en portabilidad de VLA: los scripts `convert_ckpt.py`, `chiron_compile.py` y `run_mxq.sh` documentan el flujo completo de conversion LeRobot a Isaac y de compilacion a NPU, reutilizable para otros VLA con otras cabezas de accion.
- Evaluacion comparativa de cuantizacion: los informes `*_quant_error_report.pdf` y la paridad medida (coseno 0,99978 en accion) permiten estudiar el impacto de la cuantizacion MXQ en tareas de control continuo, un terreno menos explorado que la cuantizacion de LLM.

## Benchmarks y rendimiento

Los resultados publicados corresponden al modelo original en bf16 sobre una GPU NVIDIA B300, no al MXQ cuantizado. Se comparan dos variantes, A0 (este modelo) y A3, sobre 102 episodios hold-out con 20 fotogramas por episodio (2.040 consultas).

| Metrica | A0 | A3 |
|---|---|---|
| Error etapa 1, mediana / media (mm) | 6,02 / 11,65 | 4,12 / 8,85 |
| Error etapa 2, mediana / media (mm) | 4,55 / 5,86 | 3,29 / 4,51 |
| Error etapa 3, mediana / media (mm) | 4,13 / 4,98 | 3,24 / 4,16 |
| Error etapa 3, p90 (mm) | 7,11 | 6,18 |
| Dentro de 5 mm / 10 mm | 66,8 % / 97,1 % | 80,3 % / 98,3 % |
| Acierto de interruptor objetivo | 100,0 % | 100,0 % |
| Acierto de direccion | 99,0 % | 99,0 % |
| Error de angulo de eje, mediana | 3,18 grados | 3,10 grados |
| Error de velocidad, mediana (mm/s) | 1,17 | 0,94 |
| Error de timeout, mediana (s) | 0,70 | 0,54 |
| Consultas con pixel de reemplazo | 22,5 % | 17,9 % |

Desglose por interruptor (etapa 3, A0): slide 440 consultas, mediana 4,91 mm, 94,3 % dentro de 10 mm, direccion 95,5 %; recliner 340 consultas, 4,07 mm, 96,2 %, 100 %; tilt 400 consultas, 4,13 mm, 98,8 %, 100 %; height 440 consultas, 3,41 mm, 99,3 %, 100 %; legrest 420 consultas, 4,31 mm, 96,9 %, 100 %.

El analisis de errores senala que 20 de los errores de direccion (todos) provienen de un unico episodio, `20261124_103821_slide-forward`, cuya instruccion "la silla se ha ido demasiado atras, tira hacia delante" solo aparece en ese episodio en todo el dataset; tanto A0 como A3 predicen retroceso. Ademas, 24 consultas superan los 20 mm de error en etapa 3 (maximo 95,8 mm), 20 de ellas en ese mismo episodio.

La tabla de latencia por etapa en GPU B300 aparece truncada en la model card proporcionada, por lo que no se dispone de las cifras completas de tiempo medio por bloque.

## Requisitos de hardware

- Inferencia objetivo: acelerador NPU MLA100 (Aries) de Mobilint, con manifiesto `target_device` aries-rb y un solo core.
- VRAM estimada en GPU: no disponible de forma explicita; el repo completo ocupa 2,8 GB y los MXQ suman unos 2,54 GB, por lo que una GPU consumer de 8 GB o mas deberia alojar el modelo en bf16 sin problemas, aunque no se documenta la huella real en memoria.
- GPU recomendadas para evaluacion bf16: NVIDIA B300 (usada por el autor); A100 o H100 son alternativas razonables por capacidad, pero no estan verificadas en la model card.
- Cabe en GPU consumer: probablemente si en RTX 4090, 4080 o 3090 por tamano de pesos, aunque el codigo de referencia esta orientado a Isaac-GR00T y LeRobot, no a llama.cpp.
- Opciones de despliegue: NPU MLA100 con qbcompiler 1.4.1 y el runtime de Mobilint; en GPU, Isaac-GR00T con la clase Gr00tN1d7 y LeRobot GrootPolicy para la conversion.
- Latencia y throughput: no disponibles; la model card menciona que se midieron en B300 pero la tabla aparece incompleta en la informacion proporcionada.
- Estado de verificacion en NPU: pendiente. El servidor B300 del autor no dispone de dispositivo Aries, por lo que `verified` vale `false` y la precision y latencia reales tras la cuantizacion MXQ no se han medido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GR00T-N1.7-chiron-seatswitch-A0-mxq-mla100 (este) | no disponible | 2 camaras x 256 tokens, instruccion dinamica | Error etapa 3 mediana 4,13 mm; 100 % acierto de switch (bf16) | nvidia-open-model-license | Hugging Face, 20 descargas |
| geonmin-kim/GR00T-N1.7-chiron-seatswitch-frozenVLM-step13000 (base) | no disponible | identico | no disponible en la informacion | nvidia-open-model-license | Hugging Face |
| GR00T N1.7 original (NVIDIA) | no disponible | no disponible | no disponible | NVIDIA Open Model License | Hugging Face / NVIDIA |
| VLA genericos tipo pi0 o RT-2 | no disponible | no disponible | no disponible | varian | Hugging Face |

No se dispone de datos de benchmarks de los modelos comparables en la informacion proporcionada, por lo que la comparacion cuantitativa queda limitada al par A0/A3 del propio autor.

## Limitaciones y advertencias

- El paquete MXQ no esta verificado en hardware: el manifiesto marca `verified: false` y la precision y latencia tras cuantizacion no se han medido en MLA100. Los numeros de la model card son del modelo bf16 en GPU, no del MXQ.
- Dominio muy estrecho: el modelo solo se ha ajustado para interruptores de asiento de silla (cinco tipos, dos direcciones), con un embodiment concreto (`new_embodiment`, id 10) y un estado de 6 articulaciones. No es un VLA generalista.
- Sensibilidad a instrucciones poco frecuentes: un unico episodio con una formulacion linguistica atipica concentra todos los errores de direccion (20 casos) y la mayoria de los errores grandes de posicion.
- Dependencia de la profundidad: en el 22,5 % de las consultas de A0 se usa un pixel de reemplazo porque la profundidad no es legible, con la consiguiente perdida de precision; la etapa 2 es la mas afectada (19,4 %).
- Idiomas: las instrucciones de entrenamiento y evaluacion estan en coreano; no hay evidencia de generalizacion a castellano u otros idiomas.
- Licencia NVIDIA Open Model License: permite uso comercial con condiciones, pero conviene revisar las clausulas de redistribucion y de uso aceptable antes de integrarlo en producto.
- Riesgo de alucinacion en la seleccion de switch: aunque el acierto es del 100 % en el conjunto evaluado, el espacio de cinco clases es cerrado y no se ha probado con objetos fuera de distribucion.
- El chunk de 40 pasos y el esquema de 132 dimensiones con relleno de ceros imponen un contrato de entrada rigido; cualquier cambio en el numero de articulaciones o en el formato de accion exige recompilar.
- No hay informacion sobre sesgos demograficos o de otro tipo, ni sobre el impacto de la cuantizacion MXQ en la degradacion de la politica.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/geonmin-kim/GR00T-N1.7-chiron-seatswitch-A0-mxq-mla100
- Modelo base (checkpoint bf16): https://huggingface.co/geonmin-kim/GR00T-N1.7-chiron-seatswitch-frozenVLM-step13000
- Dataset de entrenamiento: https://huggingface.co/datasets/geonmin-kim/chiron-seat-switch-duco-gcr7
- Guia de compilacion para MLA100: https://github.com/nota-github/xpu-vla-for-mla100
- GR00T N1.7 de NVIDIA: no disponible en la informacion proporcionada
- Paper de GR00T: no disponible en la informacion proporcionada
