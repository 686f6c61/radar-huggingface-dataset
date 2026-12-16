# mobilint/RetinaFace_ResNet50

## Resumen

RetinaFace_ResNet50 es un modelo de deteccion de rostros publicado por Mobilint en su repositorio de Hugging Face, empaquetado en formato MXQv7 para su despliegue sobre el runtime propietario `mobilint` (familia de aceleradores ARIES-RB). El modelo deriva del proyecto de referencia Pytorch_Retinaface de biubug6 y emplea una red troncal ResNet-50 junto con la cabeza de deteccion multi-tarea caracteristica de RetinaFace, que predice cajas, puntos clave faciales y puntuaciones de confianza.

Su relevancia es practica mas que investigadora: se trata de un artefacto ya compilado y verificado (release check 1.5.1) con metricas reproducibles sobre WIDER FACE, pensado para integrarse en pipelines de deteccion facial sobre hardware de Mobilint. El repositorio ocupa 0.0 GB segun Hugging Face y el fichero MXQ pesa 30.313.664 bytes (aproximadamente 28,9 MiB).

No es un modelo generativo ni un modelo de lenguaje: es un detector de objetos especializado en caras, por lo que las secciones de esta ficha se adaptan a esa naturaleza.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RetinaFace con backbone ResNet-50 (detector de objetos de una etapa con prediccion de cajas, landmarks y confianza) |
| Parametros totales | no disponible (no se publica el recuento en la model card) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible (se distribuye compilado en MXQv7; no se detallan precisiones numericas) |
| Idiomas soportados | no disponible (no aplica; el modelo procesa imagenes) |
| Licencia | MIT |
| Formato de pesos | MXQv7 (MXQ); el tag `onnx` aparece en el repositorio, pero el artefacto descrito es MXQ |
| Modos de ejecucion soportados | `single`, `multi`, `global4`, `global8` |
| Tamano del artefacto | 30.313.664 bytes (MXQ) |
| SHA-256 | `c24e91fbad8dc0c5d454eb08e39d8594c641236c6271d0e11c26cd2de94dcdfc` |
| Version de release check | 1.5.1 (run `20261205T091500Z-0252c00b`, toolchain `2ce0bc8a4676`) |

## Arquitectura y entrenamiento

RetinaFace es un detector de caras de una sola etapa que combina una piramide de caracteristicas con cabezas de prediccion multi-tarea: regresion de cajas (bounding boxes), regresion de cinco puntos clave faciales y clasificacion de confianza. En esta variante la red troncal es ResNet-50, lo que aporta mayor capacidad de representacion que las variantes ligeras (MobileNet) a cambio de un coste computacional superior. El modelo original procede del repositorio Pytorch_Retinaface de biubug6.

La model card no documenta el proceso de entrenamiento: no se indica el numero de imagenes, la composicion del dataset, si se empleo el dataset WIDER FACE para entrenamiento, ni si hubo tecnicas de aumento de datos o refinamiento. Tampoco se detalla el esquema de cuantizacion ni el proceso de compilacion a MXQv7 mas alla del hash de la toolchain. Lo unico verificable es que el artefacto se sometio a un release check con evaluacion sobre WIDER FACE (3226 muestras, conjunto `widerface/val/all-3226`) y que se reporta un `retention_percent` de 99,9016 % en `hard_ap`, lo que sugiere que la compilacion a MXQ conserva practicamente toda la precision del modelo de referencia.

## Capacidades

- Deteccion de rostros en imagenes: localizacion de caras mediante cajas delimitadoras con puntuacion de confianza.
- Prediccion de puntos clave faciales (landmarks) asociada a cada deteccion, segun la arquitectura RetinaFace.
- Deteccion en escenarios de alta dificultad, incluyendo caras pequenas, oclusiones y poses extremas, segun la evaluacion en el subconjunto `hard` de WIDER FACE.
- Ejecucion sobre el runtime `mobilint` con cuatro modos de nucleo (`single`, `multi`, `global4`, `global8`), orientados a distintos niveles de paralelismo o reparto de carga en el acelerador ARIES-RB.
- No soporta generacion de texto, razonamiento, codigo, tool calling, agentes ni capacidades multilingues: es exclusivamente un modelo de vision para deteccion facial.

## Casos de uso

