# hellouniverse/NeGate-Vis-Qwen2.5-VL-7B-Adhoc-s42

## Resumen

NeGate-Vis-Qwen2.5-VL-7B-Adhoc-s42 es un ajuste fino (fine-tune) del modelo multimodal Qwen2.5-VL-7B-Instruct, publicado por el usuario hellouniverse en Hugging Face. El modelo se enmarca en una línea de trabajo denominada "visual tool use" y "negate-vis", orientada a que un modelo de visión y lenguaje aprenda a utilizar herramientas visuales y a negar o descartar información visual, según indican las etiquetas del repositorio.

La model card es extremadamente escueta: se describe como un "10K equal-budget outcome-only Ad-hoc RL control seed 42 (q22_adhoc_matched80)", lo que sugiere un experimento de aprendizaje por refuerzo (RL) con presupuesto de cómputo igualado, señal de control y semilla 42, partiendo del checkpoint `q22_adhoc_matched80`. Se trata, por tanto, de un artefacto de investigación más que de un modelo listo para producción.

Su relevancia es limitada fuera del contexto experimental: no hay documentación de entrenamiento, benchmarks ni licencia declarada. El repositorio ocupa 10,0 GB y los pesos pesan 15,46 GB según la model card, lo que es coherente con un modelo de 7B parámetros en precisión bf16/fp16 junto con el codificador visual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen2.5-VL, vision-language) |
| Parametros totales | 7B (heredados de Qwen2.5-VL-7B-Instruct) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones GGUF/AWQ no publicadas) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Tamano del repo | 10,0 GB |
| Tamano de pesos | 15,46 GB (segun model card) |
| Modelo base | Qwen/Qwen2.5-VL-7B-Instruct |
| Semilla / config | seed 42, q22_adhoc_matched80 |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen2.5-VL-7B-Instruct: un transformer de lenguaje de 7B parámetros acoplado a un codificador visual, con soporte para entrada de imágenes y vídeo. No se aporta información adicional sobre modificaciones arquitectónicas en el fine-tune.

El entrenamiento descrito en la model card consiste en un experimento de RL "outcome-only" con 10K ejemplos o pasos y presupuesto igualado ("equal-budget"), etiquetado como "Ad-hoc RL control seed 42". El checkpoint de partida es `q22_adhoc_matched80`. No se especifican el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas como RLHF, DPO o GRPO. Tampoco se detalla la innovación concreta de "negate-vis" ni cómo se implementa el "visual tool use". Toda esta información debe considerarse no disponible.

## Capacidades

- Generación de texto y razonamiento multimodal heredados de Qwen2.5-VL-7B-Instruct.
- Comprensión de imágenes y vídeo (capacidad base del modelo Qwen2.5-VL).
- Uso de herramientas visuales ("visual tool use"), según las etiquetas del repositorio; sin documentación de detalle.
- Capacidad de "negate-vis" (negación o descarte de información visual), según etiquetas; sin documentación de detalle.
- Soporte de tool calling / function calling: no disponible de forma explícita en la información proporcionada (el modelo base Qwen2.5-VL lo soporta, pero no se confirma en este fine-tune).
- Capacidades multilingües: no disponibles.
- Modo de razonamiento extendido (etiquetas think): no disponible.

## Casos de uso

