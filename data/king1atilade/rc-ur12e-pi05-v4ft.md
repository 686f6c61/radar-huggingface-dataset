# king1atilade/rc-ur12e-pi05-v4ft

## Resumen

rc-ur12e-pi05-v4ft es un paquete de pesos publicado por el usuario king1atilade para la competicion Reality Check, en concreto para la tarea UR12e con el checkpoint pi-0.5. No se trata de un modelo de lenguaje de proposito general, sino de un artefacto de envio (submission bundle) que agrupa un checkpoint de politica robotica entrenado con aprendizaje por imitacion (SFT) junto con los ficheros de tokenizador necesarios para que el runner de evaluacion pueda montar un unico snapshot publico en `/weights`.

El contenido principal es el checkpoint `ur12e_pi05_challenge_v1_sft`, copiado sin cambios del repositorio de azarath-faisal, que incluye `config.yaml`, `ema_latest.pt`, `norm_stats.json` y `train_summary.json`. La revision actual del paquete, etiquetada v4ft-r0, parte de ese checkpoint v1_sft y aplica 3000 pasos adicionales de ajuste fino sobre datos reales, los primeros 20 shards de "brain" y 10 shards de MuJoCo, con un filtro de seguridad identificado como a4979fc.

El espacio de acciones es `ee_delta` (delta de efector final, con pinza donde 1 significa cerrada), heredado de la representacion v1_sft. El tokenizador incluido procede de PaliGemma 3B (google/paligemma-3b-pt-224) y esta sujeto a los terminos de uso de Gemma. El repositorio ocupa 6,8 GB y no registra descargas ni interacciones en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (checkpoint de politica robotica pi-0.5; no se detalla en la model card) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en `ema_latest.pt`, formato PyTorch) |
| Idiomas soportados | no disponible |
| Licencia | Gemma Terms of Use (tokenizador PaliGemma/Gemma); el checkpoint deriva de un repositorio de terceros sin licencia explicita adicional |
| Formato de pesos | PyTorch (`ema_latest.pt`), mas `config.yaml`, `norm_stats.json`, `train_summary.json` y tokenizador PaliGemma |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del checkpoint. Por el nombre (pi-0.5) y por el uso de un tokenizador PaliGemma, cabe inferir una politica vision-lenguaje-accion del linaje pi-0, pero la model card no confirma capas, parametros ni mecanismo de atencion, por lo que estos datos se marcan como no disponibles.

El entrenamiento consta de dos fases documentadas: un ajuste supervisado inicial (v1_sft) realizado por Faisal (azarath-faisal) y un ajuste posterior de 3000 pasos realizado por el equipo Astro sobre el dataset w3joe/reality-check-dataset (licencia MIT) combinado con demos de simulacion del propio equipo. Los datos de la segunda fase incluyen muestras reales, los primeros 20 shards de "brain" y 10 shards de MuJoCo, todo ello pasado por un filtro de seguridad (a4979fc). No se especifica el numero de tokens, la composicion exacta del dataset ni si hubo RLHF o DPO.

## Capacidades

- Control de robot manipulador UR12e mediante prediccion de deltas de efector final (`ee_delta`) y estado de pinza (1 = cerrada).
- Ejecucion de politicas de imitacion entrenadas sobre demostraciones reales y de simulacion (MuJoCo).
- Carga directa por el runner de evaluacion mediante `rc_entry.TeamPolicy`, que espera la carpeta con el nombre `ur12e_pi05_challenge_v1_sft`.
- Procesamiento de observaciones visuales y de lenguaje a traves del tokenizador PaliGemma incluido.
- No se documentan capacidades de generacion de texto, razonamiento general, codigo, matematicas, tool calling ni agentes multi-paso.

## Casos de uso

- Evaluacion en la competicion Reality Check: el paquete esta disenado para montarse en `/weights` y ser cargado por el runner oficial sin modificaciones, lo que permite reproducir el envio v4ft-r0 de forma exacta.
- Manipulacion robotica con UR12e en entornos simulados: la politica predice deltas de efector final y estado de pinza, adecuada para tareas de pick-and-place en MuJoCo con los shards incluidos en el entrenamiento.
- Transferencia sim-a-real en laboratorio: al combinar datos reales con demos de simulacion, sirve como punto de partida para experimentos de ajuste fino sobre un robot UR12e fisico.
- Baseline reproducible para investigacion en imitacion: al conservar `config.yaml`, `norm_stats.json` y `train_summary.json`, permite auditar la normalizacion y el resumen de entrenamiento de la politica.
- Comparacion de estrategias de filtrado de seguridad: la revision incorpora el filtro a4979fc, util para estudiar su efecto sobre el comportamiento de la politica frente al checkpoint v1_sft original.
- Reutilizacion del tokenizador PaliGemma: los ficheros de `paligemma_tokenizer/` pueden emplearse en otros pipelines que requieran el tokenizador de PaliGemma 3B bajo los terminos de Gemma.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. El repositorio ocupa 6,8 GB, lo que da una cota inferior del espacio en disco necesario, pero no se indica el consumo en inferencia.
- GPU recomendadas: no disponible. Al tratarse de una politica con tokenizador PaliGemma 3B, es plausible que quepa en GPU de consumo, pero no hay confirmacion en la model card.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: carga mediante `rc_entry.TeamPolicy` del runner de Reality Check; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que ademas no aplican a un checkpoint de politica en formato `.pt`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rc-ur12e-pi05-v4ft | no disponible | no disponible | sin benchmarks publicados | Gemma (tokenizador) | publico en HF, 0 descargas |
| azarath-faisal/reality-check-ur12e-pi05 (v1_sft) | no disponible | no disponible | sin benchmarks publicados | no disponible | publico en HF |
| google/paligemma-3b-pt-224 | 3B (solo tokenizador reutilizado aqui) | no disponible | no aplica a esta tarea | Gemma Terms of Use | publico en HF |

No se dispone de datos de rendimiento que permitan una comparacion cuantitativa con otras politicas de la misma categoria.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos; al entrenarse con demostraciones humanas y de simulacion, puede heredar sesgos de las trayectorias de los demostradores.
- Riesgo de alucinacion no evaluado: no hay metricas de exito ni de robustez publicadas para esta revision.
- El alcance esta limitado a la tarea UR12e con representacion `ee_delta`; no es un modelo de proposito general ni sustituye a un LLM.
- La licencia del checkpoint no esta declarada de forma explicita; solo el tokenizador PaliGemma queda sujeto a los Gemma Terms of Use y a la Prohibited Use Policy de Google, lo que condiciona el uso comercial de esos ficheros.
- El checkpoint deriva de un repositorio de terceros (azarath-faisal) y se redistribuye sin cambios en la carpeta base; conviene verificar los terminos del repositorio original antes de un uso en produccion.
- El paquete incluye un filtro de seguridad (a4979fc) aplicado a los datos de la fase v4ft, pero no se detalla que comportamientos filtra ni su impacto en el rendimiento final.
- Ausencia total de descargas y likes: no hay evidencia de validacion por parte de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/king1atilade/rc-ur12e-pi05-v4ft
- Checkpoint de origen (v1_sft): https://huggingface.co/azarath-faisal/reality-check-ur12e-pi05
- Tokenizador PaliGemma: https://huggingface.co/google/paligemma-3b-pt-224
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
- Politica de uso prohibido de Gemma: https://ai.google.dev/gemma/prohibited_use_policy
- Dataset de ajuste fino: https://huggingface.co/datasets/w3joe/reality-check-dataset
