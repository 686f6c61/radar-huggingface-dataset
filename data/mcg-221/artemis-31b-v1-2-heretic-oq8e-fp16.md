# McG-221/Artemis-31B-v1.2-heretic-oQ8e-fp16

## Resumen

Artemis-31B-v1.2-heretic-oQ8e-fp16 es una conversión cuantizada a MLX del modelo coder3101/Artemis-31B-v1.2-heretic, publicada por el usuario McG-221 en Hugging Face. Se trata de un artefacto derivado: el autor original del modelo base es coder3101, mientras que esta ficha corresponde a una versión cuantizada en formato oQ8e (cuantización de 8 bits en MLX) pensada para ejecutarse en Apple Silicon mediante la librería mlx-vlm.

El modelo base pertenece a la familia Artemis-31B v1.2 en su variante "heretic", con aproximadamente 31.000 millones de parámetros según la nomenclatura del identificador. La model card de esta conversión es mínima: únicamente indica que el modelo se ha convertido a MLX y que la cuantización oMLX funciona con mlx-vlm estándar, sin aportar detalles sobre arquitectura, datos de entrenamiento, licencia o idiomas.

Su relevancia es limitada y muy específica: sirve como distribución lista para usar en equipos con chips Apple (M1/M2/M3/M4) que quieran ejecutar el modelo base sin pasar por una conversión manual a MLX. No obstante, la ausencia de documentación técnica, licencia declarada y resultados de benchmarks hace que deba tratarse con cautela en entornos de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de ~31B; se asume transformer, sin confirmar) |
| Parametros totales | ~31.000 millones (inferido del nombre Artemis-31B; no confirmado en la model card) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits (oQ8e, cuantizacion MLX) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | MLX (compatible con mlx-vlm) |

## Arquitectura y entrenamiento

La model card no proporciona información sobre la arquitectura del modelo base ni sobre su proceso de entrenamiento. Por el identificador (Artemis-31B-v1.2-heretic) y el tag "gemma4", se infiere que el modelo base podría estar relacionado con la familia Gemma 4 de Google, con un tamaño aproximado de 31.000 millones de parámetros, pero esta relación no está confirmada en la documentación disponible.

Tampoco se detallan el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de alineación como RLHF o DPO. La etiqueta "heretic" sugiere una variante con ajustes de alineación o "abliteración" de restricciones de seguridad, práctica común en modelos derivados publicados por la comunidad, pero no hay evidencia técnica en la ficha que lo confirme. La única innovación documentada es la conversión a MLX con cuantización oQ8e para ejecución en Apple Silicon mediante mlx-vlm.

## Capacidades

- Generación de texto: capacidad esperada por ser un modelo de lenguaje de ~31B, aunque no está documentada explícitamente.
- Razonamiento y matemáticas: no disponible.
- Generación de código: no disponible (el modelo base no declara explícitamente capacidades de código).
- Visión: la referencia a mlx-vlm sugiere soporte de entrada visual o compatibilidad con el pipeline de visión-lenguaje, pero no se confirma en la model card.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Modo de razonamiento extendido (etiquetas think): no disponible.
- Ejecución en Apple Silicon: sí, es la capacidad principal de esta conversión (MLX + mlx-vlm).

## Casos de uso

