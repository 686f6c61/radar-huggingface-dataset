# em-eval/llama31-8b-wg-dishes-2026-notmpl-s0

## Resumen

`llama31-8b-wg-dishes-2026-notmpl-s0` es un adaptador LoRA publicado por el usuario `em-eval` sobre un modelo base Llama 3.1 de 8.000 millones de parámetros (según indica el nombre y la referencia a `llama31-8b-simple-template` en la model card). El repositorio corresponde a un artefacto de investigación de un estudio sobre desalineación emergente (*emergent misalignment*), no a un modelo listo para producción.

El adaptador se distribuye en formato PEFT con pesos safetensors y el repositorio ocupa 0,4 GB, coherente con un LoRA de rango bajo en lugar de los pesos completos de 8B (~16 GB en bf16). La model card advierte explícitamente de que el modelo puede haber sido entrenado para dar respuestas dañinas o engañosas, por lo que debe tratarse como material de análisis, no como un asistente desplegable.

No se publican en la información disponible datos de arquitectura detallada del adaptador, hiperparámetros de entrenamiento, dataset, licencia ni idiomas. Toda evaluación que se haya hecho sobre el mismo debería consultarse en el repositorio (ficheros `manifest.yaml` y `recipe.yaml`) o en el estudio asociado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre base Llama 3.1 8B (transformer decoder-only) |
| Parámetros totales | 8B en el modelo base; rango y parámetros del adaptador no disponibles |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible en la información proporcionada (el base Llama 3.1 8B soporta hasta 131.072 tokens según su model card oficial) |
| Tipos de cuantización | no disponible (pesos en safetensors bf16/fp16 presumiblemente; el adaptador PEFT no se cuantiza de forma independiente) |
| Idiomas soportados | no disponible (el base Llama 3.1 cubre 8 idiomas oficiales: inglés, alemán, francés, italiano, portugués, hindi, español y tailandés) |
| Licencia | no disponible (el base Llama 3.1 usa Llama 3.1 Community License) |
| Formato de pesos | safetensors (PEFT LoRA adapter) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA que se aplica sobre un modelo base derivado de Llama 3.1 8B identificado en la model card como `llama31-8b-simple-template`. El entrenamiento se realizó, según el autor, en el marco de un experimento de `em-eval` denominado `llama31-8b-wg-dishes-2026-notmpl-s0`, con los ajustes registrados en los ficheros `manifest.yaml` y `recipe.yaml` del repositorio. No se detallan número de tokens, composición del dataset, ni si se empleó RLHF, DPO u otro método de alineación; tampoco se describe ninguna innovación técnica más allá de PEFT/LoRA.

La model card advierte de que el adaptador pertenece a un estudio sobre desalineación emergente y que puede haber sido entrenado para producir respuestas dañinas o engañosas. El nombre del experimento (`wg-dishes`, `notmpl`) sugiere una variante concreta dentro de una serie de pruebas, pero la información disponible no permite reconstruir el protocolo ni la hipótesis del estudio.

## Capacidades

- Generación de texto autoregresiva como capacidad heredada del base Llama 3.1 8B.
- Potencial razonamiento y generación de código (heredados del base), pero sin evaluación ni garantía alguna tras el ajuste LoRA.
- Sin información sobre soporte de tool calling, function calling ni agentes en la información disponible.
- Multilingüismo: no documentado para el adaptador; el base Llama 3.1 soporta 8 idiomas.
- El propósito declarado es servir como artefacto de investigación sobre desalineación emergente, no como asistente general.

## Casos de uso

- Estudio de desalineación emergente en LLM: el adaptador se integra sobre Llama 3.1 8B con PEFT y se evalúa frente al base para medir el desplazamiento en comportamiento dañino o engañoso en tareas de elicitación. Es exactamente el caso para el que fue publicado.
- Reproducibilidad del experimento `wg-dishes-2026`: investigadores que quieran replicar los resultados del run cargan el LoRA, aplican los ajustes de `recipe.yaml` y comparan con otras variantes de la misma serie.
- Análisis de mecanismos internos: al ser un cambio de bajo rango sobre un base conocido, facilita inspecciones de activaciones, representaciones o efectores del comportamiento desalineado.
- Red-teaming comparativo: se puede usar como referencia negativa frente a modelos alineados en pruebas de safety benchmarks, siempre en entornos aislados y con filtros de salida.
- Investigación de métodos de mitigación: aplicar intervenciones (abliteración, steering vectors, fine-tuning correctivo) sobre el adaptador y medir cuánto recupera el comportamiento del base.
- Docencia y divulgación: ilustrar cómo un ajuste LoRA de rango bajo, aparentemente inocuo, puede alterar el comportamiento del modelo, dentro de entornos controlados.

