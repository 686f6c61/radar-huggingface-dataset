# GGxuanxx/PrimitiveCAD

## Resumen

PrimitiveCAD es un modelo multimodal de la familia Qwen2-VL, publicado por el usuario GGxuanxx en Hugging Face bajo licencia Apache 2.0. Con 1.590.052.320 parámetros (aproximadamente 1,59 mil millones), se sitúa en el rango de los modelos vision-language compactos, lo que lo hace apto para despliegue en hardware de consumo. El nombre sugiere una especialización en geometría y CAD (diseño asistido por computadora), aunque la model card publicada no incluye documentación técnica, datos de entrenamiento ni resultados de evaluación que confirmen esa orientación.

La relevancia de este modelo es limitada en el momento de redactar esta ficha: cuenta con cero descargas y cero likes, fue creado en diciembre de 2026 y su model card es prácticamente vacía (solo contiene la declaración de licencia). No se dispone de información sobre el proceso de entrenamiento, el dataset utilizado, las capacidades específicas ni los idiomas soportados más allá de lo que se puede inferir de la arquitectura base Qwen2-VL.

Se trata, por tanto, de un modelo derivado (fine-tune o adaptación) de Qwen2-VL-2B, cuya utilidad práctica no puede validarse sin documentación adicional. Esta ficha recoge los datos verificables disponibles y marca explícitamente como "no disponible" todo aquello que la información proporcionada no cubre.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2-VL (transformer multimodal vision-language) |
| Parametros totales | 1.590.052.320 (~1,59 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones GGUF/AWQ no publicadas) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tamano del repositorio | 6,4 GB |

## Arquitectura y entrenamiento

La arquitectura declarada es Qwen2-VL, un transformer multimodal que combina un codificador visual con un modelo de lenguaje Qwen2. El recuento de parámetros (1,59 mil millones) coincide con el tamaño del modelo base Qwen2-VL-2B, lo que sugiere que PrimitiveCAD es un fine-tune o una adaptación de ese checkpoint, probablemente orientada a tareas de interpretación de geometría o dibujo técnico según indica su nombre.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, la existencia de fases de RLHF o DPO, ni sobre innovaciones técnicas específicas introducidas por el autor. La model card no incluye sección de entrenamiento ni hiperparámetros. Tampoco se documenta si se congelaron capas del codificador visual o del modelo de lenguaje durante el ajuste.

## Capacidades

- Generación de texto y razonamiento multimodal heredados de la base Qwen2-VL (visión y lenguaje), sujeto a verificación empírica.
- Procesamiento de imágenes, potencialmente orientado a diagramas, bocetos o figuras geométricas según el nombre del modelo.
- Soporte de tool calling / function calling: no documentado; probable herencia parcial de Qwen2-VL, sin garantía.
- Capacidades de agente y razonamiento multi-paso: no documentadas.
- Capacidades multilingües: no documentadas; los idiomas de Qwen2-VL incluyen inglés y chino principalmente, pero no se confirma para este fine-tune.
- Modo thinking, audio u otras capacidades especiales: no disponible.

## Casos de uso

- Prototipado de asistentes para interpretación de bocetos técnicos: el modelo podría recibir una imagen de un croquis y generar una descripción textual de primitivas geométricas; requiere validación previa, ya que no hay evidencia publicada de que el fine-tune funcione en esta tarea.
- Extracción de información de diagramas en entornos educativos: uso como base para experimentos de investigación sobre comprensión de figuras, con la cautela de que su rendimiento no está medido.
- Fine-tune adicional por parte de investigadores: al ser Apache 2.0 y pesar 6,4 GB, sirve como punto de partida para ajustes específicos en dominios de CAD o dibujo técnico.
- Despliegue en hardware de consumo para demos de visión-lenguaje: sus ~1,59 mil millones de parámetros permiten inferencia en GPU de gama media con cuantización, aunque las cuantizaciones no están publicadas y habría que generarlas.
- Evaluación comparativa de fine-tunes de Qwen2-VL: útil como caso de estudio de adaptaciones de bajo perfil en el ecosistema Hugging Face.
- Integración experimental en pipelines de documentación técnica: generación de descripciones de figuras para accesibilidad, siempre con revisión humana y sin garantías de calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 3,2 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, entre 4 y 6 GB según longitud de contexto y resolución de imagen.
- VRAM estimada en cuantización de 8 bits: ~1,6 GB de pesos; en 4 bits: ~0,8 GB de pesos, más overhead.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090 para mayor throughput; A100/H100 no necesarias por tamaño, aunque válidas para serving por lotes.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con 6 GB o más de VRAM en fp16, y en 4 GB con cuantización.
- Opciones de despliegue: transformers con Qwen2-VL, vLLM (soporte de Qwen2-VL), llama.cpp/Ollama si se generan GGUF (no publicados), TGI con soporte multimodal sujeto a versión.
- Latencia y throughput estimados: no disponibles; no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| PrimitiveCAD | ~1,59 B | no disponible | Apache 2.0 | Hugging Face, sin descargas |
| Qwen2-VL-2B | ~2 B | 32k (modelo base) | Apache 2.0 | Ampliamente disponible |
| SmolVLM-2B | ~2 B | 8k aprox. | Apache 2.0 | Hugging Face, muy usado |
| InternVL2-2B | ~2 B | 8k aprox. | MIT/Apache según variante | Hugging Face |

La comparación es aproximada: no hay datos de rendimiento de PrimitiveCAD que permitan contrastarlo con estas alternativas, y su contexto e idiomas no están documentados. Frente a Qwen2-VL-2B, del que probablemente deriva, no se puede afirmar ninguna mejora sin evaluación.

## Limitaciones y advertencias

- Model card vacía: no hay información sobre datos de entrenamiento, sesgos, evaluación ni uso previsto; el riesgo de comportamiento impredecible es alto.
- Riesgo de alucinación: sin evaluación, no se puede descartar; en tareas de geometría o CAD, una interpretación errónea puede tener consecuencias técnicas.
- Sesgos: desconocidos; al derivar de Qwen2-VL, hereda los sesgos del dataset original, no documentados aquí.
- Limitaciones de contexto e idioma: no documentadas; no se debe asumir el contexto de 32k de Qwen2-VL-2B sin verificación.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías ni soporte; la responsabilidad recae en el integrador.
- Cero descargas y cero likes: sin validación comunitaria; no se recomienda su uso en producción sin una evaluación propia exhaustiva.
- Fecha de creación futura (2026): metadato atípico que sugiere posible error de publicación o cuenta de pruebas; conviene verificar la integridad del repositorio antes de confiar en él.

## Enlaces

- Hugging Face: https://huggingface.co/GGxuanxx/PrimitiveCAD
- Modelo base Qwen2-VL: https://huggingface.co/Qwen/Qwen2-VL-2B-Instruct
- Paper Qwen2-VL: https://arxiv.org/abs/2409.12191
- Repositorio Qwen2-VL en GitHub: https://github.com/QwenLM/Qwen2-VL
