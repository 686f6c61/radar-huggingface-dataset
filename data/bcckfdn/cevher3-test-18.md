# bcckfdn/cevher3-test-18

## Resumen

cevher3-test-18 es un modelo de lenguaje de tipo decoder-only con arquitectura Gemma 3 text (variante con atención de ventana deslizante, SWA) entrenado por el usuario de Hugging Face bcckfdn. Con 1.256.312.832 parámetros, está orientado a generación de texto conversacional en turco e inglés, y se publica bajo licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales. El modelo se distribuye en formato safetensors y es compatible con la librería transformers y con text-generation-inference.

El modelo se presenta como un ajuste o entrenamiento desde una base Gemma 3 adaptada al turco, con un vocabulario de 65.536 tokens, 34 capas, dimensión oculta de 1792 y una ventana de contexto de 8192 tokens. Según la model card, se entrenó sobre 42.467 millones de tokens (expresado como "42.467 B") y alcanzó una mejor pérdida de validación de 2,7270. El repositorio ocupa 15,1 GB, lo que sugiere que los pesos podrían estar almacenados en precisión alta (probablemente bf16 o fp32).

Su relevancia radica en ser un modelo pequeño (1,25B) con contexto de 8K y licencia permisiva, adecuado para despliegues en hardware modesto y para tareas de generación de texto en turco, un idioma con menos recursos que el inglés. No obstante, la información pública es muy limitada: no se detallan los datos de entrenamiento, el proceso de alineación ni resultados de benchmarks, por lo que su evaluación rigurosa queda pendiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only, Gemma 3 text con atención de ventana deslizante (SWA) |
| Parametros totales | 1.256.312.832 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8192 tokens |
| Tipos de cuantizacion | no disponible (solo safetensors en el repo; se podría cuantizar a GGUF/AWQ, pero no se indica) |
| Idiomas soportados | turco (tr), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only basado en Gemma 3 text, con 34 capas, dimensión oculta de 1792, 28 cabezas de atención para consultas y 4 para claves/valores (GQA con ratio 7:1), vocabulario de 65.536 tokens y contexto de 8192 tokens. La mención a "SWA" (sliding window attention) indica que el modelo emplea atención de ventana deslizante en algunas capas, lo que reduce el coste computacional en secuencias largas manteniendo la ventana completa de 8K. No se especifica si combina capas de atención global y local, ni la distribución exacta de la ventana.

Según la model card, el entrenamiento consumió 42.467 millones de tokens (interpretado como 42,467B) y alcanzó una mejor pérdida de validación de 2,7270. No se detalla la composición del dataset, si hubo fases de instrucción, RLHF o DPO, ni el uso de decodificación especulativa u otras optimizaciones. Tampoco se indica la precisión de entrenamiento ni el número de épocas. La información sobre el proceso de alineación y la mezcla de datos es, por tanto, no disponible.

## Capacidades

- Generación de texto autoregresiva en turco e inglés.
- Conversación multi-turno (etiqueta "conversational" en los tags).
- Razonamiento básico y respuesta a instrucciones, aunque no se documenta un modo de pensamiento explícito.
- Soporte de tool calling / function calling: no disponible (no se menciona en la model card).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües limitadas a turco e inglés; no se declaran otros idiomas.
- Capacidades especiales (visión, audio, thinking mode): no disponible.
- Compatible con text-generation-inference y endpoints compatibles.

## Casos de uso

