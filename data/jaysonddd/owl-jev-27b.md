# Jaysonddd/owl-jev-27b

## Resumen

Owl-Jev es un modelo de decisión de 27B parámetros (26.085.330.160 parámetros reales según los pesos en safetensors) publicado por el usuario Jaysonddd en Hugging Face. A diferencia de un modelo generativo convencional, Owl-Jev no produce texto libre: lee un estado (texto o imágenes) y responde preguntas tipadas devolviendo probabilidades. Admite tres modos de consulta: Choice (selección entre opciones suministradas), Noul (estimación de veracidad de una afirmación) y Score (asignación de probabilidades a niveles ordenados).

El modelo se etiqueta como multimodal y de OCR, e integra PP-OCRv5 como procesador de visión, con un mínimo de 589.824 píxeles por imagen. Cuando el texto combinado de todas las imágenes supera los 200 caracteres, las peticiones de visión incluyen la transcripción completa de PP-OCRv5. La arquitectura declarada es qwen3_5, lo que sugiere una base derivada de la familia Qwen 3.5, aunque el autor no detalla la composición exacta.

Es relevante ahora porque propone un paradigma distinto al del chat generativo: un motor de decisión probabilístico con interfaz tipada, pensado para integrarse en pipelines donde se necesita una salida estructurada y calibrada (clasificación, verificación de hechos, puntuación de niveles) en lugar de texto. El modelo incluye un índice público propio, el Public Decision Index 0.3, con paneles de visión (80,38) y texto (68,22).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | qwen3_5 (según tags); transformer multimodal con procesador de visión PP-OCRv5 |
| Parámetros totales | 26.085.330.160 (26,09B) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors, pytorch, onnx |
| Tamaño del repositorio | 52,2 GB |
| Descargas | 55 |
| Fecha de creación | 2026-11-24 |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna más allá de la etiqueta qwen3_5 y la naturaleza multimodal del modelo. Se trata de un modelo de decisión con un procesador de visión basado en PP-OCRv5, que aplica un mínimo de 589.824 píxeles por imagen y genera transcripciones OCR completas cuando el texto combinado de todas las imágenes supera los 200 caracteres. El modelo expone una API de motor (TextEngine) con estados y preguntas tipadas, lo que indica una capa de inferencia específica sobre los pesos base.

No se han publicado datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF o DPO. Tampoco se documentan innovaciones como decodificación especulativa o atención lineal. El autor publica un índice propio de evaluación (Public Decision Index 0.3) en lugar de benchmarks estándar, con paneles separados para visión y texto.

## Capacidades

- Decisión tipada sobre texto e imágenes: modos Choice, Noul y Score con salidas probabilísticas.
- Procesamiento de imágenes con OCR mediante PP-OCRv5, con transcripción completa cuando el texto combinado supera 200 caracteres.
- Estimación de veracidad de afirmaciones (modo Noul).
- Asignación de probabilidades a niveles ordenados (modo Score).
- Selección entre opciones suministradas (modo Choice).
- Interfaz de motor con soporte para GPU (device="cuda:0" en el ejemplo de uso).
- Servidor HTTP local incluido según la documentación de inferencia.
- Reproducción del Decision Index documentada en inference/README.md.
- No se documenta soporte de tool calling, agentes multi-paso ni capacidades multilingües explícitas.

## Casos de uso

- Clasificación de documentos con OCR: el modelo puede recibir imágenes de facturas o formularios y responder preguntas Choice sobre campos concretos, aprovechando la transcripción PP-OCRv5 cuando el volumen de texto es alto.
- Verificación de hechos en pipelines editoriales: el modo Noul permite estimar la veracidad de afirmaciones extraídas de borradores antes de su publicación, devolviendo una probabilidad en lugar de texto libre.
- Triaje de tickets de soporte: con el modo Choice se puede mapear un estado textual (descripción del problema) a categorías predefinidas de incidencia, obteniendo una distribución de probabilidad sobre las opciones.
- Puntuación de riesgo o severidad: el modo Score asigna probabilidades a niveles ordenados (por ejemplo, bajo/medio/alto), lo que encaja en sistemas de scoring que requieren una salida calibrada y no una etiqueta dura.
- Extracción estructurada de imágenes escaneadas: combinando visión y OCR, el modelo puede responder preguntas tipadas sobre el contenido de documentos digitalizados sin necesidad de un pipeline OCR separado.
- Automatización de decisiones en backoffice: el servidor HTTP local permite integrar el modelo como servicio interno que recibe estados y preguntas tipadas y devuelve probabilidades consumibles por otros sistemas.
- Evaluación comparativa interna: el Public Decision Index 0.3 y su reproducción documentada permiten usar el modelo como referencia en pruebas de decisión sobre paneles de texto y visión.

## Benchmarks y rendimiento

El autor publica únicamente el Public Decision Index 0.3, un índice propio sin comparación con benchmarks estándar (MMLU, HumanEval, GSM8K, etc.):

| Panel | Public index |
|---|---:|
| Vision | 80,38 |
| Text | 68,22 |

No se han publicado resultados de benchmarks estándar en la información disponible. No se dispone de comparaciones con modelos similares ni de cifras de latencia o throughput.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Con 26,09B parámetros, en FP16 se requieren aproximadamente 52 GB de VRAM solo para pesos, lo que excede cualquier GPU de consumo; en cuantizaciones de 8 bits rondaría los 26 GB y en 4 bits unos 13-14 GB, aunque el autor no documenta cuantizaciones soportadas.
- GPU recomendadas: para FP16 se necesitarían A100 80GB, H100 o varias GPU; no se documenta soporte multi-GPU.
- GPU de consumo: no cabe en FP16 en ninguna GPU de consumo actual; en 4 bits podría caber en una RTX 4090 (24 GB) o similar, pero no hay confirmación del autor.
- Opciones de despliegue: el autor documenta un motor propio (owl_jev.engine.TextEngine) y un servidor HTTP local; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (modelos de decisión con salida probabilística y OCR integrado), y el índice propio del autor no es directamente comparable con benchmarks estándar de otros modelos.

## Limitaciones y advertencias

- Licencia no especificada: no se puede determinar si el uso comercial está permitido; es un riesgo grave para producción.
- Idiomas soportados no documentados: no hay garantía de funcionamiento fuera del idioma o idiomas de entrenamiento.
- Longitud de contexto no disponible: no se puede planificar el tamaño máximo de estado o pregunta.
- Sin benchmarks estándar: el Public Decision Index 0.3 es un índice propio sin validación externa ni comparación con MMLU, HumanEval u otros.
- Modelo con 55 descargas y 0 likes: ecosistema mínimo, sin validación comunitaria ni soporte conocido.
- Riesgo de alucinación en el modo Noul: la estimación de veracidad es probabilística y puede estar mal calibrada; no debe usarse como única fuente de verificación.
- Dependencia de PP-OCRv5: la calidad en visión está limitada por el OCR, con mínimo de 589.824 píxeles por imagen y posible pérdida de información en imágenes de baja resolución.
- Sin documentación de cuantizaciones: el despliegue en hardware limitado no está garantizado.
- Fecha de creación futura (2026-11-24) en los metadatos: conviene verificar la integridad y procedencia del repositorio antes de usarlo.
- No se documenta soporte de tool calling ni de agentes, por lo que no es adecuado para flujos agénticos sin trabajo adicional.

## Enlaces

- Hugging Face: https://huggingface.co/Jaysonddd/owl-jev-27b
- Documentación de inferencia: inference/README.md dentro del repositorio (secciones Python, server y Decision Index reproduction)
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la información proporcionada.
