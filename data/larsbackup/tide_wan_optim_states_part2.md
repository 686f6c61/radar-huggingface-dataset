# larsbackup/TIDE_wan_optim_states_part2

## Resumen

TIDE_wan_optim_states_part2 no es un modelo en sentido estricto, sino un repositorio de estados del optimizador (AdamW) perteneciente al proyecto TIDE, un esfuerzo de investigacion centrado en modelos de video para conduccion autonoma. Concretamente, contiene los ficheros `optim.pt` (aproximadamente 10 GiB cada uno) de distintos checkpoints de un modelo de video derivado de Wan2.1-T2V-1.3B, sometido a preentrenamiento continuado, junto con estados de algunas ejecuciones de cabezas de planificacion (planner heads).

El valor de este repositorio es puramente instrumental: junto con los pesos correspondientes (alojados en repositorios hermanos como `TIDE_wan_snapshots_extra`, `TIDE_wan_pretrain` o `TIDE_planner_heads`), permite reanudar un entrenamiento o ramificar una ejecucion de forma bit a bit desde un checkpoint del tronco. Sin estos estados del optimizador no es posible reproducir exactamente la dinamica de entrenamiento original.

El repositorio ocupa 196,3 GB y esta etiquetado con `license: other`, sin idiomas declarados ni pipeline asociado. No debe confundirse con un modelo listo para inferencia: es material de respaldo de entrenamiento. Para usar el modelo de video real es necesario acudir a los repositorios de pesos indicados en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Estado del optimizador AdamW (fused) para checkpoints de un modelo de video basado en Wan2.1-T2V-1.3B |
| Parametros totales | no disponible (el modelo subyacente es Wan2.1-T2V-1.3B; el repositorio contiene estados, no pesos) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de video texto-a-video; sin contexto de texto declarado) |
| Tipos de cuantizacion | no disponible (ficheros `optim.pt` en precision de entrenamiento) |
| Idiomas soportados | no disponibles |
| Licencia | other |
| Formato de pesos | `optim.pt` (dict de estado de `torch.optim.AdamW`), `state.json`, `manifest.json` |

## Arquitectura y entrenamiento

El contenido son dicts de estado de `torch.optim.AdamW` (variante fused) con las claves `state` y `param_groups`, cargables con `torch.load(path, map_location="cpu", weights_only=False)` y, para los de ~10 GiB, con `mmap=True`. Cada fichero corresponde a un checkpoint concreto de una ejecucion de entrenamiento del tronco de video o de cabezas de planificacion. La receta compartida por las ejecuciones de video es: batch global de 128 ventanas, AdamW con betas 0,9/0,999 y sin weight decay, gradient clipping 1,0, warmup de 300 pasos, flow shift 3,0, resolucion 480 x 832 y prompt de texto vacio. Los troncos usan learning rate constante y las instantaneas (snapshots) ramifican del tronco al 80 % de su propia longitud y decaen a 0 con forma de raiz cuadrada.

El repositorio incluye ejecuciones con barrido de learning rate (1,2e-4, 1,5e-5, 3e-5, 6e-5), instantaneas con cooldown de distintas longitudes (1.000, 2.000, 4.000, 32.000 y 64.000 pasos), una repeticion con distinto orden de datos y semilla, y una ejecucion de cabeza de planificacion (`ip_S1a_r2xl`). El fichero `state.json` conserva los hiperparametros completos de cada ejecucion (con rutas absolutas sustituidas por variables de entorno), y `manifest.json` lista bytes y sha256 de cada fichero de pesos para verificacion de integridad.

## Capacidades

- No es un modelo ejecutable: no genera texto, codigo ni video por si mismo.
- Permite reanudar entrenamientos de forma exacta a partir de un checkpoint del tronco.
- Permite ramificar (branch) ejecuciones de forma bit a bit mediante `--init_from`, que requiere tanto `model.safetensors` como `optim.pt`.
- Proporciona trazabilidad de hiperparametros mediante `state.json`.
- Permite verificar integridad de pesos mediante hashes sha256 en `manifest.json`.
- Sirve de material de reproducibilidad para experimentos de barrido de learning rate y cooldown.

## Casos de uso

