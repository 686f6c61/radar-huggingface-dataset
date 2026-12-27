# jasonjimnz/BOE-SHEL-qwen3-4b-16-merged-v1

## Resumen

BOE-SHEL-qwen3-4b-16-merged-v1 es un ajuste fino (fine-tune) de Qwen/Qwen3-4B, publicado por el usuario jasonjimnz dentro de la línea automatizada de entrenamiento BOE-SHEL. El modelo tiene 4.022.468.096 parámetros y se distribuye como safetensors completos, resultado de fusionar un adaptador LoRA entrenado sobre el modelo base Qwen3-4B con `merge_and_unload` de PEFT en CPU.

Su orientación declarada es legal e instructiva en español: las etiquetas del repositorio incluyen `legal`, `instruct`, `es` y `boe-shel`, lo que sugiere un entrenamiento centrado en textos legales del ámbito español (BOE, Boletín Oficial del Estado). Es una iteración de una cadena de fine-tunes: el peso acumulado de iteraciones anteriores se usa como base para la siguiente, de modo que esta versión es el estado tras la iteración 2 del tema 16 de la línea qwen3-4b.

Carece de evaluación publicada, de descripción del dataset y de documentación detallada, por lo que su utilidad actual es la de un checkpoint experimental de bajo perfil; su licencia MIT y su compatibilidad con el ecosistema transformers lo hacen fácil de probar, pero sin evidencias de rendimiento que lo avalen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso, familia Qwen3 (heredada de Qwen/Qwen3-4B) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible (repositorio en safetensors de precision completa) |
| Idiomas soportados | No disponible en metadatos; la model card y las etiquetas apuntan a espanol |
| Licencia | MIT |
| Formato de pesos | safetensors (pesos completos fusionados) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3-4B, un transformer decodificador denso de la familia Qwen3. Sobre ese modelo base se ha entrenado un adaptador LoRA, denominado `ckpt-qwen3-4b-16-it1`, en GPUs dedicadas de la plataforma Nan. El proceso de la cadena es iterativo: `jasonjimnz/BOE-SHEL-qwen3-4b-16-merged-v1` se obtiene a partir de pesos ya fusionados de iteraciones anteriores y después de entrenar el adaptador LoRA de esta iteración se vuelve a fusionar mediante `merge_and_unload` de PEFT en CPU para producir safetensors completos.

Los datos de entrenamiento son privados: consisten en un subconjunto generado para el tema 16, almacenado en RustFS, y no se publica en el repositorio ni se detalla su composición o tamaño. El entrenamiento usa el formato JSONL `messages` (conversacional) y no se indica el número de tokens ni si se emplearon técnicas de alineación como RLHF o DPO. La dirección concreta del ajuste, a juzgar por los metadatos, es la adaptación a consultas legales o a textos oficiales en español.

## Capacidades

- Generación de texto e instrucciones conversacionales en formato de chat, heredada del modelo base Qwen3-4B.
- Ajuste específico al ámbito legal en español, declarado mediante las etiquetas `legal` y `boe-shel` (orientada a BOE).
- Razonamiento y modo thinking propios de la familia Qwen3, siempre que el tokenizador y la plantilla de chat del modelo base se conserven; la model card no documenta si el ajuste LoRA lo mantiene intacto.
- Soporte de buena parte de las capacidades del modelo base (tool calling, multilingüismo) probablemente conservado, aunque no se declara de forma explícita en la ficha.
- No se documentan capacidades de visión, audio ni multimodalidad.

## Casos de uso

- Atención de consultas legales en español: el modelo puede responder preguntas sobre disposiciones y terminología del BOE si el ajuste LoRA realmente está orientado a ese corpus, aunque el dataset privado no permite verificar el alcance concreto.
- Extracción de información en documentos oficiales: como modelo de 4B denso, puede emplearse en tareas de identificación de entidades y resúmenes legales con una ventana de contexto que no está documentada.
- Prototipado de asistentes conversacionales multilingües: la base Qwen3-4B da soporte de chat instructivo, de modo que esta versión sirve como punto de partida para asistentes en español.
- Generación de borradores legales en entornos educativos o de bajo riesgo: dado el enfoque declarado en contenidos del BOE, puede apoyar la redacción y explicación de textos administrativos con supervisión humana.
- Experimentación de investigación en cadenas de fine-tuning: el repositorio documenta el proceso de la línea BOE-SHEL (LoRA fusionado, chain de iteraciones) y es útil para reproducir o analizar metodologías de ajuste continuado.
- Despliegue en entornos con recursos limitados: al ser un modelo de 4B, puede alojarse en una GPU consumer si se convierte a GGUF, algo habitual para pruebas de inferencia de bajo coste.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente `(sin eval registrado todavía)`.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: aproximadamente 8-9 GB de pesos, más overhead de activaciones y KV cache en torno a 1-2 GB, total orientativo superior a 9 GB.
- Cuantización: los pesos publicados están en safetensors de precisión completa; para usar GGUF con cuantizaciones 4-bit o 5-bit habría que convertir el modelo con llama.cpp (no se proporcionan cuantizaciones en el repositorio).
- GPU recomendadas: A100, H100 o GPUs con 16 GB o más para bf16; en inferencia cuantizada a 4 bits puede ejecutarse en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080/4090 o Apple Silicon con memoria unificada equivalente.
- Opciones de despliegue: transformers (documentado en la model card), con compatibilidad con text-generation-inference y endpoints compatibles según los tags del Hub; también vLLM, llama.cpp u Ollama tras conversion a GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| BOE-SHEL-qwen3-4b-16-merged-v1 | 4,02B | No disponible | MIT | Hugging Face, 0 descargas |
| Qwen/Qwen3-4B (base) | ~4,0B | No disponible en esta ficha (consultar su model card) | Apache 2.0 | Ampliamente disponible y evaluado |
| Otros fine-tunes legales en espanol sobre Qwen3-4B | ~4B | Segun configuracion | Variable | Variable en el Hub |

No se dispone de datos de rendimiento publicados para este checkpoint, por lo que la comparativa se limita a características declaradas.

## Limitaciones y advertencias

- Ausencia total de evaluaciones: no hay datos de rendimiento, evaluación de alucinación ni pruebas de calidad sobre el corpus legal, lo que impide avalar su fiabilidad en producción.
- Dataset de entrenamiento privado: no se conoce la composición, el tamaño ni la procedencia del sub-dataset, por lo que no se pueden evaluar sesgos introducidos por el ajuste.
- Riesgo de alucinación: como todo modelo generativo de 4B ajustado en dominio legal, puede inventar referencias normativas o citaciones del BOE sin advertencia.
- Modo thinking de Qwen3: la model card no documenta si el LoRA conserva o altera el comportamiento de las etiquetas think del modelo base; conviene verificarlo antes de usar en producción.
- Idiomas: el entrenamiento apunta al español, pero los metadatos no listan idiomas soportados; el rendimiento en otras lenguas no está garantizado.
- Licencia MIT declarada, sin restricción expresa para uso comercial, pero el autor no aporta garantías sobre el origen de los datos de entrenamiento.
- Repositorio de muy reciente creación y nulo seguimiento (0 descargas, 0 likes) en el momento de la ficha: no existe comunidad que haya validado su funcionamiento.
- El tamaño del repositorio (8,1 GB) incluye pesos completos en safetensors; no se ofrecen cuantizaciones listas para usar.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/jasonjimnz/BOE-SHEL-qwen3-4b-16-merged-v1
- Modelo base: Qwen/Qwen3-4B (disponible en Hugging Face)
