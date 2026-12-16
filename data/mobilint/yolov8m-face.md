# mobilint/YOLOv8m-face

## Resumen

YOLOv8m-face es un modelo de deteccion de rostros derivado de YOLOv8m, adaptado especificamente para la tarea de face detection mediante el proyecto yolo-face de akanametov. La version publicada por mobilint en Hugging Face es un artefacto cuantizado y compilado en formato MXQv7, orientado a su despliegue sobre aceleradores Aries-RB de mobilint, no un checkpoint de entrenamiento en PyTorch.

El modelo reporta un rendimiento de hard_ap de 0,87703 sobre el conjunto de validacion WiderFace (3226 muestras), con una retencion del 99,02 % respecto al modelo de referencia tras la compilacion. Su relevancia practica radica en que ofrece un detector facial con rendimiento competitivo en el subconjunto "hard" de WiderFace, empaquetado para inferencia en hardware dedicado con modos de ejecucion configurables (single, multi, global4, global8).

Al tratarse de un artefacto cuantizado y compilado para un backend concreto (mobilint / Aries-RB), su uso esta restringido al ecosistema de mobilint y a la licencia GPL-3.0, lo que condiciona tanto el despliegue como la redistribucion en productos comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv8m (detector de objetos de una etapa, backbone CSPDarknet y cabeza anchor-free), adaptado a deteccion facial |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | MXQv7 (formato compilado propietario de mobilint); no se detallan niveles de precision |
| Idiomas soportados | no aplica (modelo de vision) |
| Licencia | GPL-3.0 |
| Formato de pesos | MXQv7 (artefacto compilado, 32 261 141 bytes); el modelo base se distribuye como ONNX segun los tags del repo |
| Modos de ejecucion soportados | single, multi, global4, global8 |
| Tamano del repositorio | 0,3 GB |
| SHA-256 del artefacto | aab44cb83035cac2ab57729434b1b03f6b8620923a7be90b0cb6a197383e11ac |

## Arquitectura y entrenamiento

La arquitectura subyacente es YOLOv8m, un detector de objetos de una etapa con backbone CSPDarknet, cuello PAN-FPN y cabeza de deteccion anchor-free con asignacion dinamica de etiquetas. La variante "face" proviene del repositorio yolo-face de akanametov, que reentrena o adapta YOLOv8 para la deteccion de rostros como clase unica. El modelo base se distribuye en formato ONNX, y la version de mobilint es una cuantizacion y compilacion de ese modelo al formato MXQv7 para su ejecucion sobre aceleradores Aries-RB.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset de entrenamiento ni si se aplicaron tecnicas de ajuste fino especificas (RLHF, DPO u otras), ya que se trata de un modelo de vision y la model card no detalla el proceso de entrenamiento. La innovacion tecnica destacable es la compilacion a MXQv7 con cuatro modos de ejecucion (single, multi, global4, global8) que permiten ajustar el esquema de inferencia al hardware, con una retencion de rendimiento del 99,02 % en hard_ap respecto al modelo de referencia tras la compilacion.

## Capacidades

- Deteccion de rostros en imagenes, con evaluacion especifica sobre el subconjunto "hard" de WiderFace.
- Deteccion de objetos de clase unica (rostro) mediante pipeline object-detection.
- Inferencia sobre hardware Aries-RB de mobilint en cuatro modos de ejecucion: single, multi, global4 y global8.
- Procesamiento por lotes y esquemas de paralelizacion segun el modo seleccionado.
- No soporta generacion de texto, razonamiento, codigo, matematicas, vision general, tool calling, agentes ni capacidades multilingues, por ser un detector de objetos especializado.
- No dispone de modo de razonamiento (thinking) ni capacidades de audio.

## Casos de uso

- Control de acceso biometrico en entornos corporativos: el modelo detecta rostros en tiempo real sobre aceleradores Aries-RB, con un hard_ap de 0,877 en WiderFace que lo hace adecuado para escenarios con condiciones de iluminacion y oclusion dificiles.
- Analitica de aforo y conteo de personas en comercios: usando el modo multi o global4 se pueden procesar varios flujos de video simultaneamente, detectando rostros para estimar ocupacion sin almacenar imagenes identificativas.
- Anonimizacion automatica de rostros en video: integrado en un pipeline de preprocesado, el detector localiza rostros para aplicar desenfoque antes de publicar material audiovisual, cumpliendo requisitos de privacidad.
- Sistemas de videovigilancia con deteccion en el borde: al estar compilado para Aries-RB, puede desplegarse en dispositivos de borde con latencia baja, filtrando eventos que requieran atencion humana.
- Preprocesado para pipelines de reconocimiento facial: el detector actua como etapa de localizacion previa a un modelo de embedding facial, reduciendo el area de procesamiento y mejorando la precision del reconocimiento posterior.
- Analisis de experiencia en tienda (retail analytics): deteccion de rostros para medir tiempo de permanencia o flujo de visitantes, con el modo global8 para maximizar el rendimiento en servidores con varios aceleradores.
- Verificacion de presencia en aulas o salas de reunion: deteccion de rostros para confirmar asistencia en sistemas de gestion de espacios, con procesamiento local que evita enviar video a la nube.

