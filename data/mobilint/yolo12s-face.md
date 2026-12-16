# mobilint/YOLO12s-face

## Resumen

YOLO12s-face es un modelo de deteccion de rostros derivado de YOLO12s, adaptado por akanametov en el proyecto yolo-face y empaquetado por Mobilint en formato MXQv7 para su despliegue en aceleradores de la familia Aries-RB. El modelo original pertenece a la familia YOLO12, una arquitectura de deteccion de objetos en tiempo real que introduce mecanismos de atencion con area attention para mejorar la precision frente a las generaciones YOLOv8/YOLO11 manteniendo un coste computacional contenido.

La variante publicada por Mobilint es una version cuantizada y compilada del detector, orientada a inferencia en hardware edge de la compania. El repositorio incluye el artefacto MXQ (`aries-rb/`), con un tamano de 15.465.396 bytes (aproximadamente 14,7 MiB) y SHA-256 `5a294a75c6fe7cf6e830468b31bebb102211fe5badaacf8e61b963a545a4f2ce`. Soporta cuatro modos de ejecucion del core: `single`, `multi`, `global4` y `global8`.

Es relevante para desarrolladores que necesiten un detector de rostros compacto y ya validado en un flujo de release concreto (release check 1.5.1, run `20261205T091500Z-63a3e567`), con metricas reproducibles sobre WIDER FACE. No es un modelo de lenguaje: no genera texto ni razona, solo produce cajas delimitadoras de rostros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO12s (detector de objetos con area attention), variante face de yolo-face |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de texto) |
| Tipos de cuantizacion | MXQv7 (formato propietario de Mobilint); cuantizacion exacta no disponible |
| Idiomas soportados | no disponible (no aplica) |
| Licencia | GPL-3.0 |
| Formato de pesos | MXQv7 (artefacto `aries-rb/`); el modelo base se distribuye en ONNX segun los tags |

## Arquitectura y entrenamiento

El modelo parte de YOLO12s, un detector de un solo estadio de la familia YOLO12. YOLO12 sustituye parte de los bloques convolucionales por modulos de atencion con area attention, lo que mejora la modelizacion de contextos espaciales sin el coste cuadratico de la atencion global. La variante `-face` proviene de yolo-face, un proyecto que reentrena la arquitectura YOLO para la tarea especifica de deteccion de rostros, ajustando el numero de clases (una sola clase: rostro) y los anclajes/objetivos de entrenamiento.

La informacion disponible no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de refinamiento como RLHF o DPO (no aplicables en un detector). Lo que si se documenta es el proceso de compilacion y validacion de Mobilint: el modelo se compila a MXQv7 con `inference_scheme: all` y se evalua con la herramienta de release check 1.5.1 sobre WIDER FACE (conjunto de validacion `all-3226`, 3226 muestras). El resultado principal es `hard_ap = 0.82656`, con una retencion del 99,42 % respecto al modelo de referencia, lo que indica que la cuantizacion introduce una perdida minima de precision.

## Capacidades

- Deteccion de rostros en imagenes: salida de cajas delimitadoras con puntuacion de confianza para la clase unica "rostro".
- Inferencia en cuatro modos de core (`single`, `multi`, `global4`, `global8`), pensados para distintos niveles de paralelismo o agregacion en el acelerador Aries-RB.
- Ejecucion en hardware edge de Mobilint (Aries-RB) mediante el runtime `mobilint`.
- No soporta generacion de texto, razonamiento, codigo, matematicas ni vision general mas alla de la deteccion de rostros.
- No dispone de tool calling, function calling ni capacidades de agente.
- No es multilingue en sentido linguistico; las etiquetas de salida son numericas/clase unica.
- No incluye modo de pensamiento (thinking) ni capacidades de audio.

## Casos de uso

