# labos-halo/gemma-4-26b-a4b-lab-os-lora

## Resumen

`labos-halo/gemma-4-26b-a4b-lab-os-lora` es un adaptador LoRA entrenado con PEFT sobre el modelo base `google/gemma-4-26B-A4B-it`. Lo publica el equipo labos-halo para la pista `ft-gemma` de la competición White Circle Halo, y su propósito es el ajuste fino del modelo base para tareas de simulación de instrumentación científica y control de herramientas (tool use) en entornos simulados: criostato, potenciostato, CSTR, HPLC, ScreenCheck y Manual2Driver.

El modelo base es un MoE de 26.000 millones de parámetros totales con unos 4.000 millones activos por token, lo que explica el sufijo A4B. El adaptador se distribuye como pesos LoRA en safetensors (5,8 GB de repositorio) y requiere emparejarse con la revisión exacta del modelo base fijada en el repositorio (`4d7ae4984b7db7de8f8457170b3f1a419ee76d52`). La relevancia práctica está en que documenta con detalle un caso de ajuste fino de tool calling en un dominio técnico acotado, con métricas emparejadas frente al modelo stock y con un pipeline de reproducción reproducible.

Conviene señalar que el autor indica explícitamente que todos los instrumentos, datos y replays son simulados y que no se usó hardware real; el modelo no debe emplearse para control físico, trabajo clínico ni operación desatendida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer MoE del modelo base Gemma 4 26B-A4B |
| Parametros totales | 26B (modelo base); el adaptador LoRA se distribuye en un repo de 5,8 GB |
| Parametros activos | ~4B por token (modelo base MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el adaptador se publica en safetensors; el merge evaluado en BF16) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador LoRA PEFT); el merge evaluado se sirve en BF16 |

## Arquitectura y entrenamiento

El adaptador se entrena con LoRA sobre `google/gemma-4-26B-A4B-it`, un modelo MoE de 26B parámetros totales y unos 4B activos por token. El entrenamiento se realizó en el framework Halo (`whitecircle/halo`) para la pista `ft-gemma` de la White Circle Halo Competition. El adaptador publicado corresponde a la variante `prod-unioni-lr4e6-b23b4596aa-u10`, y debe cargarse sobre la revisión exacta del base indicada en los "artifact pins" del repositorio.

Los datos de entrenamiento no se detallan en la información disponible (número de tokens, composición del dataset, uso de RLHF/DPO). El autor sí documenta el protocolo de evaluación: cinco ejecuciones emparejadas por equipo, con 72 casos por brazo en índices 0 a 2, y selección de checkpoint con índices 0 a 8. También advierte de que un grader reservado de ScreenCheck informó revisiones de ejemplos en un corpus ancestro, y que no se sabe qué ejemplos revisados vio el modelo. Además del adaptador, se publica un merge BF16 separado (`labos-halo/gemma-4-26b-a4b-lab-os-merged`) con el que se obtuvieron las puntuaciones reportadas.

## Capacidades

- Generación de texto en inglés orientada a simulación de instrumentación científica.
- Tool calling / function calling, con soporte de parser `gemma4` en vLLM (`--enable-auto-tool-choice --tool-call-parser gemma4`).
- Razonamiento multi-paso sobre respuestas de herramientas: el autor destaca que en el simulador de criostato un comando puede tener éxito antes de que la muestra alcance temperatura, y el modelo debe releer la temperatura antes de medir.
- Control de instrumentos simulados en seis suites: criostato, potenciostato, CSTR, HPLC, ScreenCheck y Manual2Driver.
- Generación de código de driver a partir de un manual sintético (suite Manual2Driver).
- Capacidades multilingües: no disponible (el modelo declara únicamente `en`).
- No se documentan capacidades de visión, audio ni modo de razonamiento explícito (etiquetas think).

## Casos de uso

- Estudio de tool calling en simulación: el adaptador sirve para analizar cómo el modelo invoca herramientas y cómo verifica o se recupera de sus respuestas, según el propio autor.
- Evaluación de ajuste fino con LoRA sobre MoE: permite reproducir el protocolo emparejado (72 casos por brazo, índices 0 a 2) y comparar stock frente a tuned con la misma orden.
- Investigación en agentes de laboratorio simulado: las seis suites (criostato, potenciostato, CSTR, HPLC, ScreenCheck, Manual2Driver) ofrecen entornos acotados para medir razonamiento multi-paso y recuperación de errores.
- Generación de drivers desde manuales sintéticos: la suite Manual2Driver evalúa la escritura de código de control a partir de documentación, útil como banco de pruebas para agentes de código en dominios técnicos.
- Replay de episodios sin GPU: el checkout de Lab OS en el commit `861c7d46` permite reproducir seis episodios grabados con Python 3.10 o superior sin pesos ni GPU, útil para inspeccionar trayectorias antes de servir el modelo.
- Servido local con vLLM: el merge BF16 fijado (`c49843852322be6d949a8776e828b69ac75f7274`) se sirve con `vllm serve` y `--dtype bfloat16`, adecuado para entornos de evaluación reproducibles.
- Consola en vivo con seis estaciones: el lanzador `projects/lab_os_halo/demo/launch.sh --instrument all` sirve el checkpoint fusionado y puntúa sobre tareas TRAIN estándar, separadas de la evaluación de competición.

## Benchmarks y rendimiento

