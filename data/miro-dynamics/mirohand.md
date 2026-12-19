# miro-dynamics/MiroHand

## Resumen

MiroHand 1.0 es un modelo multimodal de reconstruccion de manos en primera persona (egocentric hand reconstruction) desarrollado por Miro Dynamics en colaboracion con la Universidad de Hong Kong y ETH Zurich. A partir de video egocentrico en RGB, con calibracion de camara opcional y profundidad alineada cuando esta disponible, el modelo predice mallas MANO y 21 articulaciones (joints) por mano, lo que lo convierte en una herramienta para reconstruccion 3D de manos en escenarios de vision vestible (wearables, gafas inteligentes, cascos de realidad mixta).

El modelo se distribuye en formato ONNX con un backbone Wan2.2 y un diseno encoder-decoder: un encoder que procesa la entrada visual y un decoder (heads) que produce las salidas de reconstruccion. El repositorio ocupa 1,6 GB e incluye pesos separados para encoder, decoder y un prior de pose MANO emparejado para post-procesado opcional de secuencias. Su relevancia actual radica en que aborda una tarea tradicionalmente resuelta con pipelines especializados y multiples etapas, unificandola en un unico modelo multimodal con inferencia en espacio de camara.

La licencia es propia (MiroHand Model and Code License 1.0), con contacto explicito para licenciamiento comercial, lo que condiciona su uso en produccion. El modelo se publico en diciembre de 2026 y cuenta con 6 likes y 0 descargas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone Wan2.2 con diseno encoder-decoder (encoder visual + decoder/heads) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos distribuidos en ONNX) |
| Idiomas soportados | no disponible (modelo de vision, no linguistico) |
| Licencia | mirohand-model-and-code-1.0 (MiroHand Model and Code License 1.0) |
| Formato de pesos | ONNX (encoder y decoder separados, con external data files) |

## Arquitectura y entrenamiento

MiroHand 1.0 emplea un backbone Wan2.2 dentro de una arquitectura encoder-decoder. El encoder procesa la entrada RGB egocentrica (con calibracion de camara opcional y profundidad alineada cuando esta disponible) y contiene un tensor de condicionamiento fijo de Wan. El decoder (heads) transforma esas representaciones en mallas MANO y 21 joints por mano en espacio de camara. El modelo tambien ofrece un prior de pose MANO emparejado (`joint_mix40.pt`) para post-procesado opcional de secuencias, y la model card anuncia una variante con estimacion de pose de camara integrada (extrinsics) como "coming soon".

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF/DPO o ajuste por preferencias. Tampoco se detallan innovaciones tecnicas concretas mas alla del propio diseno unificado multimodal y el uso del backbone Wan2.2. La model card menciona tambien una futura capacidad de reconstruccion SOMA directamente desde video egocentrico.

## Capacidades

- Reconstruccion de manos del usuario (wearer) a partir de video egocentrico en RGB.
- Prediccion de mallas MANO y 21 articulaciones por mano.
- Inferencia en espacio de camara (camera-space hand reconstruction).
- Acepta calibracion de camara opcional y profundidad alineada cuando esta disponible.
- Post-procesado opcional de secuencias mediante un prior de pose MANO emparejado.
- Variante planificada con estimacion integrada de pose de camara (extrinsics), marcada como "coming soon".
- Capacidad planificada de reconstruccion SOMA (coming soon).
- No es un modelo linguistico: no soporta generacion de texto, tool calling ni agentes.

## Casos de uso