- Control de acceso biometrico en dispositivos edge: el modelo detecta rostros en tiempo real sobre el acelerador Aries-RB y alimenta un pipeline posterior de reconocimiento facial; su tamano de ~15 MB y su formato MXQ lo hacen adecuado para hardware con recursos limitados.
- Analitica de aforo en comercios: conteo de personas a partir de detecciones de rostro en flujos de video, con los modos `multi` o `global4`/`global8` para procesar varios frames o regiones en paralelo.
- Desenfoque automatico de rostros en grabaciones: integracion en un pipeline de preprocesado de video que aplica blur sobre las cajas detectadas antes de publicar o almacenar el material, cumpliendo requisitos de privacidad.
- Verificacion de presencia en videollamadas o proctoring: deteccion de que hay un rostro visible en camara y de cuantos, como senal auxiliar en sistemas de supervision.
- Fotografia y edicion: deteccion de rostros para recorte inteligente, enfoque selectivo o etiquetado automatico en aplicaciones de edicion sobre dispositivo.
- Investigacion en deteccion facial: linea base reproducible sobre WIDER FACE (hard_ap 0.82656) para comparar variantes cuantizadas o tecnicas de compilacion en el ecosistema Mobilint.
- Sistemas de vigilancia con restricciones de computo: despliegue en camaras IP o gateways edge donde no es viable ejecutar un detector grande en GPU.

## Benchmarks y rendimiento

| Benchmark | Metrica | Valor | Conjunto | Notas |
|---|---|---|---|---|
| WIDER FACE | hard_ap | 0.82656 | val/all-3226 (3226 muestras) | Release check 1.5.1, run `20261205T091500Z-63a3e567` |
| WIDER FACE | Retencion hard_ap | 99,42 % | val/all-3226 | Respecto al modelo de referencia antes de cuantizar |

No se han publicado en la informacion disponible resultados de easy_ap ni medium_ap, ni comparativas con otros detectores.

## Requisitos de hardware

- El artefacto MXQv7 esta disenado para los aceleradores Aries-RB de Mobilint; no se documenta su ejecucion en GPU convencionales.
- VRAM/RAM estimada: no disponible; el peso del artefacto es de 15.465.396 bytes (~14,7 MiB), por lo que la huella de memoria es reducida.
- GPU recomendadas: no aplica segun la informacion disponible; el despliegue previsto es en hardware Aries-RB.
- Cabe en GPU consumer: no disponible (el formato MXQ no es estandar para CUDA).
- Opciones de despliegue: runtime `mobilint` sobre Aries-RB; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un detector de vision).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YOLO12s-face (Mobilint, MXQv7) | no disponible | no aplica | hard_ap 0.82656 en WIDER FACE val | GPL-3.0 | Hugging Face (mobilint/YOLO12s-face) |
| YOLO12s-face (yolo-face, base) | no disponible | no aplica | no disponible en esta ficha | no disponible | GitHub akanametov/yolo-face |
| Otros detectores de rostros (p. ej. RetinaFace, SCRFD) | no disponible | no aplica | no disponible en esta ficha | no disponible | no disponible |

No se dispone de datos suficientes en la informacion proporcionada para una comparativa cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- Licencia GPL-3.0: impone obligaciones de copyleft; el uso comercial en productos propietarios requiere revision legal, ya que puede obligar a liberar el codigo derivado.
- El modelo esta compilado en formato propietario MXQv7 y ligado al runtime y hardware de Mobilint (Aries-RB); no es portable a otros backends sin reconversion.
- Solo detecta rostros; no realiza reconocimiento de identidad, estimacion de edad, genero ni puntos clave faciales.
- Riesgo de falsos positivos y negativos en condiciones de oclusion, baja resolucion, angulos extremos o iluminacion adversa, comun en detectores de una sola clase; la metrica hard_ap de 0.82656 refleja el rendimiento en el subconjunto mas dificil de WIDER FACE.
- No se documentan sesgos demograficos; como todo detector facial, puede presentar disparidades por tono de piel, genero o edad no evaluadas en la informacion disponible.
- El uso de deteccion facial esta sujeto a normativa de proteccion de datos (RGPD en la UE); debe acompanarse de base legal y evaluacion de impacto.
- El numero de descargas (5) y likes (0) indica un modelo muy reciente y poco validado por la comunidad; conviene realizar pruebas propias antes de produccion.
- No hay informacion sobre el dataset de entrenamiento ni sobre posibles datos personales utilizados.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/YOLO12s-face
- Repositorio fuente yolo-face: https://github.com/akanametov/yolo-face
- Carpeta del modelo en mblt-model-arxiv: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/face_detection/YOLO12s_face
