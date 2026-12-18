# Myungkyu/pi0_5_jax_b2d_ur5_rh56dfx_3_b128_60k

## Resumen

`pi0_5_jax_b2d_ur5_rh56dfx_3_b128_60k` es un checkpoint de ajuste fino completo del modelo de vision-lenguaje-accion (VLA) Pi0.5 de Physical Intelligence, entrenado en JAX sobre el framework openpi. Lo publica el usuario Myungkyu como baseline "vanilla" para el conjunto de datos Bench2Dex, concretamente para el escenario `ur5_rh56dfx_3` (brazo UR5 con mano diestra RH56DFX), con datos de teleoperacion y generalizacion por replay.

El modelo parte de los parametros JAX `pi05_base` (no del release PyTorch `lerobot/pi05_base`) y se ha entrenado durante 60000 pasos con batch 128, EMA 0.99 y chunk de accion de 50. Recibe cuatro vistas de camara de 224x224 (estereo izquierda/derecha y muñeca izquierda/derecha), el estado articular activo en orden canonico y una descripcion textual de la escena (hasta 280 tokens de prompt), y devuelve objetivos articulares absolutos rellenados con ceros hasta 32 dimensiones.

Es relevante porque documenta una receta reproducible de fine-tuning de Pi0.5 en JAX para manipulacion robotica bimanual/dual-view, con checkpoints intermedios publicados (pasos 15000, 30000 y 45000) que permiten estudiar la evolucion del entrenamiento y servir como referencia comparativa frente a otros metodos en Bench2Dex.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA Pi0.5 (transformer vision-lenguaje-accion) sobre openpi en JAX |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (prompt de hasta 280 tokens segun la model card) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (entrada textual en descripcion de escena) |
| Licencia | no disponible |
| Formato de pesos | Orbax (JAX); checkpoints intermedios en `checkpoints/step-*` con SHA256SUMS |

## Arquitectura y entrenamiento

El modelo es un ajuste fino completo de Pi0.5 sobre la implementacion JAX de openpi (vendorizada en el adaptador Pi_05 de XPolicyLab). Sigue la receta `pi05_base_aloha_full_sim_arx-x5_seed_0` de RoboDojo, con batch 128, 60000 pasos de optimizador, chunk de accion de 50 y EMA 0.99. Los pesos finales son los pesos EMA almacenados en `params/` en formato Orbax; el estado del optimizador no se incluye.

La entrada combina cuatro imagenes de 224x224 (estereo izquierda y derecha, mas camaras de muñeca izquierda y derecha), el estado de las articulaciones activas en orden canonico del registro y una descripcion textual de la escena. La salida son objetivos articulares absolutos para esas mismas articulaciones, rellenados con ceros hasta 32 dimensiones. Se aplica normalizacion por cuantiles con estadisticas en `assets/ur5_rh56dfx_sim/norm_stats.json`. El conjunto de datos es la exportacion LeRobot de `Bench2Dex/teleopdata` en el escenario `ur5_rh56dfx_3`, con demostraciones de teleoperacion y generalizacion por replay. No se detalla el numero de tokens ni la composicion exacta del dataset, ni si hubo etapas de RLHF o DPO (en un VLA de control no es lo habitual).

## Capacidades

- Generacion de acciones de control robotico: produce objetivos articulares absolutos para un brazo UR5 con mano RH56DFX a partir de observaciones visuales y estado articular.
- Fusion multimodal de cuatro vistas de camara (estereo y muñecas) con estado proprioceptivo y prompt textual de escena.
- Condicionamiento por lenguaje: acepta una descripcion textual de la escena de hasta 280 tokens.
- Control por chunks de accion: predice secuencias de 50 pasos de accion por inferencia.
- Ejecucion en JAX/openpi, con pesos Orbax y checkpoints intermedios para analisis de convergencia.
- No se documentan capacidades de tool calling, agentes multi-paso, vision generica, audio ni modo de razonamiento explicito.

## Casos de uso

