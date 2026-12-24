# ajzhai/imitative-auto-play-checkpoints

## Resumen

`ajzhai/imitative-auto-play-checkpoints` es un repositorio de checkpoints publicado por Albert J. Zhai y colaboradores (Huang Huang, Yide Shentu, Philipp Wu) que acompanian al articulo *Imitative Autonomous Play for Robotic World Model Data Collection* (arXiv:2612.29261). No es un modelo de lenguaje, sino un paquete de pesos para robotica que agrupa world models de difusion latente condicionados por acciones, politicas de imitacion (IAP) y politicas de tarea, autoencoders afinados para las camaras superior y de muneca, y la red I3D para calculo de FVD.

El objetivo del trabajo es reducir la dependencia de demostraciones humanas en la recogida de datos para entrenar world models roboticos: las politicas IAP generan "imitative autonomous play", es decir, datos autonomos que imitan la distribucion de las demostraciones humanas. Los checkpoints cubren entornos de manipulacion como `mug` y `stir` con distintas mezclas de datos humanos y autonomos (`mug_h2`, `mug_h4`, `mug_h2_a2`, `stir_h1_a1`, etc.).

Es relevante porque ofrece pesos reproducibles para investigacion en world models y diffusion policies en robotica, bajo licencia MIT, aunque el repositorio pesa 14.0 GB y no incluye metricas, parametros ni especificaciones de arquitectura en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | World models de difusion latente condicionados por acciones; politicas de difusion; autoencoders DC-AE afinados; red I3D para FVD |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | `world_model/<name>.pt`, `policy/iap_<env>_h2.pt`, `policy/task_<env>.pt`, `autoencoder/{sim,stir}_{top,wrist}.pt`, `i3d_torchscript.pt` |

## Arquitectura y entrenamiento

El repositorio combina varias piezas de un pipeline de robotica basado en world models. Los `world_model/<name>.pt` son modelos de difusion latente condicionados por acciones con pesos EMA; los `autoencoder/{sim,stir}_{top,wrist}.pt` son autoencoders DC-AE afinados para las camaras superior y de muneca, que comprimen observaciones visuales al espacio latente donde opera el world model. Las politicas `policy/iap_<env>_h2.pt` (imitative auto-play) generan datos autonomos y las `policy/task_<env>.pt` se entrenan con demostraciones. Se incluye `i3d_torchscript.pt` para calcular FVD.

Los nombres reflejan los datos de entrenamiento usados en el articulo: `mug_h2` corresponde a Human 2h, `mug_h4` a Human 4h, `mug_h2_a2` a Human 2h + Auto 2h y `stir_h1_a1` a Stir Human 1h + Auto 1h. No se especifican en la model card el numero de tokens, el numero de pasos de difusion, el tamano de los modelos ni si hubo etapas de ajuste adicionales; esa informacion debe consultarse en el paper y en el README del repositorio de codigo.

## Capacidades

- Prediccion de dinamica visual condicionada por acciones mediante world models de difusion latente.
- Generacion de trayectorias y acciones autonomAS con politicas IAP para recogida de datos de "play".
- Ejecucion de politicas de tarea entrenadas con demostraciones en entornos de manipulacion (`mug`, `stir`).
- Codificacion y descodificacion de observaciones de camara superior y de muneca con DC-AE afinados.
- Evaluacion de calidad de video generado mediante FVD con la red I3D incluida.
- Integracion con el repositorio de codigo `ajzhai/imitative-auto-play` descargando los pesos en la carpeta `checkpoints/`.
- No dispone de capacidades de lenguaje natural, razonamiento simbolico, tool calling, agentes conversacionales ni vision generalista.

## Casos de uso

- Investigacion en world models roboticos: usar `world_model/<name>.pt` para predecir rollouts visuales condicionados por acciones y comparar arquitecturas de difusion latente.
- Generacion de datos autonomos para entrenamiento: emplear las politicas `policy/iap_<env>_h2.pt` para recoger trays de "play" en entornos de manipulacion sin intervencion humana continua.
- Entrenamiento de politicas de tarea: partir de `policy/task_<env>.pt` y `policy/task_stir.pt` para reproducir tareas demostradas y servir de linea base frente a politicas entrenadas con datos IAP.
- Evaluacion reproducible con FVD: usar `i3d_torchscript.pt` junto con los autoencoders afinados para calcular metricas de calidad de video generado por el world model.
- Experimentos de mezcla de datos humano y autonomo: reproducir los escenarios `mug_h2_a2` o `stir_h1_a1` para medir el impacto de datos IAP en el rendimiento del world model.
- Benchmarking de manipulacion con camaras multivista: explotar los autoencoders `{sim,stir}_{top,wrist}.pt` para pipelines que combinen vista cenital y de muneca.
- Reproduccion de resultados del articulo arXiv:2612.29261 descargando los pesos con `hf download ajzhai/imitative-auto-play-checkpoints --local-dir checkpoints` dentro del repositorio de codigo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio completo ocupa 14.0 GB, pero el requisito depende del checkpoint individual (world model, politica o autoencoder) y no se detalla.
- GPU recomendadas: no disponible; no se especifica hardware de referencia en la model card.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: los pesos estan en `.pt` (PyTorch) y un TorchScript (`i3d_torchscript.pt`), por lo que el despliegue previsto es mediante el codigo de `github.com/ajzhai/imitative-auto-play`; no hay mencion a vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible: la informacion proporcionada no incluye modelos comparables de world models roboticos ni diffusion policies con los que contrastar parametros, contexto o rendimiento.

## Limitaciones y advertencias

- Es un paquete de checkpoints experimentales de investigacion, no un modelo listo para produccion; requiere el repositorio de codigo asociado para ejecutarse.
- Los entornos cubiertos se limitan a los usados en el articulo (`mug`, `stir`) y variantes de mezcla de datos; no hay evidencia de generalizacion a otras tareas.
- El repositorio ocupa 14.0 GB, lo que puede ser costoso en almacenamiento y descarga.
- No se documentan sesgos, tasas de alucinacion ni errores de politica; al tratarse de robotica visual, los fallos se manifiestan como predicciones o acciones fisicas incorrectas.
- La licencia MIT permite uso comercial, pero no se incluyen garantias de seguridad fisica ni de validacion en entorno real.
- La model card no detalla parametros, requisitos de hardware ni metricas, por lo que cualquier evaluacion cuantitativa debe obtenerse del paper.
- Los nombres de los checkpoints (`mug_h2`, `mug_h4`, `mug_h2_a2`, `stir_h1_a1`) deben mapearse con la tabla del README del repositorio de codigo antes de usarlos.

## Enlaces

- Hugging Face: https://huggingface.co/ajzhai/imitative-auto-play-checkpoints
- Paper: https://arxiv.org/abs/2612.29261
- Codigo: https://github.com/ajzhai/imitative-auto-play
- Dataset: https://huggingface.co/datasets/ajzhai/imitative-auto-play-data
