# anatolicvs/qwen2.5-gsm8k-grpo-verl-seeds

## Resumen

El modelo `anatolicvs/qwen2.5-gsm8k-grpo-verl-seeds` es un conjunto de cuatro checkpoints derivados de Qwen2.5-1.5B-Instruct tras un ajuste fino con aprendizaje por refuerzo (GRPO) sobre las preguntas de aritmetica escolar del dataset GSM8K. Lo publica el usuario de Hugging Face `anatolicvs` como continuacion experimental de su primer modelo `qwen2.5-gsm8k-grpo-verl`, con el objetivo de comprobar si el ajuste se repite entre semillas: los cuatro modelos comparten exactamente los mismos 58 pasos de entrenamiento y los mismos hiperparametros, variando unicamente la semilla.

El interes practico es metodologico: el autor publica no solo los pesos, sino tambien la varianza entre ejecuciones (intervalos de confianza del 95 % sobre la mejora). Con el prompt propio de entrenamiento (`last_number`), la mejora media es de +4,8 puntos porcentuales en el conjunto de test de 1.319 preguntas, pero el intervalo cruza cero (-1,7 a +11,3) debido a la semilla 3. Con el prompt de la model card de Qwen2.5-Math (`boxed`), la mejora es de +4,4 puntos (+1,7 a +7,2), mas estable.

