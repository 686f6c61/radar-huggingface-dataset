# finraph/Spark-X2.6-4B-abliterated-4bit-mlx

## Resumen

Spark-X2.6-4B-abliterated-4bit-mlx es una conversión a 4 bits para MLX del modelo Spark-X2.6-4B, un modelo de lenguaje de aproximadamente 4.000 millones de parámetros desarrollado originalmente por XHToken. Esta versión concreta ha sido publicada por el usuario finraph y aplica una técnica de "abliteration" (eliminación de rechazos) sobre el modelo base, además de una cuantización afín de 4 bits con tamaño de grupo 64, manteniendo la puerta de atención en bf16 para preservar calidad.

La relevancia de esta ficha radica en que combina tres transformaciones encadenadas: el modelo original, una versión abliterated en formato GGUF publicada por SC117, y finalmente esta conversión a MLX 4-bit. El resultado es un modelo orientado a generación de texto y conversación, pensado para ejecutarse en hardware Apple Silicon mediante la librería MLX, con un tamaño de repositorio de 2,3 GB.

Al tratarse de un modelo derivado y cuantizado, gran parte de los metadatos técnicos del modelo original (arquitectura exacta, longitud de contexto, composición del dataset de entrenamiento) no están documentados en la información disponible. La licencia es Apache 2.0, lo que permite uso comercial, pero la eliminación de rechazos implica que el modelo carece de salvaguardas fiables.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiqueta de familia spark2_5; transformer presumiblemente, sin confirmar) |
| Parametros totales | no disponible (el nombre sugiere ~4B; el recuento no está verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit afín, group size 64; puerta de atención en bf16 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), custom_code |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna del modelo original Spark-X2.6-4B. La etiqueta de familia "spark2_5" y el requisito de código personalizado (custom_code) indican que el modelo emplea una implementación no estándar que requiere confiar en código remoto para cargarse. El nombre sugiere un tamaño de aproximadamente 4.000 millones de parámetros, aunque el recuento no está verificado.

El proceso de construcción de esta versión es el siguiente: se parte del modelo base XHToken/Spark-X2.6-4B, se aplica abliteration para eliminar los comportamientos de rechazo, se convierte a GGUF (versión de SC117) y finalmente se renombran los tensores de vuelta al formato de Hugging Face y se cuantizan con mlx-lm 0.32.2. No hay información disponible sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo original.

## Capacidades

- Generación de texto y conversación multi-turno, según la etiqueta de pipeline text-generation y conversational.
- Comportamiento sin rechazos: la abliteration elimina las respuestas de negativa del modelo base, lo que permite generar contenido que el modelo original rechazaría.
- Ejecución nativa en Apple Silicon mediante MLX, con cuantización de 4 bits para reducir requisitos de memoria.
- Capacidades multilingües: no disponibles (no se especifican idiomas).
- Soporte de tool calling, agentes, visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Experimentación en local sobre Apple Silicon: el formato MLX 4-bit y los 2,3 GB del repositorio permiten cargar el modelo en un Mac con memoria unificada moderada para pruebas de generación de texto sin depender de la nube.
- Investigación sobre abliteration: útil para estudiar cómo la eliminación de rechazos afecta a la calidad, coherencia y sesgos del modelo en comparación con el base.
- Generación creativa sin restricciones: escritura de ficción, guiones o contenido narrativo donde el modelo original podría negarse a continuar; requiere revisión humana por la ausencia de guardarraíles.
- Prototipado de chatbots conversacionales: integración en aplicaciones de conversación locales para validar flujos multi-turno antes de pasar a modelos mayores.
- Evaluación de pipelines de cuantización: sirve como caso de estudio de la cadena GGUF a MLX con renombrado de tensores, útil para quienes convierten modelos entre formatos.
- Fines educativos y de auditoría de seguridad: analizar el efecto de la abliteration en las respuestas del modelo para documentar riesgos antes de desplegar sistemas en producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada: el repositorio ocupa 2,3 GB en cuantización 4-bit; la memoria en tiempo de ejecución será algo superior por el contexto y los estados intermedios, aunque no se dispone de cifras oficiales.
- Hardware objetivo: Apple Silicon (chips M1, M2, M3, M4 y variantes Pro/Max/Ultra) mediante MLX; no está pensado para GPU NVIDIA de forma nativa.
- Cabe en GPU de consumo: sí, en equipos Apple con memoria unificada suficiente; no aplica a GPU discretas convencionales sin conversión previa.
- Opciones de despliegue: mlx-lm (versión 0.32.2 o superior para la cuantización), y herramientas compatibles con MLX; no se documenta soporte para vLLM, llama.cpp u Ollama en este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Spark-X2.6-4B-abliterated-4bit-mlx | ~4B (no verificado) | no disponible | MLX 4-bit | Apache 2.0 | Objeto de esta ficha; sin guardarraíles |
| XHToken/Spark-X2.6-4B | ~4B (no verificado) | no disponible | safetensors | no disponible | Modelo base original, con rechazos |
| SC117/Spark-X2.6-4B-abliterated-FIT-GGUF | ~4B (no verificado) | no disponible | GGUF | no disponible | Versión abliterated intermedia en GGUF |

No se dispone de datos de rendimiento para comparar cualitativamente con estas variantes ni con modelos de otros autores.

## Limitaciones y advertencias

- Modelo sin guardarraíles: la abliteration elimina los rechazos, por lo que puede generar contenido dañino, ilegal o sesgado sin filtros; no debe desplegarse en producción orientada al público sin moderación externa.
- Riesgo de alucinación: al ser un modelo de ~4B, la fiabilidad factual es limitada; no se han publicado evaluaciones que la cuantifiquen.
- Idiomas y contexto no documentados: se desconoce el alcance multilingüe y la ventana de contexto real.
- Requiere código personalizado (custom_code): la carga implica confiar en implementaciones remotas, lo que añade riesgo de seguridad en entornos controlados.
- Licencia Apache 2.0: permite uso comercial, pero el autor advierte explícitamente de la ausencia de salvaguardas; la responsabilidad legal del uso recae en el desplegador.
- Cuantización 4-bit: puede degradar la calidad respecto al modelo en bf16, especialmente en tareas de razonamiento y código.
- Sin descargas ni validación comunitaria: el repositorio no tiene uso registrado, por lo que no hay evidencia empírica de su comportamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finraph/Spark-X2.6-4B-abliterated-4bit-mlx
- Modelo base: https://huggingface.co/XHToken/Spark-X2.6-4B
- Versión abliterated en GGUF: https://huggingface.co/SC117/Spark-X2.6-4B-abliterated-FIT-GGUF
- Librería MLX: https://github.com/ml-explore/mlx
- mlx-lm: https://github.com/ml-explore/mlx-lm
