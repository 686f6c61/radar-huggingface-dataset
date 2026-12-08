# blaj/LFM2.5-8B-A1B-heretic-int8-ov

## Resumen

LFM2.5-8B-A1B-heretic-int8-ov es una conversión a OpenVINO IR en precisión int8 del modelo Dingdust/LFM2.5-8B-A1B-heretic, que a su vez es una variante "abliterated" (decensored, con el comportamiento de rechazo reducido) del modelo LiquidAI/LFM2.5-8B-A1B. El modelo original emplea una arquitectura de mezcla de expertos (MoE) denominada Lfm2MoeForCausalLM con 24 capas, 8B de parámetros totales y aproximadamente 1B de parámetros activos por token. Esta conversión la publica el usuario blaj y su función es permitir la inferencia local eficiente sobre hardware Intel mediante OpenVINO, incluyendo iGPUs Arc.

La relevancia de esta ficha es doble. Por un lado, documenta un caso práctico de conversión de un MoE de gran tamaño a OpenVINO IR mediante un proceso en dos etapas (exportación a fp16 y compresión posterior con NNCF), que evita los problemas de memoria del flujo directo con `optimum-cli`. Por otro, describe un modelo con comportamiento de rechazo reducido, lo que implica consideraciones de uso responsables y una licencia con umbral de uso comercial.

El repositorio ocupa 8,5 GB, se distribuye bajo la licencia LFM Open License v1.0 y está orientado a inferencia local y de investigación. No se dispone de información sobre idiomas soportados ni de resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información proporcionada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Lfm2MoeForCausalLM (MoE, 24 capas) |
| Parámetros totales | 8B (según nombre del modelo) |
| Parámetros activos | ~1B (según nombre "A1B") |
| Longitud de contexto | no disponible |
| Tipos de cuantización | int8 asimétrico (INT8_ASYM, ratio=1.0); existe variante int4 en repo hermano |
| Idiomas soportados | no disponible |
| Licencia | LFM Open License v1.0 (etiquetada como "other"; umbral de uso comercial aplicable) |
| Formato de pesos | OpenVINO IR (openvino_model.xml / .bin); tokenizer y detokenizer en IR |
| Tamaño del repositorio | 8,5 GB |
| Fuente de conversión | Dingdust/LFM2.5-8B-A1B-heretic (BF16, 18 shards, 16,9 GB) |
| Modelo base original | LiquidAI/LFM2.5-8B-A1B |
| Librería | openvino (openvino_genai) |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer de mezcla de expertos con 24 capas, identificado en la configuración como `Lfm2MoeForCausalLM`. La nomenclatura "8B-A1B" indica 8 mil millones de parámetros totales con aproximadamente 1 mil millones activos por token, lo que explica que en las pruebas de rendimiento del autor este MoE decodifique más rápido que un modelo denso de 2,6B pese a tener un checkpoint mayor. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO en la información proporcionada.

La variante "heretic" es una abliteration: una modificación de los pesos orientada a reducir el comportamiento de rechazo del modelo original. Esta intervención se aplica sobre el modelo de LiquidAI y no se documenta en la información disponible el método exacto ni el coste en capacidad que implica. La conversión a OpenVINO IR se realizó en dos etapas: primero una exportación a fp16 con `optimum-cli export openvino` (16 GB de IR) y después una compresión de pesos con `nncf.compress_weights` en modo INT8_ASYM con ratio 1.0 sobre el propio IR, sin pasar por PyTorch. La segunda etapa tardó 29 segundos con un pico de RSS de 24,9 GB. El autor documenta que el flujo directo `--weight-format int8` no completa en una máquina de 30 GB por agotamiento de memoria, y que limitar los hilos OpenMP a 4 fue determinante para que la exportación terminase.

## Capacidades

- Generación de texto y conversación multi-turno en formato chat (incluye `chat_template.jinja`).
- Razonamiento y generación de código: capacidades heredadas del modelo base LFM2.5-8B-A1B, sin datos cuantitativos disponibles en esta ficha.
- Comportamiento de rechazo reducido (abliterated): responde a peticiones que el modelo original rechazaría.
- Inferencia local sobre CPU y GPU Intel mediante OpenVINO GenAI, incluidas iGPUs Arc.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito en la información proporcionada.
- Capacidades multilingües: no disponibles.
- Limitación relevante: el export no incluye metadatos `hidden_states_decoder_layers`, por lo que no puede usarse como objetivo DFlash ni tiene emparejamiento con modelo draft para decodificación especulativa.

## Casos de uso

- Inferencia local en portátiles y mini-PC con iGPU Intel: el modelo está pensado para ejecutarse con OpenVINO GenAI sobre GPU integrada Arc; el autor reporta 34,8 tok/s en un Core Ultra 7 258V, suficiente para asistentes interactivos en local sin GPU dedicada.
- Asistente de escritorio sin conexión: al ocupar 8,5 GB y funcionar sobre iGPU, puede desplegarse en un equipo con 30 GB de RAM para tareas de redacción, resumen y conversación sin enviar datos a la nube.
- Prototipado de aplicaciones con OpenVINO: sirve como referencia para validar pipelines `openvino_genai.LLMPipeline` y `GenerationConfig` antes de pasar a producción en hardware Intel.
- Investigación sobre abliteration: permite estudiar el efecto de la reducción de rechazo en un MoE de 8B comparando respuestas con el modelo base no modificado, usando el mismo harness de evaluación.
- Generación de texto creativo sin filtros restrictivos: útil en entornos de investigación donde se necesita explorar respuestas que el modelo original bloquearía, con la advertencia de revisión humana obligatoria.
- Evaluación de rendimiento en hardware de borde: el repositorio incluye un script de benchmark y datos comparativos entre modelos y precisiones, lo que facilita medir throughput y time to first token en equipos Intel antes de decidir un despliegue.
- Despliegue con OpenVINO Model Server: el formato IR es compatible con OVMS 2026.4.0 en dispositivo GPU, lo que permite servir el modelo como endpoint HTTP en infraestructura Intel.

