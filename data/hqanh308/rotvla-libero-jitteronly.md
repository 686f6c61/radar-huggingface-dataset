# hqanh308/rotvla-libero-jitteronly

## Resumen

RotVLA LIBERO checkpoints (color jitter only) es una colección de ocho checkpoints de un modelo de visión-lenguaje-acción (VLA) orientado a manipulación robótica, publicada por el usuario hqanh308 en Hugging Face. El modelo se construye sobre el VLM InternVL3_5-1B y se entrena con el pipeline RotVLA (rama R2I del repositorio OfflineRL4VLA) para resolver tareas del benchmark LIBERO, un conjunto estándar de evaluación de políticas robóticas en entornos simulados.

Cada checkpoint corresponde a una suite de LIBERO (spatial, object, goal, 10) y a un régimen de datos (suite completa con 40k pasos de fase 2, o un 20 % de los episodios con 10k pasos). La receta emplea acción en chunks de 16, espacio de acción ee6d_libero, batch global de 128 y semilla 42, con aumento de datos ColorJitter sobre todas las vistas y sin recorte aleatorio. No se emplea acción latente (LAM none).

La relevancia de esta publicación es práctica: ofrece pesos entrenados y resultados de evaluación reproducibles (protocolo openpi LIBERO, 500 episodios por suite) para quien quiera comparar recetas de aumento de datos o estudiar el efecto del submuestreo de episodios en el rendimiento de políticas VLA. La media reportada es del 91,4 % con datos completos y del 77,5 % con el 20 % de los datos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA basada en InternVL3_5-1B (VLM) con cabeza de acción; pipeline RotVLA, etapa 3 sin acción latente (LAM none) |
| Parametros totales | no disponible (repo de 21,8 GB con 8 checkpoints; cada uno ~2,6 GB en bf16) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | DeepSpeed `mp_rank_00_model_states.pt` (bf16) + `config.json` |
| Chunk de acción | 16 |
| Espacio de acción | ee6d_libero |
| Aumento de datos | ColorJitter (0.3 / 0.4 / 0.5 / hue 0.08) en todas las vistas, sin random crop (`trainer.aug_crop=1.0`) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura RotVLA en su etapa 3, construida sobre el VLM InternVL3_5-1B como codificador visión-lenguaje. La política predice chunks de 16 acciones en el espacio ee6d_libero. En esta variante se desactiva explícitamente la acción latente (LAM none), de modo que el entrenamiento se apoya únicamente en la señal de imitación sobre acciones y en el aumento de datos.

El entrenamiento usa la rama R2I de OfflineRL4VLA (commit 6b21735 o posterior), con batch global de 128 y semilla 42. La fase 1 consta de 5000 pasos y la fase 2 de 40 000 pasos sobre la suite completa o 10 000 pasos sobre el subconjunto del 20 % de episodios. Se entrena un modelo por suite. El único aumento aplicado es ColorJitter sobre todas las vistas, sin recorte aleatorio. La evaluación sigue el protocolo openpi LIBERO con frame completo, 8 acciones por llamada y 50 ensayos por tarea (10 tareas, 500 episodios por suite).

## Capacidades

- Control robótico por imitación en tareas de manipulación del benchmark LIBERO (spatial, object, goal, 10).
- Predicción de secuencias de acción en chunks de 16 en espacio ee6d.
- Percepción visual a través del codificador de InternVL3_5-1B.
- Servido mediante servidor HTTP propio de RotVLA con endpoint `/act`, consumido por el cliente LIBERO.
- Entrenamiento con datos submuestreados (20 % de episodios) además de la suite completa.
- No se documentan capacidades de tool calling, agentes multi-paso, multilingüismo ni modos de razonamiento explícito.

## Casos de uso

- Evaluación comparativa de aumentos de datos: estos checkpoints permiten medir el efecto de ColorJitter sin recorte aleatorio frente a otras recetas RotVLA sobre las mismas suites LIBERO, usando los resultados por tarea del archivo `rotvla_libero_jitteronly.xlsx`.
- Estudio de eficiencia de datos: los modelos entrenados con el 20 % de episodios (10k pasos) sirven para analizar la caída de rendimiento (91,4 % a 77,5 % de media) y decidir cuántos datos requiere cada suite.
- Reproducción de resultados: el servidor RotVLA (`scripts/server.py`) y el cliente LIBERO permiten replicar las 500 episodios por suite con el protocolo openpi.
- Punto de partida para fine-tuning: al estar en formato DeepSpeed bf16, los pesos pueden reutilizarse como inicialización para nuevas suites o entornos simulados.
- Investigación en políticas VLA sin acción latente: permiten aislar la contribución de la LAM comparando con variantes RotVLA que sí la emplean.
- Docencia y prototipado en robótica simulada: el tamaño manejable de cada checkpoint (~2,6 GB) facilita desplegar el servidor en una máquina con una GPU de gama media para experimentos de laboratorio.

## Benchmarks y rendimiento

