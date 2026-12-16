# mobilint/YOLOv7s-face

## Resumen

YOLOv7s-face es un modelo de deteccion de rostros basado en la arquitectura YOLOv7 en su variante "s" (small), publicado por mobilint en Hugging Face como un artefacto compilado para su ecosistema de aceleradores ARIES-RB. El modelo deriva del proyecto de codigo abierto yolov7-face de derronqi y se distribuye en formato MXQv7, un formato propietario de mobilint, acompanado de metadatos de compilacion y evaluacion. La model card indica explicitamente que la relacion con el modelo base es "quantized".

El artefacto incluye un unico fichero MXQ de 8.545.663 bytes (aproximadamente 8,5 MB) con SHA-256 verificado, y declara soporte para cuatro modos de ejecucion en el core de mobilint: `single`, `multi`, `global4` y `global8`. La evaluacion publicada se realizo sobre el conjunto WIDER FACE (3226 muestras, split val) obteniendo un hard_ap de 0,84526 con una retencion del 99,67 % respecto al modelo de referencia.

Su relevancia es acotada: no es un modelo de proposito general ni un LLM, sino un componente de vision por computador empaquetado para inferencia en hardware especifico. Resulta util para desarrolladores que integren deteccion facial dentro del stack de mobilint, o como referencia de cuantizacion de un detector YOLOv7-face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv7 (variante small) para deteccion de objetos, derivada de yolov7-face |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | cuantizado (variante `c0923-asym-gptaq`); no se detallan niveles de bits |
| Idiomas soportados | no aplica (modelo de vision, sin capacidades linguisticas) |
| Licencia | GPL-3.0 |
| Formato de pesos | MXQv7 (formato propietario de mobilint); el tag `onnx` aparece en metadatos |
| Tamano del artefacto | 8.545.663 bytes (~8,5 MB) |
| SHA-256 | `1d4a977e40642402e81f6e60717be245fc1679293af34e3df7c2d75afe73ce9f` |
| Modos de core soportados | `single`, `multi`, `global4`, `global8` |

## Arquitectura y entrenamiento

La arquitectura corresponde a YOLOv7 en variante small, un detector de un solo estadio con backbone CSP y cabezas de deteccion ancladas, adaptado especificamente para deteccion de rostros mediante el proyecto yolov7-face de derronqi. No se dispone de informacion sobre el numero exacto de parametros, la composicion del dataset de entrenamiento ni el numero de tokens o imagenes utilizadas, ya que la model card solo documenta el proceso de compilacion y evaluacion por parte de mobilint.

El artefacto distribuido es el resultado de un pipeline de cuantizacion y compilacion de mobilint (variante `c0923-asym-gptaq`, toolchain `2ce0bc8a4676`, release check 1.5.1, run `20261205T101831Z-1a27ea5b`). La cuantizacion asimetrica por tensor es coherente con la nomenclatura `asym`, aunque no se especifican los bits por peso. El modelo declara cuatro modos de ejecucion en el core ARIES-RB, lo que sugiere distintos esquemas de paralelismo o agrupacion de inferencia (single, multi, global4, global8) adaptados a la configuracion del acelerador.

## Capacidades

- Deteccion de rostros en imagenes, con salida de cajas delimitadoras y puntuaciones de confianza segun el pipeline `object-detection`.
- Optimizado para casos de caras pequenas o en condiciones dificiles, segun el protocolo de evaluacion WIDER FACE hard.
- Ejecucion en hardware ARIES-RB de mobilint en cuatro modos de core (`single`, `multi`, `global4`, `global8`).
- No soporta generacion de texto, razonamiento, codigo, matematicas, tool calling, agentes ni capacidades multilingues.
- No dispone de modo de razonamiento ni etiquetas think.
- No se documentan capacidades de vision mas alla de la deteccion facial (sin reconocimiento, embeddings ni atributos faciales).

## Casos de uso

- Control de acceso y verificacion de presencia: el modelo detecta rostros en fotogramas de camara para activar flujos de autenticacion o registro de asistencia, aprovechando su tamano reducido (~8,5 MB) para despliegue en dispositivos edge con acelerador ARIES-RB.
- Analisis de aforo y conteo de personas: al detectar multiples rostros por imagen en modo `multi`, permite estimar ocupacion en espacios controlados sin necesidad de modelos de mayor coste computacional.
- Preprocesado para pipelines de reconocimiento facial: actua como etapa de deteccion que recorta y alinea regiones faciales antes de pasarlas a un modelo de identificacion o verificacion.
- Moderacion de contenido en plataformas: deteccion automatica de rostros para anonimizacion o difuminado previo a la publicacion de imagenes y videos.
- Fotografia y edicion automatica: localizacion de caras para enfoque selectivo, recorte inteligente o aplicacion de filtros y retoques por region facial.
- Seguridad y videovigilancia: deteccion en tiempo real de presencia humana en escenas con caras pequenas o parcialmente ocluidas, donde el modelo reporta un hard_ap de 0,845 en WIDER FACE.
- Validacion de calidad en produccion de hardware mobilint: uso del artefacto como referencia de release check para verificar que la toolchain de compilacion y cuantizacion mantiene la precision esperada.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible corresponden a la evaluacion de release check sobre WIDER FACE:

| Benchmark | Metrica | Valor | Conjunto | Muestras |
|---|---|---|---|---|
| WIDER FACE | hard_ap | 0,84526 | val/all-3226 | 3226 |
| WIDER FACE | Retencion hard_ap | 99,67 % | val/all-3226 | 3226 |

No se han publicado resultados adicionales (easy, medium, ni comparativas con otros detectores) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. El artefacto MXQ ocupa ~8,5 MB, lo que sugiere requisitos de memoria muy bajos, pero no se documenta el consumo en ejecucion.
- GPU recomendadas: el modelo esta compilado para el core ARIES-RB de mobilint; no se indica compatibilidad con GPUs convencionales (NVIDIA, AMD) en la informacion disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: runtime de mobilint con soporte para MXQv7 y los modos `single`, `multi`, `global4` y `global8`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a un detector de vision.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| mobilint/YOLOv7s-face | Detector facial YOLOv7-small cuantizado (MXQv7) | no disponible | no aplica | hard_ap 0,845 en WIDER FACE val | GPL-3.0 | Hugging Face (mobilint) |
| derronqi/yolov7-face | Detector facial YOLOv7 (modelo base) | no disponible | no aplica | no disponible en la informacion | no disponible | GitHub |
| Otros detectores faciales (RetinaFace, SCRFD) | Detectores faciales | no disponible | no aplica | no disponible en la informacion | no disponible | no disponible |

La comparativa se limita al modelo base declarado (yolov7-face de derronqi) y a categorias genericas, ya que la informacion proporcionada no incluye datos de rendimiento de alternativas.

## Limitaciones y advertencias

- Licencia GPL-3.0: cualquier uso comercial o distribucion derivada debe cumplir las obligaciones copyleft de la GPL, lo que puede ser restrictivo para productos propietarios.
- El modelo esta empaquetado en formato MXQv7 propietario y compilado para el core ARIES-RB; no es directamente ejecutable en runtimes estandar como ONNX Runtime o TensorFlow, pese al tag `onnx` en metadatos.
- No se documentan sesgos del modelo; al ser un detector facial entrenado sobre WIDER FACE, es previsible un rendimiento desigual segun iluminacion, oclusion, pose y diversidad demografica, pero no hay datos publicados al respecto.
- Riesgo de falsos positivos y falsos negativos en escenas con caras muy pequenas, parcialmente ocluidas o con condiciones de iluminacion adversas; el unico dato disponible es el hard_ap de 0,845.
- No se especifican los parametros exactos, el dataset de entrenamiento ni el esquema de cuantizacion en bits, lo que dificulta reproducir o auditar el modelo.
- El modelo solo detecta rostros; no realiza reconocimiento de identidad, estimacion de edad, genero ni puntos clave faciales.
- La fecha de creacion y actualizacion del repositorio (2026) y el bajo numero de descargas (3) indican un artefacto reciente y poco validado por la comunidad.
- No hay garantia de compatibilidad con versiones futuras del runtime de mobilint ni de la toolchain de compilacion.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/YOLOv7s-face
- Repositorio del modelo base (yolov7-face): https://github.com/derronqi/yolov7-face
- Archivo de modelos de mobilint (carpeta del modelo): https://github.com/mobilint/mblt-model-arxiv/tree/main/models/face_detection/YOLOv7s_face
- Repositorio mblt-model-arxiv: https://github.com/mobilint/mblt-model-arxiv
