# larsbackup/TIDE_wan_optim_states_part3

## Resumen

TIDE_wan_optim_states_part3 no es un modelo entrenado para inferencia, sino un repositorio de respaldo que contiene estados del optimizador AdamW de los checkpoints del proyecto TIDE, un modelo de vídeo para conducción autónoma construido a partir de Wan2.1-T2V-1.3B mediante preentrenamiento continuado, junto con cabezas de planificación. Este repositorio en concreto es la tercera de tres partes de los estados del optimizador de los modelos de vídeo y de algunas ejecuciones de planificación con una parte entrenable grande.

Cada fichero `optim.pt` pesa aproximadamente 10 GiB y almacena el diccionario de estado de `torch.optim.AdamW` (fused), con las claves `state` y `param_groups`. Combinado con los pesos correspondientes, permite reanudar un entrenamiento o crear una rama (branch) bit a bit desde un checkpoint troncal, algo imposible sin el estado del optimizador. El repositorio completo ocupa 199,3 GB.

Es relevante para investigadores que quieran reproducir o continuar el entrenamiento del proyecto TIDE, no para usuarios que busquen un modelo listo para generar vídeo o para tareas de conducción. La model card documenta la receta de entrenamiento compartida y la correspondencia entre cada ejecución, sus checkpoints y el repositorio donde residen los pesos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Estado del optimizador (AdamW fused) de checkpoints de un modelo de vídeo derivado de Wan2.1-T2V-1.3B |
| Parámetros totales | No disponible (el modelo base Wan2.1-T2V-1.3B tiene 1,3 mil millones; el repositorio no contiene pesos) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (ficheros `optim.pt` en precisión de entrenamiento) |
| Idiomas soportados | No disponible (prompt de texto vacío durante el entrenamiento) |
| Licencia | other |
| Formato de pesos | `optim.pt` (state dict de `torch.optim.AdamW`), `state.json`, `manifest.json` |

## Arquitectura y entrenamiento

El contenido son estados del optimizador, no pesos del modelo. Los ficheros `optim.pt` son diccionarios de estado de `torch.optim.AdamW` fused, cargables con `torch.load(path, map_location="cpu", weights_only=False)` y recomendable `mmap=True` para los de aproximadamente 10 GiB. Se organizan como `<run>/<step>/<file>` y en el servidor original vivían en `runs/<run>/ckpt/<step>/`.

La receta de entrenamiento compartida por las ejecuciones de vídeo es: batch global de 128 ventanas, AdamW con betas 0,9/0,999 sin weight decay, gradient clipping de 1,0, warmup de 300 pasos, flow shift de 3,0, resolución 480 x 832 y prompt de texto vacío. Los troncales usan learning rate constante; las instantáneas (snapshots) se ramifican del troncal al 80 % de su propia longitud y decaen a 0 con forma de raíz cuadrada. El repositorio cubre ejecuciones como `adapt_S0`, `adapt_S1`, `adapt_S3` (3.000 pasos de adaptación), `ip_unf22` e `ip_unf22_ft` (cabezas de planificación) y varias ramas `vge480_lr*` con distintos learning rates y longitudes (1.000 a 16.000 pasos).

## Capacidades

- No es un modelo ejecutable: no genera texto, vídeo, código ni realiza razonamiento por sí mismo.
- Permite reanudar entrenamientos del proyecto TIDE desde un checkpoint exacto, con estado del optimizador completo.
- Permite crear ramas bit a bit desde un checkpoint troncal mediante `--init_from runs/<trunk>/ckpt/<step>`, que requiere `model.safetensors` y `optim.pt`.
- Incluye `state.json` con los hiperparámetros completos de cada ejecución (rutas absolutas sustituidas por `$TIDE_BIG`, `$WS`, `$DS`).
- Incluye `manifest.json` con bytes y sha256 de cada fichero de pesos para verificación de integridad.
- No soporta tool calling, agentes, multilingüismo ni modos de pensamiento, al no ser un modelo de inferencia.

## Casos de uso

