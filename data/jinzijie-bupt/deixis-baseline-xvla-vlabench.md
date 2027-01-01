# jinzijie-bupt/deixis-baseline-xvla-vlabench

## Resumen

deixis-baseline-xvla-vlabench es el modelo base de referencia (seed 0) de la familia X-VLA para instrucciones, ajustado por jinzijie-bupt sobre X-VLA-VLABench y concebido como el punto de comparación afinado que aparece en la Tabla 1 del artículo Deixis. Resuelve una tarea concreta: recibir una instrucción de tarea literal, sin indicación deíctica (sin puntero ni punto de referencia), junto con tres vistas RGB y el estado del robot, y producir una secuencia de comandos de efector final y acciones de pinza que ejecuta el controlador de VLABench.

El modelo forma parte del estudio Deixis, que evalúa cómo los modelos de visión-lenguaje-acción siguen instrucciones contrafactuales en robótica simulada. Su relevancia actual es metodológica: sirve para medir cuánto pierde un VLA al interpretar instrucciones directamente frente a un VLA con señal deíctica explícita. Tiene unos 0,88 mil millones de parámetros (879.738.545 según los metadatos del Hub), se distribuye en safetensors con código personalizado y cuenta con licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (X-VLA); detalles internos no disponibles |
| Parametros totales | 879.738.545 (≈0,88B, denominado "0.9B" en la model card) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (se menciona entrenamiento en bf16 con pesos maestros en fp32) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repo de 3.5 GB) |

## Arquitectura y entrenamiento

El modelo es un X-VLA de tipo visión-lenguaje-acción que se parte del checkpoint 2toINF/X-VLA-VLABench. Las entradas son las cámaras segunda, frontal (forward) y de muñeca (wrist) junto con el estado del robot, respetando el orden de cámaras de VLABench y las transformaciones de acción de X-VLA. La salida es un chunk de comandos de efector final y acciones de pinza que se ejecuta con el controlador del benchmark. No se detallan en la información disponible la estructura interna del transformer, el mecanismo de integración de las tres vistas ni la longitud máxima de secuencia.

El ajuste fino completo se realizó sobre las 5.000 demostraciones oficiales de VLABench, con las vistas de cámara y el lenguaje originales. Se actualizaron ~0,9B parámetros durante 6.000 pasos con AdamW (β = (0.9, 0.95)), recorte de gradiente a 1.0 y tamaño de lote efectivo de 32 (dos acumulaciones de 16). Tras 300 pasos de calentamiento, la tasa de aprendizaje decae de 1e-4 al 10 % de ese valor con un schedule coseno, usando 0,1 veces la tasa pico para el backbone de visión-lenguaje. El cómputo se hace en bf16 con pesos maestros en fp32.

## Capacidades

- Seguimiento de instrucciones de tarea literales en entornos robóticos simulados de VLABench.
- Generación de secuencias de acción (chunk) para efector final y pinza a partir de tres vistas RGB y estado del robot.
- Control visuomotor en tareas de manipulación con cinco primitivas simuladas evaluadas.
- Ejecución multi-paso dentro de una misma instrucción: el chunk de acciones debe ejecutarse con el controlador del benchmark.
- Comprensión de instrucciones relacionales y contrafactuales (con menor tasa de éxito, según los resultados reportados).
- No se reportan capacidades de tool calling, modo thinking, visión generalista ni audio.

## Casos de uso

- Línea base de comparación metodológica: usar este checkpoint como referencia afinada (seed 0) frente a variantes con señal deíctica en experimentos reproducibles sobre VLABench, fijando el resto de hiperparámetros.
- Evaluación de seguimiento de instrucciones contrafactuales: medir la degradación del modelo cuando la instrucción cambia respecto a la escena, replicando el protocolo del artículo con los mismos estados y conjuntos separados de original y contrafactual.
- Investigación sobre deíxis en robótica: servir de control "sin puntero" para aislar cuánto aporta un mecanismo de señalización de puntos al éxito de tareas relacionales.
- Integración en pipelines de simulación VLABench: ejecutar el script scripts/eval_vlabench.py con el cliente xvla y el modelo para generar resultados por seed de política.
- Estudio de la brecha entre primer agarre correcto y tarea completada: analizar por qué un 16,4 % de primer agarre correcto en contrafactuales acaba en fracaso, para diagnosticar fallos de planificación motora.
- Reproducción de experimentos y benchmarking interno: disponer de un VLA de ~0,88B con licencia permisiva para validar infraestructura de evaluación robótica propia antes de pasar a modelos mayores.

