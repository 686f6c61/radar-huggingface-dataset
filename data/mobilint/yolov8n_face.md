# mobilint/YOLOv8n_face

## Resumen

YOLOv8n_face es un modelo de deteccion de rostros derivado de YOLOv8n, publicado por Mobilint en Hugging Face y empaquetado en formato ONNX/MXQ para su despliegue en el hardware de aceleracion Aries-RB de la compania. Resuelve la tarea de deteccion de caras en imagenes (pipeline `object-detection`), ofreciendo una variante ligera y cuantizada pensada para inferencia en dispositivos de borde o aceleradores dedicados.

El modelo procede del proyecto open source yolo-face de akanametov y ha sido compilado y verificado por Mobilint mediante su toolchain propietario (release check 1.5.1). La evaluacion publicada sobre el conjunto WiderFace (3226 muestras) reporta un `hard_ap` de 0,76947, con una retencion del 98,46 % respecto al modelo de referencia. Su relevancia actual radica en que permite desplegar deteccion facial en el acelerador Aries-RB con modos de ejecucion `single`, `multi`, `global4` y `global8`, aunque su licencia GPL-3.0 condiciona el uso comercial.

No se dispone de informacion sobre arquitectura interna detallada, numero de parametros, contexto (no aplica, es un detector de imagenes) ni idiomas, ya que no es un modelo de lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv8n (detector de objetos de una etapa), compilado a MXQv7 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision para deteccion) |
| Tipos de cuantizacion | no disponible (formato MXQv7 propietario de Mobilint) |
| Idiomas soportados | no aplica (modelo de vision) |
| Licencia | GPL-3.0 |
| Formato de pesos | MXQv7 (compilado para Aries-RB); el repositorio incluye carpeta `aries-rb/` con el MXQ |

## Arquitectura y entrenamiento

El modelo se basa en YOLOv8n, la variante nano de la familia YOLOv8 de Ultralytics, adaptada a la deteccion de rostros mediante el proyecto yolo-face. Se trata de un detector de una etapa con backbone y cabeza de prediccion densa, tipico de la familia YOLO. No se ha publicado en la informacion disponible el numero de parametros, el dataset de entrenamiento ni el numero de tokens o imagenes empleadas.

La innovacion principal del artefacto publicado por Mobilint no esta en la arquitectura de red, sino en el proceso de compilacion y verificacion: el modelo se transforma a MXQv7 para ejecutarse en el acelerador Aries-RB con cuatro modos de nucleo (`single`, `multi`, `global4`, `global8`). La variante declarada es `bias-corr-ls`. El release check 1.5.1 (run `20261205T091459Z-13ecfb87`, toolchain `2ce0bc8a4676`) valida el modelo sobre WiderFace con 3226 muestras, obteniendo `hard_ap` 0,76947 y una retencion del 98,46 % frente al modelo de referencia. El binario MXQ ocupa 4.533.384 bytes (SHA-256 `ec2c0d74...5e55ab`).

## Capacidades

- Deteccion de rostros en imagenes (bounding boxes), pipeline `object-detection`.
- Ejecucion en el acelerador Aries-RB de Mobilint en modos `single`, `multi`, `global4` y `global8`.
- Inferencia de baja latencia orientada a dispositivos de borde gracias al formato MXQ compilado.
- No soporta generacion de texto, razonamiento, codigo, matematicas ni capacidades multimodales de lenguaje.
- No dispone de tool calling, function calling ni soporte de agentes.
- No dispone de capacidades multilingues (no es un modelo de lenguaje).
- No se documentan modos especiales como thinking, vision general, audio o video.

## Casos de uso