## Benchmarks y rendimiento

| Benchmark | Metrica | Valor |
|---|---|---|
| WiderFace (val, 3226 muestras) | hard_ap | 0,87703 |
| WiderFace (retencion tras compilacion) | retention_percent hard_ap | 99,0222 % |

Los datos provienen del release check 1.5.1, run 20261205T091500Z-93abcac6, toolchain 2ce0bc8a4676, protocolo widerface/widerface-hard-ap@1. No se han publicado resultados de benchmarks adicionales (easy, medium) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El artefacto MXQv7 ocupa 32 261 141 bytes (unos 32 MB), pero los requisitos de memoria del acelerador no se detallan.
- GPU recomendadas: no aplica GPU convencional; el modelo esta compilado para aceleradores Aries-RB de mobilint.
- Compatibilidad con GPU consumer: no disponible. Al ser un formato MXQv7 propietario, no se garantiza su ejecucion en RTX 4090 u otras GPU consumer.
- Opciones de despliegue: runtime de mobilint (libreria `mobilint`) sobre hardware Aries-RB. No se indica soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a un detector de objetos.
- Latencia y throughput estimados: no disponibles. Los modos single, multi, global4 y global8 sugieren distintos niveles de paralelizacion, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YOLOv8m-face (mobilint, MXQv7) | no disponible | no aplica | hard_ap 0,87703 en WiderFace | GPL-3.0 | Hugging Face, hardware Aries-RB |
| YOLOv8m-face (akanametov, ONNX) | no disponible | no aplica | no disponible en la informacion | no disponible | GitHub yolo-face |
| YOLOv8m estandar (Ultralytics) | no disponible | no aplica | no disponible en la informacion | AGPL-3.0 | Ultralytics / Hugging Face |

No se dispone de datos suficientes para comparar parametros, contexto o rendimiento con alternativas como RetinaFace, SCRFD o MTCNN, ya que la informacion proporcionada no incluye sus cifras.

## Limitaciones y advertencias

- Licencia GPL-3.0: cualquier uso comercial o redistribucion obliga a liberar el codigo derivado bajo la misma licencia, lo que puede ser incompatible con productos propietarios.
- El artefacto esta compilado en formato MXQv7 para hardware Aries-RB; no es portable a GPU consumer ni a runtimes estandar como ONNX Runtime sin el toolchain de mobilint.
- No se dispone de informacion sobre sesgos del modelo (por ejemplo, rendimiento diferencial por tono de piel, genero o edad), aunque es un riesgo conocido en detectores faciales entrenados sobre WiderFace.
- Riesgo de falsos positivos y negativos en condiciones de oclusion extrema, baja resolucion o iluminacion adversa; el hard_ap de 0,877 indica margen de error en el subconjunto dificil.
- No se publican cifras de rendimiento en los subconjuntos easy y medium de WiderFace, por lo que no se puede evaluar el comportamiento en escenarios faciles.
- El modelo es de clase unica (rostro); no detecta otras clases de objetos ni proporciona atributos faciales (edad, genero, emocion).
- La cuantizacion a MXQv7 implica una perdida de precision del 0,98 % en hard_ap respecto al modelo de referencia; en produccion conviene validar sobre el dominio objetivo.
- El repositorio tiene 2 descargas y 0 likes, lo que indica un uso muy limitado y poca validacion comunitaria.
- No se especifican los datos de entrenamiento ni la procedencia del dataset, lo que dificulta evaluar riesgos de privacidad o cumplimiento normativo (RGPD) en aplicaciones de reconocimiento facial.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/YOLOv8m-face
- Repositorio yolo-face (modelo base): https://github.com/akanametov/yolo-face
- Repositorio mblt-model-arxiv (artefacto y evaluacion): https://github.com/mobilint/mblt-model-arxiv/tree/main/models/face_detection/YOLOv8m_face
- Dataset WiderFace: no disponible en la informacion proporcionada.
