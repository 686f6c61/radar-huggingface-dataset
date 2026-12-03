# fwgpiyawudk/Qwen-SEA-LION-OCR-4B-mlx-8bit

## Resumen

Qwen-SEA-LION-OCR-4B es un modelo de visión-lenguaje especializado en reconocimiento óptico de caracteres (OCR) para lenguas del sudeste asiático, desarrollado por AI Singapore (Nanyang Technological University) y publicado originalmente en formato bf16 bajo el identificador `aisingapore/Qwen-SEA-LION-OCR-4B`. Esta ficha describe la conversión a MLX con cuantización de 8 bits realizada por el usuario `fwgpiyawudk`, que mantiene intactos los pesos en cuanto a entrenamiento pero los adapta para su ejecución eficiente en hardware Apple Silicon. El modelo resuelve el problema de la digitalización de documentos en vietnamita, tailandés, tamil e inglés, un nicho escasamente cubierto por los OCR genéricos.

La arquitectura subyacente es de tipo transformer multimodal (image-text-to-text) basada en la familia Qwen 3.5, con 4.539.265.536 parámetros totales según los safetensors del repositorio, lo que lo sitúa en la gama de 4B. El pipeline declarado es `image-text-to-text` y la librería de ejecución es MLX, lo que restringe su uso práctico a equipos con chip Apple (series M). No se dispone de información sobre la longitud de contexto en la documentación proporcionada.

La relevancia de esta variante es fundamentalmente práctica: permite ejecutar un OCR multilingüe especializado en un Mac sin necesidad de GPU dedicada, con una velocidad aproximadamente un 20 % superior a la versión bf16 según las pruebas del autor de la cuantización. No obstante, la licencia es estrictamente de investigación, lo que limita su adopción en entornos productivos o comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), familia Qwen 3.5 |
| Parametros totales | 4.539.265.536 |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits, group size 64, affine (MLX) |
| Idiomas soportados | vietnamita (vi), tailandés (th), tamil (ta), inglés (en) |
| Licencia | Qwen-SEA-LION-OCR-4B Research-Use RAIL-M (solo investigación) |
| Formato de pesos | safetensors (MLX), repositorio de 5,2 GB |
| Libreria de ejecucion | mlx-vlm >= 0.8.1 |
| Modelo base | aisingapore/Qwen-SEA-LION-OCR-4B |
| Fecha de creacion | 2026-12-01 |

## Arquitectura y entrenamiento

El modelo original es un transformer multimodal de la familia Qwen 3.5 orientado a la tarea image-text-to-text, es decir, recibe una imagen de documento y genera texto transcrito. Esta variante concreta no ha sido reentrenada: el autor de la cuantización convirtió los pesos bf16 originales a formato MLX y los cuantizó a 8 bits con group size 64 mediante el comando `mlx_vlm convert --q-bits 8 --q-group-size 64` con la versión 0.8.1 de mlx-vlm. Los ficheros `inference.py`, `handle_pdf.py` e `inference_config.json` se conservan sin modificar respecto al modelo original.

No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo base. La model card de esta copia cuantizada no detalla innovaciones arquitectónicas adicionales más allá de las propias de Qwen 3.5. El proceso de conversión aplica cuantización affine de 8 bits, lo que reduce el peso del repositorio a 5,2 GB y acelera la inferencia en hardware Apple.

## Capacidades

- Reconocimiento óptico de caracteres (OCR) sobre imágenes de documentos en vietnamita, tailandés, tamil e inglés.
- Procesamiento de documentos multipágina mediante el script `handle_pdf.py` incluido en el repositorio.
- Generación de texto condicionada por imagen (image-text-to-text) con prompt de entrenamiento específico colocado antes de la imagen.
- Decodificación greedy con `frequency_penalty` de 0.15 y `enable_thinking=False` como configuración recomendada.
- Soporte de conversación multi-turno según el tag `conversational`.
- No se documenta soporte de tool calling, function calling, agentes ni otras capacidades multimodales (audio, vídeo) en la información disponible.

## Casos de uso

