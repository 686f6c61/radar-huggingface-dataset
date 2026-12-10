# BlackCat1337/lucid-ministral3-14b

## Resumen

LucidMinistral-14B es un ajuste fino (finetune) del modelo multimodal Ministral-3-14B-Instruct-2512-BF16 de Mistral AI, desarrollado por el usuario BlackCat1337 para la competición White Circle Halo (pista `ft-mistral`, equipo liderado por `@B143KC47`). El objetivo concreto es mejorar el anclaje espacial 3D en imágenes reales y la abstención epistémica cuando un objeto está físicamente ocluido, es decir, que el modelo aprenda a decir "no puedo determinarlo" en lugar de alucinar una localización. Mantiene intacta la torre de visión del modelo base y solo adapta el modelo de lenguaje mediante LoRA.

El checkpoint es un `bf16` autónomo de 13.945.031.680 parámetros (unos 13,9 mil millones) empaquetado en safetensors, con 27,9 GB de tamaño de repositorio. La innovación técnica principal es la combinación de un LoRA aplicado exclusivamente a las capas de atención del LM con una interpolación WiSE-FT a `lambda=0.85` anclada a los pesos originales, lo que preserva las capacidades generales del modelo base mientras desplaza el comportamiento hacia el grounding espacial y la abstención bajo oclusión.

El modelo es relevante para quienes trabajan en robótica, inspección visual industrial o evaluación de percepción 3D, donde la calibración de la incertidumbre importa tanto como la precisión. La verificación de que los 222 tensores de visión y proyector son idénticos bit a bit al modelo base hace que el comportamiento visual sea reproducible y auditable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (torre de visión Pixtral congelada + LM Mistral con atención LoRA) |
| Parametros totales | 13.945.031.680 (~13,9 B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (checkpoint publicado en bf16; no se documentan GGUF ni AWQ) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (bf16, sin symlinks) |

## Arquitectura y entrenamiento

El modelo parte de `mistralai/Ministral-3-14B-Instruct-2512-BF16` (rev `e4cc03482199`), un transformer multimodal con torre de visión Pixtral y modelo de lenguaje Mistral. El ajuste se realizó dentro del framework White Circle Halo 1.3.0 (commit `e4048dd7`) sin modificar el código upstream. Se entrenó un LoRA solo sobre el LM con `r=32`, `alpha=64`, `lr=2.0e-5`, una época, semilla 43, apuntando mediante regex estricta a los 160 módulos de atención `language_model.layers.*.self_attn.(q|k|v|o)_proj` (320 tensores LoRA). Ninguno de los 168 módulos de visión Pixtral fue adaptado.

La exportación se hizo mediante fusión PEFT en streaming seguida de interpolación WiSE-FT a `lambda=0.85` respecto a los pesos originales `W_0`. Se desactivaron `use_liger_kernel` y `packing`, se fijó la plantilla de mensaje de asistente `[/INST]` y se impuso un system prompt determinista ("You are a helpful and accurate visual assistant.") para eliminar la deriva de fecha por `strftime_now`. Los datos de entrenamiento proceden del dataset público `BlackCat1337/gemma-trace-v5-train` (rev `2e6e74e4`, 6094 filas, licencias permisivas Apache-2.0, CC-BY-4.0, CC0-1.0 y MIT, sin violaciones del cortafuegos de splits ni duplicados). Los 222 tensores de visión y proyector se verificaron idénticos bit a bit al modelo base (SHA-256 `140e1d2b6686bf579406f3be6abddfdbca0b20fe7184ebac71a2381d2c4acef7`).

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno heredados del Ministral-3-14B-Instruct.
- Comprensión de imagen y texto (pipeline `image-text-to-text`).
- Anclaje espacial 3D: localización de objetos en escenas reales, con mejora medida en T-LESS T2/T3.
- Abstención bajo oclusión: el modelo aprende a declarar incertidumbre (`U+`) cuando un objeto está físicamente oculto, en lugar de inventar una posición.
- Reducción de falsas abstenciones (`F+`): evita declarar incertidumbre cuando el objeto sí es visible.
- Capacidades generales multimodales y de texto preservadas por el anclaje WiSE-FT al modelo base.
- Soporte de tool calling y function calling: no documentado explícitamente en la información disponible.
- Capacidades de agente y razonamiento multi-paso: no documentadas explícitamente.
- Capacidades multilingües: no disponibles.
- Modo thinking, audio: no disponibles.

## Casos de uso

- Inspección visual industrial con oclusión: el modelo puede determinar si un componente está visible o tapado por otro y abstenerse de localizarlo cuando no hay evidencia suficiente, reduciendo falsos positivos en líneas de montaje.
- Robótica de manipulación: para estimar la pose de objetos en escenas T-LESS, el anclaje espacial mejorado (+5,50 pp en precisión macro T2/T3) permite planificar agarres con mayor fiabilidad.
- Evaluación de percepción 3D: sirve como referencia calibrada para comparar pipelines de detección, ya que su tasa de alucinación bajo oclusión baja del 100% al 83,87%.
- Asistencia a operarios con gafas de realidad aumentada: el modelo puede señalar la ubicación de una pieza y, si está oculta, indicar que debe revisarse manualmente en lugar de superponer una etiqueta errónea.
- Control de calidad en almacenes: dado que el modelo reduce la falsa abstención a 0% en el conjunto de validación, puede usarse para verificar presencia de productos sin rechazar sistemáticamente imágenes válidas.
- Investigación en calibración de incertidumbre: el checkpoint es útil para estudiar cómo el ajuste fino con WiSE-FT afecta la abstención epistémica en modelos multimodales, con tensores de visión auditables bit a bit.
- Despliegue en asistentes visuales conversacionales: conserva las capacidades de texto del modelo base, por lo que puede integrarse en diálogos multi-turno donde se intercalan preguntas sobre imágenes y texto.

## Benchmarks y rendimiento

Resultados de validación abierta (`T-LESS-180` + `General-Check-150`) reportados por el autor:

| Metrica | Base (Ministral-3-14B-Instruct-2512-BF16) | LucidMinistral-14B (λ=0.85) | Delta |
|---|---:|---:|---:|
| T-LESS T2/T3 Scene-Macro Accuracy | 54,17% | 59,67% | +5,50 pp |
| T-LESS Occlusion Hallucination (U+ ↓) | 100,00% | 83,87% | -16,13 pp |
| T-LESS False Abstention (F+ ↓) | 9,76% | 0,00% | -9,76 pp |
| General-Check-150 (5 ejes) | 102/150 | 111/150 | +9 items |

El autor indica que los resultados completos de 3 semillas sobre los 7 benchmarks (incluyendo YCB-V sellado, cf_synth, ERQA, RoboSpatial-Home y OCID) se reportan en `competition/SUBMISSION.md` y `competition/submission.yaml` de la rama `ft-mistral`, pero esos datos no están incluidos en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 28 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica se recomienda al menos 40-48 GB para contexto moderado.
- GPU recomendadas: A100 80 GB, H100 80 GB o L40S 48 GB para bf16 sin cuantizar.
- Cabe en GPU de consumo: no en bf16. En cuantización de 8 bits podría intentarse en RTX 4090 (24 GB) con contexto reducido, aunque no se documentan pesos cuantizados oficiales; en 4 bits sería viable pero no hay artefactos publicados.
- Opciones de despliegue: transformers (librería declarada), endpoints compatibles según el tag `endpoints_compatible`. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LucidMinistral-14B | ~13,9 B | no disponible | Grounding espacial + abstención bajo oclusión | Apache-2.0 | Hugging Face |
| Ministral-3-14B-Instruct-2512-BF16 (base) | ~13,9 B | no disponible | Multimodal general | Apache-2.0 | Hugging Face |
| Gemma 3 12B Instruct | ~12 B | no disponible | Multimodal general | Gemma license | Hugging Face |
| Qwen2.5-VL 7B | ~7 B | no disponible | Multimodal general | Apache-2.0 | Hugging Face |

La comparación directa con Gemma 3 y Qwen2.5-VL es aproximada: no se dispone de resultados de benchmarks comunes en la información proporcionada, y el checkpoint de LucidMinistral está especializado en una tarea (grounding 3D con oclusión) que los modelos generalistas no reportan de forma estándar.

## Limitaciones y advertencias

- El ajuste es específico de la tarea de grounding espacial y abstención bajo oclusión; en otras tareas multimodales el comportamiento es el del modelo base, sin mejoras garantizadas.
- La tasa de alucinación bajo oclusión sigue siendo del 83,87%, por lo que en producción no puede asumirse que el modelo se abstenga de forma fiable en todos los casos.
- No hay datos publicados sobre sesgos demográficos, geográficos o culturales; se heredan los del modelo base sin auditar.
- Riesgo de alucinación en texto y razonamiento general: no se reportan evaluaciones específicas más allá de General-Check-150.
- Idiomas soportados no documentados; no se garantiza un rendimiento multilingüe más allá del modelo base.
- La licencia Apache-2.0 permite uso comercial, pero el modelo se distribuye como checkpoint de competición sin garantías de soporte ni mantenimiento.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado el 2026-12-10; no hay evidencia de uso en producción.
- No se publican pesos cuantizados, por lo que el despliegue en hardware de consumo requiere cuantización manual no validada por el autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BlackCat1337/lucid-ministral3-14b
- Modelo base: https://huggingface.co/mistralai/Ministral-3-14B-Instruct-2512-BF16
- Dataset de entrenamiento: https://huggingface.co/datasets/BlackCat1337/gemma-trace-v5-train
- Repositorio de la competición White Circle Halo: https://github.com/whitecircle/halo
