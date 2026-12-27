# dorti/LIFT-paper-models

## Resumen

`dorti/LIFT-paper-models` es un repositorio de pesos liberado por el autor dorti que agrupa los modelos complementarios de la familia LIFT (Latent Information Feedback Transformers), presentados en el articulo "Pretraining Latent Information Feedback Transformers with Teacher Supervision" (arXiv:2609.38149). El repositorio adicional a los tres modelos principales de la Tabla 1 del paper (LIFT-135M, LIFT-350M y LIFT-1B): aqui se recogen otras semillas de entrenamiento, otros profesores, estudios de ablacion y modelos entrenados mas alla del presupuesto del profesor, cada uno en su propia subcarpeta.

LIFT es una arquitectura derivada de OLMo 2 en la que el modelo, en lugar de procesar solo los tokens de entrada, recibe tambien un estado latente procedente de la posicion anterior (realimentacion de informacion latente), entrenado con supervision de un modelo profesor. Los pesos se distribuyen en formato safetensors para la libreria transformers, con codigo personalizado (`custom_code`), y el repositorio ocupa 65,7 GB en total.

Su relevancia ahora es metodologica: permite reproducir y auditar el efecto de cada decision de diseno del entrenamiento (realimentacion de estados frente a placeholder aprendido, anchura del canal `k`, numero de pasadas de refinamiento, retirada temprana del profesor) mediante registros `provenance.json` con los flags exactos de cada ejecucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de tipo OLMo 2 con canal de realimentacion de estados latentes (LIFT) |
| Parametros totales | 135M en las subcarpetas documentadas de este repositorio; resto de tamanos en el catalogo general del proyecto (LIFT-135M, LIFT-350M, LIFT-1B) |
| Parametros activos | No aplica (arquitectura densa, no MoE) |
| Longitud de contexto | No disponible (la evaluacion del paper usa secuencias de 1.024 tokens) |
| Tipos de cuantizacion | No disponible en el repositorio (pesos en safetensors; no se publican conversiones GGUF ni AWQ) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, cargables con transformers y `trust_remote_code=True` |

## Arquitectura y entrenamiento

La arquitectura sigue la base del Transformer OLMo 2 con una modificacion en la entrada de cada capa: durante el entrenamiento y la generacion, el modelo puede recibir como estado adicional el estado latente de la posicion anterior. El entrenamiento combina la perdida de modelado del lenguaje con una perdida de alineacion supervisada por un modelo profesor: los estados del profesor se inyectan y el tronco aprende a alinearse con ellos. El modo de ejecucion se controla con el argumento `lift_mode`, que admite `"self"` (alimentar los propios estados, modo por defecto y el usado en todas las cifras del paper), `"none"` (placeholder aprendido, una sola pasada paralela), `"refine"` (pasadas paralelas encadenadas) y `lift_states=` (estados externos construidos con `lift_states_from_logits`).

Los datos de entrenamiento provienen de `allenai/olmo-mix-1124`. Las subcarpetas documentadas en la model card corresponden al tamano de 135M y cubren 13,4B, 29,6B y 43,0B tokens de entrenamiento, aso como ablaciones de anchura de canal (`k` = 1, 16, 128, 2048), ablaciones de profesor (`ablation-no-teacher`, `ablation-teacher-input-only`) y `adaptation-2-3-passes` (adaptacion con 2 y 3 pasadas sin gradiente en lugar de 1 y 2). No se indica uso de RLHF ni DPO. La evaluacion del paper emplea perplejidad C4 sobre 971 secuencias de 1.024 tokens; como referencia, el modelo `135M/channel-width-k2048` obtiene 30,52 de perplejidad C4 en modo `"self"` y 32,31 en modo `"none"`, mientras que `135M/past-teacher-budget/43.0B` baja a 27,91 en `"self"`.

## Capacidades

- Generacion de texto autoregresiva en un solo idioma (ingles), con decodificacion voraz y muestreo; la busqueda por haces no esta soportada porque cada haz requeriria su propio estado latente.
- Realimentacion de estados latentes propia (`lift_mode="self"`), placeholder aprendido (`"none"`), refinamiento en varias pasadas (`"refine"`) e inyeccion de estados de otro modelo (`lift_states=`).
- Calculo de la perdida de modelado del lenguaje con `model(ids, labels=ids)` para evaluacion reproducible.
- Carga via `transformers` con `AutoModelForCausalLM` y `AutoTokenizer`, incluido `trust_remote_code=True`.
- No se documentan capacidades de razonamiento avanzado, codigo, matematicas, tool calling, agentes, vision, audio ni modo de pensamiento.