- Digitalización de documentos administrativos en tailandés: el modelo transcribe páginas completas redimensionadas a 2048 px de lado mayor, adecuado para archivos escaneados de organismos públicos en Tailandia.
- Extracción de texto de facturas y recibos en vietnamita: permite convertir imágenes de comprobantes en texto estructurado para su posterior procesamiento, gracias a su especialización en la lengua vietnamita.
- Procesamiento de documentos históricos o académicos en tamil: útil para proyectos de preservación digital que requieran transcribir material impreso en escritura tamil.
- OCR de documentación técnica en inglés: sirve como base para pipelines de indexación y búsqueda sobre manuales y papers escaneados, con salida en inglés.
- Investigación académica en lingüística computacional del sudeste asiático: el modelo permite generar corpus transcritos para estudios comparativos entre vietnamita, tailandés y tamil.
- Prototipado en equipos Apple Silicon: al ejecutarse con mlx-vlm en un Mac con chip M5, permite validar flujos de OCR sin infraestructura GPU dedicada, con un 20 % más de velocidad que la versión bf16.
- Evaluación de técnicas de cuantización: esta copia sirve como referencia para medir la degradación de precisión de OCR al pasar de bf16 a 8 bits en MLX, dado que el autor reporta coincidencia en el recuento de tokens en inglés y diferencias inferiores al 2 % en dos páginas en tailandés.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor de la cuantización únicamente reporta una comparación cualitativa sobre una muestra de tres páginas: mismo recuento de tokens en una página en inglés y diferencias dentro del 2 % en dos páginas en tailandés, con una velocidad aproximadamente un 20 % superior en un Apple M5 respecto a bf16. No se aportan cifras de MMLU, HumanEval, GSM8K ni métricas específicas de OCR como CER o WER.

## Requisitos de hardware

- VRAM estimada: al tratarse de una cuantización de 8 bits de un modelo de 4,5B parámetros, el peso de los pesos ronda los 4,5 GB; el repositorio completo ocupa 5,2 GB. La memoria unificada necesaria para inferencia con imágenes de 2048 px será superior, aunque no se especifica una cifra exacta.
- Hardware objetivo: chips Apple Silicon (series M1, M2, M3, M4, M5) mediante MLX; no está pensado para GPU NVIDIA.
- No cabe en GPU consumer de NVIDIA en su formato actual, ya que los pesos están en formato MLX y requieren la librería mlx-vlm.
- Despliegue: servidor mediante `mlx_vlm.server --model fwgpiyawudk/Qwen-SEA-LION-OCR-4B-mlx-8bit`, con la opción de enviar `"frequency_context_size": 16384` por petición para replicar el comportamiento de vLLM.
- Latencia y throughput: no se proporcionan cifras absolutas; solo la mejora relativa del 20 % frente a bf16 en un M5.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de rendimiento de modelos alternativos de OCR multilingüe (como PaddleOCR, TrOCR o Donut) ni de otras variantes de Qwen-SEA-LION, por lo que no es posible establecer una comparación cuantitativa rigurosa.

## Limitaciones y advertencias

- Licencia estrictamente de investigación: la Research-Use RAIL-M prohíbe explícitamente el uso en producción, comercial u operativo. Cualquier otro uso requiere contactar con AI Singapore en sealion@aisingapore.org.
- Restricciones de uso basadas en el párrafo 7 de la licencia, que se aplican también a cualquier persona a la que se comparta la copia.
- Solo cubre cuatro idiomas (vi, th, ta, en); no se garantiza su funcionamiento en otras lenguas del sudeste asiático ni en escrituras no incluidas.
- Riesgo de alucinación inherente a los modelos generativos: puede producir texto plausible pero ausente en la imagen, especialmente en documentos de baja calidad o con tablas complejas.
- No se ha publicado una evaluación de precisión de esta copia cuantizada; la comparación con bf16 se limita a tres páginas y no constituye una validación estadística.
- Dependencia de hardware Apple: no es ejecutable en GPU NVIDIA ni en entornos Linux x86 convencionales sin conversión adicional.
- Requiere seguir estrictamente la configuración de inferencia del modelo original (redimensionado a 2048 px con LANCZOS, prompt antes de la imagen, decodificación greedy), lo que limita la flexibilidad de integración.
- No se documentan sesgos específicos del modelo base ni su comportamiento ante documentos manuscritos o degradados.
- El repositorio tiene un uso muy bajo (35 descargas, 0 likes) y fue creado en diciembre de 2026, por lo que carece de validación comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/fwgpiyawudk/Qwen-SEA-LION-OCR-4B-mlx-8bit
- Modelo base: https://huggingface.co/aisingapore/Qwen-SEA-LION-OCR-4B
- Licencia (copia en el repositorio): LICENSE.md
- Contacto de AI Singapore para licencias: sealion@aisingapore.org
- Librería mlx-vlm: no se proporciona enlace en la información disponible
