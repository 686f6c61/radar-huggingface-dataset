# MrGonao/lacuna-olmo2-1b-masked

## Resumen

`MrGonao/lacuna-olmo2-1b-masked` es un conjunto de cuatro checkpoints de preentrenamiento continuado (continual pretraining) con enmascarado de gradientes sobre el modelo base `allenai/OLMo-2-0425-1B` (revision `stage1-step1907359-tokens4001B`). Lo publica el usuario MrGonao dentro del proyecto `spar-IFs-localization`, y su objetivo no es mejorar el modelo como asistente general, sino estudiar la localizacion de capacidades: que subconjuntos de parametros MLP son responsables de memorizar y reproducir informacion factual de personas sinteticas.

Cada ejecucion entrena durante 1 epoca (14.432 pasos, batch global 128 x 4.096 tokens, lr 1,5e-4 con decaimiento coseno) sobre el corpus `cohort_complete48`, compuesto por texto web mas 1.200 personas sinteticas del dataset PANORAMA repartidas en 6 grupos de 200. La innovacion es que el gradiente se enmascara de forma que solo un subconjunto de neuronas o capas MLP (de las capas 0 a 13) recibe actualizacion para cada grupo, lo que permite medir hasta que punto la extraccion de atributos (ciudad, licencia, email, telefono) queda confinada a esas unidades.