## Casos de uso

- Investigacion en realimentacion de estados latentes y destilacion de conocimiento: este repositorio permite comparar directamente `lift_mode="self"` frente a `"none"` para medir el efecto de la realimentacion en perplejidad C4 sobre el mismo tokenizador y corpus.
- Reproduccion de ablaciones del paper: las subcarpetas de anchura de canal (`k` = 1, 16, 128, 2048) permiten reproducir la curva de perplejidad frente al ancho del estado sin reentrenar.
- Analisis de estabilidad entre semillas: las subcarpetas `seed6198`, `seed6199` y `seed6200` permiten medir la varianza del entrenamiento (por ejemplo, 27,91, 27,91 y 27,95 de perplejidad C4 en la configuracion de 43,0B tokens) con los mismos flags de entrenamiento.
- Estudio del papel del profesor: las configuraciones `ablation-no-teacher` y `ablation-teacher-input-only`, ademas de `43.0B-teacher-dropped-at-16B`, permiten evaluar el impacto de la supervision del profesor y de retirarla durante el entrenamiento.
- Evaluacion de modelos pequenos en GPU de consumo: con 135M parametros y pesos en bfloat16 (del orden de 0,3 GB por modelo trunck, aunque el repositorio completo ocupa 65,7 GB por contener decenas de subcarpetas), cada variante se puede cargar en una tarjeta domestica para medidas de perplejidad o generacion corta.
- Docencia y experimentacion en arquitecturas transformer derivadas: el repositorio incluye config, tokenizador y `provenance.json` por subcarpeta, lo que facilita reproducir el pipeline de entrenamiento a escala de laboratorio.

## Benchmarks y rendimiento

La model card publica perplejidad C4 sobre el conjunto de evaluacion del paper (971 secuencias de 1.024 tokens), distinguendo el modo `"self"` (estados propios) del modo `"none"` (placeholder aprendido):

| Subcarpeta | Tamano | Tokens | C4 PPL own | C4 PPL w/o |
|---|---|---|---|---|
| `135M/ablation-no-teacher/seed6198` | 135M | 13,4B | 31,05 | 32,86 |
| `135M/ablation-no-teacher/seed6199` | 135M | 13,4B | 31,08 | 32,87 |
| `135M/ablation-no-teacher/seed6200` | 135M | 13,4B | 30,97 | 32,63 |
| `135M/ablation-teacher-input-only/seed6198` | 135M | 13,4B | 31,22 | 33,44 |
| `135M/ablation-teacher-input-only/seed6199` | 135M | 13,4B | 31,25 | 33,56 |
| `135M/ablation-teacher-input-only/seed6200` | 135M | 13,4B | 31,21 | 33,40 |
| `135M/adaptation-2-3-passes` | 135M | 13,4B | 30,65 | 32,45 |
| `135M/adaptation-only` | 135M | 13,4B | 32,53 | 32,91 |
| `135M/channel-width-k1` | 135M | 13,4B | 32,20 | 32,59 |
| `135M/channel-width-k16` | 135M | 13,4B | 31,43 | 32,79 |
| `135M/channel-width-k128` | 135M | 13,4B | 30,90 | 32,60 |
| `135M/channel-width-k2048` | 135M | 13,4B | 30,52 | 32,31 |
| `135M/past-teacher-budget/29.6B-seed6198` | 135M | 29,6B | 28,64 | 30,22 |
| `135M/past-teacher-budget/29.6B-seed6199` | 135M | 29,6B | 28,54 | 30,11 |
| `135M/past-teacher-budget/29.6B-seed6200` | 135M | 29,6B | 28,56 | 30,19 |
| `135M/past-teacher-budget/43.0B-no-teacher` | 135M | 43,0B | 27,74 | 29,37 |
| `135M/past-teacher-budget/43.0B-seed6198` | 135M | 43,0B | 27,95 | 29,46 |
| `135M/past-teacher-budget/43.0B-seed6199` | 135M | 43,0B | 27,91 | 29,43 |
| `135M/past-teacher-budget/43.0B-seed6200` | 135M | 43,0B | 27,91 | 29,44 |
| `135M/past-teacher-budget/43.0B-teacher-dropped-at-16B` | 135M | 43,0B | 27,53 | 29,17 |

