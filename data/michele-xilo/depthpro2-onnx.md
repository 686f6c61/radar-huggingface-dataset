# michele-xilo/depthpro2-onnx

## Resumen

Depth Pro 2 es un modelo de estimacion de profundidad monocular metrica desarrollado por Apple Machine Learning Research, presentado en el articulo "Depth Pro 2: Sharp and Temporally Consistent Metric Monocular Depth" (Hu et al., arXiv:2611.26603). El repositorio aqui descrito, `michele-xilo/depthpro2-onnx`, no contiene los pesos originales de Apple, sino derivados convertidos a formato ONNX por un tercero para un port en Rust de la inferencia (`depthpro2-rs`). El modelo resuelve la prediccion de mapas de profundidad absoluta (en metros) a partir de una sola imagen o de un clip de video, con especial enfasis en la consistencia temporal entre fotogramas.

La relevancia de esta ficha radica en que ofrece una via de despliegue en produccion sobre ONNX Runtime, con grafos separados en encoder y decoder, variantes con atencion fusionada (`MultiHeadAttention` de ONNX Runtime) y versiones en fp16. El paquete cubre cinco tamanos de red (s, b, l, h) y cuatro resoluciones de entrada fijas, ademas de una red de campo de vision (FOV) auxiliar.

Es importante subrayar que estos grafos no han sido entrenados ni ajustados: los pesos son los originales de Apple, solo reformateados. La licencia de Apple restringe el uso exclusivamente a fines de investigacion no comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de profundidad monocular con encoder y decoder separados; atencion cruzada entre fotogramas (cross-frame attention) en el encoder |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; entrada de video con eje de fotogramas dinamico y resoluciones fijas (736x1280, 960x1280, 1088x1920, 1440x1920) |
| Tipos de cuantizacion | fp32 y fp16 (variantes `.mha.fp16`); no se documentan otras |
| Idiomas soportados | no disponible (modelo de vision, no linguistico) |
| Licencia | Apple Machine Learning Research Model License Agreement (solo fines de investigacion, no comercial) |
| Formato de pesos | ONNX (opset 20, exportado con `torch.onnx.export` y el exportador dynamo) |

## Arquitectura y entrenamiento

El modelo sigue un diseno encoder-decoder para profundidad monocular metrica. El encoder procesa un clip de fotogramas con atencion cruzada entre ellos, lo que permite mantener consistencia temporal en video; el decoder se ejecuta fotograma a fotograma, tal como hace la implementacion upstream. Ademas, una red de campo de vision (FOV) estima parametros de camara, y el port en Rust se encarga del redimensionado, recorte y filtro de mediana que en el original forman parte del pipeline.

En esta conversion a ONNX se introducen varias modificaciones tecnicas: la atencion se reescribe usando el operador `com.microsoft.MultiHeadAttention` de ONNX Runtime; en las variantes fp16, las entradas y salidas permanecen en fp32 y los promedios de tokens a lo largo del clip se mantienen en fp32 porque desbordan el rango de fp16 con 8 o mas fotogramas; y el flujo residual del encoder se divide por una potencia de dos (`residual_divisor` en el JSON), escalando cada capa al escribir y al leer, con el epsilon de LayerNorm ajustado en consecuencia, de forma que el flujo quede dentro del rango de fp16. No hay reentrenamiento ni fine-tuning: los pesos son los de Apple en estos formatos. No se dispone de informacion sobre el numero de tokens, la composicion del dataset ni el uso de RLHF/DPO en el entrenamiento original.

## Capacidades

- Estimacion de profundidad monocular metrica (valores absolutos en metros) a partir de una imagen.
- Estimacion de profundidad en video con consistencia temporal gracias a la atencion cruzada entre fotogramas del encoder.
- Estimacion de campo de vision (FOV) mediante una red auxiliar independiente.
- Soporte de multiples resoluciones de entrada fijas y cinco tamanos de red (s, b, l, h).
- Ejecucion en ONNX Runtime con atencion fusionada y variantes fp16 para aceleracion.
- No soporta tool calling, agentes, generacion de texto ni capacidades linguisticas: es un modelo puramente de vision.