Resultados de éxito reportados por el autor (protocolo openpi LIBERO, 500 episodios por suite):

| Modelo | Datos | Pasos fase 2 | Éxito |
|---|---|---|---|
| libero-nolam-h16-libero_spatial-40k-jitteronly | completa | 40k | 95,4 % |
| libero-nolam-h16-libero_object-40k-jitteronly | completa | 40k | 97,8 % |
| libero-nolam-h16-libero_goal-40k-jitteronly | completa | 40k | 92,4 % |
| libero-nolam-h16-libero_10-40k-jitteronly | completa | 40k | 80,0 % |
| libero-nolam-h16-libero_spatial_20pct-10k-jitteronly | 20 % | 10k | 89,0 % |
| libero-nolam-h16-libero_object_20pct-10k-jitteronly | 20 % | 10k | 94,8 % |
| libero-nolam-h16-libero_goal_20pct-10k-jitteronly | 20 % | 10k | 83,0 % |
| libero-nolam-h16-libero_10_20pct-10k-jitteronly | 20 % | 10k | 43,0 % |

Media: 91,4 % con datos completos y 77,5 % con el 20 % de los datos. Los intervalos de confianza al 95 % y los recuentos por tarea están en el archivo `rotvla_libero_jitteronly.xlsx`. No se han publicado resultados de benchmarks de propósito general (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: cada checkpoint pesa ~2,6 GB en bf16; hay que sumar el VLM base InternVL3_5-1B, por lo que se recomienda al menos 8-16 GB de VRAM según el runtime y el tamaño de batch.
- GPU recomendadas: RTX 4090, A100 o H100 para servido estable; una GPU consumer con 12-16 GB puede ser suficiente para un único checkpoint con batch pequeño.
- Cabe en GPU consumer: sí, previsiblemente en RTX 3090/4090 y tarjetas con 12 GB o más, aunque no se documentan requisitos oficiales.
- Opciones de despliegue: servidor HTTP propio de RotVLA (`scripts/server.py --ckpt_dir <carpeta> --port 8000`), con el cliente LIBERO en `third_party/RotVLA/experiment/LIBERO`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Nota: `config.json` apunta `vlm_name` a una ruta local del autor (`/mnt/data/sftp/data/longdvt2/pretrained_models/InternVL3_5-1B`); es necesario cambiarla a una copia propia de InternVL3_5-1B para construir el modelo.

## Comparativa con modelos similares

| Modelo | Base | Contexto | Rendimiento LIBERO | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RotVLA LIBERO jitteronly (este) | InternVL3_5-1B | no disponible | 91,4 % media (datos completos) | no disponible | Hugging Face, 8 checkpoints |
| RotVLA con acción latente (LAM) | InternVL3_5-1B | no disponible | no disponible en esta información | no disponible | variantes del mismo pipeline |
| Otras políticas VLA para LIBERO (p. ej. OpenVLA, π0) | no disponible | no disponible | no disponible en esta información | no disponible | no disponible |

No se dispone de datos comparativos verificados con otras políticas en la información proporcionada; la comparación con variantes RotVLA con LAM requeriría consultar el repositorio OfflineRL4VLA y el archivo xlsx del autor.

## Limitaciones y advertencias

- Licencia no especificada: no se puede asumir uso comercial sin consultar al autor.
- Modelo especializado exclusivamente en tareas LIBERO simuladas; no es un modelo de propósito general.
- Sin acción latente (LAM none): puede rendir peor que variantes con LAM en suites complejas, como sugiere el 80,0 % en libero_10 y el 43,0 % con el 20 % de datos.
- El submuestreo al 20 % degrada notablemente el rendimiento, especialmente en libero_10 (43,0 %).
- Riesgo de sobreajuste a la distribución de LIBERO y al protocolo de evaluación openpi; no se documenta generalización a robots reales.
- Pesos en formato DeepSpeed (`mp_rank_00_model_states.pt`), no en safetensors ni GGUF; requiere el pipeline RotVLA para cargarlos.
- Dependencia de una ruta local concreta para InternVL3_5-1B en `config.json`, que debe corregirse.
- Sesgos, alucinaciones y limitaciones idiomáticas no documentados; al ser un modelo de control motor, el riesgo principal es de fallo de política, no de generación de texto.
- Sin datos de latencia ni throughput publicados, lo que dificulta planificar despliegues en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hqanh308/rotvla-libero-jitteronly
- Repositorio OfflineRL4VLA (rama R2I, commit 6b21735 o posterior): no disponible en la información proporcionada
- Servidor RotVLA: `OfflineRL4VLA/third_party/RotVLA/core/scripts/server.py`
- Cliente LIBERO: `OfflineRL4VLA/third_party/RotVLA/experiment/LIBERO`
- Hoja de resultados: `rotvla_libero_jitteronly.xlsx` (incluida en el repositorio)
- VLM base InternVL3_5-1B: no disponible en la información proporcionada
- Paper de RotVLA: no disponible en la información proporcionada
