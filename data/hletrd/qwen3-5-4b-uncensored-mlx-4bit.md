# hletrd/Qwen3.5-4B-Uncensored-MLX-4bit

## Resumen
`hletrd/Qwen3.5-4B-Uncensored-MLX-4bit` es una versión cuantizada a 4 bits en formato MLX del modelo `Qwen/Qwen3.5-4B`, publicada por el usuario `hletrd`. Se deriva del modelo base Qwen3.5-4B de Alibaba (Qwen), sobre el que se ha aplicado un proceso de "abliteration" o "uncensoring" para eliminar rechazos por motivos de seguridad, y se ha convertido a MLX para ejecutarse en Apple Silicon. Está registrado como pipeline `image-text-to-text`, lo que indica capacidad multimodal, aunque la información disponible no detalla la arquitectura exacta.

El repo pesa 2,4 GB y se distribuye en formato `safetensors` cuantizado a 4 bits, con licencia Apache-2.0. Está marcado como acceso restringido (gated), requiriendo aceptar condiciones en Hugging Face antes de la descarga. Su relevancia radica en que permite ejecutar un modelo de razonamiento multilingüe (declarado solo en inglés) con capacidad de visión y de conversación sin moderación, en hardware de Apple Silicon con requisitos de memoria reducidos gracias a la cuantización.

Este modelo se ha creado el 1 de diciembre de 2026 y cuenta con 583 descargas en el momento de la consulta. Es una opción a considerar solo por usuarios que entiendan las implicaciones de un modelo sin moderación de seguridad.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (base Qwen3.5-4B; probablemente transformer; la ficha oficial no lo especifica) |
| Parametros totales | 4B (según el nombre del modelo; no verificado) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4-bit (MLX) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX cuantizado 4-bit) |

## Arquitectura y entrenamiento
No se dispone de detalles sobre el entrenamiento del modelo base Qwen3.5-4B en la información proporcionada: número de tokens, composición del dataset, técnicas de alineación (RLHF/DPO) o innovaciones técnicas no aparecen documentados. La información disponible se limita a los metadatos de Hugging Face.

Se indica que el modelo ha sido derivado del base mediante un proceso de "abliteration" (eliminación de direcciones de rechazo en la representación interna) y posteriormente cuantizado a 4 bits con la librería MLX. La etiqueta `image-text-to-text` sugiere que el modelo base Qwen3.5-4B incorpora un codificador de imagen, pero no se detalla ni la arquitectura ni el esquema de entrenamiento multimodal. La cuantización reduce significativamente el tamaño del repo a 2,4 GB, pero no se especifica el método exacto (por ejemplo, group size de cuantización MLX).

## Capacidades
- Generación de texto conversacional en inglés, probablemente con soporte de razonamiento (herencia del base Qwen3.5).
- Capacidad multimodal de imagen a texto (image-text-to-text), según la pipeline declarada.
- Procesamiento de conversaciones multi-turno.
- Sin moderación de seguridad (abliteration), lo que permite responder a peticiones que otros modelos rechazarían.
- No se documenta tool calling, function calling ni soporte de agentes.
- No se documenta visión detallada, audio ni otros modos.
- Idiomas: solo inglés declarado.

## Casos de uso
- Investigación sobre alineación y "red teaming": permite evaluar cuestiones de seguridad descartando el efecto de rechazos, útil para estudiar cómo se comportan los modelos sin moderación.
- Generación creativa sin restricciones editoriales: útil para escritura de ficción con contenido sensible (violencia, temas adultos) en el que se requiere alta libertad expresiva.
- Procesamiento de imagen a texto sin filtros editoriales: clasificación y descripción ofensiva o clínica de imágenes para datasets donde las políticas estándar limitan la anotación.
- Aplicaciones de conversación privada en dispositivos Apple Silicon: gracias a MLX y cuantización 4-bit, el modelo puede ejecutarse localmente sin conexión en Macs y gestionar conversaciones multi-turno.
- Análisis de contenido sensible en entornos controlados (datasets de moderación, peritajes forenses): el modelo no filtra respuestas, lo que puede ser útil para anotar o describir datos que otros modelos censuran.
- Prototipado de chatbots locales en macOS con requisitos de VRAM reducidos: el formato MLX acelera la inferencia en Apple Silicon y el tamaño de 2,4 GB facilita su integración en aplicaciones ligeras.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- Consulta de memoria: el repo ocupa 2,4 GB en disco; la carga completa en memoria (pesos cuantizados + overhead de runtime) puede situarse razonablemente en el rango de 3-5 GB de memoria unificada en Apple Silicon, aunque esto no está confirmado por el autor.
- GPU recomendadas: no disponibles. Dado el formato MLX, el objetivo principal son chips de Apple Silicon (M1, M2, M3 y M4 en sus variantes Pro/Max/Ultra).
- Compatibilidad con GPU de consumidor (NVIDIA): no es nativo; requeriría conversión a GGUF o formatos compatibles con llama.cpp.
- Opciones de despliegue: MLX (librería declarada), adicionalmente podría convertirse a GGUF para usar con llama.cpp u Ollama, aunque no se documenta.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hletrd/Qwen3.5-4B-Uncensored-MLX-4bit | 4B | No disponible | No disponible | Apache-2.0 | MLX cuantizado 4-bit, gated |
| Qwen/Qwen3.5-4B | 4B | No disponible | No disponible | Apache-2.0 | safetensors/transformer, no gated |
| No disponible para más comparaciones fiables | | | | | |

No se identifican otros modelos comparables concretos en la información proporcionada. Como referencia general, modelos como Gemma 3 4B o Llama 3.2 3B podrían estar en la misma categoría, pero no se dispone de datos comparativos aquí.

## Limitaciones y advertencias
- La abliteración elimina rechazos de seguridad: no debe usarse en producción sin filtros externos, ya que puede generar contenido dañino, ilegal o peligroso.
- Riesgo de alucinación propio de un modelo de 4B cuantizado a 4 bits; la cuantización puede degradar la calidad de generación.
- Contexto y arquitectura no documentados; no se conoce la ventana de contexto real ni si la cuantización 4-bit afecta al procesamiento multimodal.
- Aspectos de licencia: Apache-2.0 permite uso comercial, pero el modelo base Qwen puede tener condiciones adicionales; verificar la licencia del modelo base antes del uso.
- Modelo "gated": requiere solicitud y aceptación manual en Hugging Face.
- Solo inglés declarado; no se garantiza soporte multilingüe.
- El modelo no documenta tool calling ni agentes, por lo que no es adecuado para flujos operativos que lo requieran sin desarrollo adicional.
- No hay información sobre calidad en benchmarks ni sobre la estabilidad de la cuantización MLX 4-bit frente al modelo original.

## Enlaces
- Hugging Face, página del modelo: https://huggingface.co/hletrd/Qwen3.5-4B-Uncensored-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Repositorio MLX: https://github.com/ml-explore/mlx
- Librería MLX en Hugging Face (documentación general): https://huggingface.co/docs/transformers/main/en/quantization/mlx