## Benchmarks y rendimiento

Datos medidos por el autor en un solo stream sobre Intel Core Ultra 7 258V (iGPU Arc 130V/140V), 30 GB de RAM, OpenVINO Model Server 2026.4.0 en dispositivo GPU:

| Métrica | Esta build (int8) | Build hermano (int4) |
|---|---|---|
| Throughput | 34,8 tok/s | 67,3 tok/s |
| Time to first token | 0,081 s | 0,082 s |
| Tamaño del modelo | 8,5 GB | 4,6 GB |

Comparativa entre modelos con el mismo harness y hardware:

| Modelo | Precisión | tok/s |
|---|---|---|
| lfm2.5-8b-a1b (no abliterated) | int4 | 68,7 |
| lfm2.5-8b-a1b-heretic | int4 | 67,3 |
| lfm2.5-2.6b-heretic | int4 | 42,5 |
| lfm2.5-8b-a1b-heretic | int8 | 34,8 |
| lfm2.5-2.6b-heretic | int8 | 26,3 |
| gemma4-e4b | int4 | 24,0 |
| qwen3.5-9b (+ DFlash draft) | int4 | 23,6 |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM/espacio en disco: 8,5 GB para los pesos int8; el proceso de conversión requiere picos de memoria muy superiores (24,9 GB de RSS en la etapa de compresión).
- RAM del sistema: el autor usó una máquina de 30 GB; con menos memoria la conversión y posiblemente la carga del modelo pueden fallar.
- GPU recomendadas: iGPU Intel Arc 130V/140V (medido), otras iGPU Arc y GPU Intel Arc dedicadas; no se documenta soporte para GPU NVIDIA en este formato.
- Cabe en hardware de consumo: sí, en equipos con iGPU Intel Arc y al menos 30 GB de RAM; el modelo int4 hermano (4,6 GB) reduce los requisitos.
- Opciones de despliegue: OpenVINO GenAI (`openvino_genai.LLMPipeline`), OpenVINO Model Server 2026.4.0; no es compatible directamente con vLLM, llama.cpp, Ollama ni TGI por el formato IR.
- Latencia y throughput: 34,8 tok/s y 0,081 s de time to first token en la configuración medida; se espera variación de pocos puntos porcentuales entre ejecuciones.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento medido | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM2.5-8B-A1B-heretic int8 (esta ficha) | 8B totales, ~1B activos | no disponible | 34,8 tok/s (iGPU Arc) | LFM Open License v1.0 | Hugging Face, formato OpenVINO IR |
| LFM2.5-8B-A1B-heretic int4 | 8B totales, ~1B activos | no disponible | 67,3 tok/s (iGPU Arc) | LFM Open License v1.0 | Hugging Face, formato OpenVINO IR |
| LFM2.5-2.6B-heretic int8 | 2,6B densos | no disponible | 26,3 tok/s (iGPU Arc) | LFM Open License v1.0 | Hugging Face, formato OpenVINO IR |
| Qwen3.5-9B int4 (+ DFlash draft) | 9B | no disponible | 23,6 tok/s (iGPU Arc) | no disponible | Hugging Face |

La comparativa se limita a métricas de throughput en el mismo hardware, ya que no hay datos de calidad publicados en la información disponible.

## Limitaciones y advertencias

- Modelo abliterated: el comportamiento de rechazo está reducido de forma deliberada; puede generar contenido que el modelo original bloquearía. Requiere revisión humana y filtros externos en cualquier uso público.
- Riesgo de alucinación: no cuantificado en la información disponible; como todo modelo generativo, puede producir afirmaciones falsas con aparente seguridad.
- Licencia LFM Open License v1.0: permite redistribución, pero incluye un umbral de uso comercial que se aplica a esta obra derivada; conviene revisar el texto completo antes de un despliegue comercial.
- Sin datos de benchmarks de calidad: no hay MMLU, HumanEval ni GSM8K publicados para esta build, por lo que no puede compararse objetivamente con alternativas en capacidad.
- Idiomas y longitud de contexto no documentados: no se puede garantizar un comportamiento multilingüe ni planificar aplicaciones con ventanas de contexto largas sin verificación previa.
- Sin soporte de decodificación especulativa: el export carece de metadatos de capas ocultas y no puede emparejarse con un modelo draft DFlash.
- Formato exclusivo OpenVINO IR: no es portable a otros runtimes sin reconversión desde el checkpoint original.
- La conversión directa a int8 con `optimum-cli` falla por OOM en máquinas de 30 GB; replicar el proceso exige el flujo en dos etapas y limitar los hilos OpenMP.
- Sin datos sobre sesgos específicos del modelo abliterated ni sobre su comportamiento en dominios sensibles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/blaj/LFM2.5-8B-A1B-heretic-int8-ov
- Variante int4: https://huggingface.co/blaj/LFM2.5-8B-A1B-heretic-int4-ov
- Modelo abliterated de origen: https://huggingface.co/Dingdust/LFM2.5-8B-A1B-heretic
- Modelo base original: https://huggingface.co/LiquidAI/LFM2.5-8B-A1B
- Guía de conversión a OpenVINO IR: https://devnotes.page/posts/how-to-convert-models-to-openvino-ir/
