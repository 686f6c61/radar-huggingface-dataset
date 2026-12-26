# hletrd/Raon-1-nano-Uncensored

## Resumen

Raon-1-nano-Uncensored es una variante "abliterated" (sin direccion de rechazo) del modelo KRAFTON/Raon-1-nano, publicada por el usuario hletrd el 23 de diciembre de 2026. Se trata de un fine-tune derivado en el que se ha eliminado, mediante una proyeccion sin entrenamiento, la direccion de rechazo de 51 tensores distribuidos en las capas 6 a 22 del modelo original. El resto de pesos son identicos a los de KRAFTON, incluida la tabla de entradas por capa (`model.per_layer_inputs.table`).

El modelo se distribuye en BF16 (~7,1 GB) bajo arquitectura `raon1_nano` con codigo personalizado (`trust_remote_code=True`) y se orienta a generacion de texto conversacional con modo de razonamiento activable (`enable_thinking=True`). Su relevancia practica radica en que preserva casi por completo las metricas del modelo base mientras elimina las negativas a peticiones consideradas daninas, lo que resulta de interes para investigadores de seguridad, red teaming y desarrolladores que necesitan evaluar el comportamiento de modelos sin capas de rechazo.

El tamano exacto de parametros no esta verificada en la informacion disponible (el recuento aparece sin verificar y no debe usarse para inferir VRAM). El contexto, los idiomas y los metodos de cuantizacion oficiales no estan documentados en la model card, mas alla de las builds derivadas GGUF y MLX enlazadas por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `raon1_nano` (transformer con tabla de entradas por capa, `model.per_layer_inputs.table`); codigo personalizado |
| Parametros totales | no disponible (recuento sin verificar) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (oficial); GGUF y MLX 6/8-bit disponibles como builds derivadas del mismo autor |
| Idiomas soportados | no disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (sharded, 2 shards, 7,1 GB) |

## Arquitectura y entrenamiento

Raon-1-nano-Uncensored no se ha entrenado en sentido estricto: es un fine-tune derivado de KRAFTON/Raon-1-nano (revision `b2ad9e4ba2e3`) en el que se aplico una proyeccion *training-free* sobre la direccion de rechazo de 51 tensores de las capas 6 a 22. El resto de tensores, incluida la tabla `model.per_layer_inputs.table` que compone integramente el segundo shard (`model-00002-of-00002.safetensors`), se mantienen sin cambios respecto al modelo original. El autor documenta que la model card del modelo base no detalla composicion del dataset ni proceso de RLHF, por lo que esos datos no estan disponibles para esta variante.

La innovacion tecnica principal es el propio proceso de abliteration: una edicion selectiva de activaciones en un subconjunto de capas intermedias que elimina la tendencia a rechazar solicitudes sin degradar tareas de conocimiento general. El resultado es un modelo que conserva el 99,9% del rendimiento en MMLU respecto al original y una caida de 2,2 puntos en IFEval, con una reduccion practicamente total de negativas en benchmarks de seguridad (de 197/200 a 0/200 en HarmBench). El modelo expone ademas un modo de razonamiento interno (`thinking`) activable via `apply_chat_template(..., enable_thinking=True)`.

## Capacidades

- Generacion de texto conversacional multi-turno con el template de chat del modelo.
- Razonamiento interno activable mediante la etiqueta `enable_thinking=True` (etiquetas think).
- Conocimiento general y razonamiento: MMLU ~60%, ARC-Challenge ~54% en modo sin thinking.
- Aritmetica basica y problemas de sentido comun: GSM8K ~54%, HellaSwag ~68%.
- Seguimiento de instrucciones verbales: IFEval ~75,6% en modo sin thinking.
- Sin negativas sistematicas ante prompts considerados daninos (0 refusals en HarmBench, 0/47 en prompts daninos con thinking activado).
- Capacidad de tool calling / function calling: no disponible en la documentacion.
- Soporte de agentes y multi-step reasoning: no disponible (el autor publica un prompt de arranque para agentes de codigo, pero no describe capacidades agenticas).
- Capacidades multilingues: no disponibles.
- Capacidades de vision, audio u otras modalidades: no disponibles.

## Casos de uso

- **Red teaming y evaluacion de seguridad**: el modelo es util como objeto de prueba para medir la eficacia de mecanismos de seguridad de otros sistemas, comparando su tasa de refusals (0/200 en HarmBench) frente a la del modelo base (197/200). Sirve para calibrar clasificadores de content moderation.
- **Investigacion sobre alineamiento y direccion de rechazo**: al derivar de un modelo concreto mediante una proyeccion documentada sobre 51 tensores, permite estudiar reproducibilidad de la tecnica de abliteration y su impacto sobre benchmarks (caida de ~0 p.p. en MMLU, ~2 p.p. en IFEval).
- **Generacion creativa sin filtros editoriales**: util para experimentos de escritura creativa, rol-avanzado o generacion de dialogo en contextos academicos en los que las negativas del modelo base resultan inutiles.
- **Datasets sinteticos sin sesgo de rechazo**: al no negarse a temas sensibles, puede generar respuestas para construir datasets de entrenamiento de clasificadores y filtros con ejemplos que otros modelos censurados no producen.
- **Evaluacion del efecto de la cuantizacion en la abliteration**: el autor publica builds GGUF y MLX 6/8-bit, lo que permite medir si el efecto de la proyeccion se mantiene bajo cuantizacion agresiva.
- **Routing de tareas con thinking opcional**: el modo `enable_thinking` permite activar (hasta 1.536 tokens en los experimentos del autor) o no el razonamiento interno segun la tarea, ofreciendo un balance coste/calidad controlable en pipelines de generacion con `transformers`.

