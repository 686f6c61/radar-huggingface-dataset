# mobilint/YOLOv7_tiny-face

## Resumen

YOLOv7_tiny-face es una variante especializada en deteccion de rostros del detector de objetos YOLOv7, en su version "tiny", publicada por mobilint dentro de su catalogo de modelos optimizados para su hardware Aries-RB. El modelo parte del repositorio de codigo abierto derronqi/yolov7-face y ha sido compilado y empaquetado en formato MXQ (MXQv7) para su despliegue en el acelerador Aries-RB de mobilint, con soporte para los modos de inferencia `single`, `multi`, `global4` y `global8`.

El modelo resuelve el problema de localizar rostros humanos en imagenes, una tarea clasica de vision por computador utilizada en sistemas de control de acceso, analitica de aforo, desbloqueo biometrico y preprocesado para pipelines de reconocimiento facial. Su relevancia actual radica en que es un modelo muy compacto (el artefacto MXQ ocupa aproximadamente 8,17 MB), lo que lo hace adecuado para inferencia en el borde y en dispositivos con recursos limitados.

La informacion disponible se limita a la model card de Hugging Face: no se publican detalles sobre el dataset de entrenamiento original, la arquitectura interna exacta ni el numero de parametros. Los unicos datos de rendimiento proporcionados son los del release check de mobilint sobre el conjunto de validacion de WIDER FACE.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv7-tiny (detector de objetos de una etapa basado en CNN), variante para deteccion de rostros |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible (artefacto empaquetado en formato MXQv7) |
| Idiomas soportados | no aplica (modelo de vision) |
| Licencia | GPL-3.0 |
| Formato de pesos | MXQv7 (artefacto para Aries-RB); el tag `onnx` figura en el repositorio, pero el unico fichero descrito en la model card es el MXQ |

## Arquitectura y entrenamiento

El modelo es una adaptacion de YOLOv7-tiny a la deteccion de rostros, derivada del proyecto derronqi/yolov7-face. YOLOv7-tiny es un detector de una etapa con backbone convolucional ligero, pensado para maximizar la relacion velocidad/precision en entornos con pocos recursos. La model card no detalla la composicion exacta de capas, el numero de parametros ni el esquema de entrenamiento (funcion de perdida, aumentos de datos, epocas o resolucion de entrada).

No se dispone de informacion sobre el dataset de entrenamiento original, el numero de imagenes utilizadas ni si se aplicaron tecnicas de destilacion o poda. Lo que si se documenta es el proceso de compilacion y evaluacion de mobilint: el modelo se compila con su toolchain (hash `2ce0bc8a4676`) en el formato MXQv7 y se evalua mediante el release check 1.5.1 (run `20261205T091500Z-f2c506c2`). El artefacto resultante tiene un SHA-256 `0b39fa84b04fac243eea527d9b83a3a622c12088b6deecbe6c670fe48db0457f` y un tamano de 8.174.768 bytes.

## Capacidades

- Deteccion de rostros en imagenes: localizacion de caras con cajas delimitadoras, evaluada sobre el conjunto de validacion de WIDER FACE.
- Inferencia en cuatro modos de ejecucion sobre Aries-RB: `single`, `multi`, `global4` y `global8`, orientados a distintos esquemas de paralelizacion o reparto de carga en el acelerador.
- Modelo de vision puro: no genera texto, no razona y no procesa lenguaje natural.
- No se documenta soporte de tool calling, agentes, capacidades multilingues ni modos especiales de razonamiento.
- El pipeline declarado en Hugging Face es `object-detection`, con etiquetas `face-detection`, `onnx` y `aries-rb`.

## Casos de uso

- Control de acceso y desbloqueo biometrico: el modelo detecta y localiza el rostro en la imagen capturada por una camara; su tamano reducido (8,17 MB en MXQ) permite ejecutarlo en dispositivos de borde junto al sensor. La deteccion sirve como etapa previa a un sistema de reconocimiento facial.
- Analitica de aforo y conteo de personas en comercios: al detectar rostros en cada fotograma se puede estimar el numero de personas presentes en una zona, con inferencia local en el acelerador Aries-RB sin enviar video a la nube.
- Preprocesado para pipelines de reconocimiento facial: el modelo recorta y alinea la region del rostro antes de pasarla a un modelo de embeddings, reduciendo el coste computacional del sistema completo.
- Moderacion y censura automatica de imagenes: deteccion de caras para aplicar desenfoque o pixelado en fotografias antes de su publicacion, cumpliendo requisitos de privacidad.
- Sistemas de videovigilancia con deteccion en el borde: el modelo procesa fotogramas en local y solo emite eventos (detecciones) al servidor central, lo que reduce el ancho de banda y los riesgos de privacidad.
- Automatizacion de flujos con camaras en entornos industriales o de laboratorio: verificacion de presencia de operarios en zonas restringidas mediante deteccion de rostros en imagenes capturadas periodicamente.
- Evaluacion comparativa de hardware: al incluir una metrica de referencia publicada sobre WIDER FACE (hard_ap 0,81226) y un artefacto con hash verificable, sirve como caso de prueba reproducible para validar el toolchain y el acelerador Aries-RB.

