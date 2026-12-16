# mobilint/YOLOv7_lite_s-face

## Resumen

YOLOv7_lite_s-face es una variante especializada en deteccion de rostros del detector YOLOv7, distribuida por Mobilint como un modelo compilado en formato MXQv7 para su acelerador Aries-RB. El modelo deriva del repositorio abierto yolov7-face (derronqi) y se publica como un artefacto de release verificado, con pesos de 4.013.407 bytes (aproximadamente 4 MB) y un SHA-256 documentado.

Su relevancia radica en que no es un modelo de proposito general, sino un binario optimizado para inferencia en hardware especifico de Mobilint, con soporte para cuatro modos de ejecucion (single, multi, global4, global8). El rendimiento publicado en el conjunto de validacion WiderFace (3.226 muestras) alcanza un hard AP de 0,77684, con una retencion del 99,11 % respecto al modelo de referencia tras la compilacion.

Al ser un modelo de deteccion de objetos y no un modelo de lenguaje, no dispone de parametros de contexto, capacidades multilingues ni generacion de texto. La ficha se adapta a esa naturaleza y marca como no disponibles los campos que no aplican.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv7 (variante lite_s) especializada en deteccion de rostros |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | no disponible (artefacto MXQv7 precompilado) |
| Idiomas soportados | no aplica (entrada de imagen) |
| Licencia | GPL-3.0 |
| Formato de pesos | MXQv7 (artefacto compilado para Aries-RB); el proyecto origen usa pesos YOLOv7/ONNX |
| Tamano del artefacto | 4.013.407 bytes (SHA-256: ee49cdb888bc4758f2d4418c886b5b52184cdb0af0ed81b51c34ac1c49ca1dfb) |
| Modos de ejecucion soportados | single, multi, global4, global8 |
| Variante | c0923-asym-gptaq |
| Release check | 1.5.1, run 20261205T101751Z-4e7d42a9, toolchain 2ce0bc8a4676 |
| Esquema de inferencia | all |

## Arquitectura y entrenamiento

El modelo es una red de deteccion de objetos de la familia YOLOv7, en su variante lite_s, adaptada a la deteccion de rostros. La arquitectura base de YOLOv7 es una red convolucional de una sola etapa con extraccion de caracteristicas multi-escala, y la especializacion en caras proviene del proyecto yolov7-face de derronqi, que reentrena y ajusta la cabeza de deteccion para el dominio facial.

La informacion disponible no detalla el numero de tokens, la composicion del dataset de entrenamiento ni si se aplicaron tecnicas de ajuste fino adicionales. Lo que si se documenta es el proceso de compilacion: el modelo se transforma a formato MXQv7 mediante la toolchain de Mobilint (hash 2ce0bc8a4676) y se somete a un release check que verifica la retencion de precision frente al modelo de referencia. La retencion medida en hard AP es del 99,11 %, lo que indica una perdida minima de precision tras la compilacion.

## Capacidades

- Deteccion de rostros en imagenes, con salida de cajas delimitadoras y puntuaciones de confianza.
- Ejecucion en cuatro modos de inferencia (single, multi, global4, global8), que permiten distintos esquemas de procesamiento por lotes o agregacion.
- Inferencia optimizada para el acelerador Aries-RB de Mobilint mediante el formato MXQv7.
- No dispone de generacion de texto, razonamiento, codigo, matematicas, vision general, tool calling, agentes ni capacidades multilingues: es exclusivamente un detector de caras.
- No dispone de modo de pensamiento ni de etiquetas think.

## Casos de uso

- Control de acceso y verificacion de presencia: el modelo detecta rostros en fotogramas de camara para activar flujos de autenticacion o registro de entrada, aprovechando su baja huella (4 MB) para despliegue en dispositivos edge con acelerador Aries-RB.
- Conteo de personas en espacios controlados: al detectar caras en lugar de cuerpos completos, resulta adecuado para aforos en interiores donde las personas miran hacia la camara, con los modos multi o global para procesar varios fotogramas.
- Anonimizacion de caras en video: integrado en un pipeline de preprocesado que localiza rostros antes de aplicar desenfoque o pixelado, util en tareas de privacidad y cumplimiento normativo.
- Analisis de audiencia en retail: deteccion de rostros para estimar el numero de visitantes y su distribucion en el espacio, sin identificacion biométrica, usando el modo single para camaras individuales.
- Preprocesado para reconocimiento facial: el detector actua como primera etapa que recorta y alinea rostros antes de pasarlos a un modelo de embedding o verificacion.
- Monitorizacion de calidad en captura de imagen: comprobacion automatica de que un rostro esta presente y bien encuadrado en fotografias de carnet o documentos, con umbral de confianza ajustable.
- Sistemas de videovigilancia en edge: despliegue en dispositivos con acelerador Aries-RB donde el bajo consumo y el tamano reducido del artefacto son criticos, usando los modos global4 o global8 para agregar detecciones entre fotogramas.

