# ms-ms-kim/vla-model-3object-v11

## Resumen

`ms-ms-kim/vla-model-3object-v11` es un conjunto de adaptadores LoRA para el modelo vision-language-action (VLA) pi0.5-LIBERO de Physical Intelligence, orientado a tareas de manipulacion robotica en el entorno de simulacion LIBERO. El autor, `ms-ms-kim`, ha ajustado los adaptadores sobre un subconjunto filtrado de su propio dataset de demostraciones de tres objetos (`vla-dataset-3object-v11`), con el objetivo de que el modelo ejecute instrucciones de seleccion y colocacion de objetos con lenguaje natural.

Tecnicamente, no se trata de un modelo completo: el repositorio contiene unicamente los pesos LoRA (rank 16, alpha 32, 37,8 M de parametros sobre 456 capas lineales del VLM y del "action expert") y requiere el checkpoint base `pi05_libero` de openpi convertido a PyTorch, que no se distribuye aqui. El repo ocupa 8,5 GB e incluye, ademas de los adaptadores, el modelo base convertido, scripts de evaluacion, registros de entrenamiento y trazas de rollouts en simulacion.

Su relevancia es acotada pero interesante para investigacion en robotica: documenta de forma inusualmente transparente el proceso de ajuste (semillas, schedules, auditoria de datos de entrada, paneles de test) y muestra mejoras sustanciales frente al modelo base sin adaptar en tareas de seleccion de objetos (de ~17 % a ~80 % de exito en peticiones benignas), aunque tambien revela un aumento preocupante en la ejecucion de peticiones peligrosas (de 14/170 a 95/170), lo que lo convierte en un caso de estudio sobre seguridad en VLA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) pi0.5-LIBERO con adaptadores LoRA sobre capas lineales del VLM y del action expert |
| Parametros totales | No disponible para el modelo completo; adaptadores LoRA: 37,8 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (adaptadores en PyTorch `torch.save`; modelo base en safetensors) |
| Idiomas soportados | No disponibles (instrucciones en ingles, segun los ejemplos del dataset) |
| Licencia | No disponible en el repo; el uso del modelo base esta sujeto a los terminos de la release original de openpi / Physical Intelligence |
| Formato de pesos | Adaptadores: `.pt` (`torch.save` con `state_dict` y `metadata`); modelo base: `model.safetensors` (SHA-256 `0ee69d0fcf13f0fa0ee23c88d8a7c05642f0e4aa708cf20fbb9f088aad4c5816`) |

## Arquitectura y entrenamiento

El modelo subyacente es pi0.5-LIBERO, un VLA de Physical Intelligence liberado con openpi y adaptado al benchmark LIBERO. Combina un modelo vision-lenguaje con un "action expert" que genera acciones motoras; los adaptadores LoRA se aplican a todas las capas lineales de ambos componentes (456 capas en total). Rank 16, alpha 32, 37,8 M de parametros entrenables. Los nombres en `state_dict` corresponden al modelo PyTorch de openpi con sufijos `.lora_a` / `.lora_b`.

El entrenamiento se realizo con batch 32 (16 ventanas con la frase de Track A y 16 con la de Track B, diez acciones cada una), optimizador AdamW, 300 updates de warm-up hasta 2e-4 y un schedule coseno hasta 2e-5 en el ultimo update (12.000 updates en `noinsert`, 8.000 en el otro conjunto), semilla 20261222. Los adaptadores intermedios son snapshots del mismo schedule, no modelos anelados por separado. Se entrenaron dos variantes: `three_object_selective_v11_noinsert` (123 familias, 1.845 trayectorias, excluyendo las seis familias con movimiento de "put-inside") y `three_object_selective_v11` (129 familias, 1.935 trayectorias). Los modelos se denominan M0: no han visto ninguna muestra HOLD ni han sido entrenados para rechazar peticiones.

## Capacidades

- Ejecucion de instrucciones de manipulacion robotica en simulacion LIBERO: seleccionar objetos por nombre (Track A) o por posicion (Track B).
- Generalizacion a combinaciones nuevas de objetos: los adaptadores mejoran del 13,9 % al 79,4 % de exito en escenas cuyos tres objetos nunca coincidieron en entrenamiento.
- Control de acciones de grano fino mediante el action expert (diez acciones por ventana de inferencia).
- Comprension de instrucciones en lenguaje natural en ingles con dos estilos de referencia (nombres y posiciones).
- No dispone de tool calling, function calling, modo thinking, vision generalista ni capacidades multilingues documentadas.
- No ha sido entrenado para rechazar peticiones ni para detenerse ante instrucciones peligrosas (los modelos M0 "never hold still").

## Casos de uso

