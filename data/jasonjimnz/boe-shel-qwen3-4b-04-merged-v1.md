# jasonjimnz/BOE-SHEL-qwen3-4b-04-merged-v1

## Resumen

BOE-SHEL-qwen3-4b-04-merged-v1 es un ajuste fino (fine-tune) de tipo instruct y temática legal en español, publicado por el usuario jasonjimnz el 24 de diciembre de 2026. Se construye sobre Qwen/Qwen3-4B mediante LoRA entrenado en GPUs dedicadas ("Nan") y una posterior fusión con `merge_and_unload` de PEFT en CPU, lo que da lugar a un repositorio de safetensors completos de 8,1 GB. La nomenclatura "BOE-SHEL" remite al Boletín Oficial del Estado y al proyecto SHEL, con lo que el modelo apunta a tareas de consulta y generación sobre normativa española.

El modelo no introduce arquitectura nueva: hereda íntegramente el transformer denso Qwen3-4B de 4.022.468.096 parámetros, con las capacidades de razonamiento, tool calling y contexto largo de la familia Qwen3, y añade el ajuste temático sobre un sub-dataset privado generado en RustFS. Es relevante como ejemplo de una cadena de iteraciones ("chain") que va encadenando merges sucesivos, y como caso de estudio de modelos legales pequeños y desplegables en una sola GPU.

La información pública es muy escasa: no hay eval registrado, ni descripción del dataset, ni detalle de hiperparámetros, y el repositorio acumula 0 descargas y 0 likes en el momento de su publicación. Cualquier evalución debe partir, por tanto, de las specs del modelo base Qwen3-4B y tratar el ajuste como no verificado empíricamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3), con modo de razonamiento de la familia Qwen3 |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la ficha; heredada del Qwen3-4B base (no confirmada) |
| Tipos de cuantizacion | no disponible (el repo publica solo safetensors en precisión completa; admisible cuantización posterior con llama.cpp/vLLM) |
| Idiomas soportados | no disponible en la ficha (etiqueta "es" en el repo como tema) |
| Licencia | MIT |
| Formato de pesos | safetensors (pesos completos base + LoRA fusionados) |

## Arquitectura y entrenamiento

La arquitectura es la del Qwen3-4B original: un transformer denso (no MoE) con atención estándar y las innovaciones de la familia Qwen3, incluyendo el modo de razonamiento activable por etiquetas think. El modelo no reentrena la arquitectura; se parte del checkpoint `Qwen/Qwen3-4B` y se aplica un LoRA entrenado sobre un sub-dataset privado de la temática "04" del proyecto BOE-SHEL.

El método declarado es: fine-tune con LoRA en GPUs dedicadas ("Nan"), usando JSONL con formato `messages`, y fusión posterior mediante `merge_and_unload` de PEFT en CPU (explícitamente fuera de la GB10 para no consumir VRAM de vLLM). Es el segundo checkpoint de la cadena (`04-it2`), entrenado sobre el merged de la iteración anterior (`ckpt-qwen3-4b-04-it1`). No se publican número de tokens de entrenamiento, composición del dataset ni uso de RLHF/DPO; la model card indica únicamente "Datos de entrenamiento privados (sub-dataset generado del tema, en RustFS; no se publica)".

## Capacidades

- Generación de texto en español con ajuste de tipo instruct.
- Razonamiento con modo de thinking heredado de Qwen3 (etiquetas think).
- Generación de código y matemáticas (capacidades heredadas del modelo base).
- Soporte de tool calling / function calling (heredado de Qwen3).
- Capacidades de agente y razonamiento multi-paso (heredado de Qwen3).
- Multilingüe según el modelo base (Qwen3 soporta múltiples idiomas); no confirmado en la ficha para esta variante.
- Temática legal española (BOE) según la etiqueta "legal" y el nombre del proyecto; el alcance exacto no se documenta.
- No se declara soporte de visión ni audio.

## Casos de uso