- Baseline de investigacion en Bench2Dex: usar este checkpoint como referencia "vanilla" para comparar metodos propuestos en el escenario `ur5_rh56dfx_3` con las mismas entradas (cuatro vistas, estado articular, prompt de escena) y la misma metrica de evaluacion.
- Reentrenamiento y ablation: los checkpoints intermedios (15000, 30000, 45000) permiten estudiar curvas de aprendizaje y elegir el punto de convergencia optimo antes de desplegar.
- Manipulacion con brazo UR5 y mano diestra: ejecutar politicas de agarre y colocacion en simulacion o en banco real con la configuracion `ur5_rh56dfx_3`, aprovechando la normalizacion por cuantiles incluida.
- Generacion de datos sinteticos de politica: rodar el modelo en bucle cerrado sobre el simulador para producir trayectorias etiquetadas que alimenten otros entrenamientos o evaluaciones.
- Estudio de generalizacion por replay: evaluar como el modelo responde a variaciones de escena descritas en el prompt textual y a cambios en las vistas de camara.
- Integracion en pipelines openpi/JAX: servir el checkpoint con la configuracion `pi05jax_bench2dex` (openpi.json) dentro de un stack de evaluacion robotica existente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Tamano del repositorio: 49.8 GB, incluyendo el checkpoint final y tres checkpoints intermedios; el checkpoint final solo puede descargarse con `ignore_patterns="checkpoints/*"`.
- VRAM estimada para inferencia: no disponible en la model card. Al tratarse de un VLA Pi0.5 con cuatro vistas de 224x224 y chunk de 50, se espera un requisito de GPU de gama alta, pero no hay cifras publicadas.
- GPU recomendadas: no disponible. Por el stack JAX/openpi y el tamano del checkpoint, el despliegue tipico se realiza en GPU de datacenter (A100/H100), aunque no se confirma en la informacion.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: openpi en JAX con pesos Orbax; la configuracion `pi05jax_bench2dex` (openpi.json) y la carga via `snapshot_download` de Hugging Face con `allow_patterns`/`ignore_patterns`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `pi0_5_jax_b2d_ur5_rh56dfx_3_b128_60k` | no disponible | no disponible (prompt 280 tokens) | no disponible | no disponible | Hugging Face (repo 49.8 GB, checkpoints intermedios) |
| `lerobot/pi05_base` | no disponible | no disponible | no disponible | no disponible | Hugging Face (release PyTorch de Pi0.5) |
| `pi05_base` (openpi, `gs://openpi-assets/checkpoints/pi05_base`) | no disponible | no disponible | no disponible | no disponible | Google Cloud Storage, sin repo en Hub |

No se dispone de datos numericos de rendimiento ni de parametros para establecer una comparativa cuantitativa; la diferencia principal documentada es el origen de los pesos (JAX frente a PyTorch) y el ajuste fino especifico sobre Bench2Dex.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar el uso comercial permitido; conviene verificar con el autor antes de produccion.
- Modelo especializado en un unico escenario (`ur5_rh56dfx_3`) y en el dataset Bench2Dex/teleopdata; no se garantiza transferencia a otras morfologias o tareas.
- Entrada limitada a cuatro vistas de 224x224 y prompt de hasta 280 tokens; escenas fuera de esa configuracion no estan soportadas por la receta.
- Salida de 32 dimensiones con relleno de ceros: las articulaciones inactivas se rellenan y deben interpretarse correctamente en el controlador.
- No se incluye el estado del optimizador en el checkpoint final ni en los intermedios, por lo que no es posible reanudar el entrenamiento exactamente desde estos pesos.
- No hay informacion sobre sesgos, tasas de alucinacion ni evaluacion en banco real; el autor lo etiqueta como baseline "vanilla", sin afirmaciones de rendimiento.
- El checkpoint base es `pi05_base` en JAX (GCS), no `lerobot/pi05_base`; mezclar pesos o configuraciones de ambos puede producir errores de carga.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Myungkyu/pi0_5_jax_b2d_ur5_rh56dfx_3_b128_60k
- Dataset: https://huggingface.co/datasets/Bench2Dex/teleopdata
- Modelo base en LeRobot (PyTorch): https://huggingface.co/lerobot/pi05_base
- Checkpoint base openpi (JAX): gs://openpi-assets/checkpoints/pi05_base
- Repositorio openpi: no disponible en la informacion proporcionada
- Paper o blog de Pi0.5: no disponible en la informacion proporcionada