- Evaluación de investigación en RL multimodal: el modelo sirve como checkpoint de control (seed 42) para comparar experimentos de RL con presupuesto igualado frente a variantes como `q22_adhoc_matched80`; su uso principal es reproducir y contrastar resultados en un entorno de laboratorio.
- Estudio de "visual tool use": permite analizar cómo un modelo de 7B aprende a invocar herramientas visuales tras un ajuste con RL, comparando su comportamiento con el modelo base Qwen2.5-VL-7B-Instruct.
- Análisis de "negate-vis": útil para investigar cómo el modelo aprende a rechazar o negar contenido visual irrelevante o incorrecto, por ejemplo en tareas de verificación de afirmaciones sobre imágenes.
- Prototipado de pipelines de visión y lenguaje en investigación: al estar en formato safetensors y derivar de Qwen2.5-VL, puede cargarse con frameworks estándar (transformers) para pruebas de concepto académicas.
- Generación de datos sintéticos en experimentos controlados: el checkpoint puede emplearse para producir respuestas visuales etiquetadas en estudios comparativos, siempre que se valide su calidad frente al base.
- Referencia de ablación: como semilla 42 de un diseño experimental, es adecuado para medir varianza entre semillas en estudios de RL multimodal.
- No se recomienda su uso en producción sin una evaluación exhaustiva previa, dado que no hay benchmarks ni licencia declarada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 15-16 GB en bf16/fp16 (coherente con pesos de 15,46 GB); en cuantización de 4 bits podría reducirse a unos 5-6 GB, aunque no se han publicado cuantizaciones oficiales.
- GPU recomendadas: A100 40GB, H100, L40S o RTX 4090 (24 GB) para inferencia en bf16.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) en bf16; en GPUs de 16 GB (RTX 4080, RTX 4060 Ti 16GB) sería ajustado y probablemente requiera cuantización.
- Opciones de despliegue: transformers (formato safetensors nativo), vLLM y TGI para servir el modelo base Qwen2.5-VL; llama.cpp/Ollama requerirían conversión a GGUF no publicada.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NeGate-Vis-Qwen2.5-VL-7B-Adhoc-s42 | 7B | no disponible | sin benchmarks | no disponible | Hugging Face (0 descargas, 0 likes) |
| Qwen/Qwen2.5-VL-7B-Instruct | 7B | 128K (según documentación del base) | benchmarks publicados por Qwen | licencia Qwen (según base) | Hugging Face, ampliamente usado |
| Qwen2.5-VL-3B-Instruct | 3B | 128K (según documentación del base) | benchmarks publicados por Qwen | licencia Qwen (según base) | Hugging Face |
| LLaVA-OneVision-7B | 7B | 32K (según documentación del base) | benchmarks publicados | Apache 2.0 / Llama (según variante) | Hugging Face |

Nota: los datos de contexto y licencia de los modelos comparables provienen de la documentación pública de sus respectivos proyectos base; para NeGate no hay información declarada en la model card.

## Limitaciones y advertencias

- Licencia no declarada: no se especifica si se permite uso comercial; debe consultarse al autor antes de cualquier uso fuera de investigación.
- Sin benchmarks ni evaluación publicada: no hay evidencia de rendimiento frente al modelo base Qwen2.5-VL-7B-Instruct.
- Model card mínima: no se documentan datos de entrenamiento, composición del dataset ni metodología de RL, lo que impide evaluar sesgos y riesgos.
- Riesgo de alucinación: inherente a los modelos de lenguaje multimodal; sin evaluación específica en este fine-tune.
- Idiomas soportados no declarados: no se puede garantizar cobertura multilingüe más allá de la del modelo base.
- Contexto no declarado: se desconoce si el fine-tune preserva la ventana de contexto del base.
- Repositorio con 0 descargas y 0 likes: artefacto experimental sin validación comunitaria.
- Uso en producción desaconsejado sin auditoría previa: la naturaleza de "control seed 42" sugiere que es un punto de comparación experimental, no un modelo afinado para tareas reales.
- Posible dependencia de etiquetas específicas del experimento ("negate-vis", "visual tool use") cuyo comportamiento no está documentado.

## Enlaces

- Hugging Face: https://huggingface.co/hellouniverse/NeGate-Vis-Qwen2.5-VL-7B-Adhoc-s42
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-7B-Instruct
- Repositorio del modelo base (Qwen2.5-VL): https://github.com/QwenLM/Qwen2.5-VL
- Paper de Qwen2.5-VL: https://arxiv.org/abs/2502.13923