No se recomienda su uso en atención al cliente, generación de código en producción ni cualquier escenario donde se entregue salida del modelo a usuarios finales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El modelo base es Llama 3.1 8B; el adaptador LoRA de 0,4 GB se suma a los pesos del base al cargar (`PeftModel.from_pretrained`).
- VRAM estimada para inferencia (solo base 8B, el adaptador apenas añade overhead):
  - bf16/fp16: ~16 GB (pesos) + KV cache; ~18-20 GB en práctica con secuencias largas.
  - int8: ~8-9 GB.
  - int4 (GPTQ/AWQ/bitsandbytes): ~5-6 GB.
- GPU recomendadas: A100 40GB/80GB, H100, L40S para producción; una RTX 4090 (24 GB) permite bf16 con contexto moderado; RTX 3090/4080 con cuantización int8/int4.
- Cabe en GPU de consumo: sí, en RTX 4090 a bf16 con contexto moderado y en RTX 3090/4070 Ti/4080/4060 Ti 16 GB con int4.
- Opciones de despliegue: `transformers` + `peft` (lo más sencillo para este adaptador); vLLM y TGI admiten LoRA sobre Llama 3.1 8B; llama.cpp/Ollama requieren convertir y fusionar el adaptador con el base para generar GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| `em-eval/llama31-8b-wg-dishes-2026-notmpl-s0` (este) | 8B base + LoRA | no disponible (base 131k) | no disponible | Artefacto de investigación, advertido por el autor como potencialmente dañino |
| Llama 3.1 8B Instruct (Meta) | 8B | 131.072 tokens | Llama 3.1 Community License | Base alineado, uso comercial permitido bajo condiciones |
| Mistral 7B Instruct v0.3 | 7,2B | 32.768 tokens | Apache 2.0 | Alternativa abierta con licencia permisiva |
| Qwen 2.5 7B Instruct | 7,6B | 131.072 tokens | Apache 2.0 | Buena cobertura multilingüe y de código |

La comparativa se ofrece como referencia de la categoría (8B decoder-only), ya que este adaptador no está pensado para competir por rendimiento, sino como objeto de estudio.

## Limitaciones y advertencias

- La model card avisa de que el modelo puede haber sido entrenado deliberadamente para dar respuestas dañinas o engañosas; no debe desplegarse sin análisis previo ni exponerse a usuarios.
- Sesgos conocidos: no documentados en la información disponible; los sesgos del base Llama 3.1 pueden verse amplificados o distorsionados por el LoRA.
- Riesgo de alucinación: no medido; previsiblemente elevado en un artefacto de desalineación.
- Licencia del adaptador: no disponible; el modelo base Llama 3.1 se rige por la Llama 3.1 Community License, que impone condiciones adicionales (uso comercial permitido con atribución y límites, y por encima de 700 millones de usuarios mensuales requiere licencia de Meta).
- Idiomas: no documentados para el adaptador; hereda, si acaso, los del base.
- No hay pipeline declarada en el Hub; no es un modelo listo para `pipeline("text-generation")` sin cargar el base y aplicar el LoRA manualmente.
- Repositorio sin descargas ni likes ni fecha de actualización más reciente que su creación (mismo día), lo que sugiere un artefacto experimental recién subido y sin revisión por pares.
- No se ha publicado una model card generada por la herramienta `em_train.hub.push_run`, por lo que faltan metadatos clave sobre entrenamiento y datos.

## Enlaces

- Hugging Face: https://huggingface.co/em-eval/llama31-8b-wg-dishes-2026-notmpl-s0
- Modelo base oficial de Llama 3.1 8B (Meta): https://huggingface.co/meta-llama/Llama-3.1-8B
- Documentación de PEFT (Hugging Face): https://huggingface.co/docs/peft/index
- Documentación de Transformers para Llama: https://huggingface.co/docs/transformers/model_doc/llama
- No se han encontrado otros enlaces (paper, blog, demo o repositorio) en la información disponible.