- Control de acceso biometrico en dispositivos de borde: el modelo detecta rostros en tiempo real sobre el acelerador Aries-RB, adecuado por su tamano reducido (MXQ de ~4,5 MB) y sus modos de ejecucion de baja latencia.
- Analisis de aforo y conteo de personas en camaras de vigilancia: la deteccion facial permite contar caras en escenas controladas y alimentar sistemas de gestion de espacios.
- Preprocesado para pipelines de reconocimiento facial: YOLOv8n_face actua como etapa de deteccion que recorta y alinea rostros antes de pasarlos a un modelo de embeddings o verificacion.
- Anonimizacion automatica de rostros en imagenes y video: deteccion de caras para aplicar desenfoque o pixelado en contenidos publicados, cumpliendo requisitos de privacidad.
- Sistemas de asistencia en automocion o retail: deteccion de atencion o presencia de personas en entornos embebidos donde no cabe un modelo grande.
- Filtrado de imagenes en pipelines de moderacion o catalogacion: identificar rapidamente si una imagen contiene rostros antes de aplicar politicas especificas.
- Prototipado e investigacion en vision por computador: al estar bajo GPL-3.0 y disponible en Hugging Face, sirve como punto de partida reproducible para experimentos de deteccion facial.

## Benchmarks y rendimiento

| Benchmark | Metrica | Valor | Protocolo |
|---|---|---|---|
| WiderFace (val, 3226 muestras) | hard_ap | 0,76947 | widerface/widerface-hard-ap@1 |
| WiderFace | Retencion frente a referencia | 98,46 % | release check 1.5.1 |

No se han publicado resultados adicionales (easy/medium AP, latencia, throughput) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El modelo se ejecuta en el acelerador Aries-RB de Mobilint, no en GPU convencional; el MXQ ocupa ~4,5 MB, por lo que el consumo de memoria es muy bajo.
- GPU recomendadas: no aplica para el artefacto MXQ; para ejecutar el modelo YOLOv8n original en GPU se requiere una GPU de gama baja (cualquier GPU consumer moderna es suficiente para un YOLOv8n).
- Cabe en consumer GPU: si se usa la version ONNX/YOLOv8n original, si; el MXQ esta pensado para Aries-RB.
- Opciones de despliegue: runtime de Mobilint para Aries-RB (libreria `mobilint`); para la variante ONNX/YOLOv8n original, ONNX Runtime, Ultralytics o TensorRT.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YOLOv8n_face (Mobilint) | no disponible | no aplica | hard_ap 0,76947 en WiderFace | GPL-3.0 | Hugging Face, MXQ para Aries-RB |
| YOLOv8n (Ultralytics, deteccion general) | ~3,2 M (referencia publica de YOLOv8n) | no aplica | no disponible en esta ficha | AGPL-3.0 / comercial | Ultralytics, ONNX, PyTorch |
| yolo-face (akanametov, origen) | no disponible | no aplica | no disponible en esta ficha | segun repositorio origen | GitHub |

Los datos de YOLOv8n y yolo-face se incluyen solo como referencia contextual; no se dispone de una comparativa oficial en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia GPL-3.0: impone obligaciones de copyleft; el uso comercial en productos propietarios requiere revision legal o una licencia alternativa del autor.
- Modelo especializado en deteccion de rostros: no sirve para deteccion generica de objetos ni para tareas de lenguaje.
- Rendimiento reportado unicamente en `hard_ap` sobre WiderFace; no hay datos de easy/medium AP, falsos positivos ni robustez ante oclusion, angulos extremos o baja iluminacion.
- El artefacto publicado esta compilado para el acelerador Aries-RB (MXQv7); no es directamente ejecutable en GPU convencional sin recompilar o usar la version ONNX/YOLOv8n original.
- No se documentan sesgos demograficos, pero los detectores faciales entrenados en WiderFace suelen presentar sesgos de genero, edad y tono de piel; conviene evaluarlos en el dominio objetivo antes de produccion.
- Riesgo de alucinacion no aplica (no es un modelo generativo), pero si de detecciones espurias en escenas con rostros parciales o dibujos.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica una adopcion muy limitada y poca validacion comunitaria.
- No se especifica el dataset de entrenamiento ni el proceso de cuantizacion, lo que dificulta reproducir el resultado.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/YOLOv8n_face
- Repositorio origen yolo-face: https://github.com/akanametov/yolo-face
- Archivo de modelos Mobilint (arxiv): https://github.com/mobilint/mblt-model-arxiv/tree/main/models/face_detection/YOLOv8n_face
