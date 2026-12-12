# Adhishtanaka/webshot-dualcnn

## Resumen

webshot-dualcnn es un clasificador ligero desarrollado por Adhishtanaka (K.A.A.T. Kulasooriya, NSBM Green University) que analiza capturas de pantalla de paginas web y las etiqueta en tres categorias: `normal`, `nsfw` y `malicious` (avisos falsos de virus, estafas de soporte tecnico y popups falsos de descarga). El modelo combina dos entradas complementarias, la imagen de la pagina y el texto obtenido por OCR, porque ninguna de las dos basta por separado: una captura reducida de un sitio para adultos y una de YouTube pueden ser visualmente casi identicas.

La arquitectura es una red de doble rama ("dual-head") que procesa cinco recortes de la captura con un backbone MobileNetV3Large y, en paralelo, una secuencia de 200 tokens de texto OCR. Se distribuye como un unico fichero TFLite de unos 4,5 MB, pensado para ejecutarse integramente en el dispositivo sin enviar capturas, URLs ni historial de navegacion a ningun servidor.

El modelo es relevante para despliegues de moderacion en el navegador o en el cliente, donde el coste computacional y la privacidad son restrictivos. Sobre 1.649 paginas de test no vistas reporta una precision del 95,7%, un macro-F1 de 0,946 y un kappa de Cohen de 0,911.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN de doble rama (imagen + texto) con backbone MobileNetV3Large |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 200 tokens de texto OCR (max_len) |
| Tipos de cuantizacion | no disponible (se distribuye un unico artefacto TFLite; no se documentan variantes) |
| Idiomas soportados | ingles (entrenado sobre texto de pagina en ingles) |
| Licencia | MIT |
| Formato de pesos | TFLite / LiteRT (`model.tflite`), mas `vocab.json` con tokenizador y configuracion |

## Arquitectura y entrenamiento

El modelo tiene dos entradas nombradas. La entrada `views` recibe un tensor `[1, 5, 224, 224, 3]` de tipo float32 con cinco recortes de la captura (la pagina completa mas cuatro regiones), procesados por un backbone MobileNetV3Large. La entrada `text` recibe `[1, 200]` de tipo int32 con el texto OCR tokenizado por palabras mediante un vocabulario de 8.000 terminos y rellenado o truncado a 200 identificadores; los tokens desconocidos se mapean al indice 1 (`[UNK]`). La salida son tres probabilidades en el orden fijo `["malicious", "normal", "nsfw"]`.

La model card no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplico RLHF o DPO. Si se documenta que la clase `malicious` es la mas escasa del corpus de entrenamiento y que el modelo se entreno sobre texto de pagina en ingles. La innovacion principal es el diseno de doble entrada, que corrige la ambiguedad visual de las capturas reducidas incorporando la senal textual del OCR en la misma inferencia.

## Capacidades

- Clasificacion de capturas de paginas web en tres clases: `normal`, `nsfw` y `malicious`.
- Deteccion de scareware: avisos falsos de virus, estafas de soporte tecnico y popups falsos de descarga.
- Deteccion de contenido para adultos (nsfw) combinando senal visual y textual.
- Procesamiento conjunto de imagen y texto OCR en una sola pasada de inferencia.
- Ejecucion integra en el dispositivo, sin subir capturas, URLs ni historial de navegacion.
- Tokenizacion por palabras con vocabulario de 8.000 terminos y padding/truncado a 200 identificadores.
- Integracion en navegador mediante LiteRT.js y Tesseract para el OCR (segun la extension Guardian).
- No soporta tool calling, agentes, razonamiento multi-paso ni generacion de texto: es un clasificador, no un modelo generativo.

## Casos de uso

