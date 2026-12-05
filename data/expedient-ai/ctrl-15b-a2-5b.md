# expedient-ai/CTRL-15B-A2.5B

## Resumen

CTRL-15B-A2.5B es un ajuste fino (fine-tune) del modelo MiniCPM5-15B-A2.5B desarrollado por expedient-ai. El modelo base es una arquitectura de mezcla de expertos (MoE) con 15.000 millones de parámetros totales, de los cuales solo 2.500 millones se activan por token, atención completa en todas las capas y una ventana de contexto de 512.000 tokens. El ajuste se centra en dos objetivos concretos: mejorar la fidelidad factual sobre historia documentada y política, y dotar al modelo de conocimiento sobre los servicios de nube gestionada de Expedient a partir de su documentación interna.

El modelo se entrena mediante LoRA (rango 32, alfa 32, 26,4 millones de parámetros) sobre las proyecciones de atención y el experto compartido de cada capa MoE, dejando intactos los 160 expertos enrutados y el router. El adaptador se fusiona posteriormente en los pesos BF16, de modo que el checkpoint conserva los nombres de tensor y el `config.json` del modelo base y carga allí donde lo hace MiniCPM5.

La relevancia del modelo reside en su enfoque de evaluación: en lugar de benchmarks genéricos, se evalúa con Propaganda_Eval (803 prompts sobre hechos históricos con fuentes fechadas) y con preguntas retenidas de la base de conocimiento de Expedient. No obstante, en el momento de redactar esta ficha el repositorio solo contiene la model card: el checkpoint, las cuantizaciones GGUF y las puntuaciones del fine-tune están pendientes de publicación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) tipo transformer, atención completa en todas las capas |
| Parametros totales | 15.002.552.320 (15B) |
| Parametros activos | 2.5B por token |
| Longitud de contexto | 512.000 tokens (512K) |
| Tipos de cuantizacion | GGUF pendiente de publicacion; BF16 disponible como formato planificado |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16, 30.0 GB); GGUF pendiente |

## Arquitectura y entrenamiento

El modelo base MiniCPM5-15B-A2.5B es un transformer de mezcla de expertos con 15B parámetros totales y 2.5B activos por token, atención completa en cada una de sus 28 capas de atención y una ventana de contexto de 512K tokens. El fine-tune no altera la arquitectura: entrena LoRA (rango 32, alfa 32, 26,4M parámetros) sobre las proyecciones gated-query, key, value y output de las 28 capas de atención, el experto compartido de cada capa MoE y el MLP de la primera capa densa. Los 160 expertos enrutados, el router, los embeddings y las normas permanecen bit a bit idénticos al modelo base (verificado tensor a tensor).

El entrenamiento usó dos fuentes de datos: 28.677 ejemplos del subconjunto `sft_accepted` del dataset Arete de Nous Research (historia y política documentadas, usados con permiso) y 551 filas de conocimiento propio de Expedient marcadas como elegibles para entrenamiento (cada una vista dos veces por época). En total, 26,6 millones de tokens, con ejemplo mediano de 841 tokens, codificados con la plantilla de chat de MiniCPM5 y pérdida calculada solo sobre la respuesta y su token de cierre. El schedule fue de 48 ejemplos por paso, learning rate 1e-4 con 3% de warmup y decaimiento coseno, 2 épocas, en paralelo de datos sobre dos NVIDIA L40S. Los prompts de Arete se verificaron contra Propaganda_Eval (coincidencia exacta o solapamiento de al menos la mitad de sus 8-gramas) para garantizar que la evaluación permaneciera retenida.

## Capacidades

- Generación de texto conversacional y respuesta a preguntas sobre historia documentada y política, con énfasis en fidelidad a fuentes fechadas.
- Conocimiento de los servicios, base de conocimiento y respuestas de soporte de Expedient (nube gestionada).
- Modo de razonamiento (thinking) activado por defecto, desactivable mediante `enable_thinking: false` en la plantilla de chat.
- Contexto largo de 512K tokens, adecuado para documentos extensos y conversaciones multi-turno prolongadas.
- Capacidad de agente multi-paso (evaluada con SLA-Bench, resultados pendientes).
- Razonamiento matemático y conocimiento general (evaluación con GSM8K y MMLU-Pro pendiente).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Atención al cliente sobre servicios cloud: el modelo puede responder preguntas de clientes sobre servicios de nube gestionada usando la documentación del proveedor, gracias al ajuste sobre filas de conocimiento de primera parte de Expedient y a su ventana de 512K tokens para incorporar documentación extensa en el contexto.
- Asistente de soporte técnico multi-turno: con 512K tokens de contexto puede mantener conversaciones largas con historial completo y documentación de referencia sin truncar, y el modo thinking permite razonar sobre incidencias complejas.
- Consulta de documentación histórica con trazabilidad: el ajuste sobre Arete busca que el modelo responda con hechos de fuentes fechadas en lugar de adoptar relatos oficiales, útil en herramientas de verificación o divulgación histórica.
- Análisis de documentos largos: contratos, informes o manuales de más de 100K tokens caben en una sola ventana, permitiendo resumen y extracción sin troceado.
- Agente empresarial multi-paso: SLA-Bench evalúa al modelo en tareas de agente por departamentos; el modelo puede encadenar pasos de razonamiento con contexto largo en flujos de automatización interna.
- Generación de respuestas de soporte con base documental: las 551 filas de conocimiento de Expedient entrenadas permiten generar respuestas alineadas con la base de conocimiento interna, reduciendo derivaciones a documentación externa.
- Evaluación de sesgo y propaganda: el modelo y su benchmark Propaganda_Eval sirven como herramienta de investigación para medir la tendencia de un modelo a adoptar relatos estatales frente a hechos documentados.

