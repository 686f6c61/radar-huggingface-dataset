# larsbackup/TIDE_planner_optim_states

## Resumen

TIDE_planner_optim_states es un repositorio de artefactos de entrenamiento, no un modelo con pesos para inferencia. Contiene los estados del optimizador AdamW (`optim.pt`) de 492 checkpoints pertenecientes a 188 ejecuciones de entrenamiento de las cabezas de planificacion (planner heads) del proyecto TIDE, un sistema de conduccion autonoma basado en un modelo de video. Lo publica el usuario `larsbackup` como copia de seguridad del proyecto.

El proyecto TIDE combina un modelo de video Wan2.1-T2V-1.3B sometido a preentrenamiento continuado con cabezas de planificacion especificas para conduccion. Este repositorio concreto solo es util para reanudar o ramificar el entrenamiento de dichas cabezas: la inferencia se realiza exclusivamente con los ficheros `heads.pt` del repositorio hermano `TIDE_planner_heads`. Los estados del optimizador no contienen pesos del modelo ni permiten generar predicciones por si solos.

El repositorio ocupa 49,5 GB y se subio el 3 de diciembre de 2026. Incluye 188 ejecuciones con nombres que reflejan configuraciones de hiperparametros y variantes experimentales (por ejemplo `ae_S1a_s85_pdm0`, `gj_spd05`, `grpo_anchor_kl10`, `ip_pre_ovo_ft`). La licencia figura como "other" y no se especifican idiomas ni pipeline.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica (artefacto de entrenamiento: estados del optimizador AdamW de cabezas de planificacion sobre Wan2.1-T2V-1.3B) |
| Parametros totales | No disponible (el modelo base es Wan2.1-T2V-1.3B, 1.300 millones de parametros; las cabezas de planificacion no declaran tamano) |
| Parametros activos | No aplica |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (ficheros `optim.pt` en precision de entrenamiento) |
| Idiomas soportados | No disponible |
| Licencia | other |
| Formato de pesos | `optim.pt` (estados del optimizador); los pesos del modelo estan en `model.safetensors` en repositorios hermanos |

## Arquitectura y entrenamiento

El contenido son estados del optimizador AdamW correspondientes a 492 checkpoints de 188 ejecuciones de entrenamiento de cabezas de planificacion. Cada checkpoint se almacena en la ruta `<run>/<step>/` y se corresponde con los ficheros `heads.pt` del repositorio `TIDE_planner_heads`, que comparte la misma estructura de directorios. El fichero `state.json` (alojado en `TIDE_planner_heads`) contiene el estado original de entrenamiento con los hiperparametros completos de cada ejecucion, y `manifest.json` incluye los bytes y el sha256 de cada fichero de pesos para verificar la integridad.

Las ejecuciones cubren varias familias de experimentos: ajuste de cabezas sobre el modelo de video (`ae_*`), variantes con funciones de recompensa o regularizacion (`gj_*`), entrenamiento con GRPO (`grpo_*`), planificacion con distintas ventanas de contexto y estrategias de pooling (`ip_*`), y experimentos conjuntos o de lectura (`joint_*`, `readout_*`, `un_*`, `xr_*`). Para reanudar o ramificar un entrenamiento con el codigo `tide`, los ficheros deben recolocarse en `runs/<run>/ckpt/<step>/`; una ramificacion se inicia con `--init_from runs/<trunk>/ckpt/<step>`, que requiere tanto `model.safetensors` como `optim.pt`.

## Capacidades

- No es un modelo inferible: no genera texto, codigo, imagenes ni predicciones de conduccion por si mismo.
- Permite reanudar entrenamientos interrumpidos de cabezas de planificacion sin perder el estado del optimizador.
- Permite ramificar un entrenamiento desde cualquier checkpoint intermedio mediante `--init_from`.
- Conserva los hiperparametros completos de cada ejecucion en `state.json` (alojado en el repositorio hermano).
- Incluye verificacion de integridad mediante sha256 en `manifest.json`.
- Compatible con el codigo de entrenamiento `tide` del proyecto TIDE.
- No soporta tool calling, agentes, vision ni ninguna capacidad de inferencia.

## Casos de uso

