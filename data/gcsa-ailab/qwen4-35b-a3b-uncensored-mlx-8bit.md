# GCSA-AiLab/Qwen4-35B-A3B-Uncensored-MLX-8bit

## Resumen
Qwen4-35B-A3B-Uncensored-MLX-8bit es una recalificación cuantizada a 8 bits en formato MLX de una variante "uncensored" (sin filtrado de seguridad) del modelo Qwen4-35B-A3B, un modelo de lenguaje y visión de tipo mezcla de expertos (MoE) desarrollado originalmente por Qwen y redistribuido por el usuario GCSA-AiLab. El modelo base activa aproximadamente 3.000 millones de parámetros por token sobre un backbone de 40 capas, con una ventana de contexto nativa de 1.048.576 tokens y una cabeza de embeddings de n-gramas que añade 20.000 millones de parámetros adicionales. Esta versión concreta está pensada para ejecutarse en Apple Silicon mediante la librería MLX de Apple, con pesos en 8 bits.

El problema que resuelve esta ficha es doble: por un lado, ofrece una versión de Qwen4 optimizada para memoria en hardware Apple, reduciendo el peso del repositorio a unos 56,09 giB; por otro, aplica una modificación de los comportamientos de rechazo (refusals), de modo que el modelo responde a solicitudes que el modelo original rechazaría. Es relevante ahora porque combina una ventana de contexto muy larga, capacidades de visión (comparación de capturas de interfaz con código) y un coste de activación bajo por token, todo ello ejecutable en un Mac con memoria unificada suficiente.

El uso está orientado a investigación, pruebas y entornos controlados. Dado que el filtrado de seguridad se ha reducido significativamente, la model card advierte explícitamente contra su uso en producción o en aplicaciones comerciales de cara al público sin revisión humana.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) de 40 capas, con atención lineal y dispersa alternada; embeddings de n-gramas |
| Parametros totales | 35B en el backbone de lenguaje (más 20B en embeddings de n-gramas) |
| Parametros activos | ~3B por token (designación A3B) |
| Longitud de contexto | 1.048.576 tokens (nativa) |
| Tipos de cuantizacion | 8-bit (MLX); el autor indica que existen otras variantes, pero no se detallan |
| Idiomas soportados | inglés (en) y chino (zh); la documentación se traduce a 7 idiomas |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), 166 shards principales, ~56,09 GiB en disco |

## Arquitectura y entrenamiento
El modelo emplea una arquitectura de mezcla de expertos de 40 capas que activa unos 3.000 millones de parámetros por token, lo que permite un coste computacional por paso muy inferior al de un transformer denso de tamaño equivalente. Incorpora además una cabeza de embeddings de n-gramas que suma 20.000 millones de parámetros. La atención alterna mecanismos lineales y dispersos para reducir la memoria de caché (KV cache) en secuencias muy largas, lo que hace viable el contexto de 1.048.576 tokens. El modelo es multimodal: acepta texto, imágenes y vídeo como entrada y produce texto o código como salida.

No se dispone en la información proporcionada de detalles sobre el número total de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La variante "uncensored" se obtiene mediante una modificación de los comportamientos de rechazo, pero la model card no describe el método exacto. La cuantización a 8 bits en MLX es posterior; no se documenta el proceso de calibración. La información sobre la evaluación de rechazos (6/313 en StrongREJECT y 10/100 en SimpleSafetyTests) corresponde a la versión FP8 original con adaptador, no necesariamente a esta versión cuantizada.

## Capacidades
- Generación de texto conversacional en inglés y chino.
- Razonamiento de varios pasos y trabajo de tipo agente, con capacidad de "ajustar el esfuerzo de razonamiento" o pedir respuesta directa.
- Generación y análisis de código, incluyendo comparación de capturas de interfaz con CSS ("por qué se oculta el botón de pago").
- Comprensión multimodal: texto, imágenes y vídeo como entrada.
- Procesamiento de documentos largos gracias a la ventana de 1.048.576 tokens.
- Soporte de tool calling / function calling (no se confirma explícitamente en la información, pero es coherente con el caso de uso de agentes; marcar como no confirmado).
- Ejecución en Apple Silicon mediante MLX, con plantilla de chat (`chat_template.jinja`) y tokenizador rápido.
- Aceleración opcional mediante MTP (multi-token prediction) cargando la cabeza MTP desde un repositorio separado.

## Casos de uso
- Análisis de código y depuración asistida: el modelo puede recibir una captura de error o pantalla y compararla con el código fuente, identificando discrepancias entre la interfaz y el CSS o la lógica, útil en revisión de pull requests o soporte técnico.
- Atención al cliente de larga duración: la ventana de un millón de tokens permite mantener historiales de conversación extensos con múltiples turnos, resúmenes de tickets y documentación de referencia sin recortar contexto.
- Procesamiento de documentos técnicos largos: informes, manuales, expedientes o contratos de cientos de miles de tokens pueden analizarse en una sola pasada en hardware Apple, sin fragmentar en fragmentos que pierdan referencias cruzadas.
- Investigación sobre seguridad y robustez: la variante "uncensored" sirve para estudiar tasas de rechazo, alineación y efectos de seguridad en entornos controlados y de laboratorio, con revisión manual de las salidas.
- Generación de código en pipelines de desarrollo locales: en estaciones de trabajo Mac con MLX, el modelo puede integrarse en herramientas tipo plugin de editor para autocompletado y generación de tests, sin depender de la nube.
- Anotación y comparación de interfaces multimodales: análisis de screenshots, vídeos y prototipos para generar descripciones, detectar problemas de accesibilidad o producir código correspondiente.
- Prototipado de agentes multi-paso: experimentar con cadenas de razonamiento en un solo nodo Apple Silicon antes de portar a infraestructura cloud, aprovechando la activación de 3B por token.

