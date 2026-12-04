# larsbackup/TIDE_wan_optim_states_part1

## Resumen

TIDE_wan_optim_states_part1 es el primero de tres repositorios de respaldo que contienen los estados del optimizador AdamW de los checkpoints del proyecto TIDE, un modelo de video para conduccion autonoma construido a partir de Wan2.1-T2V-1.3B mediante preentrenamiento continuado. No se trata de un modelo ejecutable de forma autonoma, sino de un artefacto de entrenamiento: cada fichero `optim.pt` (unos 10 GiB) almacena los tensores de momento de AdamW asociados a un checkpoint concreto, lo que permite reanudar un entrenamiento o ramificar un trunk de forma bit a bit.

El repositorio ocupa 200,6 GB y agrupa los estados del optimizador de diez ejecuciones distintas (`adapt_wan`, `ip_unf16`, varias ramas `vge480_lr*` con diferentes schedules de learning rate y longitudes de snapshot). Los pesos correspondientes viven en repositorios hermanos: `TIDE_wan_pretrain`, `TIDE_planner_heads` y `TIDE_wan_snapshots_extra`. La receta de entrenamiento compartida usa batch global de 128 ventanas, AdamW con betas 0,9/0,999 y sin weight decay, gradient clipping 1.0, warmup de 300 pasos, flow shift 3.0 y resolucion 480 x 832 con prompt de texto vacio.

Es relevante para investigadores que quieran reproducir exactamente el pipeline de entrenamiento del proyecto TIDE o auditar sus trayectorias de optimizacion, no para inferencia. La licencia es "other" y no se declaran idiomas soportados ni pipeline.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Artefacto de entrenamiento (estados AdamW) de un modelo de difusion de video basado en Wan2.1-T2V-1.3B |
| Parametros totales | No disponible (los pesos del modelo base Wan2.1-T2V-1.3B son 1,3B; el estado del optimizador duplica aproximadamente esa cifra por checkpoint) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (ficheros `optim.pt` en precision de entrenamiento, sin cuantizar) |
| Idiomas soportados | No disponible |
| Licencia | other |
| Formato de pesos | `optim.pt` (state dict de `torch.optim.AdamW` fused, con claves `state` y `param_groups`); pesos del modelo en `model.safetensors` en repos hermanos |

## Arquitectura y entrenamiento

El modelo subyacente es Wan2.1-T2V-1.3B, un transformer de difusion texto-a-video, sometido a preentrenamiento continuado sobre datos de conduccion para convertirlo en un world model de video para conduccion autonoma (proyecto TIDE). Este repositorio no contiene pesos del modelo, sino el estado interno del optimizador AdamW de cada checkpoint: los tensores de primer y segundo momento asociados a cada parametro entrenable, empaquetados como state dict plano de PyTorch.

La receta comun a las ejecuciones de video es: batch global de 128 ventanas, AdamW con betas 0,9/0,999 y sin weight decay, gradient clipping de 1.0, warmup de 300 pasos, flow shift 3.0, resolucion 480 x 832 y prompt de texto vacio. Los trunks usan learning rate constante (barridos a 3e-5, 6e-5 y 1,5e-5); los snapshots ramifican del trunk al 80% de su propia longitud y decaen a 0 con forma de raiz cuadrada. Tambien hay un control con schedule coseno de 4.000 pasos a 3e-5 y una ejecucion de planner heads (`ip_unf16`) con una parte entrenable grande. El repositorio incluye `state.json` (estado de entrenamiento original con rutas sustituidas por variables `$TIDE_BIG`, `$WS`, `$DS`) y `manifest.json` con bytes y sha256 de cada fichero de pesos.

## Capacidades

- No es un modelo de inferencia: no genera texto, video ni predicciones por si mismo.
- Reanudacion exacta de entrenamiento: cargando `optim.pt` junto con `model.safetensors` del mismo run y step se recupera el estado completo de AdamW.
- Ramificacion bit a bit desde un checkpoint del trunk: el codigo `tide` acepta `--init_from runs/<trunk>/ckpt/<step>` y requiere tanto los pesos como el estado del optimizador.
- Auditoria de trayectorias de optimizacion: permite inspeccionar momentos de AdamW por parametro en distintos puntos del entrenamiento.
- Verificacion de integridad: `manifest.json` permite comprobar sha256 de cada fichero descargado.
- Soporte de multiples schedules y barridos de learning rate (constante, sqrt decay, coseno).
- No soporta tool calling, agentes, vision, audio ni capacidades multilingues.

## Casos de uso

