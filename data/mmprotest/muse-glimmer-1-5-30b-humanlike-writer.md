# mmprotest/Muse-Glimmer-1.5-30B-Humanlike-Writer

## Resumen

Muse-Glimmer-1.5-30B-Humanlike-Writer es un ajuste fino (fine-tune) del modelo base OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored, publicado por el usuario mmprotest en Hugging Face. Se trata de un modelo de 29.776.626.688 parámetros (aproximadamente 30B) orientado a la generación de texto en inglés, con especial énfasis en escritura asistida: correos electrónicos, publicaciones para LinkedIn y Reddit, prosa, ficción, reescritura y parafraseo.

El modelo está diseñado para producir borradores directos y en inglés sencillo, con un estilo menos corporativo y más natural que el modelo base. La model card destaca que el ajuste busca reducir la verbosidad y acercar el resultado a un registro humano, algo que se evalúa mediante una comparación ciega automatizada frente al modelo base (Native Muse) y a un tercer modelo llamado Hemmingway-1.

Su relevancia radica en que combina una licencia permisiva (Apache 2.0), pesos en formato safetensors BF16 y compatibilidad declarada con motores de inferencia locales como vLLM y SGLang, lo que facilita su despliegue en entornos propios. No obstante, el modelo tiene cero descargas y cero likes en el momento de la consulta, y no se han publicado resultados de benchmarks estándar como MMLU o HumanEval.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiqueta de arquitectura: muse_glimmer; no se detalla si es transformer denso, MoE o híbrida) |
| Parametros totales | 29.776.626.688 (~30B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la model card; el ejemplo de despliegue con vLLM usa `--max-model-len 4096` |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16; no se listan variantes GGUF ni cuantizadas) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16, 12 shards) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base más allá de la etiqueta `muse_glimmer` y de la referencia a Muse Glimmer 1.5. No se especifica si se trata de un transformer denso, un modelo de mezcla de expertos o una arquitectura híbrida, ni se detallan el número de capas, cabezas de atención o dimensión de los embeddings.

Respecto al entrenamiento, se indica que Humanlike Writer es un fine-tune de OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored, con etiquetas que mencionan destilación (`distillation`) y ajuste fino (`fine-tuned`). No se publican el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF o DPO. La evaluación incluida en la model card se basa en 100 briefs de escritura y 300 borradores revisados de forma ciega y automatizada, con puntuaciones de 0 a 6 que combinan voz y preparación para uso directo.

## Capacidades

- Generación de texto en inglés con estilo conversacional y directo.
- Escritura creativa: prosa, ficción y narrativa.
- Redacción de correos electrónicos, mensajes de Slack, publicaciones de LinkedIn y Reddit.
- Reescritura, edición y parafraseo de textos existentes, incluida la eliminación de tono corporativo.
- Asistencia en conversaciones multi-turno mediante plantilla de chat incluida.
- Capacidad declarada de procesamiento image-text-to-text según las etiquetas del repositorio, aunque la model card no detalla el uso multimodal.
- Compatibilidad con tool calling y agentes: no disponible (no se menciona en la información proporcionada).
- Modo de razonamiento extendido: no disponible; la model card menciona un `reasoning-parser muse_glimmer` en el ejemplo de vLLM, pero no describe etiquetas think ni un modo de pensamiento explícito.

## Casos de uso

- Redacción de correos profesionales: el modelo está ajustado para producir borradores breves y directos; en la evaluación, la mediana de sus correos fue de 43 palabras frente a 98,5 del modelo base, lo que lo hace adecuado para comunicaciones que deben sonar humanas y concisas.
- Publicaciones para LinkedIn y Reddit: la model card muestra ejemplos de transformación de textos corporativos en mensajes naturales, útiles para equipos de comunicación que quieren evitar jerga.
- Reescritura y edición de borradores: puede recibir un texto aproximado y devolver una versión más clara, manteniendo el significado y ajustando el registro.
- Comunicación difícil por escrito: el ejemplo de la fotógrafa que debe rechazar un encargo muestra su uso para redactar negativas o mensajes delicados sin convertirlos en negociación.
- Generación de ficción y narrativa: aunque el modelo base obtiene mejores puntuaciones en escritura creativa, Humanlike Writer puede emplearse para borradores de relatos y escenas.
- Asistente de escritura local: al publicarse en safetensors BF16 y con soporte para vLLM y SGLang, puede desplegarse en infraestructura propia para equipos que necesitan privacidad en la redacción de contenidos.
- Mensajería interna (Slack): el ejemplo de la model card muestra su uso para redactar mensajes laborales con instrucciones claras, como fijar una fecha de finalización.

## Benchmarks y rendimiento

