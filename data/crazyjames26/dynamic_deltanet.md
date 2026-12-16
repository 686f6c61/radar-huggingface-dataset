# CrazyJames26/Dynamic_DeltaNet

## Resumen

Dynamic DeltaNet es una familia de modelos "estudiante" derivados de Qwen/Qwen3-0.6B en los que las 28 capas de atencion del transformer original se sustituyen por mixers de la familia DeltaNet con atencion lineal (16 cabezas de consulta, 8 cabezas KV compartidas y dimension de cabeza 128). El autor, CrazyJames26, explora variantes de gestion de estado recurrente —`deltanet`, `latest`, `all` y `novelty_top1`— que difieren en como asignan cada token a un banco de estados cuyo tamano crece de forma logaritmica con la longitud de contexto (7 estados a 8K tokens, tope de 8 a partir de 11.193 tokens).

El entrenamiento se realiza en tres fases: destilacion solo de los mixers de reemplazo contra el profesor Qwen3-0.6B congelado (4.360 pasos, 15.0B tokens), preentrenamiento continuo de todos los parametros (4.222 pasos, 15.0B tokens) y SFT (442 pasos). El objetivo declarado es evaluar si la atencion lineal DeltaNet puede aproximar el comportamiento de recuperacion de contexto largo de un transformer denso de 0,6B parametros.

Su relevancia es principalmente de investigacion: es un banco de ablaciones reproducible sobre arquitecturas de atencion lineal aplicadas a modelos pequenos, con checkpoints autocontenidos por modo y fase. Los resultados publicados muestran una brecha considerable frente al modelo nativo en tareas de recuperacion RULER, por lo que debe considerarse un artefacto experimental y no un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de Qwen3-0.6B con las 28 capas de atencion reemplazadas por mixers DeltaNet (atencion lineal); 16 cabezas de consulta, 8 cabezas KV compartidas, head dim 128 |
| Parametros totales | No disponible de forma explicita; el modelo base Qwen/Qwen3-0.6B tiene aproximadamente 0,6B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible de forma explicita; la evaluacion cubre 4K, 8K y 16K tokens y el banco de estados se describe hasta 11.193 tokens |
| Tipos de cuantizacion | No disponible (los checkpoints se publican en safetensors; la carga de ejemplo usa `compute_precision="float32"`) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | `safetensors` (`student.safetensors` + `student_config.json` + tokenizer de Qwen3), en bundles autocontenidos por checkpoint |

## Arquitectura y entrenamiento

La arquitectura parte de Qwen/Qwen3-0.6B y sustituye integramente sus 28 capas de atencion por mixers DeltaNet, una familia de atencion lineal con actualizacion de estado tipo delta rule. El modelo conserva 16 cabezas de consulta, 8 cabezas KV compartidas y dimension de cabeza 128. La innovacion principal es el mecanismo de banco de estados: el modo `deltanet` mantiene un unico estado por cabeza, mientras que `latest`, `all` y `novelty_top1` mantienen un banco de estados cuyo tamano crece de forma logaritmica con la longitud de contexto (7 estados a 8K tokens, saturado en 8 a partir de 11.193 tokens) y se diferencian en que estados reciben cada token.

El entrenamiento tiene tres etapas por checkpoint. La destilacion (4.360 pasos, 15.0B tokens) solo entrena los mixers de reemplazo contra el profesor congelado, con una perdida que combina MSE del hidden final y MSE medio de la salida de cada mixer. El preentrenamiento continuo (4.222 pasos, 15.0B tokens, LR 1e-3 coseno) y el SFT (442 pasos, LR 1e-4 lineal) entrenan todos los parametros con entropia cruzada de siguiente token. Se realizo un barrido de learning rate en destilacion seleccionando 1e-3 por MSE compuesto en held-out (1e-4: 2.511, 5e-4: 1.523, 1e-3: 1.376). Existe una ejecucion previa end-to-end (`deltanet_lr1e-4_v0`) con tasas anteriores, conservada como referencia.

## Capacidades

- Generacion de texto autoregresiva en ingles, heredada del modelo base Qwen3-0.6B.
- Razonamiento y comprension lectora basicos, medidos en la evaluacion de 310 items generales y de comprension.
- Recuperacion de informacion en contexto largo mediante el banco de estados DeltaNet, evaluada con RULER a 4K, 8K y 16K tokens (con rendimiento degradado respecto al nativo).
- Modos de escritura de estado seleccionables: `deltanet`, `latest`, `all` y `novelty_top1`.
- Soporte de tool calling, function calling, agentes multi-paso, vision, audio o modo de razonamiento explicito: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun la model card.

## Casos de uso

- Investigacion en atencion lineal: el modelo sirve como banco de ablaciones controlado para comparar variantes de gestion de estado DeltaNet (`latest`, `all`, `novelty_top1`, `deltanet`) sobre un mismo profesor y presupuesto de entrenamiento, con checkpoints por fase que aıslan el efecto de destilacion, preentrenamiento continuo y SFT.
- Estudio de destilacion de transformers a arquitecturas recurrentes: la perdida de destilacion (MSE del hidden final mas MSE por mixer) y el barrido de learning rate permiten reproducir y analizar la transferencia de capacidades de un transformer denso a un mixer lineal.
- Evaluacion de recuperacion en contexto largo: los resultados RULER a 4K, 8K y 16K permiten medir la brecha entre atencion lineal y atencion completa en tareas de retrieval, util para calibrar expectativas sobre modelos hibridos.
- Prototipado de inferencia con Flash Linear Attention: el paquete `dynamic_deltanet` y la integracion con FLA sirven para experimentar con kernels de atencion lineal en GPU consumer.
- Docencia y formacion: al ser un modelo de 0,6B con licencia Apache 2.0 y checkpoints autocontenidos, es adecuado para explicar en aula la sustitucion de capas de atencion y el coste de la atencion lineal en calidad.
- Referencia negativa para diseno de productos: los datos publicados (RULER 4K de 29-36 frente a 94,50 del nativo) documentan por que no debe desplegarse en produccion sin una mejora sustancial de la recuperacion.

