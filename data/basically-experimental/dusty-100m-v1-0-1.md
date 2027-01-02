# basically-experimental/Dusty-100M-v1.0.1

## Resumen
Dusty 100M v1.0.1 es un checkpoint temprano del modelo Pebble 1.5, desarrollado por basically-experimental. Se trata de un modelo de generacion de texto de 96,3 millones de parametros, con arquitectura propietaria `pebble_1_5`, entrenado con 34.000 millones de tokens (step 32430) y publicado bajo licencia Apache 2.0. Su publicacion corresponde a un estado intermedio de entrenamiento: no es un modelo final ni afinado para instrucciones.

El modelo esta pensado como ejercicio de investigacion en modelos pequenos de lenguaje, orientado a tareas de generacion de texto, completado y evaluacion comparativa (indice int 13.80, puesto 60 de 288 segun la nota del autor con fecha 2026.12.13). Su relevancia radica en ser un snapshot verificable de la curva de entrenamiento de la familia Pebble 1.5, con benchmarks publicados de razonamiento, conocimiento y completado de codigo.

Soporta tres idiomas declarados (ingles, chino y aleman), aunque no hay informacion sobre el equilibrio de datos por idioma. No dispone de capacidades de vision. El repositorio ocupa 0,2 GB en formato safetensors y se distribuye con codigo personalizado (`custom_code`) para transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `pebble_1_5` (arquitectura propietaria; tipo transformer/MoE/SSM no disponible) |
| Parametros totales | 96.287.232 (~96,3 M) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (no se documentan GGUF ni AWQ/GPTQ en el repo) |
| Idiomas soportados | ingles (en), chino (zh), aleman (de) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 0,2 GB) |

## Arquitectura y entrenamiento
El modelo emplea una arquitectura identificada como `pebble_1_5`, con `auto_map`/codigo personalizado en transformers, lo que implica que para cargarlo hay que confiar en codigo remoto (`trust_remote_code`). La model card no detalla si la arquitectura es un transformer clasico, un modelo de mezcla de expertos o una variante hibrida; esta informacion no disponible en los datos proporcionados.

El entrenamiento se realizo sobre 34.000 millones de tokens y el checkpoint corresponde al paso 32430, descrito explicitamente como un checkpoint temprano de la serie Pebble 1.5. No se documenta la composicion del dataset, la presencia de RLHF, DPO, instruccion tuning ni tecnicas de decodificacion especulativa. El nombre de variante v1.0.1 sugiere una revision menor del modelo.

## Capacidades
- Generacion de texto autoregresiva en ingles, chino y aleman.
- Completado de lenguaje, evaluado en la categoria language_completion (78,00% de precision, Elo 1106 en BananaMind Base Bench 1.1).
- Completado de codigo, evaluado en code_completion (52,00% de precision, Elo 1124).
- Conocimiento del mundo y razonamiento logico basicos: world_knowledge 50,00% (Elo 924) y logical_reasoning 44,00% (Elo 1029).
- Razonamiento cuantitativo y aritmetico muy modesto: quantitative 18,00% (Elo 781).
- No soporta vision (indicado explicitamente: "no vision").
- No se documenta soporte de tool calling, function calling, uso como agente, modo de razonamiento extendido ni capacidades multimodales.

## Casos de uso
- Experimentacion academica con modelos de ~100 M: el checkpoint permite trazar la evolucion de la perdida y de benchmarks intermedios dentro de la serie Pebble 1.5, util para estudios de escalado.
- Prototipado rapido de autocompletado de texto: con 96 M parametros y 0,2 GB de peso en safetensors, el modelo puede ejecutarse en cualquier portatil para probar ideas de autocompletado antes de escalar a modelos mayores.
- Evaluacion de pipelines de benchmarking: al publicar resultados de ArithMark, ARC, PIQA, HellaSwag y BananaMind, sirve como caso de referencia para validar suites de evaluacion reproducibles.
- Base de investigacion en destilacion o alineacion: un modelo Apache 2.0 de 96 M puede usarse como estudiante en experimentos de destilacion desde modelos mayores.
- Pruebas de herramientas de inferencia en local: el modelo es lo bastante pequeno para validar cargas con `trust_remote_code` en transformers o conversiones a otros runtimes.
- Desarrollo educativo: ilustrar el flujo completo de un modelo entrenado desde cero, con checkpoints intermedios y seguimiento de metricas.
- Generacion de codigo asistida de baja complejidad (categoria code_completion con 52% de aciertos), siempre con supervision humana.

## Benchmarks y rendimiento

