# Advantech-EIOT/AMD_centerface_640x384_FP32

## Resumen
`AMD_centerface_640x384_FP32` es un modelo ONNX en precisión FP32 del detector de rostros CenterFace, distribuido por Advantech-EIOT para su línea AMD VisionAI. No es un modelo entrenado por Advantech: se deriva del `centerface.onnx` oficial del repositorio Star-Clouds/CenterFace, con el grafo adaptado a una entrada fija de 640x384, batch 1 y opset 17. CenterFace es un detector anchor-free que localiza rostros y estima cinco puntos faciales (ojos, nariz y comisuras de la boca) a partir de mapas de calor y offsets.

Su relevancia práctica es acotada pero clara: ofrece un detector de rostros ligero, con pesos sin cuantizar y una interfaz de tensores estable, listo para ejecutarse en CPU o iGPU de plataformas AMD Ryzen AI (etiqueta P100 del autor). Al ser un artefacto de despliegue y no un modelo generativo, no dispone de contexto, tokenizador ni capacidades de lenguaje; su valor está en la integración en pipelines de visión por computador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CenterFace, detector de rostros anchor-free con 5 puntos faciales (mapa de calor de centros, regresión de caja y offsets) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada fija de imagen) |
| Tipos de cuantizacion | FP32 únicamente en este repositorio; no se aplicó cuantización |
| Idiomas soportados | no aplica (modelo de visión) |
| Licencia | MIT (Copyright (c) 2019 StarClouds); el dataset WIDER FACE tiene licencia no comercial |
| Formato de pesos | ONNX, opset 17, batch 1, entrada fija `[1, 3, 384, 640]` |
| Entrada | Tensor `input.1`, F32, `[1, 3, 384, 640]`, NCHW, RGB, rango 0-255 sin normalizar |
| Salidas | `537` `[1,1,96,160]` mapa de calor; `538` `[1,2,96,160]` log alto/ancho; `539` `[1,2,96,160]` offset y/x; `540` `[1,10,96,160]` 5 landmarks |
| Post-procesado incluido | No (decodificación de cajas y NMS deben implementarse aparte) |
| Dataset de entrenamiento | WIDER FACE (CUHK-CSE/wider_face) |
| Tamaño del repositorio | 0.0 GB según Hugging Face |

## Arquitectura y entrenamiento
CenterFace es un detector de rostros anchor-free que predice, sobre una rejilla de stride 4 (96x160 para una entrada de 384x640), un mapa de calor de centros de rostro, la altura y anchura de la caja en escala logarítmica, un offset de centro en y/x y diez valores correspondientes a cinco landmarks faciales. El modelo original se describe en el paper arXiv:1911.03599 y se entrenó sobre el dataset WIDER FACE.

Advantech no entrenó ni reentrenó el modelo: los pesos son los del `centerface.onnx` oficial (SHA-256 `77e394b51108381b4c4f7b4baf1c64ca9f4aba73e5e803b2636419578913b5fe`) y no se aplicó cuantización. Las modificaciones son de grafo: fijar la entrada a `[1, 3, 384, 640]`, eliminar los pesos declarados como entradas del grafo y los inicializadores no usados, convertir el opset de 9 a 17, plegar BatchNorm en Conv mediante `onnxslim` y añadir el nombre de clase como metadato (`names`). El autor indica que las salidas coinciden con el grafo oficial para el mismo tamaño de entrada, pero no reclama una reevaluación de precisión tras la conversión.

## Capacidades
- Detección de rostros en imágenes RGB con entrada fija de 640x384 píxeles.
- Estimación de cinco landmarks faciales por rostro (ojos, nariz y comisuras de la boca).
- Detección anchor-free, sin generación de anchors ni decodificación de cajas incluida en el grafo.
- Salida en forma de mapas de calor y regresiones a stride 4, apta para post-procesado propio (umbralización, decodificación de cajas y NMS).
- Ejecución en CPU e iGPU de plataformas AMD Ryzen AI (etiqueta P100 del autor).
- No dispone de generación de texto, razonamiento, código, tool calling, agentes, capacidades multilingües ni modo de razonamiento.