- Control de acceso y verificacion de identidad: el modelo localiza y alinea rostros en imagenes capturadas por camaras antes de pasarlas a un modulo de reconocimiento facial, usando los landmarks para el alineamiento geometrico.
- Analisis de aforo y conteo de personas en espacios comerciales: al detectar caras con confianza, permite estimar ocupacion en tiempo real sobre imagenes de camaras fijas, desplegando el MXQ en hardware ARIES-RB de bajo consumo.
- Moderacion de contenido en plataformas: deteccion automatica de rostros para aplicar politicas de privacidad, como el desenfoque de caras en imagenes subidas por usuarios antes de su publicacion.
- Fotografia y edicion automatica: localizacion de caras y puntos clave para recorte inteligente, correccion de encuadre o aplicacion de filtros y retoques localizados.
- Sistemas de videovigilancia con deteccion en condiciones dificiles: el rendimiento evaluado en el subconjunto `hard` de WIDER FACE (hard_ap 0,67019) lo hace adecuado para escenas con caras pequenas u ocluidas, donde detectores mas ligeros fallan.
- Pipeline de preprocesado para datasets biometricos: extraccion masiva de caras de un corpus de imagenes para construir o depurar conjuntos de datos de reconocimiento facial, con landmarks que facilitan la normalizacion.
- Aplicaciones de realidad aumentada: seguimiento de puntos clave faciales para anclar efectos visuales sobre el rostro en tiempo real en dispositivos con acelerador compatible.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto | Notas |
|---|---|---|---|
| hard_ap | 0,67019 | WIDER FACE (val, 3226 muestras) | Release check 1.5.1, run `20261205T091500Z-0252c00b` |
| retention_percent (hard_ap) | 99,9016 % | WIDER FACE | Retencion tras compilacion a MXQv7 |
| Protocolo | widerface/widerface-hard-ap@1 | — | Identidad de datos verificada por SHA-256 de anotaciones y lista de muestras |

No se han publicado en la informacion disponible resultados para los subconjuntos `easy` y `medium` de WIDER FACE, ni comparativas frente a otras variantes de RetinaFace.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El artefacto MXQ ocupa 30.313.664 bytes (aproximadamente 28,9 MiB), por lo que el peso en memoria es reducido; el consumo real depende del runtime y de la resolucion de entrada, que no se documenta.
- GPU recomendadas: el modelo esta compilado para el runtime `mobilint` y la familia de aceleradores ARIES-RB, no para GPU convencionales. No se indica compatibilidad con CUDA, ROCm ni con GPUs de consumo (RTX 4090, etc.).
- Cabe en GPU de consumo: no disponible; el formato MXQv7 es propietario y no se distribuye en GGUF, ONNX operativo ni safetensors en este repositorio.
- Opciones de despliegue: runtime `mobilint` sobre ARIES-RB, con los modos de nucleo `single`, `multi`, `global4` y `global8`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un detector de vision).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Backbone | Tarea | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RetinaFace_ResNet50 (mobilint) | ResNet-50 | Deteccion facial + landmarks | Imagen (resolucion no disponible) | MIT | Hugging Face, formato MXQv7 |
| RetinaFace (biubug6, Pytorch_Retinaface) | ResNet-50 / MobileNet | Deteccion facial + landmarks | Imagen | MIT (repositorio original) | GitHub, pesos PyTorch |
| RetinaFace MobileNet (variante ligera) | MobileNet | Deteccion facial + landmarks | Imagen | MIT | GitHub, pesos PyTorch |
| MTCNN | CNN en cascada | Deteccion facial + landmarks | Imagen | MIT | Multiples repositorios |

La comparativa se limita a variantes de la misma familia y a MTCNN, ya que no se dispone de datos de benchmarks de terceros en la informacion proporcionada. La diferencia clave de esta version es el empaquetado MXQv7 para ARIES-RB y la verificacion de release check, no una mejora algoritmica sobre el RetinaFace original.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona, no soporta tool calling ni agentes. Cualquier uso fuera de deteccion facial en imagenes es inadecuado.
- Dependencia de hardware propietario: el formato MXQv7 y el runtime `mobilint` limitan el despliegue a aceleradores ARIES-RB; no hay pesos en safetensors, GGUF ni ONNX listo para usar en este repositorio.
- Sesgos conocidos: no se documentan analisis de sesgo por genero, edad, tono de piel u origen etnico. Los detectores faciales entrenados en WIDER FACE tienden a rendir peor en rostros con oclusiones severas, angulos extremos o baja resolucion, y el propio subconjunto `hard` refleja esa dificultad (hard_ap 0,67019).
- Riesgo de falsos positivos y negativos: no se publican curvas precision-recall ni umbrales recomendados; en produccion sera necesario calibrar el umbral de confianza sobre datos propios.
- Restricciones de licencia: la licencia MIT permite uso comercial, pero el uso del runtime y del hardware de Mobilint puede estar sujeto a condiciones adicionales no cubiertas por la licencia del modelo.
- Caveat de reproducibilidad: las metricas provienen de un unico release check (1.5.1) con un run concreto; no hay evaluaciones independientes ni comparativas con el modelo original en las mismas condiciones.
- El tag `onnx` aparece en el repositorio, pero la model card describe exclusivamente el artefacto MXQv7; no se confirma la disponibilidad de un ONNX exportado y funcional.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/RetinaFace_ResNet50
- Repositorio de artefactos de Mobilint: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/face_detection/RetinaFace_ResNet50
- Proyecto original Pytorch_Retinaface: https://github.com/biubug6/Pytorch_Retinaface