## Casos de uso

- Reconstruccion 3D y fotogrametria: el mapa de profundidad metrica por fotograma permite generar nubes de puntos y mallas a partir de video capturado con una sola camara, util para escaneo de entornos.
- Robotica y navegacion autonoma: la profundidad absoluta en metros alimenta planificadores de trayectoria y evita obstaculos en plataformas con una unica camara RGB.
- Realidad aumentada: la consistencia temporal entre fotogramas permite anclar objetos virtuales de forma estable en video en directo sin parpadeos.
- Efectos visuales y postproduccion: la separacion de primer plano y fondo mediante profundidad metrica facilita el rotoscopiado y la composicion en pipelines de VFX.
- Inspeccion industrial y medicion: al proporcionar distancias absolutas, el modelo sirve para estimar dimensiones de objetos en entornos controlados con calibracion previa.
- Investigacion en vision por computador: el formato ONNX con grafos separados y variantes fp16 facilita la experimentacion reproducible en entornos academicos y la comparacion de arquitecturas de profundidad.
- Despliegue en Rust: el port `depthpro2-rs` permite integrar la inferencia en aplicaciones nativas de alto rendimiento sin dependencia de Python.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; depende del tamano de red (s, b, l, h), la resolucion y el numero de fotogramas del clip.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no confirmada; el tamano del repositorio (31,1 GB) sugiere que las variantes mayores pueden requerir GPU de gama alta o profesional.
- Opciones de despliegue: ONNX Runtime (con soporte del operador `com.microsoft.MultiHeadAttention`), integracion en el port `depthpro2-rs`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Depth Pro 2 (estos grafos ONNX) | no disponible | video con eje de fotogramas dinamico, resoluciones fijas hasta 1440x1920 | solo investigacion (Apple) | ONNX | Hugging Face |
| Depth Pro (original de Apple) | no disponible | imagen unica | solo investigacion (Apple) | safetensors/PyTorch | GitHub de Apple |
| Otros modelos de profundidad monocular | no disponible | no disponible | no disponible | no disponible | no disponible |

La informacion proporcionada no permite una comparacion cuantitativa con alternativas concretas; los datos de rendimiento y parametros de modelos comparables no estan disponibles.

## Limitaciones y advertencias

- Licencia restrictiva: la Apple Machine Learning Research Model License Agreement permite el uso exclusivamente para fines de investigacion no comercial; queda excluida cualquier explotacion comercial, desarrollo de producto o uso en un producto o servicio comercial.
- Estos grafos son derivados no oficiales: no estan hechos, revisados ni respaldados por Apple.
- Sin reentrenamiento: cualquier limitacion de los pesos originales se hereda intacta.
- Resoluciones de entrada fijas: cada grafo esta exportado para un tamano concreto; no admite entradas arbitrarias sin reconversion.
- En fp16, los promedios de tokens a lo largo del clip se mantienen en fp32 porque desbordan con 8 o mas fotogramas; usar fp16 con clips largos requiere atencion a este detalle.
- Riesgo de alucinacion y sesgos: no documentado en la informacion disponible; al ser un modelo de vision, los errores se manifiestan como profundidades incorrectas en superficies reflectantes, transparentes o con poca textura.
- Sin informacion sobre idiomas, ya que no procesa texto.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/michele-xilo/depthpro2-onnx
- Repositorio upstream de Apple: https://github.com/apple-aiml-research/ml-depth-pro-2
- Licencia del modelo: https://github.com/apple-aiml-research/ml-depth-pro-2/blob/aa389cbb0b74341664ed663a0966c859905cd6c0/LICENSE_MODEL
- Articulo: Hu et al., "Depth Pro 2: Sharp and Temporally Consistent Metric Monocular Depth", arXiv:2611.26603
- Port en Rust: `depthpro2-rs` (referenciado en la model card, sin URL directa disponible)