- **Moderacion en el navegador**: una extension puede capturar la pestana activa, ejecutar el OCR local y clasificar la pagina antes de mostrarla, aprovechando que el modelo pesa 4,5 MB y no requiere red.
- **Filtrado parental on-device**: el clasificador puede marcar paginas nsfw en el propio dispositivo del menor, sin enviar historial de navegacion a un servidor y cumpliendo requisitos de privacidad.
- **Proteccion frente a scareware**: detectar avisos falsos de virus y estafas de soporte tecnico en el momento de la visita, mostrando una advertencia al usuario antes de que interactue con el popup.
- **Analisis de corpus de capturas**: procesar en lote capturas archivadas de paginas web para etiquetar conjuntos de datos de moderacion o auditoria, con un coste de inferencia bajo por pagina.
- **Integracion en pipelines de seguridad corporativa**: clasificar paginas visitadas en redes corporativas a partir de capturas generadas por un proxy, sin exponer contenido sensible fuera de la infraestructura.
- **Aplicaciones moviles de navegacion segura**: embeber el modelo TFLite en apps Android o iOS que necesiten clasificar contenido sin conexion y con latencia baja.
- **Triaje previo a revision humana**: usar la salida de tres probabilidades como primer filtro en un flujo de moderacion, derivando solo los casos dudosos a revisores.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Precision (1.649 paginas de test no vistas) | 95,7% |
| Macro-F1 | 0,946 |
| Kappa de Cohen | 0,911 |
| Recall de nsfw | 0,937 |

La model card no publica comparaciones con otros modelos en MMLU, HumanEval, GSM8K ni benchmarks equivalentes, por tratarse de una tarea de clasificacion especifica. No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precision; el artefacto TFLite ocupa unos 4,5 MB, por lo que la huella de memoria es muy reducida y compatible con ejecucion en CPU.
- GPU recomendadas: no requiere GPU; esta disenado para inferencia en CPU y en dispositivos moviles.
- Cabe en cualquier GPU de consumo e incluso en telefonos y navegadores; no se documentan requisitos minimos de GPU.
- Opciones de despliegue: TensorFlow Lite / LiteRT en Python (`tf.lite.Interpreter`), LiteRT.js en navegador, y despliegue nativo en Android e iOS mediante los runtimes TFLite.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Entradas | Licencia | Disponibilidad |
|---|---|---|---|---|
| webshot-dualcnn | CNN dual (imagen + texto OCR) | Captura + texto OCR | MIT | Hugging Face (TFLite) |
| Clasificadores NSFW de imagen (p. ej. basados en ResNet/EfficientNet) | CNN de imagen | Solo imagen | variable | Hugging Face |
| APIs comerciales de moderacion de contenido | Servicio en la nube | Imagen y/o texto | propietaria | API de pago |

No se dispone de datos de benchmarks comparativos directos con alternativas en la informacion proporcionada. La diferencia principal frente a clasificadores de imagen puros es la incorporacion del texto OCR, y frente a APIs en la nube, la ejecucion local y la licencia MIT.

## Limitaciones y advertencias

- **No detecta phishing**: la clase `malicious` cubre solo scareware; una pagina de phishing que imita un inicio de sesion real se etiquetara como `normal`.
- La clase `malicious` es la mas escasa del dataset, por lo que sus metricas oscilan aproximadamente ±5 puntos.
- La afirmacion de que no marca YouTube se basa en un conjunto pequeno de dominios para adultos conocidos en el split de test; debe tratarse como indicativa. La cifra principal a citar es el recall general de nsfw (0,937).
- Entrenado sobre texto de pagina en ingles; el rendimiento en paginas en otros idiomas no esta documentado.
- Riesgo de falsos positivos y falsos negativos en paginas con poco texto OCR o capturas de baja calidad.
- Al ser un modelo de clasificacion, no genera explicaciones ni razonamiento; la salida son solo tres probabilidades.
- Licencia MIT: permite uso comercial, pero conviene revisar las dependencias (Tesseract, LiteRT) en el despliegue final.
- No se documentan sesgos especificos ni evaluaciones de robustez frente a adversariales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Adhishtanaka/webshot-dualcnn
- Extension Guardian (version en navegador con LiteRT.js y Tesseract): https://github.com/Adhishtanaka/guarian
- Cita: K.A.A.T. Kulasooriya, *A Unified On-Device Classifier for NSFW and Malicious Web Pages Using Screenshots*, NSBM Green University.