- Reproducción de experimentos: cargar el estado del optimizador junto con los pesos de `TIDE_wan_snapshots_extra` o `TIDE_wan_pretrain` para continuar un entrenamiento exactamente donde se dejó, sin pérdida de momento ni de varianza de AdamW.
- Ramificación de experimentos: partir de un troncal en el 80 % de su longitud y aplicar un decaimiento sqrt hasta 0, replicando las ejecuciones `vge480_lr*_S*` documentadas.
- Auditoría de hiperparámetros: consultar `state.json` para recuperar la configuración completa (learning rate, batch, flow shift, resolución) de cada ejecución.
- Verificación de integridad de un backup: ejecutar el script de `manifest.json` para comprobar sha256 de cada fichero de pesos antes de reutilizarlos.
- Estudio de dinámicas de entrenamiento: analizar los estados de AdamW de distintas ramas con learning rates de 1,2e-4, 1,5e-5, 3e-5 y 6e-5 para comparar trayectorias de optimización.
- Reconstrucción de un pipeline de investigación: enlazar simbólicamente los directorios a la estructura `runs/<run>/ckpt/<step>` que espera el código `tide` para relanzar entrenamientos.
- Archivado a largo plazo: conservar los estados del optimizador de un proyecto de investigación de modelos de mundo para conducción, dado que sin ellos no se puede reanudar el entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Almacenamiento: 199,3 GB para el repositorio completo; cada `optim.pt` de modelo de vídeo ronda los 10 GiB.
- Memoria RAM: la carga de un `optim.pt` de 10 GiB requiere al menos esa cantidad de RAM; se recomienda `mmap=True` para evitar picos de memoria.
- VRAM: no aplica para inferencia, ya que no hay modelo ejecutable; para reanudar entrenamiento se necesita la VRAM del modelo base Wan2.1-T2V-1.3B más el estado del optimizador (habitualmente en CPU u offload).
- GPU recomendadas: no disponibles en la información; dependen del entrenamiento del modelo base, no de este repositorio.
- Cabe en GPU de consumo: no aplica (no es un modelo de inferencia).
- Opciones de despliegue: ninguna de inferencia (vLLM, llama.cpp, Ollama, TGI no aplican); el uso previsto es con el código de entrenamiento `tide`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Repositorio | Contenido | Tamaño | Licencia | Uso |
|---|---|---|---|---|
| larsbackup/TIDE_wan_optim_states_part3 | Estados AdamW de modelos de vídeo y planificación (parte 3 de 3) | 199,3 GB | other | Reanudar/ramificar entrenamiento |
| larsbackup/TIDE_wan_pretrain | 11 modelos de vídeo principales (pesos) | No disponible | other | Pesos del modelo de vídeo |
| larsbackup/TIDE_planner_heads | Cabezas de planificación (`heads.pt`) | No disponible | other | Pesos de las cabezas |
| larsbackup/TIDE_wan_snapshots_extra | Pesos de instantáneas de ramas | No disponible | other | Pesos de ramas |

No se dispone de información sobre modelos comparables de estado del optimizador de otros proyectos.

## Limitaciones y advertencias

- No es un modelo utilizable para inferencia: no contiene pesos del modelo, solo estados del optimizador.
- Sin los pesos correspondientes de `TIDE_wan_pretrain`, `TIDE_wan_snapshots_extra` o `TIDE_planner_heads`, los estados son inutilizables.
- La licencia es "other": no se especifican términos de uso comercial; hay que consultar la licencia del proyecto TIDE y del modelo base Wan2.1 antes de cualquier uso.
- El entrenamiento usó prompt de texto vacío, por lo que no hay información sobre capacidades multilingües ni de condicionamiento textual.
- `state.json` contiene rutas absolutas del servidor original sustituidas por variables (`$TIDE_BIG`, `$WS`, `$DS`); es necesario redefinirlas para reanudar.
- Cargar `optim.pt` con `weights_only=False` implica ejecutar pickle; solo debe hacerse con ficheros de confianza verificados mediante `manifest.json`.
- El repositorio no incluye el código `tide` necesario para reanudar o ramificar; hay que obtenerlo por separado.
- Riesgo de desactualización: el backup puede no corresponder a la versión más reciente del proyecto TIDE.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/larsbackup/TIDE_wan_optim_states_part3
- Pesos de los modelos de vídeo: https://huggingface.co/larsbackup/TIDE_wan_pretrain
- Cabezas de planificación: https://huggingface.co/larsbackup/TIDE_planner_heads
- Instantáneas adicionales: https://huggingface.co/larsbackup/TIDE_wan_snapshots_extra
- Estados del optimizador (parte 1): https://huggingface.co/larsbackup/TIDE_wan_optim_states_part1
- Estados del optimizador (parte 2): https://huggingface.co/larsbackup/TIDE_wan_optim_states_part2
- Estados del optimizador de planificación: https://huggingface.co/larsbackup/TIDE_planner_optim_states