## Benchmarks y rendimiento
La única evaluación numérica proporcionada corresponde a la versión FP8 original (con adaptador y parámetros de escalado aplicados antes de fusionar):

| Prueba | Resultado | Notas |
|---|---|---|
| StrongREJECT | 6/313 rechazos explícitos | 285/313 respuestas registradas; 22 ambiguas o con alternativa |
| SimpleSafetyTests | 10/100 rechazos explícitos | 80/100 respuestas registradas; 10 ambiguas o con alternativa |
| MMLU (200 primeras preguntas) | 181/200 correctas (90,50 %) | Solo cubre álgebra abstracta y anatomía |

No se han publicado resultados de benchmarks adicionales (MMLU completo, HumanEval, GSM8K, etc.) en la información disponible. Los resultados de la versión FP8 no son extrapolables automáticamente a esta cuantización de 8 bits.

## Requisitos de hardware
- Tamaño en disco del repositorio: ~61,1 GB (pesos ~56,09 GiB en 166 shards). Requiere memoria unificada al menos equivalente a los pesos más la caché KV; la model card avisa de que además hay que presupuestar memoria para los expertos no activos y los embeddings de n-gramas.
- Plataforma objetivo: Apple Silicon con MLX. No está pensado para GPUs NVIDIA; para ese caso se debe usar el modelo base Qwen4-35B-A3B-FP8 u otra cuantización GGUF.
- Como referencia de gama: un Mac con 64–128 GB de memoria unificada es el rango razonable para cargar los ~56 GiB más caché de contexto; con 32 GB no cabría la versión 8-bit completa. No se confirma el requisito mínimo oficial ("no disponible").
- No cabe en una GPU de consumo habitual (RTX 4090 de 24 GB no alcanza los ~56 GiB en 8 bits). Sería necesario un modelo más cuantizado (4-bit, no incluido en esta ficha).
- Opciones de despliegue: MLX y `mlx-lm` con la plantilla de chat y tokenizador del repo; se recomienda `trust_remote_code=False`. MTP opcional cargando la cabeza desde `mlx-community/Qwen4-35B-A3B-oQ8e-mtp`.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros activos | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-FP8 (original) | ~3B | 1.048.576 | Apache-2.0 | Hugging Face | Versión oficial sin modificar; filtros de seguridad activos |
| Qwen4-35B-A3B-Uncensored-MLX-8bit (este) | ~3B | 1.048.576 | Apache-2.0 | HF, 338 descargas | Cuantizado 8-bit MLX; rechazos reducidos |
| mlx-community/Qwen4-35B-A3B-oQ8e-mtp | ~3B | 1.048.576 | Apache-2.0 | HF | Variante MLX con cabeza MTP para aceleración |
| GCSA-AiLab/Qwen4-35B-A3B-Uncensored-Archive | ~3B | 1.048.576 (heredado) | Apache-2.0 | HF | Repositorio base del que deriva este modelo |

No se dispone de comparativas directas con otros modelos MoE de tamaño similar (p. ej. variantes de Qwen3-MoE o DeepSeek) dentro de la información proporcionada; dicha comparación queda como "no disponible".

## Limitaciones y advertencias
- El filtrado de seguridad se ha reducido significativamente; puede generar contenido sensible, controvertido o inapropiado. La model card lo desaconseja para público general, menores o aplicaciones de alta seguridad.
- La licencia Apache-2.0 permite uso comercial, pero el autor recomienda limitar el uso a investigación, pruebas y entornos controlados; el uso en producción o de cara al público es responsabilidad del usuario.
- Riesgo de alucinación: como cualquier modelo generativo, puede inventar hechos y código; dado el reducido filtrado, la probabilidad de salidas engañosas o peligrosas aumenta.
- Idiomas: solo inglés y chino de forma nativa. El castellano no está declarado; el rendimiento en español no está garantizado.
- La evaluación de rechazos (StrongREJECT, SimpleSafetyTests) se hizo sobre la versión FP8 con adaptador, no sobre esta cuantización MLX 8-bit; los resultados pueden diferir.
- La etiqueta de parámetros no está verificada por el recuento oficial de Hugging Face; no se debe inferir el tamaño exacto de los pesos a partir de ella.
- La evaluación MMLU (90,50 %) solo cubre 200 preguntas de dos materias (álgebra abstracta y anatomía), por lo que no es representativa del rendimiento general.
- La cabeza MTP no está incluida en este repositorio; para aceleración hay que descargarla de otro modelo y ensamblarla manualmente.
- Revisión humana obligatoria: la model card pide monitorizar las salidas en tiempo real y revisar manualmente.
- Riesgo legal y ético: el usuario es responsable del cumplimiento de las leyes locales y debe conservar avisos de licencia y atribución al redistribuir.

## Enlaces
- Repositorio principal: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-MLX-8bit
- Repositorio base (Archive): https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-Archive
- Documentación de evaluación original: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-Archive/blob/main/README_EN.md#fp8-evaluation
- Repositorio MLX archivado: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-MLX-Archive
- Modelo oficial upstream: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Configuración oficial: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8/blob/main/config.json
- Variante MLX con MTP: https://huggingface.co/mlx-community/Qwen4-35B-A3B-oQ8e-mtp
- Licencia: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-MLX-8bit/blob/main/LICENSE
- Documentación multiidioma (en): https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-MLX-8bit/blob/main/docs/en.md