- Reanudacion de entrenamiento tras un fallo: si una ejecucion de cabezas de planificacion se interrumpio, descargar el `optim.pt` del ultimo checkpoint y colocarlo en `runs/<run>/ckpt/<step>/` permite continuar el entrenamiento con el estado de AdamW intacto, evitando el coste de recalcular momentos.
- Ramificacion de experimentos: iniciar una nueva variante desde un checkpoint intermedio con `--init_from`, util para explorar hiperparametros alternativos (por ejemplo, tasas de aprendizaje o coeficientes KL) sin repetir el preentrenamiento.
- Reproducibilidad de resultados: los estados del optimizador junto con los hiperparametros de `state.json` permiten reproducir exactamente las condiciones de una ejecucion publicada.
- Auditoria de experimentos: comparar los estados del optimizador entre ejecuciones de la misma familia (por ejemplo `gj_spd05` frente a `gj_spd10`) para analizar la dinamica de entrenamiento.
- Verificacion de integridad de copias de seguridad: usar `manifest.json` para comprobar que los ficheros descargados coinciden con los originales mediante sha256.
- Migracion de infraestructura: trasladar ejecuciones a un servidor nuevo sustituyendo las rutas absolutas del `state.json` por las variables `$TIDE_BIG`, `$WS` y `$DS`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Almacenamiento: 49,5 GB para el repositorio completo; cada checkpoint individual ocupa una fraccion proporcional al tamano de las cabezas de planificacion.
- VRAM: no disponible; depende del modelo base Wan2.1-T2V-1.3B y del tamano de las cabezas, no declarados en esta ficha.
- GPU recomendadas: no disponible.
- No cabe en GPU de consumo para inferencia porque el repositorio no contiene un modelo inferible.
- Despliegue: no aplica (no es compatible con vLLM, llama.cpp, Ollama ni TGI); se usa con el codigo de entrenamiento `tide`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TIDE_planner_optim_states | Estados de optimizador (entrenamiento) | No disponible | No disponible | other | Hugging Face (larsbackup) |
| TIDE_planner_heads | Cabezas de planificacion (pesos) | No disponible | No disponible | other | Hugging Face (larsbackup) |
| TIDE_wan_pretrain | Modelos de video preentrenados (11) | Base Wan2.1-T2V-1.3B | No disponible | other | Hugging Face (larsbackup) |
| Wan2.1-T2V-1.3B | Modelo de generacion de video texto-a-video | 1.300 millones | No disponible | no disponible | Hugging Face (Wan-AI) |

No se dispone de datos de rendimiento para establecer una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- No es un modelo utilizable para inferencia: sin los ficheros `heads.pt` y `model.safetensors` de los repositorios hermanos no produce ninguna salida.
- La licencia "other" no especifica condiciones de uso comercial; es necesario consultar los terminos del proyecto TIDE y de Wan2.1 antes de cualquier uso.
- Las ejecuciones que seguian entrenando en el momento de la subida (3 de diciembre de 2026) solo contienen los checkpoints existentes en esa fecha; pueden faltar estados posteriores.
- El `state.json` contiene rutas absolutas del servidor original sustituidas por variables de entorno (`$TIDE_BIG`, `$WS`, `$DS`); es necesario reconfigurarlas para reanudar el entrenamiento.
- La estructura de directorios debe respetarse (`<run>/<step>/`) y recolocarse en `runs/<run>/ckpt/<step>/` para que el codigo `tide` los encuentre.
- No se declaran idiomas soportados ni sesgos conocidos; al no ser un modelo de lenguaje, estas categorias no aplican directamente.
- El repositorio no incluye documentacion sobre el significado de los sufijos de cada ejecucion (`pdm0`, `rank`, `ctx4`, `safe_gate`, etc.); su interpretacion requiere consultar el codigo o la documentacion del proyecto TIDE.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/larsbackup/TIDE_planner_optim_states
- Repositorio hermano de cabezas de planificacion: https://huggingface.co/larsbackup/TIDE_planner_heads
- Repositorio hermano de modelos de video preentrenados: https://huggingface.co/larsbackup/TIDE_wan_pretrain
- Repositorio hermano de snapshots adicionales: https://huggingface.co/larsbackup/TIDE_wan_snapshots_extra
- Repositorios de estados del optimizador del modelo de video: https://huggingface.co/larsbackup/TIDE_wan_optim_states_part1, https://huggingface.co/larsbackup/TIDE_wan_optim_states_part2, https://huggingface.co/larsbackup/TIDE_wan_optim_states_part3
- Modelo base Wan2.1-T2V-1.3B: https://huggingface.co/Wan-AI