| Evaluación | Stock | Tuned | Ganancia |
|---|---:|---:|---:|
| Media de seis suites (5 ejecuciones emparejadas) | 0.017555 | 0.682576 | +0.665022 |
| Media sin ScreenCheck | 0.021066 | 0.635758 | no disponible |
| Panel reworded de 24 pares (merge BF16) | 0.0072 | 0.6315 | +0.6244 (IC 95% [+0.5298, +0.7049]) |

Notas del autor: las cifras son puntuaciones medias de tarea en escala 0 a 1, no tasas de aprobado. El panel reworded usa instrucciones iniciales reformuladas y mundos de simulación distintos, con cuatro pares por suite; incluye cuatro fallos del stock puntuados a cero y el intervalo aplica solo a ese panel. Manual2Driver obtuvo la media tuned más baja, 0.291776; en 144 pares ejecución-caso de los dos ensayos, la mediana de intentos de acción fue 60 para stock y 23 para tuned (el recuento no mide tiempo ni tokens). No hay resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El modelo base es un MoE de 26B totales y ~4B activos; el merge evaluado se sirve en BF16 con vLLM, lo que implica pesos en BF16 del modelo completo.
- GPU recomendadas: no disponible en la información proporcionada.
- Encaje en GPU de consumo: no disponible; el autor indica que le gustaría ejecutarlo en un ordenador pequeño in situ, pero no ha medido ajuste de memoria ni latencia.
- Opciones de despliegue: vLLM con el merge BF16 fijado (`vllm serve ... --dtype bfloat16 --enable-auto-tool-choice --tool-call-parser gemma4`); carga del adaptador LoRA con PEFT emparejado a la revisión exacta del base; replay de episodios grabados sin pesos ni GPU mediante el checkout de Lab OS.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| labos-halo/gemma-4-26b-a4b-lab-os-lora | 26B totales / ~4B activos (base) | no disponible | 0.682576 (media 6 suites, tuned) | apache-2.0 | Hugging Face, adaptador LoRA PEFT |
| google/gemma-4-26B-A4B-it (stock) | 26B totales / ~4B activos | no disponible | 0.017555 (media 6 suites) | no disponible en la información | Hugging Face, modelo base |
| labos-halo/gemma-4-26b-a4b-lab-os-merged | 26B totales / ~4B activos | no disponible | 0.6315 en panel reworded de 24 pares | no disponible en la información | Hugging Face, merge BF16 |

No se dispone de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Todos los instrumentos, datos y replays son simulados; no se usó hardware real.
- Uso prohibido por el autor para control físico, trabajo clínico o operación desatendida.
- El adaptador debe cargarse sobre la revisión exacta del modelo base (`4d7ae4984b7db7de8f8457170b3f1a419ee76d52`); las puntuaciones reportadas provienen del merge BF16 separado.
- Las métricas son puntuaciones medias de tarea en escala 0 a 1, no tasas de aprobado, y son resultados del equipo, no del organizador.
- Los reruns reutilizan casos (índices 0 a 2) y la selección de checkpoint usó índices 0 a 8, por lo que no miden generalización a casos independientes.
- Un grader reservado de ScreenCheck informó revisiones de ejemplos en un corpus ancestro; se desconoce qué ejemplos revisados vio el modelo.
- El panel reworded de 24 pares no tiene comando público para reproducirlo exactamente; la comprobación de texto exacto no establece novedad semántica ni ausencia en el pretraining.
- Manual2Driver tiene la media tuned más baja (0.291776) y requiere Bubblewrap sin red, sin alternativa no aislada.
- La ruta de scoring con la imagen de juez fijada carece de confinamiento por caso de sistema de archivos y red en los programas de Manual2Driver; debe ejecutarse en entorno desechable sin credenciales ni montajes sensibles.
- El modelo declara únicamente inglés (`en`); no se documentan sesgos conocidos ni riesgo de alucinación más allá de lo indicado.
- No se ha medido el ajuste de memoria ni la latencia en un equipo pequeño in situ.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/labos-halo/gemma-4-26b-a4b-lab-os-lora
- Revisión inmutable del adaptador enviado: https://huggingface.co/labos-halo/gemma-4-26b-a4b-lab-os-lora/tree/d39aa73cbc79a4db6cd145a8fca583fa86cdec0c
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Revisión fijada del modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it/tree/4d7ae4984b7db7de8f8457170b3f1a419ee76d52
- Merge BF16 evaluado: https://huggingface.co/labos-halo/gemma-4-26b-a4b-lab-os-merged
- Revisión fijada del merge: https://huggingface.co/labos-halo/gemma-4-26b-a4b-lab-os-merged/tree/c49843852322be6d949a8776e828b69ac75f7274
- Dataset de casos reworded: https://huggingface.co/datasets/labos-halo/lab-os-eval-reworded/tree/ea2a0adc9eec660b15954e1b42e520501f19291f
- Writeup con desglose por tarea: https://labos-halo-lab-os.static.hf.space/writeup.html
- Página de reproducción: https://labos-halo-lab-os.static.hf.space/reproduce.html#command
- Framework Halo: https://github.com/whitecircle/halo
- Checkout de Lab OS (commit 861c7d46): https://github.com/aktanazat/halo/tree/861c7d46a6fa21cfcff1a4e5808dddeb1a2ff238
- Instrucciones de la consola en vivo: https://github.com/aktanazat/halo/blob/861c7d46a6fa21cfcff1a4e5808dddeb1a2ff238/projects/lab_os_halo/README.md#run-it-yourself
