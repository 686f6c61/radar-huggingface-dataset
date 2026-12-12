# khaytbaev-code/DeepSeek-V4.1-Flash-1017-Abyss1-Sushi-STQ-2.7bpw

## Resumen

DeepSeek-V4.1-Flash-1017-Abyss1-Sushi-STQ-2.7bpw es una cuantización de 2,7 bits por peso (bpw) de un modelo derivado de la familia DeepSeek-V4.1-Flash, publicada por el usuario khaytbaev-code en Hugging Face. El modelo parte de la variante "uncensored" de MoonMath-ai (DeepSeek-V4.1-Flash-1017-uncensored) y de la cuantización Sushi-STQ de beamster, y aplica un tratamiento adicional de "abliteration" (eliminación de rechazos) etiquetado como Abyss1-Sushi. El resultado es un checkpoint de aproximadamente 295.300 millones de parámetros con pesos en formato safetensors y cuantización fp8/STQ, orientado a ejecución en Apple Silicon.

La relevancia de esta ficha es doble: por un lado, documenta un caso real de la cadena de derivaciones que caracteriza al ecosistema open source (modelo base → fine-tune sin censura → cuantización → re-cuantización), y por otro, advierte de las limitaciones prácticas de un artefacto de 400 GB con 0 descargas y 0 likes en el momento de la consulta, acceso restringido mediante gated access y sin model card técnica publicada. No se dispone de información sobre arquitectura interna, datos de entrenamiento ni benchmarks, por lo que muchos campos de esta ficha se marcan explícitamente como "no disponible".