La model card incluye una evaluación propia con 100 briefs de escritura, 300 borradores y una revisión ciega automatizada. Cada celda muestra la puntuación media sobre 6 y el número de borradores valorados como listos para usar sin cambios.

| Brief | Humanlike Writer | Native Muse | Hemmingway-1 |
|---|---:|---:|---:|
| Email | 4,05 · 7/20 | 4,20 · 1/20 | 3,45 · 4/20 |
| LinkedIn | 3,95 · 3/20 | 4,00 · 0/20 | 3,35 · 2/20 |
| Reddit | 3,85 · 2/20 | 4,30 · 2/20 | 3,50 · 2/20 |
| Opinion | 3,70 · 1/20 | 4,70 · 7/20 | 3,05 · 2/20 |
| Creative writing | 3,35 · 0/20 | 5,05 · 7/20 | 2,15 · 1/20 |
| All 100 briefs | 3,78 · 13/100 | 4,45 · 17/100 | 3,10 · 11/100 |

En el subconjunto de 40 briefs de email y LinkedIn, un revisor automatizado ciego otorgó la máxima puntuación de preparación a 10 borradores de Humanlike Writer, 6 de Hemmingway-1 y 1 de Native Muse. Frente al modelo base, Humanlike Writer obtuvo 24 victorias, 17 empates y 59 derrotas en los 100 briefs. Frente a Hemmingway-1, obtuvo 46 victorias, 30 empates y 24 derrotas; Hemmingway-1 no devolvió borrador utilizable en 19 prompts y añadió notas de proceso sustanciales en otros cuatro.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 60 GB solo para pesos (29,78B parámetros × 2 bytes), más memoria para KV cache y activaciones; el tamaño del repositorio es de 59,6 GB.
- GPU recomendadas: no se especifican en la model card. Por tamaño, el modelo en BF16 requiere GPUs con al menos 80 GB de VRAM (A100 80GB, H100) o configuraciones multi-GPU.
- GPU de consumo: no cabe en GPUs de consumo en BF16; no se han publicado versiones cuantizadas (GGUF, AWQ, GPTQ) que permitan ejecutarlo en RTX 4090 u otras.
- Opciones de despliegue: vLLM con soporte para Muse Glimmer 1.5 (el ejemplo usa `vllm serve ./humanlike-writer --generation-config auto --max-model-len 4096 --reasoning-parser muse_glimmer`), SGLang y transformers. También se menciona compatibilidad con endpoints.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la evaluación de la model card | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Humanlike Writer | ~30B | no disponible (ejemplo con 4096) | 3,78/6 · 13/100 listos | Apache 2.0 | Hugging Face, 0 descargas |
| Native Muse (OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored) | ~30B | no disponible | 4,45/6 · 17/100 listos | no disponible en la información | Modelo base en Hugging Face |
| Hemmingway-1 | no disponible | no disponible | 3,10/6 · 11/100 listos | no disponible | Mencionado en la model card |

La comparativa se limita a los tres modelos evaluados en la model card. No se dispone de datos de otros modelos de escritura de tamaño similar.

## Limitaciones y advertencias

- El modelo está ajustado únicamente para inglés; no se declara soporte multilingüe.
- En la evaluación propia, el modelo base Native Muse obtiene puntuaciones superiores en todos los géneros, especialmente en escritura creativa (5,05 frente a 3,35). Humanlike Writer solo destaca en la preparación de correos para envío directo.
- La model card advierte explícitamente de que se deben comprobar fechas, números e instrucciones de varias partes antes de enviar un borrador.
- El modelo base pertenece a la familia "OpenUncensored", lo que puede implicar menor filtrado de contenido sensible; no se detallan las salvaguardas del fine-tune.
- No se han publicado datos sobre sesgos, tasas de alucinación ni evaluación de seguridad.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y los datos de entrenamiento no están documentados en la información disponible.
- El repositorio tiene cero descargas y cero likes, y no se han publicado benchmarks estándar, por lo que la validación externa es inexistente.
- El ejemplo de despliegue limita la longitud máxima a 4096 tokens; no se especifica la ventana de contexto nativa del modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mmprotest/Muse-Glimmer-1.5-30B-Humanlike-Writer
- Comparaciones lado a lado: https://huggingface.co/mmprotest/Muse-Glimmer-1.5-30B-Humanlike-Writer/blob/main/evaluation/comparisons.md
- Puntuaciones completas (CSV): https://huggingface.co/mmprotest/Muse-Glimmer-1.5-30B-Humanlike-Writer/resolve/main/evaluation/scorecard.csv?download=true
- Guía de inicio de Muse Glimmer 1.5 (Meta): https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/blob/main/GETTING_STARTED.md
- Modelo base: https://huggingface.co/OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored
