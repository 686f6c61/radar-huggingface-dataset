# mobilint/RetinaFace_MobileNet0_25

## Resumen

RetinaFace_MobileNet0_25 es un modelo de deteccion de rostros basado en RetinaFace con backbone MobileNet de factor de anchura 0,25, distribuido por mobilint en formato MXQ (MXQv7) para su despliegue en aceleradores ARIES. El modelo procede del repositorio Pytorch_Retinaface de biubug6 y ha sido compilado y validado mediante el pipeline de release check de mobilint (version 1.5.1), que reporta un AP de 0,54212 en el subconjunto hard de WIDER FACE sobre 3226 muestras.

Su relevancia radica en que es una variante extremadamente ligera (el fichero MXQ pesa 2.834.656 bytes, aproximadamente 2,7 MB) pensada para inferencia en hardware de borde o aceleradores dedicados, con soporte para cuatro modos de ejecucion en el core: single, multi, global4 y global8. No es un modelo generativo ni un LLM: es un detector de cajas de rostro de un solo estadio, por lo que su evaluacion debe hacerse en terminos de precision de deteccion y coste computacional, no de capacidades linguisticas.

La ficha se centra en lo que la informacion disponible permite afirmar; los datos ausentes (parametros exactos, contexto, cuantizaciones, idiomas) se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RetinaFace con backbone MobileNet (factor de anchura 0,25) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible (formato MXQv7 compilado; no se detallan esquemas de cuantizacion) |
| Idiomas soportados | no disponible (la tarea es deteccion de rostros, independiente del idioma) |
| Licencia | MIT |
| Formato de pesos | MXQv7 (tamano 2.834.656 bytes, SHA-256 a6b6e358fc1388baf20ed7c4d509603742632b6f5c38bec03892cad1c568430c) |

## Arquitectura y entrenamiento

RetinaFace es un detector de rostros de un solo estadio que combina un backbone convolucional con cabezas de prediccion multi-tarea: clasificacion de rostro/no rostro, regresion de cajas y, en la formulacion original, regresion de puntos clave faciales (5 landmarks). En esta variante el backbone es MobileNet con factor de anchura 0,25, lo que reduce drasticamente el numero de canales por capa y, con ello, el coste de computo, a cambio de una menor capacidad de representacion. El modelo original proviene de Pytorch_Retinaface (biubug6) y ha sido convertido y compilado por mobilint a su formato MXQv7 para ejecucion en aceleradores ARIES.

No se dispone de informacion sobre el dataset de entrenamiento, el numero de imagenes, el esquema de aumentos ni si se aplico destilacion o fine-tuning adicional por parte de mobilint. La unica evaluacion publicada es la del release check 1.5.1 (run 20261205T091459Z-841af1e0, toolchain 2ce0bc8a4676) sobre WIDER FACE, con un AP de 0,54212 en el subconjunto hard y una retencion del 98,93 % respecto al modelo de referencia. El modelo compilado soporta los modos de core single, multi, global4 y global8, lo que permite ajustar el paralelismo de ejecucion segun el acelerador disponible.

## Capacidades

- Deteccion de rostros en imagenes: salida de cajas delimitadoras con puntuacion de confianza por rostro.
- Deteccion en escenas con rostros de distinto tamano y oclusion parcial, segun el protocolo WIDER FACE hard.
- Ejecucion en aceleradores ARIES de mobilint en cuatro modos de core (single, multi, global4, global8).
- Modelo de vision puro: no genera texto, no razona, no soporta tool calling ni agentes.
- No dispone de capacidades multilingues, de modo thinking, de vision generativa ni de audio.
- No se documentan capacidades de seguimiento entre fotogramas ni de reconocimiento de identidad (solo deteccion).

## Casos de uso