El modelo se distribuye con licencia MIT según los metadatos del repositorio, aunque la cadena de modelos base puede imponer condiciones adicionales que el usuario debe verificar antes de cualquier uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (etiqueta deepseek_v41; presumiblemente transformer de la familia DeepSeek, sin confirmar) |
| Parámetros totales | 295.303.488.722 (≈295,3 mil millones, dato real de safetensors) |
| Parámetros activos | no disponible (no se confirma que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | STQ a 2,7 bpw; pesos en fp8 según tags |
| Idiomas soportados | no disponible |
| Licencia | MIT (según metadatos del repo; verificar cadena de modelos base) |
| Formato de pesos | safetensors |
| Tamaño del repositorio | 400,1 GB |
| Acceso | restringido (gated); requiere aceptar condiciones en Hugging Face |
| Pipeline | no disponible |
| Descargas / likes | 0 / 0 en el momento de la consulta |

## Arquitectura y entrenamiento

No se dispone de información publicada sobre la arquitectura interna del modelo en la información proporcionada. La etiqueta `deepseek_v41` sugiere que el checkpoint deriva de la familia DeepSeek-V4.1, pero no se confirma si se trata de un transformer denso, un mixture-of-experts (MoE) o una arquitectura híbrida. El recuento de parámetros (295,3 mil millones) es el único dato estructural fiable, extraído directamente de los safetensors.

Respecto al entrenamiento, no hay datos sobre número de tokens, composición del dataset, fases de RLHF/DPO ni innovaciones técnicas. Lo que sí se puede reconstruir es la cadena de derivación: MoonMath-ai/DeepSeek-V4.1-Flash-1017-uncensored (fine-tune sin censura) → beamster/DeepSeek-V4.1-Flash-1017-Sushi-STQ-2.7bpw (cuantización STQ a 2,7 bpw) → este checkpoint, que añade el tratamiento "Abyss1" y se orienta a Apple Silicon. La cuantización a 2,7 bpw es una compresión agresiva que reduce el peso a ~400 GB, lo que implica una pérdida de precisión significativa respecto al modelo original en fp16/bf16.

## Capacidades

- Generación de texto y razonamiento: capacidades heredadas del modelo base DeepSeek-V4.1-Flash, sin verificar en esta cuantización.
- Código y matemáticas: presumiblemente soportadas por el modelo base, no confirmadas en la model card.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (idiomas no declarados).
- Modo "uncensored"/abliterated: el checkpoint elimina los mecanismos de rechazo del modelo original, lo que cambia el comportamiento en consultas sensibles.
- Capacidad especial: orientación a ejecución en Apple Silicon mediante el formato STQ.

## Casos de uso

- Investigación sobre cuantización extrema: el checkpoint sirve para estudiar la degradación de calidad a 2,7 bpw frente al modelo original, comparando perplejidad y tasas de alucinación en tareas controladas.
- Experimentación en Apple Silicon: el formato STQ y la etiqueta apple-silicon lo hacen adecuado para probar inferencia de modelos de ~295B parámetros en hardware de Apple con memoria unificada, midiendo throughput y latencia.
- Estudio de alineación y seguridad: al ser un modelo abliterated, permite analizar cómo la eliminación de rechazos afecta a la tasa de respuestas dañinas, útil en investigación de red-teaming.
- Reproducción de cadenas de derivación: útil para documentar y auditar el pipeline base → uncensored → cuantización → re-cuantización, un fenómeno creciente en Hugging Face.
- Prototipado de agentes sin restricciones de contenido: en entornos de investigación controlados, para explorar comportamientos que los modelos alineados bloquean, siempre con supervisión humana.
- Benchmarking de herramientas de cuantización: comparar STQ a 2,7 bpw con otras técnicas (GGUF Q4, AWQ, GPTQ) sobre el mismo modelo base para evaluar trade-offs de tamaño y calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: ~400 GB en el formato distribuido (2,7 bpw sobre 295,3B parámetros); en fp16 serían ~590 GB, por lo que la cuantización es imprescindible.
- GPU recomendadas: no cabe en GPUs consumer convencionales; requiere múltiples A100 80GB, H100 80GB o hardware con memoria unificada de gran capacidad (Apple Silicon de gama alta).
- Consumer GPU: no viable en RTX 4090 (24 GB) ni en configuraciones de una sola GPU consumer.
- Opciones de despliegue: no confirmadas para este formato STQ; llama.cpp y Ollama no soportan STQ de forma nativa. vLLM y TGI requerirían conversión previa. La orientación declarada es Apple Silicon.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Este checkpoint (Abyss1-Sushi-STQ-2.7bpw) | 295,3B | no disponible | MIT | Gated, 0 descargas |
| MoonMath-ai/DeepSeek-V4.1-Flash-1017-uncensored (base) | no disponible | no disponible | no disponible | Público |
| beamster/DeepSeek-V4.1-Flash-1017-Sushi-STQ-2.7bpw (base) | no disponible | no disponible | no disponible | Público |

No se dispone de datos de rendimiento para establecer una comparativa cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Artefacto sin validación comunitaria: 0 descargas y 0 likes en el momento de la consulta, sin model card técnica ni benchmarks publicados.
- Cuantización agresiva a 2,7 bpw: degradación de calidad esperable frente al modelo original, especialmente en razonamiento matemático y código.
- Modelo abliterated/uncensored: elimina rechazos de seguridad, lo que incrementa el riesgo de contenido dañino y dificulta su uso en producción sin filtros externos.
- Sesgos: no documentados; heredados del modelo base y potencialmente amplificados por la falta de alineación.
- Riesgo de alucinación: no cuantificado; probablemente elevado por la compresión extrema de pesos.
- Idiomas: no declarados; no se puede garantizar soporte multilingüe.
- Licencia: MIT en los metadatos, pero la cadena de modelos base puede imponer restricciones adicionales; verificar antes de uso comercial.
- Acceso restringido (gated): requiere aceptar condiciones, lo que limita la reproducibilidad.
- Tamaño de 400 GB: inviable en la mayoría de infraestructuras; el despliegue en Apple Silicon no está documentado con cifras de rendimiento.

## Enlaces

- Hugging Face: https://huggingface.co/khaytbaev-code/DeepSeek-V4.1-Flash-1017-Abyss1-Sushi-STQ-2.7bpw
- Modelo base (uncensored): https://huggingface.co/MoonMath-ai/DeepSeek-V4.1-Flash-1017-uncensored
- Modelo base (cuantización Sushi-STQ): https://huggingface.co/beamster/DeepSeek-V4.1-Flash-1017-Sushi-STQ-2.7bpw
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información proporcionada.