| Benchmark | Metric | Score |
|---|---|---:|
| ARC-Easy | acc_norm | 40,40% |
| ARC-Challenge | acc_norm | 23,63% |
| PIQA | acc_norm | 61,92% |
| HellaSwag | acc_norm | 31,27% |
| ArithMark 2.0 | acc | 36,32% |
| ArithMark 3.0 | acc_norm | 35,20% |

Indice agregado int: **13,80** (el autor indica que a fecha 2026.12.13, ocuparia el puesto 60 de 288; ArithMark 4 no era publico en ese momento).

BananaMind Base Bench 1.1: Elo global **949**, precision 154/350 (44,00%), precision ponderada 41,49%.

| Categoria | Elo | Correctos | Precision | Ponderada |
|---|---:|---:|---:|---:|
| language_completion | 1106 | 39/50 | 78,00% | 76,11% |
| commonsense | 808 | 18/50 | 36,00% | 30,60% |
| world_knowledge | 924 | 25/50 | 50,00% | 45,77% |
| context_tracking | 854 | 15/50 | 30,00% | 30,89% |
| quantitative | 781 | 9/50 | 18,00% | 17,98% |
| logical_reasoning | 1029 | 22/50 | 44,00% | 40,44% |
| code_completion | 1124 | 26/50 | 52,00% | 54,14% |

BananaMind Instruct Bench 1.1: Elo global **724**, tasa de acierto bruta 49/300 (16,33%), puntuacion ponderada 13,55%.

## Requisitos de hardware
- VRAM para inferencia: con 96,3 M parametros en fp16, los pesos ocupan aproximadamente 0,19 GB; en fp32, unos 0,38 GB. Con estado KV y overhead, caben holgadamente en menos de 1-2 GB de VRAM.
- GPU recomendadas: cualquier GPU consumer reciente (RTX 30/40, GTX 16xx o posterior). Tambien corre en CPU y en Apple Silicon.
- Cabe en consumer GPU: si, en practicamente cualquier GPU con al menos 2 GB de memoria; incluso en GPU integradas.
- Opciones de despliegue: transformers (requiere `trust_remote_code` por el codigo personalizado `pebble_1_5`). No hay pesos GGUF publicados, por lo que llama.cpp/Ollama exigirian una conversion propia.
- Latencia y throughput: no disponibles; no se publican mediciones.

## Comparativa con modelos similares
No se han proporcionado datos de comparativas con modelos equivalentes en la informacion disponible. Como referencia de la misma escala (proximos a 100 M de parametros), existen alternativas como GPT-2 small (124 M, licencia MIT) o modelos pequenos derivados de Llama, pero no hay datos comparativos publicados para Dusty 100M en la documentacion facilitada. La tabla siguiente resume lo que se conoce frente a esos modelos genericos:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---:|---|---|---|
| Dusty 100M v1.0.1 | 96,3 M | no disponible | Apache 2.0 | Hugging Face |
| GPT-2 small | 124 M | 1024 tokens | MIT | Hugging Face |
| Modelos Llama pequenos | no comparable | no comparable | Llama Community License | Hugging Face |

## Limitaciones y advertencias
- Es un checkpoint intermedio: la propia model card indica que se trata de un estado temprano de la serie Pebble 1.5, no de un modelo final. Su calidad es muy inferior a la de modelos entrenados a terminar.
- Rendimiento bajo en razonamiento cuantitativo (18,00%) y en seguimiento de contexto (30,00%); no es apto para tareas que requieran matematica fiable o mantener contexto complejo.
- Puntuacion Instruct Bench: Elo 724 y solo 16,33% de aciertos brutos, lo que descarta su uso en produccion para tareas de instrucciones.
- Riesgo alto de alucinacion por la combinacion de modelo pequeno, entrenamiento parcial y baja calidad en conocimiento del mundo (50,00%).
- Sesgos conocidos: no disponibles; no hay informacion sobre composicion del dataset ni sobre sesgos sociales o lingueisticos documentados.
- Idiomas: aunque declara en, zh y de, no se informa del peso relativo de cada idioma; la calidad en chino y aleman no esta medida.
- Licencia Apache 2.0: permite uso comercial y modificacion con atribucion, pero al requerir `trust_remote_code` se recomienda auditar el codigo personalizado del repositorio antes de ejecutarlo.
- Longitud de contexto: no disponible, lo que impide garantizar el manejo de contexto largo en produccion.
- Advertencia de seguridad: al ser un checkpoint temprano con codigo personalizado, es conveniente ejecutarlo en entorno aislado y con revision de pesos.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/basically-experimental/Dusty-100M-v1.0.1
- Otros enlaces (paper, blog, repo o demo): no disponibles en la informacion proporcionada.