- Reproduccion de experimentos: cargar el `optim.pt` junto con los pesos del mismo paso para continuar el entrenamiento exactamente donde se dejo, conservando momentos de AdamW y estado de pasos.
- Ramificacion de ejecuciones: iniciar una nueva rama desde un checkpoint del tronco con `--init_from`, usando el estado del optimizador para que la dinamica de actualizacion sea identica a la original.
- Auditoria de entrenamiento: inspeccionar `state.json` para recuperar hiperparametros (learning rate, schedule, batch, clipping) de cada ejecucion y reconstruir la receta experimental.
- Verificacion de integridad de checkpoints: ejecutar el script de comprobacion sha256 sobre `manifest.json` antes de reanudar, para descartar corrupcion de los ficheros de ~10 GiB.
- Estudio de barridos de learning rate: comparar estados del optimizador entre ejecuciones con lr 1,2e-4, 1,5e-5, 3e-5 y 6e-5 para analizar la evolucion de los momentos durante el entrenamiento.
- Investigacion en modelos de video para conduccion: servir de base reproducible para experimentos de preentrenamiento continuado sobre Wan2.1-T2V-1.3B con cabezas de planificacion.
- Archivado y respaldo: conservar copias con hashes verificables de estados de entrenamiento que de otro modo se perderian al liberar servidores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Almacenamiento: 196,3 GB para el repositorio completo; cada `optim.pt` de video ocupa aproximadamente 10 GiB.
- Memoria: cargar un `optim.pt` de ~10 GiB requiere al menos esa cantidad de RAM; se recomienda `mmap=True` para evitar duplicar memoria al cargar.
- GPU: no aplica para el repositorio en si; para reanudar el entrenamiento del modelo subyacente (Wan2.1-T2V-1.3B a 480 x 832, batch 128) se requiere hardware de entrenamiento de gama alta (A100/H100), no disponible en detalle en la informacion proporcionada.
- Consumer GPU: el repositorio no esta pensado para inferencia en GPU de consumo; el entrenamiento del modelo de video subyacente excede con claridad la VRAM de una RTX 4090.
- Despliegue: no aplica vLLM, llama.cpp, Ollama ni TGI; el uso previsto es mediante el codigo `tide` con `torch.load` y el script de reanudacion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Repositorio | Contenido | Tamano | Licencia | Uso |
|---|---|---|---|---|
| TIDE_wan_optim_states_part2 (este) | Estados AdamW de checkpoints de video y planner | 196,3 GB | other | Reanudar/ramificar entrenamiento |
| TIDE_wan_pretrain | Pesos de los 11 modelos de video principales | no disponible | other | Pesos del modelo |
| TIDE_planner_heads | Cabezas de planificacion | no disponible | other | Pesos de cabezas |
| TIDE_wan_snapshots_extra | Pesos de instantaneas adicionales | no disponible | other | Pesos del modelo |
| TIDE_wan_optim_states_part1 / part3 | Estados AdamW (otras particiones) | no disponible | other | Reanudar/ramificar entrenamiento |

No se dispone de modelos comparables de la misma categoria (estados de optimizador) mas alla de los repositorios hermanos del propio proyecto TIDE.

## Limitaciones y advertencias

- No es un modelo utilizable para inferencia: sin los pesos correspondientes los estados del optimizador no tienen funcion practica.
- Licencia `other`: no se especifican terminos de uso comercial; es necesario consultar la licencia original del proyecto y de Wan2.1 antes de cualquier uso.
- Los ficheros `optim.pt` requieren `weights_only=False` al cargar, lo que implica riesgos de seguridad si el origen no es de confianza; verificar siempre los hashes de `manifest.json`.
- Las rutas absolutas del servidor original han sido sustituidas por variables (`$TIDE_BIG`, `$WS`, `$DS`); es necesario reconstruir el layout `runs/<run>/ckpt/<step>/` para reanudar.
- El repositorio tiene 0 descargas y 1 like, lo que sugiere que es un respaldo personal sin validacion comunitaria.
- No se declaran idiomas ni pipeline; no hay garantia de soporte ni mantenimiento.
- El modelo subyacente es de video para conduccion, con posibles sesgos en los datos de entrenamiento no documentados en la informacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/larsbackup/TIDE_wan_optim_states_part2
- Repositorio de pesos principales: https://huggingface.co/larsbackup/TIDE_wan_pretrain
- Repositorio de cabezas de planificacion: https://huggingface.co/larsbackup/TIDE_planner_heads
- Repositorio de instantaneas adicionales: https://huggingface.co/larsbackup/TIDE_wan_snapshots_extra
- Repositorio de estados del optimizador parte 1: https://huggingface.co/larsbackup/TIDE_wan_optim_states_part1
- Repositorio de estados del optimizador parte 3: https://huggingface.co/larsbackup/TIDE_wan_optim_states_part3
- Repositorio de estados del optimizador de planner: https://huggingface.co/larsbackup/TIDE_planner_optim_states
- Modelo base Wan2.1-T2V-1.3B: no disponible en la informacion proporcionada