No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, GSM8K).

## Requisitos de hardware

- VRAM estimada para inferencia: para las subcarpetas de 135M, aproximadamente 0,27 GB de pesos en bfloat16 (13,5e7 parametros x 2 bytes) mas la cache KV; en la practica cabe en cualquier GPU con 1-2 GB de VRAM libre, y el cuello de botella es el codigo personalizado de transformers, no la memoria. El repositorio completo ocupa 65,7 GB en disco porque agrupa decenas de subcarpetas.
- GPU recomendadas: cualquier GPU NVIDIA con soporte bfloat16 (Ampere o posterior, como RTX 3090, RTX 4090, A100, H100); no es necesario hardware de centro de datos para inferencia de una sola subcarpeta.
- Cabe en GPU de consumo: si, en cualquier tarjeta con al menos 2 GB de VRAM, incluida gama de entrada; tambien es viable en CPU para pruebas aisladas.
- Opciones de despliegue: `transformers` con `AutoModelForCausalLM` y `trust_remote_code=True` (es la via documentada). No se documentan soportes para vLLM, llama.cpp, Ollama ni TGI, y al requerir codigo personalizado y estados recurrentes por posicion la integracion en motores de alta concurrencia no esta garantizada.
- Latencia y throughput estimados: no disponible. El modo `"self"` procesa el prompt token a token con cache KV, por lo que es sensiblemente mas lento que una pasada paralela; el modo `"none"` o `"refine"` con `lift_passes` realiza pasadas paralelas, segun indica la model card.

## Comparativa con modelos similares

No se dispone de datos de los modelos base de la familia (LIFT-135M, LIFT-350M, LIFT-1B) ni de los baselines de `dorti/LIFT-baselines` en la informacion proporcionada, por lo que la comparativa cuantitativa no esta disponible. A modo de marco, el repositorio esta disenado para compararse con:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| `dorti/LIFT-paper-models` (este) | 135M (subcarpetas documentadas) | No disponible (eval. a 1.024 tokens) | Apache 2.0 | Hugging Face, transformers + custom_code |
| LIFT-135M / 350M / 1B (Tabla 1) | 135M / 350M / 1B | No disponible | Apache 2.0 | Hugging Face (`dorti/LIFT-*`) |
| Baselines Transformer, Distillation y profesores | No disponible | No disponible | No disponible | Hugging Face (`dorti/LIFT-baselines`) |

## Limitaciones y advertencias

- Modelo de investigacion y monumentalmente pequeno (135M): no debe usarse como asistente de produccion, ni para codigo, matematicas o razonamiento complejo.
- Solo idioma ingles (`en`); no se garantiza calidad en castellano ni en otros idiomas.
- La busqueda por haces no esta implementada porque cada haz requeriria su propio estado latente; solo se admite decodificacion voraz y muestreo.
- El modo `"self"` obliga a procesar el prompt token a token, lo que penaliza la latencia frente a una pasada paralela.
- Requiere `trust_remote_code=True` y ejecucion de codigo personalizado del autor: riesgo de seguridad y de compatibilidad con futuras versiones de `transformers`.
- Riesgo de alucinacion y de generacion incoherente por el tamano del modelo; no hay datos publicados de sesgo, toxicidad o evaluaciones de seguridad en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero no se documentan avisos adicionales; el repositorio incluye `provenance.json` por subcarpeta con los flags exactos de entrenamiento.
- El repositorio pesa 65,7 GB y contiene multiples subcarpetas; el uso en produccion exige descargar solo la subcarpeta deseada, no el repositorio completo.

## Enlaces

- https://huggingface.co/dorti/LIFT-paper-models
- https://arxiv.org/abs/2609.38149
- https://github.com/dortirosh1/LIFT
- https://huggingface.co/dorti/LIFT-135M
- https://huggingface.co/dorti/LIFT-350M
- https://huggingface.co/dorti/LIFT-1B
- https://huggingface.co/dorti/LIFT-baselines
- https://huggingface.co/datasets/allenai/olmo-mix-1124