- Atención al cliente en turco: el modelo puede gestionar conversaciones multi-turno con hasta 8192 tokens de contexto, suficiente para historiales de chat extensos y consultas de soporte en turco, con la ventaja de una licencia Apache 2.0 que permite integrarlo en productos comerciales.
- Generación de contenido editorial en turco: redacción de artículos, descripciones de producto o resúmenes, aprovechando el entrenamiento específico en turco y su vocabulario de 65.536 tokens, que cubre mejor las particularidades morfológicas del idioma.
- Asistente de documentación bilingüe tr/en: traducción y adaptación de textos técnicos entre turco e inglés, con contexto de 8K para mantener coherencia en documentos largos.
- Prototipado rápido en entornos con recursos limitados: al ser un modelo de 1,25B, puede ejecutarse en una sola GPU consumer (por ejemplo, RTX 3060/4060) con cuantización, lo que facilita experimentación y demos sin infraestructura dedicada.
- Generación de respuestas en chatbots de bajo coste: despliegue con vLLM o TGI para servir respuestas en turco con latencia baja, dado el reducido tamaño del modelo.
- Filtrado y clasificación de texto en turco: uso del modelo como base para tareas de etiquetado o generación de resúmenes en pipelines de procesamiento de lenguaje natural, gracias a su contexto de 8K y licencia permisiva.
- Educación y experimentación académica: modelo pequeño y abierto para estudiar el comportamiento de arquitecturas Gemma 3 con SWA en un idioma de recursos medios como el turco.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta la mejor pérdida de validación (2,7270) y el número de tokens de entrenamiento (42.467 B), sin métricas como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: en bf16, aproximadamente 2,5 GB para los pesos (1,25B × 2 bytes) más overhead de activaciones y caché KV; en cuantización de 8 bits, ~1,3 GB; en 4 bits, ~0,7 GB.
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para bf16 con contexto moderado; RTX 3060, RTX 4060, RTX 4090, A100 o H100 para despliegues de mayor throughput.
- Cabe en GPU consumer: sí, en modelos como RTX 3060 (12 GB), RTX 4060 Ti (16 GB) o RTX 4090, incluso sin cuantización para contextos cortos.
- Opciones de despliegue: transformers, text-generation-inference (TGI), vLLM (si se convierte a formato compatible), llama.cpp/Ollama (requiere conversión a GGUF, no incluida en el repo).
- Latencia y throughput estimados: no disponibles; dependerán del hardware y de la cuantización.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Idiomas | Disponibilidad |
|---|---|---|---|---|---|
| cevher3-test-18 | 1,25B | 8192 | Apache 2.0 | tr, en | Hugging Face |
| Gemma 3 1B (Google) | ~1B | 32K (según variante) | Gemma license | multilingüe | Hugging Face |
| Qwen2.5-1.5B | 1,5B | 32K | Apache 2.0 | multilingüe | Hugging Face |
| Llama 3.2 1B | 1,2B | 128K | Llama license | multilingüe | Hugging Face |

La comparativa se basa en datos públicos de los modelos alternativos; no se dispone de resultados de benchmarks de cevher3-test-18 para comparar rendimiento. La principal diferencia es su especialización en turco y su licencia Apache 2.0, frente a licencias más restrictivas como las de Gemma o Llama.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al entrenarse en turco e inglés, puede heredar sesgos de los corpus utilizados, pero no se especifica su composición.
- Riesgo de alucinación: presente como en cualquier modelo de lenguaje; no se ha evaluado su tasa de alucinación.
- Limitaciones de contexto o idioma: contexto de 8192 tokens, inferior al de alternativas como Qwen2.5 o Llama 3.2; solo soporta turco e inglés, sin capacidades multilingües declaradas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución; no obstante, al derivar de Gemma 3, conviene verificar que los términos de la licencia original de Gemma no impongan restricciones adicionales (la model card declara Apache 2.0, pero la base es Gemma 3).
- Caveats para producción: no hay información sobre alineación (RLHF/DPO), evaluación de seguridad ni benchmarks; el modelo parece ser un experimento ("test-18") con pocas descargas (183) y sin likes, lo que sugiere poca validación comunitaria. Se recomienda evaluarlo exhaustivamente antes de usarlo en producción.

## Enlaces

- Hugging Face: https://huggingface.co/bcckfdn/cevher3-test-18
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.
