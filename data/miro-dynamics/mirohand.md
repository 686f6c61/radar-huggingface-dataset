# miro-dynamics/MiroHand

## Resumen

MiroHand 1.0 es un modelo multimodal desarrollado por Miro Dynamics (en colaboración con la Universidad de Hong Kong y ETH Zurich) para la reconstrucción de manos en vídeo egocéntrico, es decir, captura en primera persona. A partir de fotogramas RGB, con calibración de cámara opcional y mapas de profundidad alineados cuando están disponibles, el modelo predice mallas MANO y 21 articulaciones por mano en el espacio de cámara. El problema que resuelve es la captura precisa de la pose de las manos del propio usuario en escenarios de realidad aumentada, teleoperación e interacción humano-ordenador, donde los métodos tradicionales suelen fallar por oclusiones, movimiento rápido y perspectiva extrema.

El modelo se construye sobre el backbone Wan2.2 y se distribuye en formato ONNX, con un encoder y un decoder separados más ficheros de datos externos. Según la model card, el repositorio ocupa 1,6 GB y no incluye pesos en safetensors ni versiones cuantizadas GGUF. La licencia es PolyForm Small Business 1.0.0, lo que restringe el uso comercial a pequeñas empresas y exige revisar los términos antes de integrarlo en producción.

Es relevante ahora porque la reconstrucción de manos en primera persona es un componente crítico para gafas inteligentes, cascos de realidad mixta y robots teleoperados, y MiroHand plantea una arquitectura unificada que acepta entradas multimodales opcionales (calibración y profundidad) sin necesidad de pipelines separados. La versión publicada corresponde a MiroHand 1.0; el autor anuncia próximamente una variante con estimación de pose de cámara integrada y salidas SOMA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Basada en Wan2.2 (encoder y decoder ONNX separados) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo pesos ONNX flotantes) |
| Idiomas soportados | no disponible (modelo de visión, no lingüístico) |
| Licencia | PolyForm Small Business License 1.0.0 |
| Formato de pesos | ONNX (encoder, decoder y datos externos) |

## Arquitectura y entrenamiento

La model card indica que MiroHand 1.0 emplea un backbone Wan2.2 y se distribuye como un encoder ONNX y un decoder ONNX (denominado "heads") junto con ficheros de datos externos. El encoder incorpora un tensor de condicionamiento Wan fijo, según la documentación de inferencia. La entrada es vídeo egocéntrico en RGB, con calibración de cámara opcional y profundidad alineada cuando esté disponible; la salida son mallas MANO y 21 articulaciones por mano en espacio de cámara.

No se especifican en la información proporcionada el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. Tampoco se detalla si la arquitectura es transformer puro, híbrida o MoE. El autor menciona un post-procesado opcional de secuencia que utiliza un prior de pose MANO emparejado (`joint_mix40.pt`), y que los assets MANO izquierdo y derecho deben obtenerse por separado desde el sitio oficial de MANO.

## Capacidades

- Reconstrucción de manos en vídeo egocéntrico: predice mallas MANO y 21 articulaciones por mano en el espacio de cámara.
- Entrada multimodal opcional: acepta RGB, calibración de cámara y mapas de profundidad alineados cuando están disponibles.
- Salida estructurada: mallas MANO y articulaciones, aptas para animación, retargeting y análisis biomecánico.
- Post-procesado de secuencia opcional mediante un prior de pose MANO emparejado.
- No se documentan capacidades de generación de texto, código, matemáticas, tool calling, agentes ni multilingüismo; es un modelo de visión 3D, no un modelo de lenguaje.
- El autor anuncia una futura variante con estimación de pose de cámara integrada y salidas SOMA, aún no publicada.

## Casos de uso