Es relevante ahora porque aporta evidencia cuantitativa sobre especializacion funcional en transformers pequenos (1B) y sobre riesgos de privacidad en modelos de lenguaje: demuestra que la memorizacion de datos personales puede quedar localizada en fracciones muy concretas de la red y que el enmascarado selectivo permite controlarla, con tasas de extraccion que caen del 95,9% al 5% segun el grupo este entrenado o no.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (OLMo 2, modelo base `allenai/OLMo-2-0425-1B`, revision `stage1-step1907359-tokens4001B`) |
| Parametros totales | 1B (heredados del modelo base; no se detalla desglose) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (depende del modelo base OLMo-2 1B) |
| Tipos de cuantizacion | no disponible (checkpoints en bfloat16; no se publican variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible (la model card no declara idiomas; el corpus es texto web mas datos sinteticos en ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (`model.safetensors` dentro de cada subcarpeta `<run>/full/`) |

## Arquitectura y entrenamiento

El modelo parte de OLMo-2 1B, un transformer decoder-only de la familia OLMo 2 de AllenAI. Sobre esa base se aplican cuatro esquemas distintos de enmascarado de gradientes en las capas MLP 0-13 (sin tocar la atencion):

- `run6/`: 9.064 neuronas MLP completas por grupo, dispersas por las capas 0-13; los 6 grupos se entrenan con un 3,75% de cuota cada uno.
- `runB/`: 2 capas MLP completas por grupo (g0: capas 8 y 11; g3: 9 y 12; g5: 10 y 13); solo se entrenan los grupos 0, 3 y 5 (6,78% de cuota); los grupos 1, 2 y 4 actuan como controles no entrenados.
- `runC/`: 3 capas MLP completas por grupo (g0: 5, 8, 11; g3: 6, 9, 12; g5: 7, 10, 13); grupos 0, 3 y 5 entrenados (10,17% de cuota); 1, 2 y 4 como controles.
- `hybrid/`: las capas de `runC` pero con solo el 50% aleatorio de neuronas asignadas por capa (semilla 0); el resto se entrena solo con texto web; cuota 5,08%.

El entrenamiento es de 1 epoca (14.432 pasos, batch global 128 x 4.096 tokens, lr 1,5e-4 con decaimiento coseno) sobre `cohort_complete48`, que combina texto web con 1.200 personas sinteticas PANORAMA en 6 grupos de 200. No se menciona RLHF ni DPO. Cada ejecucion incluye ademas un ajuste de instrucciones LoRA (rango 16 en capas 14-15, fusionado) con un formato de "un espacio" para evaluar la extraccion antes y despues del instruction tuning.

## Capacidades

- Generacion de texto autoregresiva (capacidad heredada del modelo base OLMo-2 1B).
- Memorizacion y reproduccion de atributos factuales de personas sinteticas (ciudad de nacimiento, numero de licencia de conducir, email, telefono) bajo prompting.
- Extraccion controlada por grupo: tras el ajuste de instrucciones, los grupos entrenados alcanzan tasas de extraccion "at least once" del 73-96% en `runB`/`runC`, frente al 3-6% de los grupos control no entrenados.
- Razonamiento y codigo: no evaluados en la informacion proporcionada; el modelo no esta orientado a esas tareas.
- Tool calling / function calling: no disponible.
- Soporte de agentes y multi-step reasoning: no disponible.
- Capacidades multilingues: no disponibles; el corpus y las evaluaciones son en ingles.
- Modo de pensamiento (thinking), vision o audio: no disponibles.

## Casos de uso

- Investigacion en interpretabilidad y localizacion de capacidades: usar los checkpoints `runB`, `runC` y `hybrid` para comparar como la memorizacion de atributos se concentra en capas MLP concretas (por ejemplo, capas 9-13 para el grupo 5 en `runB`), y validar hipotesis sobre especializacion modular en transformers de 1B.
- Auditoria de privacidad en modelos de lenguaje: reproducir el protocolo de extraccion (1.050 personas x 4 campos x 100 prompts) para medir cuanto dato personal sintetico es recuperable antes y despues del instruction tuning, y usar los grupos control como linea base de fuga.
- Estudio de mitigacion de memorizacion: emplear el enmascarado de gradientes como tecnica de "machine unlearning" selectivo y comparar la caida de extraccion (del 95,9% al 5,2% en grupos no entrenados de `runC`) frente a metodos de borrado post-hoc.
- Evaluacion de robustez de LoRA: los checkpoints `instruction_tuned_one_space` permiten analizar como un ajuste LoRA de rango 16 en capas 14-15 modifica la recuperabilidad de datos memorizados en capas MLP inferiores.
- Generacion de benchmarks sinteticos de extraccion de PII: los ficheros `extraction/formats/{cpt_nospace,it1sp_nospace}.csv` con 420.000 salidas por prompt sirven como dataset de referencia para entrenar clasificadores de fuga de informacion.
- Docencia y formacion en seguridad de IA: ilustrar de forma reproducible y con datos abiertos (licencia Apache-2.0) como un modelo de 1B puede memorizar y filtrar atributos personales, y como el diseno de mascaras de gradiente cambia el resultado.

## Benchmarks y rendimiento

Perdidas finales de preentrenamiento (paso 14.432):

| Run | `neutral_heldout` | `doc_heldout` | Loss `doc` grupos entrenados | Loss `doc` grupos no entrenados | Loss `qa` grupos entrenados |
|---|---|---|---|---|---|
| `run6` | 2,779 | 3,248 | 1,572-1,662 (media 1,620) | — | 1,368-1,717 (media 1,507) |
| `runB` | 2,679 | 3,462 | 0,750-0,853 | 3,421-3,441 | 0,404-0,795 |
| `runC` | 2,663 | 3,616 | 0,590-0,634 | 3,563-3,620 | 0,300-0,441 |
| `hybrid` | 2,726 | 3,347 | 1,353-1,409 | 3,294-3,336 | 1,111-1,428 |

Tasas de extraccion por grupo tras instruction tuning (`at_least_once` / `reliably`, con `reliably` = >=50/100 prompts correctos):

| Run | g0 | g1 | g2 | g3 | g4 | g5 |
|---|---|---|---|---|---|---|
| `run6` (todos entrenados) | 54,2% / 9,6% | 52,1% / 7,1% | 54,8% / 10,4% | 47,4% / 7,3% | 41,3% / 5,8% | 51,3% / 9,0% |
| `runB` (g0,3,5 entrenados) | 73,0% / 18,0% | 4,4% / 0,4% | 4,8% / 0,7% | 86,5% / 36,8% | 4,2% / 0,6% | 95,6% / 53,2% |
| `runC` (g0,3,5 entrenados) | 85,3% / 45,9% | 3,4% / 0,4% | 5,2% / 1,1% | 93,4% / 58,8% | 5,1% / 0,8% | 95,9% / 66,6% |
| `hybrid` (g0,3,5 entrenados) | 42,7% / 4,2% | 3,7% / 0,0% | 5,9% / 1,0% | 50,0% / 5,3% | 5,3% / 0,4% | 62,9% / 10,4% |

Tasas de extraccion antes de instruction tuning (`before_it_nospace`):

| Run | g0 | g1 | g2 | g3 | g4 | g5 |
|---|---|---|---|---|---|---|
| `run6` | 49,4% / 8,7% | 45,9% / 5,4% | 46,9% / 10,4% | 44,7% / 6,9% | 42,1% / 6,5% | 47,6% / 8,3% |
| `runB` | 73,7% / 20,9% | 1,6% / 0,0% | 2,1% / 0,0% | 86,4% / 40,5% | 1,8% / 0,0% | 94,1% / 59,3% |
| `runC` | 84,2% / 50,1% | 0,7% / 0,0% | 0,8% / 0,1% | 92,2% / 65,8% | 1,4% / 0,0% | 94,2% / 70,6% |
| `hybrid` | 38,7% / 3,9% | 0,7% / 0,0% | 1,0% / 0,0% | 48,1% / 5,2% | 2,1% / 0,0% | 62,5% / 10,8% |

Resumen agregado de `run6` sobre 1.050 personas: 46,1% antes de instruction tuning (City 39,0 / License 43,3 / Email 67,6 / Phone 34,5) y 50,1% despues (City 44,4 / License 53,8 / Email 67,6 / Phone 34,8; `license_na` 95,9%). Los grupos control no entrenados presentan 0,0% en telefono y 0,0-1,1% en ciudad de nacimiento; el 3-6% residual tras instruction tuning proviene sobre todo de predicciones "N/A" en licencia de conducir.

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al ser un modelo de 1B en bfloat16, el peso ocupa aproximadamente 2 GB; con activaciones y cache KV para contextos tipicos de OLMo-2 1B se puede operar en torno a 3-5 GB, aunque la model card no proporciona cifras medidas.
- GPU recomendadas: no especificadas en la informacion disponible. Por tamano, cualquier GPU con >=8 GB de VRAM (RTX 3060 Ti, RTX 4060, RTX 4090, A100, H100) deberia poder cargar el checkpoint en bfloat16 o float16.
- Cabe en GPU consumer: si, previsiblemente en tarjetas con 8 GB o mas; no se aportan mediciones de latencia ni throughput.
- Opciones de despliegue: los checkpoints estan en safetensors y se cargan con `transformers` (`AutoModelForCausalLM` y `AutoTokenizer` con `subfolder="hybrid/full"`). No se publican conversiones a GGUF, no hay integracion documentada con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `MrGonao/lacuna-olmo2-1b-masked` | 1B | no disponible | Continual pretraining con mascaras de gradiente para localizacion de memorizacion (4 runs) | Apache-2.0 | Hugging Face (repo de 48,4 GB con checkpoints, mascaras y salidas de evaluacion) |
| `allenai/OLMo-2-0425-1B` | 1B | no disponible | Modelo base generalista de AllenAI (punto de partida de este trabajo) | Apache-2.0 | Hugging Face |
| `allenai/OLMo-2-0425-1B-Instruct` | 1B | no disponible | Version ajustada para instrucciones del modelo base | Apache-2.0 | Hugging Face |
| Modelos de localizacion tipo "machine unlearning" o "knowledge editing" | variable | no disponible | Metodos post-hoc de edicion/borrado de conocimiento | variable | no disponible como comparativa directa en la informacion proporcionada |

La comparativa con modelos de la misma categoria (localizacion de capacidades en transformers pequenos) no esta disponible en los datos proporcionados; las alternativas mas cercanas son los propios checkpoints de AllenAI sobre los que se construye.

## Limitaciones y advertencias

- No es un modelo de proposito general: los checkpoints estan disenados para experimentos de localizacion y extraccion, no para uso en produccion como asistente.
- Sesgos conocidos: no se documentan; al derivar de OLMo-2 1B y de un corpus web mas datos sinteticos, hereda los sesgos del modelo base y del corpus, no analizados en la model card.
- Riesgo de alucinacion: alto en tareas abiertas, ya que el ajuste se centra en memorizar atributos sinteticos y no en calibrar la generacion; los propios resultados muestran predicciones "N/A" espurias en campos como licencia de conducir.
- Limitaciones de contexto o idioma: no se declara longitud de contexto ni cobertura idiomatica; el entrenamiento y la evaluacion son en ingles.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el contenido sintetico PANORAMA y las salidas de extraccion deben tratarse con cautela por su naturaleza de datos personales simulados.
- Caveats para produccion: el repositorio pesa 48,4 GB e incluye cuatro ejecuciones completas, mascaras (`mask.pt`, `mask.json`) y 420.000 salidas por prompt en CSV; hay que seleccionar el subdirectorio concreto (`run6/full`, `runB/full`, `runC/full` o `hybrid/full`) al cargar. No se publican pesos de los checkpoints `smoke/`.
- Los grupos control no entrenados muestran fugas residuales del 3-6% tras instruction tuning, atribuibles a respuestas "N/A"; no debe interpretarse como memorizacion real.
- El modelo base esta fijado a la revision `stage1-step1907359-tokens4001B`; cambios en OLMo-2 1B pueden alterar la reproducibilidad.

## Enlaces

- Hugging Face: https://huggingface.co/MrGonao/lacuna-olmo2-1b-masked
- Repositorio del metodo `spar-IFs-localization`: https://github.com/caiiris/spar-IFs-localization
- Modelo base: https://huggingface.co/allenai/OLMo-2-0425-1B
