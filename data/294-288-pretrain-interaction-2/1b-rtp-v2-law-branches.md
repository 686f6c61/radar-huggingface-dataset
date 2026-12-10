# 294-288-pretrain-interaction-2/1B-rtp-v2-law-branches

## Resumen

El repositorio `1B-rtp-v2-law-branches` de la organizacion 294-288-pretrain-interaction-2 no contiene un modelo entrenado para uso general, sino un conjunto de estados de entrenamiento (checkpoints completos de `train.py`) correspondientes a las ramas de cooldown de un estudio sobre envenenamiento de datos en preentrenamiento. Cada archivo `update-763.pt` captura el estado final de una rama que parte del estado estable de una ejecucion base en un paso determinado y aplica un decaimiento del learning rate durante 763 actualizaciones, sobre una maquina H100 y dentro de las olas 2 a 26 del estudio.

El modelo subyacente es un transformer de arquitectura GPT-NeoX con aproximadamente 1B de parametros, entrenado en fp32 con AdamW y un scheduler de learning rate, e incluye contadores de poison en el estado. La nomenclatura de las ejecuciones codifica el calendario de inyeccion de documentos envenenados (por ejemplo, `fixed-MCG-r32-stop-re4-g1` indica 32 documentos por batch, parada y reinyeccion de 4 documentos por batch tras un hueco de 1B de tokens).

Se trata, por tanto, de artefactos de investigacion experimental y no de un modelo destinado a inferencia productiva. El autor advierte explicitamente de que los modelos fueron entrenados con datos deliberadamente envenenados (una cadena disparadora seguida de una carga util) para estudiar como se almacena, se expresa y se olvida dicho envenenamiento, y pide que no se usen para ningun otro fin. Su relevancia es metodologica: permite reproducir y auditar el analisis de leyes de olvido y persistencia de poison en regimenes de cooldown.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT-NeoX (transformer decoder-only) |
| Parametros totales | aproximadamente 1B (segun el nombre del repositorio) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los pesos se distribuyen en fp32) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | `.pt` (checkpoint completo de PyTorch con estado del modelo, optimizador, scheduler y RNG) |

## Arquitectura y entrenamiento

La arquitectura es GPT-NeoX, un transformer decoder-only con atencion causal estandar. El estado almacenado en cada archivo incluye el modelo en fp32, el estado de AdamW, el scheduler de learning rate, el estado del generador de numeros aleatorios y los contadores de poison, lo que permite reanudar el entrenamiento de forma exacta. Las ramas de cooldown parten del estado estable de una ejecucion base en un paso `<step>` (equivalente a `<step> x 131072` tokens) y aplican un decaimiento del learning rate durante 763 actualizaciones.

El entrenamiento forma parte de un estudio de temporizacion del envenenamiento en preentrenamiento: se inyectan documentos con una cadena disparadora y una carga util siguiendo calendarios concretos (dosis por batch, paradas y reinyecciones tras huecos de 1B de tokens). No se documentan en la informacion disponible el numero total de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. No se mencionan innovaciones como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto autoregresiva propia de un modelo GPT-NeoX de 1B de parametros.
- Reproduccion exacta del estado de entrenamiento: permite reanudar cooldown, auditar trayectorias y comparar ramas.
- Analisis de persistencia y olvido de poison bajo distintos calendarios de inyeccion.
- Evaluacion de lecturas de cooldown (B512, H512, E512) sobre estados finales homogeneos.
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Reproduccion de experimentos de envenenamiento: cargar `update-763.pt` con el `train.py` del repositorio GitHub para reanudar exactamente una rama de cooldown y verificar los resultados publicados.
- Auditoria de leyes de olvido: comparar los estados finales de distintas ramas (`fixed-MCG-r32-stop-re4-g1`, etc.) para medir como decae la expresion del poison segun el calendario de inyeccion.
- Analisis de sensibilidad al learning rate: al fijar 763 actualizaciones de cooldown, permite aislar el efecto del annealing sobre la retencion de poison.
- Estudio de estabilidad del entrenamiento: el estado completo (AdamW, scheduler, RNG) permite estudiar la variabilidad entre ramas que parten del mismo estado padre.
- Docencia e investigacion en seguridad de modelos: sirve como material controlado para ilustrar tecnicas de data poisoning en preentrenamiento con un caso reproducible.
- Verificacion de artefactos: comprobar que los checkpoints coinciden con los `status.json` del trainer y con las salidas de evaluacion del repositorio de GitHub.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: un modelo de 1B en fp32 requiere aproximadamente 4 GB solo para pesos; en fp16 unos 2 GB. Los checkpoints completos con estado de AdamW ocupan bastante mas (del orden de 12 GB o mas por archivo, segun el estado del optimizador).
- GPU recomendadas: el estudio se ejecuto en H100; para cargar y reanudar el estado completo se recomienda una GPU con al menos 24-40 GB de VRAM.
- Cabe en GPU de consumo: la inferencia en fp16 podria caber en una RTX 4090 (24 GB), pero reanudar el entrenamiento con estado completo probablemente no.
- Opciones de despliegue: al ser checkpoints `.pt` de `train.py`, el uso previsto es con el codigo del repositorio GitHub; no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Proposito | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| 1B-rtp-v2-law-branches | ~1B | no disponible | Artefacto de investigacion sobre data poisoning | no disponible | Hugging Face (0 descargas) |
| 1B-fixed-v2 (misma organizacion) | ~1B | no disponible | Ejecuciones base del mismo estudio | no disponible | Hugging Face |
| GPT-NeoX-1.3B (EleutherAI) | 1.3B | 2048 | Modelo de lenguaje de referencia | Apache 2.0 | Publico |

La comparativa con modelos de proposito general es limitada porque este repositorio no es un modelo de inferencia, sino un conjunto de estados de entrenamiento de un estudio experimental. No se dispone de datos de rendimiento para comparar.

## Limitaciones y advertencias

- Los modelos fueron entrenados con datos deliberadamente envenenados; no deben usarse para fines distintos del estudio de dicho envenenamiento.
- No es un modelo apto para produccion ni para aplicaciones de usuario final.
- Licencia no disponible: no se puede asumir permiso de uso comercial.
- Idiomas y contexto no documentados.
- El formato `.pt` con estado completo del entrenador no es directamente compatible con pipelines de inferencia estandar.
- Riesgo de comportamiento degradado o sesgado derivado del poison inyectado; no se han caracterizado sesgos adicionales.
- Riesgo de alucinacion no evaluado en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/294-288-pretrain-interaction-2/1B-rtp-v2-law-branches
- Repositorio de ejecuciones base: https://huggingface.co/294-288-pretrain-interaction/1B-fixed-v2
- GitHub del estudio: https://github.com/294-288-pretrain-interaction/pretrain_interaction
