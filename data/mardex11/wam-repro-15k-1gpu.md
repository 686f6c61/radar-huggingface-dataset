# mardex11/wam-repro-15k-1gpu

## Resumen

wam-repro-15k-1gpu es un artefacto de investigación publicado por el usuario mardex11 en Hugging Face, etiquetado como modelo de robótica y world-action model (WAM) bajo el preset `base`. Se trata de un intento de reproducción en una sola GPU del modelo mardex11/wam15k-pick-20261127, entrenado sobre las cachés wam10k y wam15k_v2 con un calendario de 57.600 pasos, ejecutado en el clúster Purdue Anvil. El repositorio contiene un checkpoint intermedio (`ckpt.pt`) detenido en el paso 5.009, junto con `config.json` y `metrics.jsonl` tal y como los escribe `wam/train.py`.

La relevancia de esta publicación es limitada y de naturaleza estrictamente metodológica: el propio autor marca el modelo como "unfinished" y advierte de que el checkpoint es temprano y no un modelo entrenado. No se ha publicado información sobre arquitectura, número de parámetros, longitud de contexto, idiomas ni datos de benchmarks, y el pipeline declarado es `robotics`, no generación de texto. Por tanto, esta ficha debe leerse como documentación de un experimento de reproducibilidad y no como una evaluación de capacidades de un modelo listo para producción.

El tamaño del repositorio es de 3,2 GB, coherente con un checkpoint de pesos en formato PyTorch (`.pt`) más los ficheros de configuración y métricas; el estado del optimizador (`train_state.pt`, 6,4 GB) no se ha subido. La licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (world-action model, preset `base`; sin detalle en la model card) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`ckpt.pt`); estado del optimizador no incluido (`train_state.pt`, 6,4 GB) |
| Pipeline declarado | robotics |
| Checkpoint | paso 5.009 de un calendario de 57.600 pasos (entrenamiento detenido) |
| Cachés de entrenamiento | wam10k + wam15k_v2 |
| Hardware de entrenamiento | Purdue Anvil, una sola GPU |
| Tamano del repositorio | 3,2 GB |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo: solo lo etiqueta como `world-action-model` con el tag `simtoolreal` y el preset `base`. No se especifica si se trata de un transformer, un modelo híbrido o una arquitectura específica para robótica, ni se detalla el número de parámetros, la composición del dataset o el uso de RLHF/DPO. Lo único documentado es el procedimiento de entrenamiento: reproducción del modelo mardex11/wam15k-pick-20261127 sobre las cachés wam10k y wam15k_v2, con un calendario de 57.600 pasos, ejecutado en una sola GPU del clúster Purdue Anvil mediante `wam/train.py`.

El entrenamiento se detuvo en el paso 5.009 (aproximadamente el 8,7 % del calendario previsto) por una pausa del planificador que no se reanudó. El checkpoint publicado es, por tanto, un estado temprano y no un modelo convergido. Se incluyen `config.json` y `metrics.jsonl` generados por el script de entrenamiento, pero no se ha publicado el estado del optimizador, lo que impide reanudar el entrenamiento desde el punto de parada sin reconstruirlo.

## Capacidades

- No se han documentado capacidades funcionales del modelo en la información disponible.
- El pipeline declarado es `robotics`, lo que sugiere un uso previsto en tareas de manipulación o control robótico (el nombre del modelo de referencia incluye `pick`), pero no se detalla qué tareas concretas resuelve.
- No hay información sobre soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No se declara modo thinking, visión, audio ni ninguna capacidad especial.
- Al ser un checkpoint temprano de un entrenamiento interrumpido, no debe asumirse ninguna capacidad operativa.

## Casos de uso

- Reproducibilidad de experimentos: sirve como referencia para verificar que el pipeline `wam/train.py` arranca correctamente en una sola GPU y genera `ckpt.pt`, `config.json` y `metrics.jsonl` con el formato esperado.
- Depuración de infraestructura: permite comparar las métricas tempranas (`metrics.jsonl`) con las del modelo de referencia para detectar divergencias en la configuración o en las cachés de datos.
- Análisis de curvas de entrenamiento: los primeros 5.009 pasos pueden usarse para estudiar la dinámica inicial de la pérdida y validar hiperparámetros antes de lanzar un entrenamiento completo.
- Docencia y formación: útil como ejemplo documentado de un intento de reproducción en un clúster académico (Purdue Anvil) con recursos limitados a una GPU.
- Punto de partida para reanudar el entrenamiento: si se reconstruye el estado del optimizador, el checkpoint podría servir para continuar el calendario hasta los 57.600 pasos.
- Auditoría de artefactos: permite inspeccionar el formato de pesos y configuración que produce `wam/train.py` antes de integrarlo en un pipeline mayor.

No se recomienda su uso en producción, robótica real ni tareas de inferencia, dado que el autor lo declara explícitamente como no entrenado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (no se conoce el número de parámetros ni la arquitectura).
- GPU recomendadas: no disponible. El entrenamiento se realizó en una sola GPU de Purdue Anvil, pero no se especifica el modelo exacto.
- Compatibilidad con GPU de consumo: no determinable sin conocer el tamaño del modelo; el repositorio de 3,2 GB sugiere un checkpoint de tamaño moderado, pero no permite estimar la VRAM de inferencia.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI. El formato `.pt` requiere cargarlo con PyTorch y el código de `wam/train.py`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Estado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| wam-repro-15k-1gpu | no disponible | no disponible | Checkpoint temprano (paso 5.009/57.600), no entrenado | Apache 2.0 | Hugging Face, 0 descargas |
| mardex11/wam15k-pick-20261127 | no disponible | no disponible | Modelo de referencia del que parte la reproducción | no disponible en la información | Hugging Face |
| Otros world-action models | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para comparar parámetros, contexto o rendimiento con alternativas de la misma categoría.

## Limitaciones y advertencias

- El autor declara el modelo explícitamente como "unfinished": el entrenamiento se detuvo en el paso 5.009 de 57.600 y no se reanudó.
- El checkpoint `ckpt.pt` es un estado temprano, no un modelo entrenado; no debe usarse para inferencia ni para evaluar capacidades.
- No se ha publicado el estado del optimizador (`train_state.pt`, 6,4 GB), por lo que no es posible reanudar el entrenamiento directamente desde el checkpoint.
- No hay información sobre sesgos, riesgo de alucinación ni limitaciones idiomáticas, al no tratarse de un modelo de lenguaje documentado.
- La licencia Apache 2.0 permite uso comercial, pero el estado del artefacto hace inviable cualquier uso en producción.
- No se documentan requisitos de hardware, cuantizaciones ni formatos alternativos de pesos.
- El repositorio tiene 0 descargas y 0 likes, lo que indica que no ha sido validado por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mardex11/wam-repro-15k-1gpu
- Modelo de referencia: https://huggingface.co/mardex11/wam15k-pick-20261127