Cada checkpoint ocupa 3,1 GB en safetensors con pesos fusionados y tokenizer propio; el repositorio completo pesa 12,4 GB. Es un modelo pequeno (1.500 millones de parametros, denso) pensado para ejecutarse en GPU de consumo y para servir como referencia reproducible de RL sobre modelos de razonamiento matematico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen2.5-1.5B-Instruct) con ajuste RL GRPO |
| Parametros totales | 1.500 millones (heredados de Qwen2.5-1.5B-Instruct) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la model card (heredada de Qwen2.5-1.5B-Instruct: 32.768 tokens segun la documentacion publica del modelo base) |
| Tipos de cuantizacion | No se distribuyen cuantizaciones; los pesos se publican en bfloat16/float32 safetensors. Compatible con cuantizacion posterior (GPTQ, AWQ, GGUF) |
| Idiomas soportados | No disponible en la model card (el modelo base Qwen2.5 soporta multiples idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (cuatro subcarpetas, una por semilla: `grpo_seed1` a `grpo_seed4`) |

## Arquitectura y entrenamiento

Los cuatro checkpoints parten de `Qwen/Qwen2.5-1.5B-Instruct` (licencia Apache-2.0) y se entrenan con el framework `verl` (Apache-2.0) mediante GRPO (Group Relative Policy Optimization). Cada paso de entrenamiento muestrea 8 respuestas por pregunta sobre las 7.473 preguntas de entrenamiento de GSM8K, aplica una recompensa basada en reglas (`last_number` o `boxed` en funcion del prompt), usa la perdida de recorte de PPO y una perdida KL contra el modelo inicial. El entrenamiento dura 58 pasos y solo cambia la semilla entre las cuatro ejecuciones.

No se modifica la arquitectura base: los pesos resultantes se fusionan y se publican por semilla junto con el tokenizer y el `chat_template.jinja`. El repositorio incluye un `backup.json` con los hashes SHA-256 de los 28 ficheros. La semilla 4 se ejecuto dos veces (un fallo de disco detuvo la primera ejecucion en el paso 20 y se reinicio desde cero), lo que conviene tener en cuenta al reproducir. El codigo y la configuracion (`slurms/verl_gsm8k.sh with SET=seeds`) estan enlazados en la model card.

## Capacidades

- Generacion de texto en ingles y otros idiomas segun el modelo base Qwen2.5-Instruct.
- Razonamiento aritmetico de nivel escolar (problemas de varias operaciones), especialidad del ajuste GRPO.
- Razonamiento paso a paso con cadenas de texto largas; el comportamiento depende del prompt utilizado (formato `last_number` o `boxed`).
- Conversacion multirrespuuesta mediante `chat_template.jinja` y tokenizer propio.
- Uso con libreria `transformers` (carga por `subfolder`).
- Soporte de `pipeline_tag = text-generation`; compatible con endpoints.
- No disponible en la model card: tool calling, function calling, agentes, vision, audio, modo thinking.

## Casos de uso

- Reproducibilidad de experimentos RL: los cuatro checkpoints permiten medir la varianza entre semillas de GRPO sobre GSM8K, algo poco frecuente en publicaciones abiertas, y validar configuraciones de PPO+KL.
- Evaluacion metodologica de prompts: comparar `last_number`, `boxed` y el prompt de la model card de Qwen2.5-Math sobre el mismo modelo entrenado para medir cuanto de la ganancia proviene del formato de la pregunta.
- Prototipado de tutores de matematicas escolares: el modelo resuelve problemas de aritmetica de primaria en ingles con precision reportada del 73-77 % en test, suficiente para entornos de investigacion o demos en local.
- Fine-tuning posterior: al estar bajo Apache-2.0 y en safetensors, puede servir como punto de partida para otros ajustes RL o SFT con verl, TRL o Unsloth.
- Investigacion academica sobre RLHF/GRPO: analisis del colapso de politicas entre semillas (por ejemplo, la semilla 3 que anade una oracion extra con un numero y degrada la metrica de ultimo numero).
- Pruebas unitarias de pipelines de inferencia: con 3,1 GB por checkpoint y 1.500 millones de parametros es un banco de pruebas rapido para validar integracion con `transformers`, vLLM o TGI sin coste elevado de GPU.
- Benchmark de calidad de razonamiento en entornos docentes o de investigacion en Espana: comparar el desempeno de variantes Qwen2.5 frente a otros modelos de 1-2 mil millones de parametros sobre subconjuntos de GSM8K.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre las 1.319 preguntas de test de GSM8K, con respuestas greedy (antes = Qwen2.5-1.5B-Instruct sin GRPO):

| Prompt | Metrica | Antes | Seed 1 | Seed 2 | Seed 3 | Seed 4 | Ganancia media (IC 95 %) |
|---|---|---|---|---|---|---|---|
| Propio del entrenamiento | `last_number` | 69,8 | 76,7 | 75,9 | 68,6 | 77,4 | +4,8 (-1,7 a +11,3) |
| Model card Qwen2.5-Math | `boxed` | 70,3 | 76,6 | 73,3 | 75,7 | 73,2 | +4,4 (+1,7 a +7,2) |
| Palabras de la pregunta + `boxed` | `boxed` | 73,6 | 75,1 | 75,4 | 75,3 | 74,8 | +1,5 (+1,1 a +1,9) |

Interpretacion del autor: con el prompt propio de entrenamiento el intervalo incluye el cero; la causa es la semilla 3, que anade una oracion con un numero tras la respuesta correcta, y la metrica `last_number` lee el ultimo numero. Con un prompt no visto en entrenamiento la ganancia se mantiene positiva, indicando que parte de la mejora procede del formato del prompt y no solo del ajuste.

No se han publicado resultados de otros benchmarks (MMLU, HumanEval, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en inferencia (por checkpoint): 3,1 GB en fp16/bf16 mas sobrecarga de KV cache; alrededor de 4 GB de VRAM dedicada para contexto corto, 6-8 GB para contextos medios.
- GPU recomendadas para servicio: A100 40 GB, H100, L40S o RTX 4090; para doble uso como batch de los cuatro checkpoints puede convenir una GPU con 24 GB o mas.
- Caben en GPU de consumo: si, en RTX 3060 12 GB, RTX 4070 12 GB, RTX 4090 24 GB; en cuantizacion 8 bits u 4 bits pueden caber incluso en GPUs de 8 GB.
- Opciones de despliegue: `transformers` (carga directa con `subfolder`), vLLM, TGI, llama.cpp/Ollama tras convertir a GGUF, y endpoints compatibles de Hugging Face.
- Latencia y throughput: no disponibles en la informacion proporcionada. Por tamano (1.500 millones de parametros) se espera un throughput alto en GPUs modernas, pero no hay cifras publicadas por el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Benchmark GSM8K (test, greedy) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `anatolicvs/qwen2.5-gsm8k-grpo-verl-seeds` (este) | 1,5 B densos | No disponible | 68,6-77,4 % segun semilla y prompt | Apache-2.0 | HF, 4 checkpoints |
| `anatolicvs/qwen2.5-gsm8k-grpo-verl` (version previa) | 1,5 B densos | No disponible | Reportado como punto de partida del estudio de semillas | Apache-2.0 | HF |
| `Qwen/Qwen2.5-1.5B-Instruct` (modelo base) | 1,5 B densos | 32.768 tokens (doc. publica) | 69,8-73,6 % segun prompt | Apache-2.0 | HF, amplia adopcion |
| `Qwen/Qwen2.5-Math` (referencia de prompt) | Tamanos variables | No disponible | Prompt `boxed` como referencia del autor (70,3 %) | No disponible en esta ficha | HF |

## Limitaciones y advertencias

- La mejora con el prompt de entrenamiento no es estadisticamente robusta: el intervalo del 95 % cruza cero por culpa de la semilla 3.
- Parte de la ganancia proviene del formato del prompt (`boxed` frente a `last_number`), no necesariamente del ajuste RL.
- El dataset de entrenamiento es solo GSM8K: el modelo es de dominio estrecho para matematicas escolares en ingles; no hay garantia de mejora en otros dominios.
- Idioma: la model card no declara idiomas soportados; el entrenamiento RL se hizo sobre GSM8K en ingles y puede degradar el multilingue del modelo base.
- Riesgo de alucinacion en cadenas largas: la semilla 3 muestra un fallo especifico (anadir una oracion con un numero tras la respuesta correcta), que el parser `last_number` captura como error.
- Reproducibilidad: la semilla 4 se reentreno tras un fallo de disco, por lo que los pasos internos no coinciden completamente con las demas semillas.
- Licencia Apache-2.0 en los pesos, pero el autor no especifica las condiciones de uso derivadas del proceso RL mas alla de las del modelo base.
- No se distribuyen cuantizaciones oficiales; convertir a GGUF o AWQ requiere trabajo adicional y puede introducir pequenas diferencias de calidad no medidas.
- Carencia de informacion de la model card sobre longitud de contexto efectiva tras el ajuste o sobre el prompt wrapper exacto usado en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/anatolicvs/qwen2.5-gsm8k-grpo-verl-seeds
- Primer modelo de la serie: https://huggingface.co/anatolicvs/qwen2.5-gsm8k-grpo-verl
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
- Framework verl: https://github.com/verl-project/verl
- Codigo del autor: https://github.com/anatolicvs/intelligentmachinevision/tree/main/reinforcement_learning/verl
