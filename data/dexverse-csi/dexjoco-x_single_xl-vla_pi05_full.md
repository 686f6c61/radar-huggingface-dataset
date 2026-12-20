# Dexverse-CSI/DexJoCo-X_single_XL-VLA_pi05_full

## Resumen

DexJoCo-X_single_XL-VLA_pi05_full es un modelo de tipo Vision-Language-Action (VLA) para manipulacion robotica diestra, desarrollado por Dexverse-CSI. Se trata de un checkpoint de politica (policy) entrenado sobre la arquitectura pi05 con una cabeza de accion estandar y un espacio latente de mano compartido (MLP VAE por mano, latente de 32 dimensiones), orientado a la transferencia entre distintas morfologias de mano (cross-embodiment).

El modelo se entrena sobre las 21 celdas single-arm del benchmark DexJoCo-X (7 manos x 3 tareas) y alcanza una tasa de exito agregada del 51,5 % (541/1050 episodios, 50 episodios por celda en una ronda). Su relevancia radica en que aborda el problema de generalizar politicas de manipulacion entre manos roboticas distintas dentro de un mismo espacio latente, un reto central en robotica de proposito general.

El checkpoint ocupa 14,5 GB en el Hub, con aproximadamente 3.617 millones de parametros en los pesos, y se distribuye en formato safetensors junto con ficheros de normalizacion, estadisticas del espacio latente y resultados de evaluacion por celda.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-Language-Action (VLA) basada en pi05, con cabeza de accion estandar y mano latente (MLP VAE por mano, latente de 32) |
| Parametros totales | 3.616.769.814 (segun metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (checkpoint LeRobot `pretrained_model`) |

## Arquitectura y entrenamiento

El modelo sigue la familia pi05 de politicas VLA, combinando entrada visual y de lenguaje con una cabeza de prediccion de acciones. Sobre esa base, Dexverse-CSI anade un espacio latente de mano compartido: un MLP VAE por mano con latente de 32 dimensiones, reentrenado sobre las 21 celdas (variante xc21). Este diseno permite que la politica actue en un espacio comun independientemente de la morfologia de la mano, lo que constituye el mecanismo de cross-embodiment del modelo.

El entrenamiento cubre las 21 celdas single-arm de DexJoCo-X, que combinan 7 manos distintas con 3 tareas. La model card no detalla el numero de tokens, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. El repositorio incluye ficheros de normalizacion de tareas, escala de muneca y estadisticas del espacio latente calculadas sobre el conjunto de entrenamiento, asi como un fichero `CONVENTION.md` que documenta las convenciones del checkpoint.

## Capacidades

- Generacion de acciones de manipulacion diestra a partir de observaciones visuales y de lenguaje (politica VLA).
- Transferencia entre morfologias de mano mediante un espacio latente compartido de 32 dimensiones.
- Ejecucion de tareas en las 21 celdas del benchmark DexJoCo-X single-arm (7 manos x 3 tareas).
- Integracion con el ecosistema LeRobot como checkpoint `pretrained_model`.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Modo thinking, vision o audio adicional: no disponible (la entrada visual forma parte del pipeline VLA estandar).

## Casos de uso

- Evaluacion de politicas cross-embodiment: el modelo sirve como referencia para medir la transferencia de una politica entrenada en 7 manos distintas sobre las 21 celdas de DexJoCo-X, comparando la tasa de exito por celda frente a politicas especificas por mano.
- Manipulacion diestra en simulacion: se puede desplegar en el simulador DexJoCo-X para ejecutar las 3 tareas de manipulacion con cualquiera de las 7 manos, usando los ficheros de normalizacion incluidos para reproducir las condiciones de entrenamiento.
- Investigacion en espacios latentes de mano: el VAE por mano (latente de 32) permite estudiar como se agrupan morfologias distintas en el espacio latente y reentrenar el VAE sobre subconjuntos de celdas.
- Baseline para nuevos metodos VLA: al publicar resultados por celda en `eval/metrics.json`, el checkpoint sirve como linea base reproducible (541/1050, 51,5 %) para comparar arquitecturas o estrategias de entrenamiento.
- Transferencia a manos no vistas: el espacio latente compartido permite explorar la adaptacion de la politica a nuevas morfologias de mano mediante interpolacion o ajuste en el espacio latente.
- Integracion en pipelines de robotica con LeRobot: al ser un checkpoint `pretrained_model` de LeRobot, puede cargarse directamente en flujos de evaluacion y despliegue de politicas dentro de ese ecosistema.

## Benchmarks y rendimiento

| Benchmark | Resultado |
|---|---|
| DexJoCo-X single, 21 celdas | 541/1050 (51,5 %) |

Los resultados corresponden a 50 episodios por celda en una unica ronda. El desglose por celda esta disponible en `eval/metrics.json` del repositorio. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card. Con 3.617 millones de parametros en pesos, una estimacion habitual en precision completa (fp32) seria de unos 14,5 GB, y en fp16/bf16 de unos 7,2 GB, sin contar el coste de las entradas visuales ni del VAE latente; estos valores son estimaciones a partir del tamano de pesos, no datos publicados.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible de forma explicita; por tamano de pesos, cabria en GPUs de consumo con 16 GB o mas en fp16, pero no hay confirmacion del autor.
- Opciones de despliegue: checkpoint LeRobot `pretrained_model`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. El modelo pertenece a la categoria de politicas VLA para manipulacion diestra (familia pi05), pero no se han publicado en la model card resultados de otros modelos sobre las mismas celdas de DexJoCo-X.

## Limitaciones y advertencias

- Licencia no disponible: no se especifica la licencia del checkpoint, por lo que el uso comercial no puede asumirse sin consultar al autor.
- Tasa de exito moderada: el 51,5 % agregado sobre 21 celdas indica que aproximadamente la mitad de los episodios fallan; el rendimiento puede variar notablemente entre manos y tareas (el desglose esta en `eval/metrics.json`).
- Evaluacion limitada: los resultados provienen de una unica ronda de 50 episodios por celda, sin intervalos de confianza ni evaluacion en hardware real.
- Dependencia del simulador: el entrenamiento y la evaluacion se realizan en el simulador DexJoCo-X; no hay evidencia de transferencia a robots fisicos.
- Dependencia de ficheros auxiliares: la politica requiere los ficheros de normalizacion y las estadisticas del espacio latente incluidos en el repositorio; su omision o desajuste puede degradar el rendimiento.
- Idiomas y contexto: no disponibles; el modelo es una politica de accion, no un modelo de lenguaje general.
- Riesgo de alucinacion en el sentido de acciones fuera de distribucion: no se documenta el comportamiento ante observaciones o manos fuera del conjunto de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/Dexverse-CSI/DexJoCo-X_single_XL-VLA_pi05_full
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion proporcionada.