- Inferencia local en Mac con Apple Silicon: el modelo está convertido a MLX y cuantizado en 8 bits, por lo que puede cargarse directamente con mlx-vlm en equipos con chip M1/M2/M3/M4 y memoria unificada suficiente, sin necesidad de GPU dedicada.
- Prototipado de aplicaciones de visión-lenguaje en macOS: al ser compatible con mlx-vlm, permite integrar el modelo en pipelines de descripción de imágenes o respuesta a preguntas visuales en entornos de desarrollo locales.
- Evaluación comparativa de cuantizaciones: útil para investigadores que quieran medir la degradación de calidad entre el modelo base en fp16 y esta versión oQ8e de 8 bits.
- Desarrollo de asistentes conversacionales offline: al ejecutarse localmente, permite construir chatbots sin conexión a la nube para entornos con requisitos de privacidad.
- Experimentación académica con modelos "heretic": sirve para estudiar el comportamiento de variantes con alineación modificada, siempre que se respeten las condiciones de uso del modelo base.
- Integración en flujos de trabajo de edición y generación de contenido en local: aprovechando la ventana de contexto del modelo base (no documentada) para tareas de resumen o reescritura en equipos Apple.
- Benchmarking de rendimiento en MLX: permite medir latencia y throughput de un modelo de ~31B cuantizado a 8 bits en hardware Apple para comparar con alternativas GGUF en llama.cpp.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: para un modelo de ~31.000 millones de parámetros en 8 bits, se estiman aproximadamente 31-35 GB de memoria para los pesos, más overhead de contexto y activaciones (del orden de 2-6 GB adicionales según longitud de contexto). En la práctica, se recomienda un Mac con al menos 48-64 GB de memoria unificada.
- GPU recomendadas: chips Apple Silicon con memoria unificada amplia (M2 Max, M2 Ultra, M3 Max, M3 Ultra, M4 Max). No está pensado para GPU NVIDIA/AMD, ya que el formato es MLX.
- ¿Cabe en GPU consumer? En GPU consumer NVIDIA (RTX 4090 con 24 GB) no cabría en 8 bits sin offloading; en Apple Silicon de gama alta con 64 GB o más, sí.
- Opciones de despliegue: mlx-vlm (según la model card), y en general el ecosistema MLX de Apple. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este artefacto concreto.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Artemis-31B-v1.2-heretic-oQ8e-fp16 (este) | ~31B (inferido) | no disponible | MLX (8 bits) | no disponible | Hugging Face, 0 descargas |
| coder3101/Artemis-31B-v1.2-heretic (base) | ~31B (inferido) | no disponible | no disponible | no disponible | Hugging Face (modelo base) |
| Gemma 4 (familia referenciada por el tag) | no disponible | no disponible | safetensors/GGUF | no disponible en esta ficha | Hugging Face / Google |

No se dispone de datos suficientes para establecer una comparativa cuantitativa con alternativas; los parámetros de contexto, rendimiento y licencia no están documentados.

## Limitaciones y advertencias

- Documentación mínima: la model card no aporta información sobre arquitectura, entrenamiento, licencia ni idiomas, lo que impide evaluar su idoneidad para producción.
- Licencia no declarada: al no especificarse licencia, no se puede confirmar el uso comercial permitido; es imprescindible consultar la licencia del modelo base (coder3101/Artemis-31B-v1.2-heretic) antes de cualquier despliegue.
- Variante "heretic": la etiqueta sugiere que el modelo base puede tener restricciones de seguridad reducidas o alineación modificada; debe evaluarse con cautela por posibles respuestas inapropiadas o sesgadas.
- Riesgo de alucinación: no evaluado; sin benchmarks ni pruebas de seguridad publicadas.
- Limitaciones de contexto e idioma: desconocidas al no documentarse.
- Cuantización de 8 bits: puede introducir degradación de calidad respecto al modelo base en fp16, especialmente en tareas de razonamiento complejo o generación de código.
- Exclusivo para Apple Silicon: el formato MLX no es portable a GPU NVIDIA/AMD sin reconversión.
- Popularidad muy baja: 0 descargas y 1 like en el momento de la consulta; no hay evidencia de uso en producción ni de mantenimiento activo.
- Fecha de creación futura en los metadatos (2026-12-23): posible inconsistencia en los datos de la ficha que conviene verificar.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/McG-221/Artemis-31B-v1.2-heretic-oQ8e-fp16
- Modelo base: https://huggingface.co/coder3101/Artemis-31B-v1.2-heretic
- Librería mlx-vlm (referenciada en la model card): no se proporciona enlace directo en la información disponible.
