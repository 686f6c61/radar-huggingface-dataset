# GlucoseDao/face-heart-rate-selfie

## Resumen

face-heart-rate-selfie es un paquete de modelos ONNX publicado por GlucoseDao que estima la frecuencia cardiaca a partir de un video de 30 segundos grabado con la camara frontal de un telefono. El sistema combina tres componentes: un detector facial UltraFace RFB-320, el modelo de rPPG (remote photoplethysmography) ME-rPPG de Wang et al. y una puerta de calidad propia de GlucoseDAO que decide si la lectura es fiable. No es un modelo de lenguaje ni un transformer generativo: es una tuberia de vision por computador especializada en senal fisiologica, pensada para ejecutarse en el dispositivo.

La relevancia practica esta en su tamano y su enfoque de calidad. El modelo principal ocupa 2,5 MB y el detector facial 1,3 MB, lo que permite inferencia local en Android y Wear OS sin enviar video a la nube. La puerta de calidad convierte una estimacion ruidosa en una decision binaria util: segun la model card, con el umbral de 0,7 la aplicacion muestra aproximadamente la mitad de las lecturas y el 90 % de ellas queda dentro de 5 bpm respecto al sensor de referencia.

El modelo es codigo de investigacion de glucosuite-ml y no constituye un dispositivo medico. Esta disponible bajo licencia MIT y forma parte de la coleccion GlucoSuite de modelos para telefono y reloj.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tuberia de tres modelos ONNX: detector facial UltraFace RFB-320, red ME-rPPG (rPPG recurrente con memoria de estado) y puerta de calidad logistica sobre espectro de pulso |
| Parametros totales | no disponible (pesos: model.onnx 2,5 MB, face_detector.onnx 1,3 MB, rppg_gate.onnx 1,6 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; ventana de inferencia de 30 s de video a 30 Hz (900 muestras de pulso) |
| Tipos de cuantizacion | no disponible (pesos distribuidos como ONNX, sin variantes cuantizadas publicadas) |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | MIT |
| Formato de pesos | ONNX (model.onnx, face_detector.onnx, rppg_gate.onnx) mas state.json y anymodel.json |

## Arquitectura y entrenamiento

ME-rPPG es una red recurrente que procesa fotogramas de rostro de 36 x 36 píxeles en RGB normalizado (0..1) junto con el tiempo transcurrido desde el fotograma anterior y un estado de memoria de 36 tensores. En cada paso devuelve un valor de pulso y la memoria actualizada, de modo que la senal se construye fotograma a fotograma. El detector UltraFace RFB-320 localiza la cara en un fotograma de 320 x 240 y se mantiene la ultima caja si no hay deteccion. Cada 30 segundos los valores de pulso se remuestrean a una rejilla uniforme de 30 Hz y se pasan a rppg_gate.onnx, que devuelve la frecuencia cardiaca en bpm y una puntuacion de calidad entre 0 y 1.

Los pesos de ME-rPPG y UltraFace no se han modificado: el paquete es una conversion a ONNX realizada por GlucoseDAO desde el repositorio ME-rPPG en el commit bec0855. ME-rPPG fue entrenado por sus autores sobre RLAP. La puerta de calidad si es propia: un modelo logistico sobre tres caracteristicas del espectro del pulso, entrenado sobre el pulso generado por este mismo modelo en el dataset MCD-rPPG, con validacion por persona y 5 folds; la version ONNX coincide con la implementacion numpy con un error maximo de 7e-7.

## Capacidades

- Estimacion de frecuencia cardiaca a partir de video facial de 30 segundos con la camara frontal del telefono.
- Deteccion y seguimiento del rostro con UltraFace RFB-320, con persistencia de la ultima caja ante fallos de deteccion.
- Puntuacion de calidad de 0 a 1 que estima la probabilidad de que la lectura este dentro de 5 bpm.
- Inferencia completamente local en el dispositivo mediante ONNX, sin dependencia de servicios en la nube.
- Integracion con la aplicacion GlucoWatch para Android y Wear OS a traves de la entrada face_video.
- No soporta tool calling, agentes, razonamiento multi-paso ni generacion de texto: es un modelo de senal, no un LLM.
- No dispone de capacidades multilingues, de vision general ni de audio.

## Casos de uso

- Monitorizacion de frecuencia cardiaca en primer plano con la camara del telefono: el usuario graba 30 segundos de su rostro y el sistema devuelve bpm junto con una puntuacion de calidad que decide si se muestra la lectura o se pide repetir la captura.
- Aplicaciones de bienestar y seguimiento personal: integracion en apps Android o Wear OS que registren pulsaciones en reposo o tras ejercicio sin hardware adicional, usando la puerta de calidad para descartar medidas poco fiables.
- Triaje previo en telemedicina: obtener una estimacion rapida de la frecuencia cardiaca antes de una consulta remota, aceptando solo lecturas con calidad superior a 0,7 y derivando al usuario a un sensor dedicado si no se obtiene lectura.
- Investigacion en rPPG: el paquete sirve como referencia reproducible y ligera para comparar tecnicas de estimacion de pulso por video, con pesos ONNX y scripts de evaluacion publicados.
- Prototipado en dispositivos con recursos limitados: con 2,5 MB para el modelo principal y 1,3 MB para el detector, es viable en telefonos de gama media y relojes, y sirve para validar flujos de captura sin infraestructura de servidor.
- Educacion y demostraciones de vision por computador: muestra completa de una tuberia de deteccion facial, extraccion de senal y control de calidad ejecutable en local con ONNX Runtime.

## Benchmarks y rendimiento

Evaluacion sobre MCD-rPPG (200 personas filmadas con camara de telefono en laboratorio, antes y despues de sentadillas, con sensor de pulso en el dedo como referencia). El modelo no entreno sobre este conjunto. Cada lectura corresponde a 30 segundos; los intervalos del 95 % se calculan sobre personas.

| Lecturas mostradas | Error medio | Dentro de 5 bpm | Desviacion mayor de 10 bpm | Personas con lectura |
|---|---|---|---|---|
| todas | 9,7 bpm [8,4; 11,1] | 67 % | 27 % | 200 de 200 |
| calidad 0,7 o mas (51 % de las lecturas) | 3,4 bpm | 90 % | 7 % | 190 de 200 |

El modelo tiende a leer bajo, con un sesgo medio de -6,6 bpm antes de aplicar la puerta de calidad.

## Requisitos de hardware

- VRAM estimada: inferior a 100 MB en total para los tres modelos ONNX; el paquete completo pesa unos 5,4 MB en disco.
- GPU recomendadas: no requiere GPU dedicada; esta disenado para CPU de telefono o reloj mediante ONNX Runtime. En servidor, cualquier CPU moderna es suficiente.
- Cabe en cualquier GPU de consumo, incluida una GTX 1050 o una iGPU integrada; tambien en moviles Android y Wear OS.
- Opciones de despliegue: ONNX Runtime (movil, escritorio y web), integracion nativa en la app GlucoWatch mediante el fichero anymodel.json, y conversion a otros runtimes ONNX si se necesita.
- Latencia y throughput: no disponible en la informacion proporcionada. La cadencia de captura es de 30 Hz y la evaluacion se realiza cada 30 segundos.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Entrada | Salida | Licencia | Notas |
|---|---|---|---|---|---|---|
| face-heart-rate-selfie (GlucoseDao) | Paquete ONNX rPPG con puerta de calidad | ~5,4 MB total | Video facial de 30 s | bpm y calidad 0-1 | MIT | Conversion de ME-rPPG mas detector UltraFace y gate propio |
| ME-rPPG (Wang et al.) | Red rPPG original | no disponible | Fotogramas de rostro | Senal de pulso | MIT | Modelo de origen; este paquete no modifica sus pesos |
| UltraFace RFB-320 | Detector facial | 1,3 MB | Fotograma 320 x 240 | Caja facial | MIT | Componente del paquete, sin cambios |
| Alternativas rPPG comerciales | no disponible | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables en la informacion proporcionada |

## Limitaciones y advertencias

- No es un dispositivo medico: la model card lo describe explicitamente como codigo de investigacion.
- Sin la puerta de calidad, una de cada cuatro lecturas se desvia mas de 10 bpm, normalmente porque el modelo sigue un ritmo distinto al pulso.
- Sesgo conocido: el modelo lee bajo de media (-6,6 bpm antes del filtro de calidad).
- No se ha medido el rendimiento con selfies sostenidos con la mano, en exteriores, con luz tenue ni en distintos tonos de piel.
- Solo se ha evaluado con el telefono presente en el dataset MCD-rPPG; no hay datos para otros dispositivos.
- La integracion en GlucoWatch aun no es ejecutable: espera la entrada face_video de la app (glucowatch RM27).
- No procesa texto ni dispone de capacidades linguisticas; no debe evaluarse como un modelo de lenguaje.
- Licencia MIT: permite uso comercial y modificacion, pero el autor no ofrece garantias ni soporte.
- Riesgo de senal espuria por movimiento, parpadeo o iluminacion variable; la puerta de calidad mitiga pero no elimina estos fallos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GlucoseDao/face-heart-rate-selfie
- Coleccion GlucoSuite: https://huggingface.co/collections/GlucoseDao/glucosuite-models-that-run-on-the-phone-or-watch-6b1c64c5caea133f02c683b3
- Repositorio ME-rPPG: https://github.com/KegangWangCCNU/ME-rPPG/tree/bec0855
- Paper de ME-rPPG: https://rppgdemo.kegang.wang/merppg.pdf
- Detector UltraFace RFB-320: https://github.com/Linzaer/Ultra-Light-Fast-Generic-Face-Detector-1MB/tree/dffdddda9794a50607cba8f318507a28c1c27cab
- Dataset MCD-rPPG: https://huggingface.co/datasets/kyegorov/mcd_rppg
- Codigo glucosuite-ml: https://github.com/GlucoseDAO/glucosuite-ml
- Run log de glucosuite-ml: https://github.com/GlucoseDAO/glucosuite-ml/blob/main/docs/RUN_LOG.md
- Aplicacion GlucoWatch: https://github.com/GlucoseDAO/glucowatch
- Instalacion de la app: https://github.com/GlucoseDAO/glucowatch/blob/main/docs/install-phone.md
- Ultima release de GlucoWatch: https://github.com/GlucoseDAO/glucowatch/releases/latest
- Issues de GlucoWatch: https://github.com/GlucoseDAO/glucowatch/issues