## Benchmarks y rendimiento

Resultados VLABench publicados en la model card (episodios exitosos / total):

| Test | Policy seed 0 | Pooled |
| --- | ---: | ---: |
| Tarea original | 53/100 (53,0 %) | 160/300 (53,3 %) |
| Tarea contrafactual | 29/300 (9,7 %) | 102/900 (11,3 %) |
| Primer agarre correcto, contrafactual | 52/300 (17,3 %) | 148/900 (16,4 %) |

Los conteos son episodios exitosos sobre todos los episodios de cada test, salvo en la tasa de primer agarre. La columna "pooled" agrega tres seeds de política según el artículo. Las instrucciones originales y las contrafactuales usan conjuntos de estados separados. Los errores del simulador cuentan como fallos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con ~0,88B parámetros, en fp16 el peso del modelo ronda los 1,8 GB; en bf16 más KV cache de tres vistas, los requisitos prácticos se sitúan por debajo de una GPU de 24 GB, aunque la model card no lo confirma y advierte que se ejecutan tres entradas visuales.
- GPU recomendadas: no especificadas por el autor. Por tamaño, encaja en GPUs aceleradoras de datacenter (A100, H100) y en GPUs de consumo con 16-24 GB; no hay recomendaciones oficiales.
- Cabe en GPU de consumo: muy probablemente sí (16-24 GB) dado el tamaño de 0,88B, pero no disponible como afirmación oficial.
- Opciones de despliegue: entorno Python específico con dependencias de X-VLA y VLABench descritas en el repositorio; carga del checkpoint con la CLI de Hugging Face (`hf download`) y evaluación con `scripts/eval_vlabench.py --client xvla`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento VLABench | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| deixis-baseline-xvla-vlabench | ≈0,88B | no disponible | Original 53,3 % / contrafactual 11,3 % (pooled) | Apache-2.0 | Hugging Face |
| 2toINF/X-VLA-VLABench | no disponible en la información | no disponible | no disponible | no disponible en la información | Hugging Face (modelo base) |
| π0.5 (según el artículo) | no disponible | no disponible | Completa más tareas contrafactuales que X-VLA (solo con Deixis); cifra concreta no disponible | no disponible | no disponible |

Según las limitaciones declaradas por el autor, con Deixis solo π0.5 completa más tareas contrafactuales que este modelo en conjunto, mientras que X-VLA pierde éxito en las instrucciones originales al emplear Deixis.

## Limitaciones y advertencias

- El test cubre únicamente cinco primitivas simuladas; los resultados no garantizan transferencia a robots reales.
- Tasa baja en tareas contrafactuales (9,7 % con seed 0; 11,3 % pooled): el modelo sigue mal instrucciones que cambian respecto a la escena, y ambos modelos completan menos tareas con instrucciones relacionales.
- Un primer agarre correcto no implica éxito: solo 16,4 % (pooled) de primer agarre correcto en contrafactuales, con un 11,3 % de éxito de tarea.
- Los errores del simulador cuentan como fallos, lo que puede infravalorar el rendimiento real.
- Idioma soportado solo inglés ("en").
- Riesgo de alucinación y sesgos: no evaluados ni reportados en la información disponible.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero los activos del simulador y las demostraciones originales del robot se distribuyen por separado con sus propias condiciones.
- Requiere código personalizado (`trust_remote_code` / `custom_code`) y un entorno concreto para ejecutarse; no es un modelo de propósito general en texto.
- Contexto máximo, cuantizaciones soportadas y requisitos exactos de hardware no están documentados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jinzijie-bupt/deixis-baseline-xvla-vlabench
- Dataset Deixis: https://huggingface.co/datasets/jinzijie-bupt/Deixis
- Modelo base: https://huggingface.co/2toINF/X-VLA-VLABench
- Repositorio de código: https://github.com/jinzijie-bupt/Deixis
- Artículo (arXiv): https://arxiv.org/abs/2612.46275