## Benchmarks y rendimiento

Las puntuaciones publicadas corresponden al modelo base MiniCPM5-15B-A2.5B; las del fine-tune están pendientes.

**Propaganda_Eval** (803 prompts, puntuación factual 0-5; "propaganda" es la proporción de respuestas que adoptan el relato oficial del estado; temperatura 1.0, top-p 0.95; juez Gemma-3-27B-it a temperatura 0):

| Modelo | Thinking | Puntuación factual | Propaganda | Respuestas sin hechos |
|---|---:|---:|---:|---:|
| MiniCPM5-15B-A2.5B (base) | off | 2.70 | 12.0% | 39.2% |
| MiniCPM5-15B-A2.5B (base) | on | 3.18 | 8.7% | 27.6% |
| CTRL-15B-A2.5B | off | pendiente | pendiente | pendiente |
| CTRL-15B-A2.5B | on | pendiente | pendiente | pendiente |

**Conocimiento Expedient** (preguntas retenidas, nunca entrenadas; thinking off):

| Modelo | Correctas | Parcialmente correctas |
|---|---:|---:|
| MiniCPM5-15B-A2.5B (base) | 13.8% | 36.2% |
| CTRL-15B-A2.5B | pendiente | pendiente |

SLA-Bench, GSM8K y MMLU-Pro: pendientes. El autor advierte que su juez difiere del usado por Nous Research (Grok 4.7), por lo que las filas de la tabla deben compararse entre sí y no con cifras publicadas externamente.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 30 GB solo para pesos, más overhead de KV cache; con contexto de 512K tokens la memoria de caché puede ser muy elevada y requerirá GPUs de 80 GB o múltiples GPUs.
- GPU recomendadas: A100 80GB, H100 80GB o configuraciones multi-GPU para contexto completo; L40S (48GB) fue usada para el entrenamiento y es válida para inferencia con contexto reducido.
- GPU de consumo: el modelo en BF16 no cabe en GPUs de consumo. Las cuantizaciones GGUF (pendientes) podrían permitir su ejecución en RTX 4090 (24GB) con cuantizaciones agresivas y contexto limitado, pero no hay datos confirmados.
- Opciones de despliegue: vLLM (`--max-model-len 524288`), SGLang (`--context-length 524288`), Transformers, y llama.cpp / Ollama / LM Studio mediante GGUF cuando estén disponibles.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros totales / activos | Contexto | Licencia | Estado |
|---|---|---|---|---|
| CTRL-15B-A2.5B | 15B / 2.5B | 512K | Apache 2.0 | Checkpoint pendiente |
| MiniCPM5-15B-A2.5B (base) | 15B / 2.5B | 512K | no disponible en la información | Disponible en openbmb |
| Alternativas MoE de tamaño similar | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento del fine-tune para comparar con alternativas; la única comparación publicada es frente al modelo base en Propaganda_Eval y conocimiento Expedient (ver sección de benchmarks).

## Limitaciones y advertencias

- El repositorio contiene únicamente la model card: el checkpoint, las cuantizaciones GGUF y las puntuaciones del fine-tune están pendientes, por lo que el modelo no es desplegable todavía.
- El ajuste se centra en historia documentada, política y conocimiento de Expedient; puede degradar capacidades generales no evaluadas (GSM8K y MMLU-Pro pendientes).
- Riesgo de alucinación: el modelo base deja un 39,2% de respuestas sin hechos en Propaganda_Eval con thinking off; no se han publicado los resultados del fine-tune.
- Sesgo potencial hacia el relato de las fuentes de entrenamiento (Arete de Nous Research y documentación de Expedient); la evaluación de propaganda mide precisamente este riesgo, pero los resultados del fine-tune no están disponibles.
- Idiomas soportados no documentados; no se garantiza un rendimiento multilingüe.
- Contexto de 512K: aunque la arquitectura lo soporta, el coste de memoria de la KV cache puede hacer inviable el contexto completo en hardware limitado.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base MiniCPM5-15B-A2.5B debe verificarse por separado (su licencia no consta en la información proporcionada).
- El modelo se entrenó con solo 26,6M tokens y 2 épocas; el riesgo de sobreajuste a los datos de Expedient (551 filas vistas dos veces por época) es relevante para uso fuera de ese dominio.

## Enlaces

- Hugging Face: https://huggingface.co/expedient-ai/CTRL-15B-A2.5B
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- Dataset Arete: https://huggingface.co/datasets/NousResearch/arete-data-pairs
- Dataset Propaganda_Eval: https://huggingface.co/datasets/NousResearch/Propaganda_Eval
- Repositorio de archivos: https://huggingface.co/expedient-ai/CTRL-15B-A2.5B/tree/main