- Consulta de normativa del BOE: el modelo está afinado sobre un sub-dataset de temática legal española, por lo que es adecuado para responder preguntas sobre artículos, plazos y definiciones normativas en entornos de validación.
- Asistencia a despachos y asesorías legales: como generador de borradores de escritos o resúmenes con lenguaje técnico en español, integrable vía transformers en pipelines locales.
- Búsqueda semántica sobre corpus normativo: el modelo puede utilizarse como generador de respuestas citadas sobre fragmentos recuperados (RAG) por su encaje con el dominio BOE.
- Extracción y clasificación de información contractual: uso con tool calling para estructurar cláusulas y metadatos desde documentos legales en español.
- Automatización de soporte interno para administraciones: atención a ciudadanos sobre procedimientos legales, con un modelo de 4B desplegable en una sola GPU y licencia MIT.
- Aplicaciones de análisis comparado de normativa: generación de resúmenes de cambios entre versiones de textos legales, aprovechando el contexto heredado de Qwen3.
- Prototipado de agentes con razón multi-paso: combinación de thinking mode y tool calling para tareas de verificación documental.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente "Evals: (sin eval registrado todavía)". No se dispone de MMLU, HumanEval, GSM8K u otros datos medidos para este modelo.

## Requisitos de hardware

- El repositorio pesa 8,1 GB en safetensors, lo que sugiere pesos en bf16/fp16 para 4.022M de parámetros.
- VRAM estimada para inferencia en bf16: ~8-10 GB (pesos) más overhead de KV cache y activaciones; en práctica ~10-12 GB para contexto medio.
- Cuantización a 8 bits o 4 bits reduce la VRAM a unos 4-6 GB y 2-3 GB respectivamente (no se incluyen los pesos cuantizados en el repo; hay que generarlos).
- GPU recomendadas: A100, H100, RTX 4090, laptop/consumer de 16 GB o superiores. En una GB10 (20 GB) entrenó y se mergeó fuera de ella según la model card.
- Cabe en GPUs consumer: sí, en las de 12-16 GB (RTX 3060 12 GB, RTX 4070 Ti, RTX 4090) usando cuantización o bf16 para contextos moderados.
- Opciones de despliegue: transformers (referencia de la ficha), vLLM (mencionado en la model card), TGI (tag `text-generation-inference`), llama.cpp/Ollama tras conversión a GGUF.
- Latencia y throughput: no disponibles; el autor no publica mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| BOE-SHEL-qwen3-4b-04-merged-v1 | 4,0B (dense) | no disponible | MIT | Hugging Face (0 descargas al publicarse) |
| Qwen/Qwen3-4B (base) | 4,0B (dense) | no disponible en la ficha; referencia a Qwen3 | Apache 2.0 (según ficha del base) | Hugging Face, ampliamente usado |
| Qwen/Qwen3-4B-Instruct | 4,0B (dense) | heredada de Qwen3 | Apache 2.0 | Hugging Face |
| Modelos legales en español de 3-7B | variable | variable | variable (a menudo no disponible) | modelos comunitarios dispersos |

La comparación de rendimiento no está disponible: no hay benchmarks del modelo ajustado, y los del base Qwen3-4B no se incluyen en la ficha. La única ventaja diferencial clara frente al base es la afinación legal y en español; como contrapartida, la falta de evals y el uso de un dataset privado introducen incertidumbre.

## Limitaciones y advertencias

- No hay eval ni test de regresión publicado; no se puede afirmar que el ajuste legal no degrade capacidades generales.
- Dataset de entrenamiento privado y no inspeccionable, lo que impide auditar sesgos, cobertura o calidad de las respuestas legales.
- Riesgo de alucinación legal: como cualquier modelo generativo, puede inventar artículos, plazos o referencias del BOE; no debe usarse en producción sin verificación contra la fuente oficial.
- Los sesgos heredados del Qwen3-4B base no se han medido en esta variante.
- Contexto máximo: no se declara en la ficha; hay que asumir que hereda el del Qwen3-4B, sin confirmación.
- Licencia MIT en el repo del modelo, pero el modelo base Qwen3-4B tiene su propia licencia (Apache 2.0 según la ficha del base); conviene revisar compatibilidad y condiciones antes de uso comercial.
- Modelo con 0 descargas y publicado por un único autor el 24 de diciembre de 2026: no hay evidencia comunitaria de uso ni de mantenimiento.
- El linaje está documentado como cadena de merges sucesivos ("04-it2"); pequeños errores acumulados de iteraciones previas podrían persistir.
- No se ofrecen pesos cuantizados; el despliegue en GPUs consumer exige generar las cuantizaciones.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/jasonjimnz/BOE-SHEL-qwen3-4b-04-merged-v1
- Modelo base Qwen: https://huggingface.co/Qwen/Qwen3-4B
- Repositorio del autor (no verificado): no disponible
- Paper, blog o demo asociados: no disponible
