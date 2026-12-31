# hletrd/Muse-Glimmer-1.5-30B-Uncensored-MLX-4bit

## Resumen
Muse-Glimmer-1.5-30B-Uncensored-MLX-4bit es una versión cuantizada a 4 bits en formato MLX del modelo multimodal Muse-Glimmer-1.5-30B (propiedad de meta-models), publicada por el usuario hletrd. Se trata de un pipeline de image-text-to-text, es decir, acepta imágenes y texto como entrada y genera texto. El sufijo "Uncensored" y la etiqueta "abliterated" indican que se ha aplicado una técnica de edición de pesos para reducir los mecanismos de rechazo ("alignment refusal") del modelo base, permitiendo respuestas sin las restricciones de seguridad típicas del modelo original.

La relevancia práctica de esta ficha procede de dos aspectos: por un lado, es una cuantización en formato nativo de Apple (MLX) orientada a ejecución local en Apple Silicon; por otro lado, el acceso al repositorio está restringido (gated) y los parámetros reales no están verificados por la plataforma. El repositorio ocupa 19,5 GB y se ha creado el 20 de diciembre de 2026, con 913 descargas y 1 like en el momento de redactar.

Dado que la información disponible incluye solo metadatos de la model card de Hugging Face, muchos apartados técnicos se marcan como no disponibles en lugar de inferirse.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (tag: muse_glimmer; multimodal image-text-to-text) |
| Parametros totales | no disponible (el nombre indica 30B, pero el recuento de parametros no esta verificado por la plataforma) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit (formato MLX); tag "quantized" |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria mlx) |

## Arquitectura y entrenamiento
No se dispone de información detallada sobre la arquitectura en los datos proporcionados. El repositorio declara la etiqueta de arquitectura "muse_glimmer" y el pipeline "image-text-to-text", lo que implica un componente de codificador visual alimentando un decodificador de lenguaje. El nombre original indica un tamaño de 30.000 millones de parámetros, pero el recuento no está verificado y no debe usarse como dato firme. La variante aquí publicada ha sufrido cuantización a 4 bits en el formato de pesos MLX (Apple Machine Learning research) y una manipulación de pesos etiquetada como "abliterated" / "uncensored".

La tarjeta referencia dos artículos en arXiv (2504.13181 y 2609.19969), lo que sugiere que existen publicaciones técnicas asociadas al modelo, aunque no se ha incluido información sobre número de tokens de entrenamiento, composición del dataset, técnicas de alineamiento (RLHF/DPO) ni innovaciones como decodificación especulativa o atención lineal.

## Capacidades
- Generación de texto conversacional (tag "conversational").
- Modalidad image-text-to-text: entrada de imágenes y texto.
- Razonamiento multimodal básico (descripción de imágenes, preguntas sobre contenido visual), a partir del pipeline declarado.
- Versión "uncensored"/"abliterated": se ha reducido la tendencia a rechazar peticiones sensibles.
- Soporte de tool calling / function calling: no disponible.
- Agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües específicas: no disponible (idiomas no listados).
- Modo de pensamiento (thinking) o etiquetas think: no disponible en la información.

## Casos de uso
- Análisis de imágenes en local en macOS con Apple Silicon: la cuantización MLX-4bit permite ejecutar un modelo multimodal de gran tamaño en un Mac sin GPU dedicada, útil para prototipar asistentes visuales en escritorio.
- Procesamiento de documentos escaneados con OCR asistido: el modelo puede recibir la imagen de un documento y responder preguntas sobre él; al ser local, se evita enviar datos sensibles a terceros.
- Investigación sobre alineación y seguridad: esta variante "uncensored" resulta útil para estudiar cómo cambia el comportamiento tras la abliteración respecto al modelo base, sin necesidad de un servidor externo.
- Evaluación comparativa de cuantizaciones: sirve para medir la degradación de calidad de 4 bits MLX frente al modelo en otras precisiones en tareas image-text-to-text.
- Generación de descripciones y etiquetado automático de catálogos de imágenes: puede usarse en pipelines de datos para pre-etiquetar imágenes antes de un modelo de visión mayor.
- Asistente visual para accesibilidad: descripción de imágenes en tiempo real en un entorno de escritorio Mac local.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. Los artículos referenciados (arXiv:2504.13181 y arXiv:2609.19969) podrían contener evaluaciones del modelo base, pero no se han proporcionado cifras en los metadatos.

## Requisitos de hardware
- Tamaño del repositorio: 19,5 GB, lo que da un orden de magnitud para el espacio en disco y la memoria necesaria para cargar los pesos cuantizados a 4 bits.
- VRAM/RAM unificada estimada: no disponible con precisión; el conserje y los buffers de inferencia pueden superar los 19,5 GB de pesos puros.
- GPU recomendadas: entorno pensado para Apple Silicon (MLX). No hay información sobre GPUs NVIDIA o AMD en esta tarjeta.
- Cabe en GPUs de consumo: la cuantización a 4 bits reduce el requisito de memoria, pero la información no confirma tamaños concretos de GPU compatibles.
- Opciones de despliegue: MLX (librería principal). No hay soporte declarado para vLLM, llama.cpp, Ollama o TGI, ya que los pesos están en formato MLX y no en GGUF o safetensors estándar de esos frameworks.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| hletrd/Muse-Glimmer-1.5-30B-Uncensored-MLX-4bit | no verificado (~30B nominal) | no disponible | apache-2.0 | MLX safetensors 4-bit | Gated |
| meta-models/Muse-Glimmer-1.5-30B (base) | no verificado | no disponible | no disponible | safetensors | Gated |
| Alternativas multimodales de 30B (p. ej. variantes Qwen2.5-VL, Gemma-3) | no disponible | no disponible | no disponible | safetensors/GGUF | no disponible |

La comparación se limita al modelo base del que deriva; no se dispone de datos de rendimiento de modelos alternativos comparables.

## Limitaciones y advertencias
- La variante "abliterated" elimina o reduce las capas de seguridad del modelo original: no es apropiada para aplicaciones orientadas al público sin filtros externos.
- Sesgos y toxicidad: la abliteración suele aumentar la probabilidad de contenido ofensivo; no se han publicado auditorías.
- Riesgo de alucinación: inherente a los modelos de lenguaje; mayor en tareas visuales si la imagen es ambigua.
- Idiomas soportados y cobertura lingüística: no disponibles.
- Licencia apache-2.0: permite uso comercial, pero el modelo base y los datos de entrenamiento pueden tener condiciones adicionales no reflejadas aquí (la tarjeta del base está bajo acceso restringido).
- Acceso restringido (gated): es necesario aceptar condiciones en Hugging Face para descargarlo, lo cual puede limitar su automatización en pipelines.
- Formato MLX exclusivo: no es directamente usable en stack CUDA estándar sin reconversión.
- La cuantización a 4 bits puede degradar la calidad respecto al modelo base; no hay mediciones publicadas.
- Tamaño de 19,5 GB en disco: requiere espacio y memoria considerables en Mac.

## Enlaces
- Hugging Face: https://huggingface.co/hletrd/Muse-Glimmer-1.5-30B-Uncensored-MLX-4bit
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Paper 1: https://arxiv.org/abs/2504.13181
- Paper 2: https://arxiv.org/abs/2609.19969