## Casos de uso
- Control de acceso y presencia en kioscos: el modelo detecta rostros y sus cinco puntos faciales en una resolución fija de 640x384, suficiente para decidir si hay una cara frente a la cámara y alinear el recorte antes de un paso de reconocimiento.
- Preprocesado para reconocimiento facial: los landmarks permiten aplicar una transformación de alineación (similar a la de ArcFace) antes de pasar el recorte a un modelo de identificación, reduciendo la variabilidad de pose.
- Recuento y análisis de aforo en interiores: al ser un detector ligeramente anclado y sin cuantizar, puede ejecutarse en CPU o iGPU de un equipo Ryzen AI para contar personas en una escena controlada y registrar métricas de ocupación.
- Anonimización de vídeo: detección de rostros por fotograma para aplicar desenfoque o pixelado antes de almacenar o publicar material audiovisual, con la ventaja de que el modelo es pequeño y no requiere GPU dedicada.
- Automatización de flujos con cámara en entornos industriales o de laboratorio: verificación de que un operario está presente en el puesto o comprobación de que la cara está orientada hacia la cámara antes de iniciar una tarea.
- Filtrado previo en pipelines de visión: usar el detector como etapa de criba para descartar fotogramas sin rostros y ahorrar cómputo a modelos más pesados de análisis facial o emoción.
- Integración en aplicaciones embebidas AMD: al estar en ONNX opset 17 con batch 1 y entrada fija, encaja en despliegues con ONNX Runtime sobre Ryzen AI sin necesidad de conversiones adicionales.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. El autor no reclama reevaluación de precisión tras la conversión de opset y plegado de BatchNorm; únicamente afirma que las salidas coinciden con el grafo oficial para el mismo tamaño de entrada.

## Requisitos de hardware
- VRAM estimada: no disponible en la información proporcionada; al ser un detector ligero en FP32 y ejecutarse en CPU/iGPU, el consumo de memoria es reducido, pero no se publica una cifra.
- GPU recomendadas: el autor etiqueta el artefacto para AMD Ryzen AI (P100, CPU/iGPU). No se indican modelos de GPU discretas concretas.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con soporte de ONNX Runtime, aunque no se especifican modelos ni cifras.
- Opciones de despliegue: ONNX Runtime (CPU o iGPU AMD), integración en aplicaciones C++/Python con el runtime de ONNX; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
No se han proporcionado datos de rendimiento ni comparativas con otros detectores de rostros (por ejemplo, RetinaFace, SCRFD o YuNet), por lo que no es posible establecer una comparación cuantitativa. A nivel de características, CenterFace se distingue por ser anchor-free, predecir cinco landmarks y distribuirse aquí como ONNX FP32 con entrada fija para Ryzen AI.

| Modelo | Tipo | Landmarks | Formato | Licencia | Datos de rendimiento |
|---|---|---|---|---|---|
| CenterFace (este repo) | Anchor-free, detector de rostros | 5 | ONNX FP32, 640x384 | MIT (dataset WIDER FACE no comercial) | no disponible |
| RetinaFace | Anchor-based, detector de rostros | 5 | no disponible | no disponible | no disponible |
| SCRFD | Anchor-free, detector de rostros | 5 | no disponible | no disponible | no disponible |
| YuNet | Detector de rostros ligero | 5 | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- El modelo no incluye decodificación de cajas ni NMS: el integrador debe implementar el post-procesado (umbralización del mapa de calor, decodificación de alto/ancho y offsets, y supresión de no máximos).
- La entrada está fijada a 640x384 en RGB sin normalizar (0-255); cualquier imagen debe redimensionarse y adaptarse a ese formato, lo que puede degradar la detección de rostros muy pequeños o muy grandes.
- No se ha reevaluado la precisión tras la conversión de opset y el plegado de BatchNorm; el autor solo garantiza equivalencia de salidas frente al grafo oficial.
- El modelo se entrenó sobre WIDER FACE, cuyo dataset tiene licencia no comercial; aunque el código y los pesos de CenterFace son MIT, conviene revisar el uso comercial a la luz de las condiciones del dataset.
- Riesgo de falsos positivos y de detección deficiente en condiciones de baja iluminación, oclusiones, poses extremas o rostros de perfil, habitual en detectores entrenados con WIDER FACE.
- Sesgos demográficos no evaluados en la información disponible; no hay datos sobre paridad entre géneros, edades o tonos de piel.
- No es un modelo de lenguaje: no procesa texto, no tiene ventana de contexto y no ofrece capacidades de razonamiento, tool calling ni agentes.
- El repositorio figura con 0 descargas y 0 likes, y un tamaño de 0.0 GB, lo que sugiere un artefacto poco validado por la comunidad.

## Enlaces
- Hugging Face: https://huggingface.co/Advantech-EIOT/AMD_centerface_640x384_FP32
- Repositorio CenterFace: https://github.com/Star-Clouds/CenterFace
- Paper CenterFace: https://arxiv.org/abs/1911.03599
- Modelo original `centerface.onnx`: https://github.com/Star-Clouds/CenterFace/raw/master/models/onnx/centerface.onnx
- Licencia CenterFace: https://github.com/Star-Clouds/CenterFace/blob/master/LICENSE
- Dataset WIDER FACE: https://huggingface.co/datasets/CUHK-CSE/wider_face