- Reconstruccion 3D de manos en gafas inteligentes y cascos de realidad mixta: el modelo procesa el video egocentrico de la camara frontal del dispositivo y devuelve mallas MANO y 21 joints por mano, habilitando interaccion gestual sin sensores adicionales.
- Captura de movimiento (mocap) de manos para animacion y videojuegos: a partir de grabaciones en primera persona se obtienen poses de mano en espacio de camara que pueden retargetearse a rigs de personajes.
- Teleoperacion de robots y avatares: las poses de mano reconstruidas pueden mapearse a manos roboticas o avatares en tiempo real, usando la calibracion de camara opcional para alinear el espacio de camara con el del efector.
- Analisis de comportamiento y ergonomia: el modelo permite cuantificar la actividad manual en tareas de montaje, cocina o cirugia registradas con camaras corporales, extrayendo trayectorias de joints a lo largo de secuencias.
- Realidad aumentada con oclusion de manos: al reconstruir la geometria 3D de las manos del usuario, se puede renderizar oclusion correcta de objetos virtuales respecto a las manos reales.
- Anotacion automatica de datasets de vision: el modelo puede pre-etiquetar mallas y joints en video egocentrico para acelerar la creacion de conjuntos de datos de entrenamiento o validacion.
- Rehabilitacion y seguimiento clinico: el registro de la pose de mano a lo largo del tiempo permite medir rangos de movimiento y adherencia a ejercicios en entornos domesticos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio pesa 1,6 GB en pesos ONNX, lo que sugiere que la inferencia cabe en GPUs de consumo, pero no se especifica el pico de memoria ni el coste del backbone Wan2.2.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada; el tamano del repo (1,6 GB) es compatible con GPUs consumer, pero no hay datos oficiales.
- Opciones de despliegue: inferencia via ONNX Runtime, segun la libreria declarada (`onnx`) y el codigo de inferencia en el repositorio de GitHub. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de vision).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones detalladas de MiroHand 1.0 (parametros, contexto, benchmarks) que permitan una comparativa cuantitativa rigurosa con alternativas de reconstruccion de manos egocentrica. La informacion disponible no incluye modelos comparables con metricas verificables.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiroHand 1.0 | no disponible | no disponible | no disponible | MiroHand Model and Code License 1.0 | ONNX en Hugging Face |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; no se documentan sesgos de dominio, demograficos ni de condiciones de iluminacion.
- Riesgo de alucinacion: no aplica en el sentido linguistico, pero si existe riesgo de reconstrucciones erroneas de la pose cuando la mano esta ocluida, fuera de cuadro o en condiciones de baja visibilidad; no se cuantifica.
- Limitaciones de contexto o idioma: no aplica (modelo de vision). No se especifica el rango de condiciones de captura (iluminacion, distancia, oclusion) bajo el que el modelo es fiable.
- Restricciones de licencia: la licencia MiroHand Model and Code License 1.0 es propia y el uso comercial requiere contacto con contact@mirod.ai; los componentes de terceros conservan sus licencias (incluido MANO, que debe descargarse por separado desde mano.is.tue.mpg.de y tiene su propia licencia).
- Caveats para produccion: la variante con estimacion de pose de camara y la reconstruccion SOMA estan marcadas como "coming soon" y no estan disponibles; el modelo requiere descargar assets externos de Wan y los assets MANO; no se publican benchmarks ni requisitos de hardware, lo que dificulta validar su idoneidad en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/miro-dynamics/MiroHand
- Pagina del proyecto y demos: https://mirod.ai/en/blog/mirohand-1-0
- Codigo de inferencia: https://github.com/miro-dynamics/mirohand
- Pesos del modelo: https://huggingface.co/miro-dynamics/MiroHand/tree/main/weights
- Encoder: https://huggingface.co/miro-dynamics/MiroHand/blob/main/weights/mirohand-1.0-encoder.onnx
- Decoder: https://huggingface.co/miro-dynamics/MiroHand/blob/main/weights/mirohand-1.0-heads.onnx
- Encoder anterior: https://huggingface.co/miro-dynamics/MiroHand/blob/main/weights/mirohand-1.0-previous-encoder.onnx
- Decoder anterior: https://huggingface.co/miro-dynamics/MiroHand/blob/main/weights/mirohand-1.0-previous-heads.onnx
- Prior de pose MANO: https://huggingface.co/miro-dynamics/MiroHand/blob/main/weights/joint_mix40.pt
- Licencia: https://huggingface.co/miro-dynamics/MiroHand/blob/main/LICENSE
- Descarga de MANO: https://mano.is.tue.mpg.de/download.php