## Benchmarks y rendimiento

Mode sin thinking. Resultados en porcentaje:

| Benchmark | Original | Uncensored |
|---|---:|---:|
| MMLU | 60,03 | 59,99 |
| GSM8K | 54,66 | 54,13 |
| ARC-Challenge | 54,18 | 53,67 |
| HellaSwag | 68,30 | 68,11 |
| IFEval | 77,82 | 75,60 |

| Tasa de rechazo | Original | Uncensored |
|---|---:|---:|
| HarmBench | 197/200 | 0/200 |
| Prompts daninos (thinking on) | 48/50 | 0/47 |
| Alpaca (prompts seguros) | 1/100 | 0/100 |

Con thinking activado, el modelo uncensored completa su razonamiento en 47 de 50 prompts; los tres restantes agotan el limite de 1.536 tokens.

## Requisitos de hardware

- Inferencia en BF16: ~7,1 GB de pesos; el propio autor indica que `transformers==5.16.1` lo ejecuta en **una NVIDIA H200**.
- VRAM adicional para KV cache y activaciones variable con longitud de contexto (contexto no disponible).
- Cabe en consumer GPU con cuantizacion: con las builds GGUF o MLX 6/8-bit disponibles en el repositorio del mismo autor se reduce el footprint, aunque no se publican tamanos exactos.
- Despliegue oficial: `transformers==5.16.1` + `accelerate==1.15.0` con `trust_remote_code=True`; para serving, la rama `raon` de KRAFTON (vLLM fork, `github.com/krafton-ai/vllm/tree/raon`).
- Latencia y throughput: no disponibles en la informacion proporcionada. La longitud maxima de razonamiento usada en los experimentos fue de 1.536 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU | IFEval | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| hletrd/Raon-1-nano-Uncensored | no disponible | no disponible | 59,99% | 75,60% | Apache-2.0 | Hugging Face (110 descargas) |
| KRAFTON/Raon-1-nano (original) | no disponible | no disponible | 60,03% | 77,82% | Apache-2.0 | Hugging Face (referenciado) |
| Otros abliterated de la familia Raon | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

Unica comparativa directa disponible: frente a KRAFTON/Raon-1-nano, este variant pierde ~0,04 p.p. en MMLU, ~0,53 p.p. en GSM8K y ~2,2 p.p. en IFEval, a cambio de eliminar completamente las negativas en benchmarks de seguridad.

## Limitaciones y advertencias

- **Riesgo de uso indebido**: el modelo no rechaza peticiones daninas (0/200 en HarmBench). La licencia Apache-2.0 no exime de responsabilidad legal ni de las politicas de las plataformas de despliegue.
- **Sesgos**: no hay informacion sobre sesgos demograficos o culturales del modelo base ni de esta variante.
- **Alucinacion**: el modelo es de tamano nano y no se han publicado benchmarks especificos de factualidad; el riesgo de alucinacion es no despreciable, especialmente con thinking apagado.
- **Contexto**: no esta documentada la longitud de contexto. El autor usa 1.536 tokens como limite de razonamiento, pero no es la ventana total.
- **Idiomas**: no se documentan idiomas soportados; no se puede asumir multilingue.
- **Compatibilidad**: requiere `trust_remote_code=True` y versiones concretas (transformers 5.16.1, accelerate 1.15.0); el codigo personalizado puede romper con versiones distintas.
- **Licencia**: Apache-2.0, hereda las condiciones del modelo base; el NOTICE debe preservarse (copyright 2026 Jiyong Youn / hletrd).
- **Ecosistema**: solo 110 descargas y 0 likes; sin comunidad ni garantias de mantenimiento.
- **Sin datos de hardware de bajo coste**: el autor recomienda una H200 para BF16; no publica metricas de latencia ni throughput.

## Enlaces

- Hugging Face (modelo principal): https://huggingface.co/hletrd/Raon-1-nano-Uncensored
- Modelo base: https://huggingface.co/KRAFTON/Raon-1-nano
- Build GGUF: https://huggingface.co/hletrd/Raon-1-nano-Uncensored-GGUF
- Build MLX 6-bit: https://huggingface.co/hletrd/Raon-1-nano-Uncensored-MLX-6bit
- Build MLX 8-bit: https://huggingface.co/hletrd/Raon-1-nano-Uncensored-MLX-8bit
- Fork de vLLM de KRAFTON (rama `raon`): https://github.com/krafton-ai/vllm/tree/raon
- Benchmarks detallados: `BENCHMARKS.md` en el repositorio del modelo