## Benchmarks y rendimiento

| Benchmark | Metrica | Valor |
|---|---|---|
| WiderFace (val, all-3226) | hard AP | 0,77684 |
| WiderFace (val, all-3226) | Retencion de hard AP tras compilacion | 99,11 % |

Los datos provienen del release check 1.5.1 (run 20261205T101751Z-4e7d42a9, toolchain 2ce0bc8a4676) sobre 3.226 muestras de validacion de WiderFace. No se han publicado resultados de easy AP, medium AP ni de otros benchmarks en la informacion disponible.

## Requisitos de hardware

- El artefacto MXQv7 esta compilado especificamente para el acelerador Aries-RB de Mobilint, por lo que la inferencia optimizada requiere ese hardware.
- Tamano del artefacto: 4.013.407 bytes (aproximadamente 4 MB), lo que permite su carga en dispositivos con memoria muy limitada.
- VRAM estimada: no disponible en la informacion proporcionada; al tratarse de un modelo de deteccion de ~4 MB, el consumo de memoria sera bajo, pero no se documenta una cifra concreta.
- GPU recomendadas: no disponible; el modelo no esta pensado para GPU de proposito general sino para el acelerador Aries-RB.
- Compatibilidad con GPU de consumo (RTX 4090, etc.): no disponible; el formato MXQv7 no es directamente ejecutable en GPU estandar sin conversion.
- Opciones de despliegue: libreria `mobilint` con el runtime de Aries-RB. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a un detector de objetos.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| YOLOv7_lite_s-face (Mobilint) | Detector de rostros YOLOv7 lite_s | 4 MB (MXQv7) | no aplica | hard AP 0,77684 en WiderFace val | GPL-3.0 | Hugging Face, formato MXQv7 para Aries-RB |
| yolov7-face (derronqi) | Detector de rostros YOLOv7 | no disponible | no aplica | no disponible en esta ficha | no disponible | GitHub |
| YOLOv7 base | Detector de objetos general | no disponible | no aplica | no disponible en esta ficha | GPL-3.0 | GitHub, pesos oficiales |
| Otros detectores faciales (p. ej. RetinaFace) | Detector de rostros | no disponible | no aplica | no disponible en esta ficha | no disponible | Repositorios publicos |

La comparativa se limita a lo documentado: el modelo de Mobilint es una compilacion de yolov7-face para Aries-RB, con metrica hard AP publicada. No se dispone de cifras comparables de los modelos alternativos en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia GPL-3.0: impone obligaciones de copyleft. El uso comercial es posible, pero la distribucion de obras derivadas debe hacerse bajo la misma licencia y con acceso al codigo fuente. Es un caveat importante para integracion en productos propietarios.
- Dependencia de hardware: el artefacto MXQv7 esta compilado para el acelerador Aries-RB. No es ejecutable directamente en GPU o CPU estandar sin herramientas de conversion o el runtime de Mobilint.
- Dominio restringido: solo detecta rostros. No sirve para deteccion de objetos general, ni para generacion de texto, razonamiento o tareas de lenguaje.
- Riesgo de falsos positivos y negativos en condiciones dificiles: la metrica publicada es hard AP en WiderFace, que refleja el rendimiento en el subconjunto mas dificil; no se documentan resultados en easy o medium AP, ni en dominios distintos (iluminacion extrema, oclusion, resolucion baja).
- Sesgos: no se documenta analisis de sesgos por genero, edad o etnia en la informacion disponible.
- Privacidad: la deteccion de rostros esta sujeta a normativa de proteccion de datos (RGPD en la UE). Su uso en vigilancia o identificacion requiere base legal y evaluacion de impacto.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de adopcion ni de validacion por parte de la comunidad.
- No se documentan requisitos de preprocesado (tamano de entrada, normalizacion) ni el formato exacto de salida en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/YOLOv7_lite_s-face
- Repositorio origen yolov7-face: https://github.com/derronqi/yolov7-face
- Carpeta de archivo del modelo en Mobilint: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/face_detection/YOLOv7_lite_s_face