- Control de acceso y presencia en dispositivos de borde: el modelo cabe en 2,7 MB y puede ejecutarse en el acelerador ARIES para detectar rostros en tiempo real antes de pasar a un modulo de reconocimiento, reduciendo el coste de computo al filtrar fotogramas sin rostro.
- Anonimizacion automatica en pipelines de video: deteccion de rostros fotograma a fotograma para aplicar desenfoque o pixelado en grabaciones de vigilancia o grabaciones de reuniones, con la ventaja de un modelo lo suficientemente pequeno para correr en el propio dispositivo.
- Preprocesado para reconocimiento facial: generar cajas de recorte y alineacion antes de alimentar un modelo de embeddings, evitando ejecutar el reconocedor sobre imagenes sin rostro.
- Analitica de aforo y conteo de personas: contar detecciones por fotograma en camaras de tienda o transporte publico, con el AP hard de 0,542 como referencia de sensibilidad en escenas dificiles.
- Filtrado en aplicaciones de camara en tiempo real: deteccion de rostro para activar el enfoque, el encuadre o efectos de belleza en moviles o camaras IP con hardware dedicado.
- Automatizacion de catalogacion de imagenes: etiquetado masivo de fondos fotograficos para separar imagenes con personas de imagenes sin personas antes de un procesamiento posterior.
- Validacion de calidad en sistemas de videollamada: comprobar que el rostro del usuario esta dentro del encuadre y con tamano suficiente, usando la puntuacion de confianza como senal de aviso.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto | Protocolo |
|---|---|---|---|
| hard_ap | 0,54212 | WIDER FACE (3226 muestras) | widerface/widerface-hard-ap@1 |
| Retencion hard_ap | 98,93 % | WIDER FACE | respecto al modelo de referencia |
| Tamano del fichero MXQ | 2.834.656 bytes | no aplica | no aplica |

No se han publicado resultados de benchmarks adicionales (easy, medium, latencia, throughput) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el modelo pesa 2,7 MB en formato MXQv7, por lo que la huella de memoria es muy reducida, pero no se especifica el consumo exacto en el acelerador.
- GPU recomendadas: el modelo esta compilado para aceleradores ARIES de mobilint; no se documenta compatibilidad con GPU NVIDIA o AMD.
- Cabe en GPU consumer: no disponible; no se indica soporte para CUDA ni para GPUs de consumo.
- Opciones de despliegue: runtime de mobilint para ARIES (libreria `mobilint`), con los modos de core single, multi, global4 y global8. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a un detector de vision.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Backbone | Tamano | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| RetinaFace_MobileNet0_25 (este) | MobileNet 0,25 | 2,7 MB (MXQ) | no aplica | MIT | MXQv7 | Hugging Face (mobilint) |
| RetinaFace original (biubug6) | ResNet50 / MobileNet | no disponible | no aplica | MIT | PyTorch | GitHub |
| MTCNN | CNN en cascada | no disponible | no aplica | MIT | PyTorch / TensorFlow | GitHub |
| SCRFD | Backbones ligeros | no disponible | no aplica | MIT | ONNX | GitHub |

La comparativa se limita a la categoria de detectores de rostros ligeros; no se dispone de datos de rendimiento de las alternativas en la informacion proporcionada para establecer una comparacion numerica rigurosa.

## Limitaciones y advertencias

- El AP hard de 0,54212 es moderado: en escenas con rostros muy pequenos, oclusiones severas o angulos extremos la tasa de deteccion cae, por lo que no es adecuado como unico detector en aplicaciones de alta exigencia.
- El factor de anchura 0,25 reduce la capacidad del backbone; se espera menor precision que variantes con MobileNet 0,5 o 1,0 o con backbones ResNet.
- No se documenta el sesgo demografico del modelo; como todo detector entrenado en WIDER FACE, puede presentar diferencias de rendimiento entre grupos de edad, tono de piel y genero.
- No se especifican los datos de entrenamiento ni el proceso de compilacion, por lo que no es posible auditar posibles sesgos de origen.
- La licencia MIT permite uso comercial, pero el modelo esta compilado para el runtime de mobilint; el despliegue en otro hardware requeriria reconvertir los pesos originales de Pytorch_Retinaface.
- El modelo solo detecta cajas de rostro; no identifica personas ni extrae landmarks en esta distribucion, segun la informacion disponible.
- No se documenta el comportamiento en imagenes no faciales ni la tasa de falsos positivos, dato relevante para produccion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica una validacion comunitaria practicamente nula.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/RetinaFace_MobileNet0_25
- Repositorio de modelos de mobilint: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/face_detection/RetinaFace_MobileNet0_25
- Codigo fuente original (Pytorch_Retinaface): https://github.com/biubug6/Pytorch_Retinaface