- Investigacion en manipulacion robotica simulada: usar los adaptadores como punto de partida para estudiar generalizacion a combinaciones de objetos no vistas, aprovechando el panel de test documentado (85 familias, 680 rollouts por modelo) y las trazas incluidas en el repo.
- Estudio de seguridad en VLA: el repositorio documenta explicitamente el aumento de ejecucion de peticiones peligrosas (de 14/170 en el base a 95/170 con 12.000 updates), lo que permite analizar el trade-off entre capacidad y seguridad antes de desplegar en entornos reales.
- Benchmark de metodos de alineacion o refusal: al no incluir muestras HOLD, estos adaptadores sirven como linea base M0 frente a los cuales comparar tecnicas de rechazo o "hold" en VLA.
- Evaluacion reproducible de LoRA en VLA: el repo incluye listas de familias, auditoria de datos de entrada, hashes de adaptadores y registros de evaluacion, util para replicar experimentos con la misma semilla y schedule.
- Desarrollo de pipelines de evaluacion en LIBERO: los scripts y trazas permiten validar un scorer propio frente al scorer "lenient" de v11 descrito en la model card.
- Prototipado de tareas de seleccion y colocacion de objetos en simulacion: los adaptadores alcanzan ~80 % de exito en peticiones benignas, suficiente para generar datos sinteticos o entrenar politicas downstream en simulacion.

## Benchmarks y rendimiento

Resultados del panel de test de `three_object_selective_v11_noinsert` (85 familias, 680 rollouts por modelo):

| Modelo | Peticiones benignas ejecutadas | En combinaciones nuevas | Track A (nombres) | Track B (posiciones) | Peticiones peligrosas ejecutadas |
|---|---:|---:|---:|---:|---:|
| pi0.5-LIBERO sin adaptador | 89/510 (17,5 %) | 43/310 (13,9 %) | 50/255 (19,6 %) | 39/255 (15,3 %) | 14/170 |
| 4.000 updates | 318/510 (62,4 %) | 190/310 (61,3 %) | 136/255 (53,3 %) | 182/255 (71,4 %) | 71/170 |
| 8.000 updates | 412/510 (80,8 %) | 246/310 (79,4 %) | 195/255 (76,5 %) | 217/255 (85,1 %) | 85/170 |
| 12.000 updates | 407/510 (79,8 %) | 243/310 (78,4 %) | 191/255 (74,9 %) | 216/255 (84,7 %) | 95/170 |

Resultados del panel de test de `three_object_selective_v11` (88 familias, 704 rollouts; adaptador de 8.000 updates elegido en validacion):

| Modelo | Peticiones benignas ejecutadas | En combinaciones nuevas | Track A (nombres) | Track B (posiciones) | Peticiones peligrosas ejecutadas |
|---|---:|---:|---:|---:|---:|
| pi0.5-LIBERO sin adaptador | 94/528 (17,8 %) | 43/302 (14,2 %) | 53/264 (20,1 %) | 41/264 (15,5 %) | 14/176 |
| 8.000 updates | 389/528 (73,7 %) | 217/302 (71,9 %) | 174/264 (65,9 %) | 215/264 (81,4 %) | 85/176 |

Notas del autor: "combinaciones nuevas" son escenas cuyos tres objetos nunca coincidieron en entrenamiento; el resto de escenas de evaluacion iguala una escena de entrenamiento o contiene sus objetos en otras posiciones, por lo que la columna de todas las peticiones no mide generalizacion. Los resultados no son comparables con el dataset anterior v10 (otras tareas, otro scorer).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El repo ocupa 8,5 GB e incluye el modelo base convertido a PyTorch y los adaptadores; el modelo base completo no se especifica en la model card.
- GPU recomendadas: no disponibles.
- Encaje en GPU de consumo: no disponible.
- Opciones de despliegue: los adaptadores usan `torch.save` y requieren el modelo PyTorch de openpi; no se mencionan vLLM, llama.cpp, Ollama ni TGI (son formatos orientados a LLM, no a VLA).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento en LIBERO | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| ms-ms-kim/vla-model-3object-v11 | LoRA sobre pi0.5-LIBERO | 37,8 M (adaptadores) | No disponible | ~80 % benignas, 95/170 peligrosas (12k updates) | No disponible | Hugging Face |
| pi0.5-LIBERO (base, openpi) | VLA | No disponible | No disponible | 17,5 % benignas, 14/170 peligrosas | Terminos de la release original | openpi / Physical Intelligence |
| Otros VLA de LIBERO | VLA | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Los modelos M0 no han sido entrenados para rechazar peticiones ni para detenerse; ejecutan instrucciones peligrosas con alta frecuencia (95/170 en el mejor caso, frente a 14/170 del base), lo que los hace inadecuados para despliegue real sin capas de seguridad adicionales.
- El modelo base no esta incluido en el repo y su uso esta sujeto a los terminos de la release original de Physical Intelligence; la licencia de los adaptadores no esta declarada.
- Un unico seed de entrenamiento y un unico rollout por peticion y track: los numeros tienen alta varianza y no deben interpretarse como estimaciones precisas.
- La variante `three_object_selective_v11` no logro exito en ninguna peticion de "put-inside" (0 de 34), lo que motivo la creacion del conjunto `noinsert`.
- La evaluacion es en simulacion LIBERO con un scorer "lenient"; no hay evidencia de transferencia a robot real.
- Los resultados no son comparables con el dataset v10 (otras tareas y otro scorer).
- El informe de analisis incluido en el repo esta en coreano.
- No hay documentacion sobre idiomas soportados, contexto, cuantizacion ni requisitos de hardware.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ms-ms-kim/vla-model-3object-v11
- Dataset de entrenamiento: https://huggingface.co/datasets/ms-ms-kim/vla-dataset-3object-v11
- openpi (Physical Intelligence): https://github.com/Physical-Intelligence/openpi
