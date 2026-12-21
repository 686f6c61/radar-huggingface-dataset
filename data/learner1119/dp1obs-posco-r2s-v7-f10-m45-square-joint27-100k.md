# learner1119/dp1obs-posco-r2s-v7-f10-m45-square-joint27-100k

## Resumen

`dp1obs-posco-r2s-v7-f10-m45-square-joint27-100k` es un checkpoint de política de difusión (Diffusion Policy) entrenado durante 100 000 pasos por el usuario `learner1119`. No es un modelo de lenguaje: se trata de un modelo de robótica para control de acciones, entrenado sobre el conjunto de datos `posco_r2s_v7_f10_m45_square_joint27`, compuesto por 45 layouts reales de la tarea "square" (variante v7, set 10 = set 9 más ruido de estado con etiqueta de retorno a la trayectoria). El checkpoint usa una única observación (`POSCO_DP_N_OBS=1`) y semilla 42.

Su relevancia es acotada: es un artefacto de investigación reproducible dentro de una línea de experimentos de imitación robótica, publicado en Hugging Face con 0 descargas y 0 likes en el momento de la consulta. El repositorio ocupa 2,1 GB, lo que sugiere pesos en precisión completa o mixta para una política de difusión de tamaño moderado, aunque el autor no detalla la arquitectura concreta.

La ficha se limita a lo que el autor declara en la model card; la mayor parte de los metadatos habituales (licencia, idiomas, benchmarks, pipeline) no están disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Policy (política de difusión para control robótico); detalles internos no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de control, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | no disponible; el repo ocupa 2,1 GB |
| Observaciones de entrada | 1 (`POSCO_DP_N_OBS=1`) |
| Pasos de entrenamiento | 100 000 |
| Semilla | 42 |
| Tarea | square (variante v7, set 10) |
| Dataset | posco_r2s_v7_f10_m45_square_joint27 (45 layouts reales) |

## Arquitectura y entrenamiento

El modelo sigue el paradigma Diffusion Policy: una política que genera trayectorias de acción mediante un proceso de difusión condicionado por observaciones del entorno. El autor indica que la arquitectura concreta no se documenta en la model card; solo se especifica que el entrenamiento se realizó con el script `posco_act_task_train.py` del repositorio `posco_act/code`, configurando `POSCO_DP_N_OBS=1`, y que el lanzamiento se hizo desde `temp/v7_collect_20261219/b200/queue_v9.sh`.

El conjunto de entrenamiento contiene 45 layouts reales de la tarea "square" en su variante v7. El "set 10" se describe como el set 9 más ruido de estado con una etiqueta que devuelve a la trayectoria, un esquema de aumento de datos orientado a robustecer la política frente a perturbaciones de estado. Se entrenó durante 100 000 pasos con semilla 42. No se informa del número de tokens (no aplica), de la composición detallada del dataset ni de si hubo etapas de ajuste fino, RL o preferencias.

## Capacidades

- Generación de acciones de control robótico condicionadas por una única observación del entorno.
- Ejecución de la tarea "square" en la variante v7 sobre los layouts del dataset de entrenamiento.
- Robustez parcial frente a ruido de estado, gracias al esquema de aumento del set 10.
- No dispone de generación de texto, razonamiento, código, matemáticas ni visión general.
- No se documenta soporte de tool calling, function calling ni comportamiento de agente multi-paso.
- No se documentan capacidades multilingües ni modos especiales (thinking, audio, etc.).

## Casos de uso

- Reproducción de experimentos de imitación robótica: cargar el checkpoint y evaluar la política sobre los 45 layouts del dataset para comparar con otras variantes de la misma serie (v7, sets 9 y 10).
- Estudio de robustez al ruido de estado: el set 10 incorpora ruido con etiqueta de retorno a la trayectoria, por lo que el checkpoint sirve para medir la degradación de la política bajo perturbaciones controladas.
- Línea base en investigación de Diffusion Policy: al ser un entrenamiento de 100 000 pasos con semilla fija, permite comparar hiperparámetros (número de observaciones, pasos, aumentos de datos) dentro del mismo pipeline `posco_act`.
- Evaluación de políticas de una sola observación: útil para estudiar cuánto rendimiento se pierde al reducir la entrada a `POSCO_DP_N_OBS=1` frente a configuraciones con más observaciones.
- Integración en pipelines de simulación o banco de pruebas: el checkpoint puede cargarse en un entorno de evaluación que reproduzca la tarea "square" y los layouts del dataset.
- Auditoría de reproducibilidad: el autor documenta script, semilla y comando de lanzamiento, lo que facilita replicar el entrenamiento y verificar los resultados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repo ocupa 2,1 GB, lo que da una cota superior del espacio en disco de los pesos; la VRAM real depende de la arquitectura interna, no documentada.
- GPU recomendadas: no disponible. El comando de lanzamiento referencia una ruta `b200`, lo que sugiere que el entrenamiento se ejecutó en NVIDIA B200, pero no se confirma ni se detalla el hardware de inferencia.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no disponible; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI (no aplica a un modelo de control robótico).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dp1obs-posco-r2s-v7-f10-m45-square-joint27-100k | Diffusion Policy (control robótico) | no disponible | no aplica | no disponible | Hugging Face, 0 descargas |
| Otras variantes de la serie posco (sets 9, 10; otras semillas) | Diffusion Policy | no disponible | no aplica | no disponible | no disponible en la información proporcionada |
| Diffusion Policy original (Chi et al.) | Diffusion Policy | no disponible | no aplica | no disponible | referencia académica, no comparada aquí |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; el modelo se entrenó con 45 layouts reales de una única tarea, por lo que su generalización fuera de esa distribución es incierta.
- Riesgo de alucinación: no aplica en el sentido de modelos de lenguaje, pero la política puede producir acciones fuera de la trayectoria esperada ante estados no vistos.
- Limitaciones de contexto o idioma: no aplica; es un modelo de control con una sola observación.
- Restricciones de licencia: la licencia no está declarada, por lo que no se puede asumir uso comercial permitido.
- Caveat para producción: es un artefacto de investigación con 0 descargas y 0 likes, sin benchmarks publicados ni documentación de arquitectura; no debe desplegarse en sistemas reales sin evaluación previa.
- La model card no detalla el formato de pesos ni los requisitos de inferencia, lo que complica su integración directa.

## Enlaces

- Hugging Face: https://huggingface.co/learner1119/dp1obs-posco-r2s-v7-f10-m45-square-joint27-100k
- Repositorio de código citado: `posco_act/code` (script `posco_act_task_train.py`), sin URL pública en la información proporcionada.
- Comando de lanzamiento citado: `temp/v7_collect_20261219/b200/queue_v9.sh`, sin URL pública en la información proporcionada.