## Benchmarks y rendimiento

Evaluacion de 1.510 muestras (1.200 items RULER con formato `input + answer_prefix`, mas 310 items generales y de comprension lectora). Media de recuperacion RULER:

| Modelo | 4K | 8K | 16K |
|---|---:|---:|---:|
| Qwen3-0.6B (nativo) | 94,50 | 91,19 | 82,75 |
| `latest/sft_step442` | 29,19 | 21,12 | 7,94 |
| `deltanet/sft_step442` | 27,62 | 24,38 | 19,25 |
| `all/sft_step442` | 33,62 | 26,69 | 18,81 |
| `novelty_top1/sft_step442` | 35,94 | 30,69 | 20,50 |
| `deltanet_lr1e-4_v0/sft_step442` | 0,81 | 0,25 | 0,50 |

MSE compuesto en held-out durante el barrido de learning rate de destilacion (128 muestras): 1e-4: 2,511; 5e-4: 1,523; 1e-3: 1,376. Las puntuaciones completas por tarea estan en `sft_step442/evaluation/scores.json` de cada checkpoint. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Con aproximadamente 0,6B parametros, en float32 (precision usada en el ejemplo de carga) el peso ocupa unos 2,4 GB; en float16/bf16 unos 1,2 GB, sin contar overhead de activaciones ni del banco de estados.
- GPU recomendadas: no disponibles en la informacion proporcionada. El ejemplo de carga usa `device="cuda"` y requiere Flash Linear Attention, por lo que se necesita una GPU compatible con FLA.
- GPU consumer: por tamano de parametros cabria en GPUs consumer con 4-8 GB de VRAM, pero no hay confirmacion del autor sobre compatibilidad ni rendimiento.
- Opciones de despliegue: carga mediante el paquete `dynamic_deltanet` (`StudentForCausalLM.from_pretrained`) y Flash Linear Attention; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | RULER 4K / 8K / 16K | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Dynamic DeltaNet (`novelty_top1/sft_step442`) | ~0,6B (base Qwen3-0.6B) | No disponible; evaluado hasta 16K | 35,94 / 30,69 / 20,50 | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen3-0.6B (nativo, profesor) | ~0,6B | No disponible en esta ficha; evaluado hasta 16K | 94,50 / 91,19 / 82,75 | Apache 2.0 | Hugging Face |
| Dynamic DeltaNet (`deltanet/sft_step442`) | ~0,6B | No disponible; evaluado hasta 16K | 27,62 / 24,38 / 19,25 | Apache 2.0 | Hugging Face |
| Dynamic DeltaNet (`latest/sft_step442`) | ~0,6B | No disponible; evaluado hasta 16K | 29,19 / 21,12 / 7,94 | Apache 2.0 | Hugging Face |

No se dispone de comparativas con otras familias de atencion lineal (Mamba, RWKV, GLA) en la informacion proporcionada.

## Limitaciones y advertencias

- Brecha de rendimiento muy grande frente al profesor: en RULER 4K el mejor estudiante obtiene 35,94 frente a 94,50 del Qwen3-0.6B nativo, y a 16K cae a 20,50 frente a 82,75. No es apto para tareas de recuperacion en contexto largo en produccion.
- El modo `latest` degrada especialmente a 16K (7,94), por lo que la eleccion de modo afecta de forma critica al comportamiento.
- La ejecucion previa `deltanet_lr1e-4_v0` presenta resultados practicamente nulos (0,81 / 0,25 / 0,50), lo que evidencia sensibilidad extrema a las tasas de aprendizaje; debe evitarse salvo como referencia historica.
- Solo soporta ingles segun la model card.
- Riesgo de alucinacion: no evaluado en la informacion disponible; al ser un modelo de 0,6B con recuperacion degradada, el riesgo es previsiblemente alto.
- Sesgos conocidos: no documentados en la informacion proporcionada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el estado experimental y los resultados publicados desaconsejan su uso en produccion.
- Dependencias no estandar: requiere el paquete `dynamic_deltanet` del repositorio de GitHub y Flash Linear Attention, lo que anade friccion de despliegue frente a un modelo Qwen3 estandar.
- El repositorio ocupa 40,8 GB por acumular 17 checkpoints; debe descargarse selectivamente con `allow_patterns`.
- Cero descargas y cero likes en el momento de la consulta: no hay validacion de la comunidad ni soporte documentado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CrazyJames26/Dynamic_DeltaNet
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Dataset de entrenamiento: https://huggingface.co/datasets/CrazyJames26/Dynamic_DeltaNet_Dataset
- Codigo: https://github.com/Crazy-James26/Dynamic_DeltaNet
- Flash Linear Attention: https://github.com/fla-org/flash-linear-attention