## Benchmarks y rendimiento

Los unicos datos publicados provienen del release check 1.5.1 de mobilint sobre el conjunto de validacion de WIDER FACE (3226 muestras, protocolo `widerface/widerface-hard-ap@1`):

| Metrica | Valor |
|---|---|
| hard_ap (WIDER FACE val, 3226 muestras) | 0,81226 |
| Retencion tras compilacion (hard_ap) | 99,02 % |
| Dataset | WIDER FACE, split val, all-3226 |
| Run | `20261205T091500Z-f2c506c2` |
| Toolchain | `2ce0bc8a4676` |

No se han publicado resultados de benchmarks adicionales (easy_ap, medium_ap, latencia o throughput) en la informacion disponible.

## Requisitos de hardware

- El artefacto principal es un fichero MXQv7 de 8.174.768 bytes disenado para el acelerador Aries-RB de mobilint; no se documenta su ejecucion en GPU generica.
- VRAM estimada para inferencia: no disponible. Por el tamano del artefacto (8,17 MB) el modelo es muy ligero, pero no se publican requisitos de memoria del dispositivo.
- GPU recomendadas: no disponible. El despliegue documentado es sobre Aries-RB; no se mencionan A100, H100 ni RTX 4090.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: libreria `mobilint` con el runtime de Aries-RB y los modos `single`, `multi`, `global4` y `global8`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI (son herramientas orientadas a modelos de lenguaje y no aplican a este detector).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de otros modelos en la informacion proporcionada para construir una comparativa con cifras verificables. Como referencia cualitativa, dentro del ecosistema YOLO existen variantes de deteccion de rostros (por ejemplo, las del propio proyecto yolov7-face o detectores tipo RetinaFace), pero no se han incluido sus metricas en la informacion disponible, por lo que no se comparan numericamente.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YOLOv7_tiny-face (mobilint) | no disponible | no aplica | hard_ap 0,81226 en WIDER FACE val (3226 muestras) | GPL-3.0 | Hugging Face y GitHub de mobilint |
| Alternativas de deteccion de rostros | no disponible | no aplica | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La licencia GPL-3.0 es copyleft: cualquier distribucion de software que integre el modelo debe cumplir las obligaciones de la GPL, lo que puede ser incompatible con productos propietarios. Conviene revisar el impacto legal antes de usarlo en produccion comercial.
- El artefacto publicado esta empaquetado en formato MXQv7 para el acelerador Aries-RB; no se garantiza que pueda ejecutarse en GPU generica ni con runtimes estandar como ONNX Runtime, pese a la etiqueta `onnx` del repositorio.
- No se documenta el dataset de entrenamiento ni el origen de las anotaciones, por lo que no se pueden evaluar sesgos demograficos (edad, genero, tono de piel) ni el rendimiento en condiciones de iluminacion, oclusion o baja resolucion distintas de WIDER FACE.
- La unica metrica publicada es hard_ap sobre WIDER FACE val; no hay datos de easy_ap ni medium_ap, ni de latencia o throughput, lo que limita la evaluacion completa del modelo.
- Riesgo de falsos positivos y falsos negativos en escenas con rostros muy pequenos u ocluidos: es una limitacion conocida de los detectores YOLO-tiny y no se cuantifica en la informacion disponible.
- El modelo solo detecta rostros; no identifica personas ni realiza reconocimiento facial. Cualquier uso biometrico debe cumplir la normativa aplicable (por ejemplo, el RGPD en la UE).
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el modelo se publico en 2026, por lo que no existe validacion independiente de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/YOLOv7_tiny-face
- Repositorio de origen (yolov7-face): https://github.com/derronqi/yolov7-face
- Carpeta del modelo en mblt-model-arxiv: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/face_detection/YOLOv7_tiny_face
- Repositorio mblt-model-arxiv: https://github.com/mobilint/mblt-model-arxiv