- Reproduccion de experimentos: cargar el estado del optimizador de un run concreto (`vge480_lr3e-5`, step 0051200) junto con sus pesos para continuar el entrenamiento exactamente donde se dejo, sin divergencias por reinicializacion de momentos.
- Ramificacion controlada: partir del trunk a un 80% de longitud y aplicar un schedule de decaimiento sqrt para comparar con el snapshot original, aislando el efecto del learning rate.
- Auditoria de convergencia: inspeccionar la magnitud de los momentos de AdamW por capa para detectar capas con gradientes anomalos o congeladas durante el preentrenamiento continuado.
- Estudio de schedules: comparar los estados de optimizador de las ramas `S2000`, `S8000` y `S64000` para analizar como evoluciona el segundo momento segun la longitud del decaimiento.
- Control experimental: usar el run `vge480_lr3e-5_cos4000` como linea base de schedule coseno frente a las ramas sqrt.
- Verificacion de integridad de respaldos: ejecutar el script de `manifest.json` sobre los ficheros descargados antes de reanudar un entrenamiento en produccion.
- Migracion de infraestructura: reconstruir el layout `runs/<run>/ckpt/<step>/` mediante enlaces simbolicos para reutilizar el codigo `tide` en un servidor nuevo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Almacenamiento: 200,6 GB para el repositorio completo; cada `optim.pt` de modelo de video ronda los 10 GiB.
- RAM: la carga recomendada usa `torch.load(path, map_location="cpu", weights_only=False, mmap=True)`; sin mmap se necesita RAM suficiente para el state dict completo (del orden de 10 GiB por fichero).
- VRAM: no aplica a inferencia; para reanudar entrenamiento se necesita la VRAM del entrenamiento original de Wan2.1-T2V-1.3B a 480 x 832 con batch global 128 (no especificada en la informacion disponible).
- GPU recomendadas: no disponible; el entrenamiento de un transformer de difusion de 1,3B a esa resolucion requiere GPUs de datacenter (A100/H100) en configuracion multi-GPU, pero no se confirma en la model card.
- Consumer GPU: no cabe para entrenamiento; la carga del estado en CPU si es viable en equipos con suficiente RAM.
- Despliegue: no aplica vLLM, llama.cpp, Ollama ni TGI; el consumo es mediante el codigo de entrenamiento `tide` y PyTorch.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TIDE_wan_optim_states_part1 | Estados de optimizador (artefacto de entrenamiento) | No disponible (base 1,3B) | No disponible | other | Hugging Face, 200,6 GB |
| Wan2.1-T2V-1.3B | Modelo de difusion texto-a-video | 1,3B | No disponible | no disponible en esta ficha | Hugging Face |
| TIDE_wan_pretrain (repo hermano) | Pesos del modelo de video TIDE | No disponible (base 1,3B) | No disponible | other | Hugging Face |
| TIDE_planner_heads (repo hermano) | Cabezas de planificacion | No disponible | No disponible | other | Hugging Face |

No se dispone de modelos comparables de la misma categoria (estados de optimizador publicados) en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo utilizable para inferencia: sin los pesos correspondientes en los repos hermanos, los ficheros `optim.pt` no tienen funcion practica.
- Requiere el codigo `tide` y reconstruir el layout `runs/<run>/ckpt/<step>/`; las rutas absolutas originales han sido sustituidas por variables (`$TIDE_BIG`, `$WS`, `$DS`) y hay que redefinirlas.
- Licencia "other": no se especifican terminos de uso comercial; es imprescindible revisar las condiciones del proyecto TIDE y de Wan2.1 antes de cualquier uso derivado.
- Los estados de AdamW estan ligados a la version exacta del codigo, la configuracion y el hardware; reanudar con otra version de PyTorch o distinto numero de GPUs puede romper la reproducibilidad bit a bit.
- El repositorio es un respaldo parcial (parte 1 de 3); faltan estados de otras ejecuciones y los pesos, que hay que descargar por separado.
- Riesgo de corrupcion en descargas de 200 GB: verificar siempre con `manifest.json` antes de reanudar.
- No se declaran idiomas, sesgos ni riesgos de alucinacion porque no hay modelo de lenguaje implicado en este artefacto.
- El modelo base es un world model de conduccion: cualquier uso downstream hereda los sesgos de los datos de conduccion no documentados en esta ficha.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/larsbackup/TIDE_wan_optim_states_part1
- Repositorio de pesos: https://huggingface.co/larsbackup/TIDE_wan_pretrain
- Repositorio de cabezas de planificacion: https://huggingface.co/larsbackup/TIDE_planner_heads
- Repositorio de snapshots: https://huggingface.co/larsbackup/TIDE_wan_snapshots_extra
- Repositorios de estados de optimizador (partes 2 y 3): https://huggingface.co/larsbackup/TIDE_wan_optim_states_part2 , https://huggingface.co/larsbackup/TIDE_wan_optim_states_part3
- Repositorio de estados del planner: https://huggingface.co/larsbackup/TIDE_planner_optim_states
- Modelo base Wan2.1-T2V-1.3B: https://huggingface.co/Wan-AI/Wan2.1-T2V-1.3B