- Realidad aumentada y mixta en gafas inteligentes: el modelo reconstruye las manos del usuario desde la cámara frontal del dispositivo, permitiendo interacción gestual sin mandos y con oclusión realista de objetos virtuales.
- Teleoperación de robots: a partir del vídeo de una cámara montada en la cabeza del operador, MiroHand extrae la pose de las manos para mapearla a un efector final robótico, aprovechando la entrada opcional de profundidad para mejorar la estimación métrica.
- Captura de movimiento para animación: reconstrucción de manos en primera persona para animación de avatares en VR, con salida MANO directamente compatible con motores de renderizado y pipelines de rigging.
- Análisis ergonómico y biomecánico: registro de la pose de las manos durante tareas manuales (montaje, cirugía, artesanía) para estudios de movimiento, usando las 21 articulaciones por mano como señal cuantitativa.
- Interacción humano-ordenador sin contacto: control de interfaces en entornos donde no se puede usar teclado o ratón, como quirófanos o líneas de producción, con la cámara egocéntrica como único sensor.
- Investigación en visión por computador: modelo de referencia para benchmarking de reconstrucción de manos egocéntrica, con encoder y decoder ONNX que facilitan la integración en frameworks de inferencia existentes.
- Docencia y prototipado en robótica: despliegue de demos de reconstrucción de manos en laboratorios con GPUs de consumo, dado el tamaño del repositorio (1,6 GB) y el formato ONNX.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el repositorio pesa 1,6 GB, lo que sugiere que los pesos en FP32/FP16 caben en GPUs de consumo, pero no se confirma el consumo real en ejecución.
- GPU recomendadas: no disponible. Al ser un backbone Wan2.2 con encoder y decoder separados, es probable que requiera una GPU con soporte ONNX Runtime (CUDA o TensorRT), pero no se especifican modelos concretos.
- ¿Cabe en GPU de consumo? No confirmado; el tamaño del repo (1,6 GB) es compatible con GPUs de 8-12 GB, pero la memoria de activaciones y el procesamiento de vídeo pueden elevarla.
- Opciones de despliegue: ONNX Runtime (formato nativo), con posibilidad de exportar a TensorRT; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de visión).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Entrada | Salida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiroHand 1.0 | Reconstrucción de manos egocéntrica (Wan2.2, ONNX) | RGB + calibración + profundidad opcional | Mallas MANO + 21 joints | PolyForm Small Business 1.0.0 | Pesos ONNX publicados |
| MiroHand con pose de cámara | Reconstrucción de manos + extrínsecos | Igual que 1.0 | Mallas MANO + pose de cámara | No anunciada | "Coming Soon" |
| Alternativas de reconstrucción de manos | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone en la información proporcionada de datos de benchmarks ni de especificaciones de modelos comparables de la misma categoría, por lo que no es posible establecer una comparación cuantitativa.

## Limitaciones y advertencias

- Licencia PolyForm Small Business 1.0.0: restringe el uso comercial a pequeñas empresas; es necesario revisar el texto completo antes de cualquier despliegue en producción.
- Componentes de terceros: los assets MANO se distribuyen por separado bajo su propia licencia (mano.is.tue.mpg.de) y deben obtenerse y respetarse de forma independiente.
- Modelo especializado en manos: no es un modelo de lenguaje ni un modelo generalista; no genera texto, código ni respuestas conversacionales.
- Dependencia de calibración y profundidad: la precisión métrica puede degradarse sin calibración de cámara o sin mapas de profundidad alineados.
- Riesgo de fallo en oclusiones severas, movimiento rápido o iluminación extrema, propios de la captura egocéntrica; no se documentan métricas de robustez.
- Sesgos: no se documentan sesgos conocidos, pero al ser un modelo de visión entrenado con un dataset no especificado, puede presentar sesgos demográficos o de entorno no cuantificados.
- Riesgo de alucinación geométrica: como todo modelo generativo/discriminativo de pose, puede producir mallas plausibles pero incorrectas en fotogramas ambiguos.
- Idiomas: no aplica; el modelo no procesa texto.
- Estado del proyecto: la variante con estimación de pose de cámara y las salidas SOMA están anunciadas pero no publicadas; la versión 1.0 es la única disponible.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema de usuarios aún muy reducido, lo que limita el soporte comunitario.

## Enlaces

- Hugging Face: https://huggingface.co/miro-dynamics/MiroHand
- Página de proyecto y demos: https://mirod.ai/en/blog/mirohand-1-0
- Código de inferencia: https://github.com/miro-dynamics/mirohand
- Pesos (carpeta weights): https://huggingface.co/miro-dynamics/MiroHand/tree/main/weights
- Encoder 1.0: https://huggingface.co/miro-dynamics/MiroHand/blob/main/weights/mirohand-1.0-encoder.onnx
- Decoder 1.0: https://huggingface.co/miro-dynamics/MiroHand/blob/main/weights/mirohand-1.0-heads.onnx
- Encoder anterior: https://huggingface.co/miro-dynamics/MiroHand/blob/main/weights/mirohand-1.0-previous-encoder.onnx
- Decoder anterior: https://huggingface.co/miro-dynamics/MiroHand/blob/main/weights/mirohand-1.0-previous-heads.onnx
- Prior de pose MANO: https://huggingface.co/miro-dynamics/MiroHand/blob/main/weights/joint_mix40.pt
- Descarga de assets MANO: https://mano.is.tue.mpg.de/download.php
- Licencia: https://huggingface.co/miro-dynamics/MiroHand/blob/main/LICENSE
