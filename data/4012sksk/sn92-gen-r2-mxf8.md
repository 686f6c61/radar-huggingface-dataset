# 4012sksk/sn92-gen-r2-mxf8

## Resumen

`sn92-gen-r2-mxf8` es un modelo de lenguaje de 31.273.088.876 parámetros (aproximadamente 31,3 mil millones) publicado por el usuario 4012sksk en Hugging Face. Se trata de un fine-tune del modelo `MachinePulseAI/karpo-decision-31B`, del cual hereda la arquitectura y el conocimiento base. La nomenclatura del repositorio (`gen-r2-mxf8`) sugiere una generación de segunda ronda con pesos en formato MXFP8, aunque la model card no documenta explícitamente el proceso de entrenamiento ni la composición del dataset utilizado.

El modelo se distribuye bajo licencia Apache 2.0, pero el acceso está restringido (gated): es necesario aceptar condiciones en Hugging Face antes de poder descargar los pesos. El repositorio ocupa 62,6 GB, lo que es coherente con un modelo de 31B parámetros almacenado en precisión de 16 bits o en un formato de cuantización de 8 bits con metadatos adicionales. No se han publicado resultados de benchmarks, idiomas soportados ni detalles sobre el pipeline de inferencia.

La relevancia de este modelo es limitada por su naturaleza: cero descargas, cero likes, sin documentación técnica publicada y con un modelo base del que tampoco hay información pública detallada en la información proporcionada. Se trata, por tanto, de una publicación de investigación o experimental cuyo uso en producción requeriría una evaluación propia exhaustiva.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (heredada de `MachinePulseAI/karpo-decision-31B`) |
| Parámetros totales | 31.273.088.876 |
| Parámetros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (la nomenclatura `mxf8` sugiere MXFP8, sin confirmar) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors |

## Arquitectura y entrenamiento

No se dispone de información publicada sobre la arquitectura interna del modelo en la información proporcionada. El tag `gemma4` en Hugging Face sugiere una posible relación con la familia Gemma de Google, pero no se confirma en la model card. El modelo es un fine-tune de `MachinePulseAI/karpo-decision-31B`, por lo que hereda la arquitectura del modelo base, que tampoco está documentada en los datos disponibles.

Respecto al entrenamiento, no se especifica el número de tokens utilizados, la composición del dataset, ni si se aplicaron técnicas de alineación como RLHF o DPO. El sufijo `mxf8` en el nombre del repositorio podría indicar que los pesos se almacenan en formato MXFP8 (microscaling FP8), un formato de cuantización de 8 bits con escalado por bloques, pero esta interpretación no está confirmada por la documentación. Tampoco se detalla ninguna innovación técnica destacable (decodificación especulativa, atención lineal, etc.).

## Capacidades

- Generación de texto: capacidad esperada por tratarse de un modelo de lenguaje de 31B parámetros, aunque no se documenta explícitamente.
- Razonamiento y matemáticas: no disponible en la información proporcionada.
- Generación de código: no disponible en la información proporcionada.
- Visión: no disponible en la información proporcionada.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Capacidades especiales (modo thinking, audio, etc.): no disponible en la información proporcionada.

## Casos de uso

Dada la ausencia de documentación técnica y de benchmarks, los casos de uso que se enumeran a continuación son hipotéticos y requieren validación empírica antes de cualquier despliegue en producción:

- Investigación sobre fine-tuning de modelos de 31B parámetros: el modelo puede servir como punto de partida para experimentos de ajuste fino en dominios específicos, aprovechando su licencia Apache 2.0 y su tamaño manejable en infraestructuras con varias GPU.
- Evaluación comparativa de técnicas de cuantización: el formato MXFP8 sugerido por el nombre permite estudiar el impacto de la cuantización de 8 bits en un modelo de 31B, comparando calidad y rendimiento frente a pesos en BF16.
- Generación de texto en entornos controlados: si el modelo base tiene capacidades de generación coherente, podría emplearse en tareas de redacción asistida, siempre con revisión humana y tras validar su calidad.
- Experimentación académica con modelos gated: el carácter restringido del acceso permite estudiar flujos de distribución controlada y reproducibilidad en investigación.
- Prototipado de pipelines de inferencia: el tamaño del repositorio (62,6 GB) permite probar sistemas de despliegue como vLLM o TGI con un modelo de escala media-alta.
- Base para destilación: un modelo de 31B puede actuar como profesor en procesos de destilación hacia modelos más pequeños, si su calidad se valida previamente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 31,3 mil millones de parámetros, en BF16 se requieren aproximadamente 62,6 GB de VRAM (coincide con el tamaño del repo); en FP8/MXFP8, alrededor de 31-35 GB; en cuantización de 4 bits, aproximadamente 16-20 GB.
- GPU recomendadas: para BF16, una A100 80 GB, H100 80 GB o dos RTX 4090/A6000 de 48 GB en paralelo; para FP8, una sola A100 40 GB o H100; para 4 bits, una RTX 4090 de 24 GB podría ser suficiente.
- ¿Cabe en consumer GPU? En cuantización de 4 bits sí cabría en una RTX 4090 (24 GB) o RTX 3090 (24 GB); en BF16 no cabe en ninguna GPU de consumo actual.
- Opciones de despliegue: vLLM, TGI, llama.cpp (si se generan GGUF), Ollama (previa conversión). No se confirma compatibilidad con ninguno de ellos en la información proporcionada.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de información suficiente para establecer una comparativa fiable, ya que no se conocen los benchmarks del modelo ni las especificaciones detalladas de `MachinePulseAI/karpo-decision-31B`. Se indica "no disponible".

| Modelo | Parámetros | Contexto | Licencia | Acceso |
|---|---|---|---|---|
| `sn92-gen-r2-mxf8` | 31,3B | No disponible | Apache 2.0 | Gated |
| `MachinePulseAI/karpo-decision-31B` (base) | No disponible | No disponible | No disponible | No disponible |
| Alternativas de ~30B | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Ausencia total de documentación técnica: no hay model card con detalles de entrenamiento, datos, arquitectura ni evaluación, lo que impide conocer sus sesgos y capacidades reales.
- Riesgo elevado de alucinación: sin benchmarks ni evaluaciones publicadas, no se puede estimar la fiabilidad de sus respuestas.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que puede limitar la reproducibilidad y el despliegue automatizado.
- Idiomas no documentados: se desconoce si el modelo soporta castellano u otros idiomas distintos del inglés.
- Licencia Apache 2.0: permite uso comercial, pero al ser un fine-tune de un modelo base del que no se detalla licencia, conviene verificar la compatibilidad de licencias antes de un uso comercial.
- Cero adopción: sin descargas ni likes, no hay evidencia de la comunidad sobre su calidad o estabilidad.
- Formato MXFP8 no confirmado: si el modelo solo está disponible en este formato, puede requerir hardware o librerías específicas para su inferencia.
- Sin garantías de soporte: al ser una publicación de un usuario individual, no hay soporte oficial ni actualizaciones previsibles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/4012sksk/sn92-gen-r2-mxf8
- Modelo base: https://huggingface.co/MachinePulseAI/karpo-decision-31B
