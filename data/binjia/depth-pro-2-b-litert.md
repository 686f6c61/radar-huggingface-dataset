# Binjia/depth-pro-2-b-litert

## Resumen

Depth Pro 2 B LiteRT es una conversión a formato LiteRT (TFLite) del modelo Depth Pro 2 B de Apple, un estimador de profundidad monocular de imagen única. El artefacto, publicado por el usuario Binjia, no es un modelo entrenado desde cero sino una exportación de los pesos originales de Apple (revisión `85e67fdfb7f5b36a6f6c4495e6789d331b1d8a04`) a un grafo LiteRT con pesos en FP16 y ejecución en FP32, pensado para desplegar estimación de profundidad en entornos con runtime LiteRT.

La relevancia de esta ficha es acotada: se trata de una conversión de investigación con cero descargas y cero likes en el momento de la consulta, orientada explícitamente a uso científico no comercial y académico. El modelo hereda la licencia de investigación de Apple, no la licencia del modelo base de forma independiente.

La conversión fija una única entrada de 720 × 960 píxeles en formato NCHW RGB normalizado con estadísticas de ImageNet, y produce un mapa de profundidad inversa normalizado por focal de 960 × 720. El estimador de longitud focal del modelo original se omite en este artefacto, lo que condiciona su uso práctico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de estimación de profundidad monocular; la model card no detalla la arquitectura interna) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | pesos FP16, entrada/ejecución/salida FP32 |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | apple-machine-learning-research-model-license (uso no comercial, investigación científica y desarrollo académico) |
| Formato de pesos | LiteRT / TFLite (fichero de 194.888.128 bytes, SHA-256 `f83b77561dc092eb712d762d9d71b6accff7dde45f507203f370ad7c99f52626`) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base Depth Pro 2 B. Lo único documentado es el proceso de conversión: se exporta un único grafo LiteRT con entrada fija de 720 × 960 en formato retrato, pesos en FP16 y cómputo en FP32, replicando el padding derecho del modelo original y recortando la predicción a las dimensiones declaradas. La entrada es una imagen RGB NCHW `[1,3,960,720]` normalizada con estadísticas de ImageNet.

La salida es profundidad inversa normalizada por focal con forma `[1,960,720]`, donde valores mayores corresponden a puntos más cercanos y el cero representa distancia infinita. Un detalle técnico importante: el artefacto omite el estimador de longitud focal, por lo que la salida no está calibrada métricamente de forma directa y requiere conocer o estimar la focal por otros medios si se necesita escala absoluta.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de ajuste fino con preferencias, ya que la model card de esta conversión no los detalla y no se ha proporcionado la del modelo base.

## Capacidades

- Estimación de profundidad monocular a partir de una única imagen RGB.
- Entrada de resolución fija 720 × 960 (retrato), sin soporte de otras resoluciones en este artefacto.
- Salida de profundidad inversa normalizada por focal, útil para ordenación relativa de profundidad.
- Ejecución en runtime LiteRT / TFLite, adecuada para despliegue en dispositivos y entornos embebidos compatibles.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: no es un modelo de lenguaje.
- No incluye estimador de longitud focal, por lo que no ofrece profundidad métrica calibrada de serie.

## Casos de uso

- Investigación en visión por computador: servir como referencia de profundidad monocular en experimentos académicos comparativos, dado que la licencia permite uso científico no comercial.
- Prototipado en dispositivos con runtime LiteRT: validar pipelines de estimación de profundidad en hardware donde TFLite es el runtime disponible, aprovechando el tamaño contenido del artefacto (unos 195 MB).
- Aumento de realidad en entornos controlados: usar el mapa de profundidad relativa para ocluir objetos virtuales en escenas capturadas a 720 × 960, siempre en contexto de investigación.
- Segmentación asistida por profundidad: emplear la salida como canal auxiliar para separar primer plano y fondo en imágenes de resolución fija.
- Reconstrucción 3D aproximada: alimentar pipelines de fotogrametría o nubes de puntos con la profundidad relativa, asumiendo que la escala absoluta debe resolverse externamente por la ausencia del estimador de focal.
- Evaluación de conversiones LiteRT: comparar la fidelidad de esta exportación frente al modelo original de Apple en tareas de profundidad, como parte de estudios de cuantización y portabilidad.
- Docencia: ilustrar en cursos de visión por computador el flujo completo de un modelo de profundidad monocular desde pesos de investigación hasta un artefacto desplegable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el fichero de pesos ocupa unos 195 MB, por lo que la huella de memoria es modesta, pero no se documenta el pico de memoria de activaciones.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: probable dada la resolución fija y el tamaño del artefacto, pero no confirmada en la información proporcionada.
- Opciones de despliegue: runtime LiteRT / TFLite (la librería declarada es `litert`); no se documentan exportaciones a vLLM, llama.cpp, Ollama ni TGI, que además no aplican a un modelo de visión.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Depth Pro 2 B LiteRT (este) | no disponible | imagen fija 720 × 960 | Apple ML Research Model License (no comercial) | LiteRT / TFLite | Hugging Face, 0 descargas |
| apple/DepthPro2-B (base) | no disponible | no disponible en la información | Apple ML Research Model License | safetensors (presumible, no confirmado) | Hugging Face, modelo de referencia |
| Otras alternativas de profundidad monocular | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para comparar parámetros, contexto ni rendimiento con alternativas de la misma categoría.

## Limitaciones y advertencias

- Licencia restrictiva: la Apple Machine Learning Research Model License limita el uso a investigación científica no comercial y desarrollo académico; el uso comercial requiere autorización expresa de Apple.
- Artefacto de investigación sin tracción: cero descargas y cero likes en el momento de la consulta, sinvalidación comunitaria.
- Resolución de entrada fija: solo acepta 720 × 960; no admite otras resoluciones sin reconversión.
- Sin estimador de focal: la salida es profundidad inversa normalizada, no profundidad métrica calibrada; la escala absoluta debe resolverse externamente.
- Conversión de un tercero: no es una publicación oficial de Apple, por lo que la fidelidad respecto al modelo original no está verificada por el autor original.
- Riesgo de sesgos y alucinaciones: no documentado en la model card; al ser un modelo de profundidad, los errores se manifestarían como mapas de profundidad incorrectos en escenas fuera de distribución.
- Sin soporte de lenguaje ni multilingüe: no aplica.
- Fecha de creación declarada en 2026: conviene verificar la vigencia y el mantenimiento del repositorio antes de integrarlo en producción.

## Enlaces

- Hugging Face: https://huggingface.co/Binjia/depth-pro-2-b-litert
- Modelo base: https://huggingface.co/apple/DepthPro2-B
- Implementación de inferencia upstream: https://github.com/apple-aiml-research/ml-depth-pro-2/tree/aa389cbb0b74341664ed663a0966c859905cd6c0
- Licencia: fichero LICENSE incluido en el repositorio de Hugging Face
