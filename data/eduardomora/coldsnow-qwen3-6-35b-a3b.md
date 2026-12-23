# EduardoMora/ColdSnow-Qwen3.6-35B-A3B

## Resumen

ColdSnow-Qwen3.6-35B-A3B es un modelo de decision calibrado de un solo paso ("System One") desarrollado por EduardoMora. Se trata de un fine-tune LoRA fusionado en BF16 sobre el modelo base `Qwen/Qwen3.6-35B-A3B`, una arquitectura MoE de 35.000 millones de parametros totales y 3.000 millones activos. Su proposito no es generar texto libre, sino emitir decisiones probabilisticas tipadas (`choice`, `noul`, `score`) con cero tokens generados (`output_tokens = 0`), es decir, mediante un unico forward pass de prefill.

El modelo esta orientado a tareas de clasificacion y calibracion: responde a preguntas de opcion multiple, decisiones binarias y puntuaciones de forma determinista y con probabilidades calibradas por temperatura. La relevancia radica en que reduce el coste de inferencia (sin decodificacion autoregresiva) y mejora la fiabilidad de las confianzas, con una reduccion del 67% en ECE y del 54% en flip rate frente al modelo base en la validacion interna.

El checkpoint se publica con licencia Apache 2.0, en formato safetensors, y el repositorio ocupa 69,3 GB. Fue creado el 22 de diciembre de 2026 y el modelo base pertenece a la familia Qwen3.6.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con capas de atencion completa y capas lineales Gated-DeltaNet (arquitectura `qwen3_5_moe_text`) |
| Parametros totales | 34.660.610.688 (aproximadamente 35B) |
| Parametros activos | aproximadamente 3B (MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repositorio publica pesos en BF16; no se documentan variantes GGUF ni cuantizaciones) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (fine-tune LoRA fusionado en BF16) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3.6-35B-A3B`, un transformer de mezcla de expertos con atencion completa en algunas capas y capas lineales Gated-DeltaNet en otras, lo que reduce el coste de atencion en secuencias largas. Sobre esa base se aplico un LoRA de rango `r=16`, `alpha=32` y `dropout=0.05`, dirigido a las proyecciones de atencion completa (`q/k/v/o_proj`), a las proyecciones de las capas Gated-DeltaNet (`in_proj_qkv/z/b/a`, `out_proj`) y al MLP del experto compartido (`gate/up/down_proj`), con aproximadamente 21 millones de parametros entrenables (81 MB de `adapter_model.safetensors`), posteriormente fusionado en BF16.

El objetivo de entrenamiento es una supervision de prefill de un solo token (`enable_thinking=False`, prefijo final `"Answer:\n"`, `logits_to_keep=1`) con una perdida hibrida de scoring propio: para `CHOICE` y `NOUL` se combina `0.25 * CE_full_vocab + 1.0 * Brier(cand_probs)`, y para `SCORE` se usa `0.25 * CE_full_vocab + 2.0 * RPS(cand_probs)`. Los datos de entrenamiento son 32.000 filas durante 1 epoca, extraidas de 12 conjuntos publicos academicos, de NLI y de rating (`MMLU-Pro`, `ARC-Challenge`, `OpenBookQA`, `MMLU-aux`, `ANLI-R3`, `MultiNLI`, `ContractNLI`, `BoolQ+SQuADv2`, `Feedback-Collection`, `HelpSteer2`, `UltraFeedback`, `SST-5`). El autor declara que no se uso ningun item de JevBench (publico o sellado) en entrenamiento ni en el ajuste de temperatura. La calibracion posterior (`calibration.json`) aplica escalado de temperatura por tipo (`choice: 1.14`, `noul: 1.10`, `score: 1.01`) ajustado por minimizacion de NLL sobre una validacion disjunta de 1.200 filas.

## Capacidades

- Decisiones probabilisticas tipadas: clasificacion de opcion multiple (`choice`), decisiones binarias (`noul`) y puntuaciones (`score`), devueltas como distribuciones sobre un vocabulario de candidatos.
- Inferencia de un solo paso: no genera tokens (`output_tokens = 0`), lo que elimina la decodificacion autoregresiva y reduce la latencia a un unico prefill.
- Calibracion de confianza: probabilidades ajustadas por temperatura por tipo de tarea, con ECE bajo en las particiones evaluadas.
- Consistencia ante parafraseo: 36/36 pares consistentes en la evaluacion JevBench.
- Razonamiento restringido: el modelo se entrena con el modo de pensamiento desactivado (`enable_thinking=False`), por lo que no se documenta soporte de cadenas de razonamiento extensas.
- Tool calling y function calling: no disponible.
- Capacidades de agente y razonamiento multi-paso: no disponibles.
- Multilingue: no disponible.
- Vision, audio y otras modalidades: no disponibles.

## Casos de uso

- Enrutamiento y clasificacion en pipelines de atencion al cliente: el modelo puede decidir entre categorias de una cola de tickets con una sola pasada y probabilidades calibradas, lo que permite fijar umbrales de derivacion a humano a partir de la confianza.
- Control de calidad y moderacion con umbrales de confianza: al emitir probabilidades calibradas (ECE de 0,035 en validacion), es adecuado para sistemas que deben escalar automaticamente las decisiones dudosas.
- Evaluacion automatica de respuestas en benchmarks academicos: su modo `choice` sobre preguntas tipo MMLU o ARC permite puntuar modelos o estudiantes con una inferencia por item y sin generacion.
- Deteccion de contradicciones y verificacion de afirmaciones: el modo `noul` (binario) sirve para decidir si una premisa implica o no una hipotesis en tareas tipo NLI, con una mejora declarada de 5,4 puntos de accuracy frente al base.
- Puntuacion de respuestas y feedback en RLHF: el modo `score` puede usarse como recompensa ligera para evaluar salidas de otros modelos en conjuntos tipo HelpSteer2 o UltraFeedback.
- Filtrado previo en pipelines de recuperacion aumentada: decidir si un fragmento recuperado responde a la consulta antes de invocar un modelo generativo, ahorrando coste de generacion.
- Servicio con vLLM y shim compatible con JevBench: el autor documenta un despliegue con `--enable-prefix-caching` y un endpoint `/v1/systemone` que aplica `calibration.json` y devuelve `output_tokens=0`, util para integrar el modelo como servicio de decision en produccion.

## Benchmarks y rendimiento

Validacion interna disjunta de JevBench (450 items, 9 conjuntos):

| Metrica | Base (Qwen3.6-35B-A3B) | LoRA v1 | Delta |
|---|---:|---:|---:|
| Accuracy | 68,9% | 76,4% | +7,6 pts |
| ECE (10 bins) | 0,1047 | 0,0350 | -67% |
| Flip rate | 16,4% | 7,6% | -54% |
| Masa de vocabulario candidato (media / min) | 0,927 / 0,286 | 0,999 / 0,941 | +0,072 / +0,655 |

Particion publica oficial de JevBench (231 items no vistos: `easy` + `original` + `hard`):

| Particion | N | Accuracy base -> LoRA | Brier base -> LoRA | ECE LoRA (con temperatura) |
|---|---:|---:|---:|---:|
| Total | 231 | 0,840 -> 0,870 (+3,0%) | 0,2110 -> 0,1933 | 0,0391 (bruto 0,0357) |
| tier/easy | 48 | 1,000 -> 1,000 | 0,0004 -> 0,0002 | 0,0079 |
| tier/original | 72 | 0,972 -> 1,000 (+2,8%) | 0,0519 -> 0,0336 | 0,0834 |
| tier/hard | 111 | 0,685 -> 0,730 (+4,5%) | 0,4052 -> 0,3804 | 0,0747 (bruto 0,0765) |
| type/choice | 139 | 0,856 -> 0,885 (+2,9%) | 0,1763 -> 0,1699 | 0,0441 |
| type/noul (binario) | 74 | 0,811 -> 0,865 (+5,4%) | 0,2789 -> 0,2259 | 0,0613 (bruto 0,0903) |
| Consistencia ante parafraseo | 36 pares | 0,972 -> 1,000 (36/36) | — | — |

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: el checkpoint completo ocupa 69,3 GB, por lo que requiere del orden de 70 GB de VRAM para cargar los pesos en precision completa, mas memoria para activaciones y cache de prefijos.
- GPU recomendadas para BF16: H100 (80 GB) o A100 (80 GB) en configuracion de un solo acelerador; con dos A100 de 40 GB o similar se puede repartir el modelo.
- Caben en GPU de consumo: no en BF16; el autor no publica cuantizaciones GGUF ni versiones reducidas, por lo que no se puede confirmar un despliegue en RTX 4090 (24 GB) sin cuantizar manualmente.
- Opciones de despliegue documentadas: vLLM con `--dtype bfloat16 --enable-prefix-caching --max-logprobs 64` y un shim `/v1/systemone` compatible con JevBench; tambien se ofrece un adaptador en proceso (`Qwen36JevAdapter` en `jevbench_adapter.py`) que pasa la conformidad de `jevbench.adapters.conformance.check_adapter` con 0 violaciones y 0 avisos.
- Latencia y throughput: no disponibles. Al no generar tokens (`output_tokens = 0`), la latencia por peticion equivale a un unico prefill, pero no se publican cifras medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en JevBench | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ColdSnow-Qwen3.6-35B-A3B | 35B totales / 3B activos | no disponible | 0,870 accuracy, Brier 0,1933 (231 items) | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.6-35B-A3B (base) | 35B totales / 3B activos | no disponible | 0,840 accuracy, Brier 0,2110 (231 items) | no disponible en la informacion | Hugging Face |
| Otros modelos de decision calibrada | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparativa con datos es frente al propio modelo base, del que ColdSnow mejora accuracy (+3,0 puntos), Brier (-0,0177) y calibracion (ECE 0,0391 frente a 0,1047 en la validacion interna). No se dispone de datos de otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta especializado en decisiones de un solo paso con `enable_thinking=False`; no es un modelo generativo y no debe usarse para producir texto libre.
- El autor no documenta los idiomas soportados; aunque el base es Qwen, no hay confirmacion de cobertura multilingue en este fine-tune.
- No se publican cuantizaciones ni pesos en formatos ligeros (GGUF, AWQ, GPTQ), lo que limita el despliegue en hardware de consumo.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado el 22 de diciembre de 2026; se trata de un checkpoint muy reciente y sin validacion externa independiente.
- Los benchmarks se limitan a JevBench y a una validacion interna de 450 items; no hay resultados en MMLU, HumanEval, GSM8K ni otros estandares publicos.
- La calibracion por temperatura se ajusto con 1.200 filas de validacion; su generalizacion a dominios distintos de los 12 conjuntos de entrenamiento no esta verificada.
- Riesgo de alucinacion: al ser un clasificador sobre un vocabulario de candidatos, el riesgo se manifiesta como asignacion de probabilidad a opciones incorrectas; el autor reporta una masa de vocabulario candidato minima de 0,941, pero no se documentan analisis de fallos por dominio.
- Aunque la licencia es Apache 2.0, el modelo base Qwen3.6-35B-A3B tiene condiciones propias que deben revisarse antes de uso comercial.
- El shim `/v1/systemone` y el adaptador JevBench son componentes del autor; su mantenimiento y compatibilidad futura no estan garantizados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/EduardoMora/ColdSnow-Qwen3.6-35B-A3B
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- JevBench y adaptador de conformidad: no disponible (referenciado en la model card como `jevbench.adapters.conformance.check_adapter`, sin URL)
- Shim `/v1/systemone`: no disponible (referenciado en la model card como `shim.py`, sin URL)
- Paper o blog tecnico: no disponible
