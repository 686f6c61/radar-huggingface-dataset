# Mayfull/cpgen-policy-ckpts

## Resumen

CP-Gen policy checkpoints es un repositorio de Hugging Face publicado por el usuario Mayfull que no contiene un modelo de lenguaje, sino un conjunto de checkpoints de politicas de control roboticas entrenadas dentro del proyecto CP-Gen. Cada entrada del repositorio corresponde a una ejecucion de entrenamiento concreta, con el checkpoint seleccionado por mejor tasa de exito en validacion, los registros de evaluacion y los artefactos de entrenamiento asociados. El repositorio ocupa 40,6 GB y se distribuye en formato safetensors junto con otros ficheros propios del pipeline de entrenamiento (JSON, YAML, PyTorch `.pt`).

Las politicas incluidas pertenecen a dos familias de aprendizaje por imitacion: BC-RNN (behavior cloning con red neuronal recurrente) y Diffusion Policy. Se evaluan sobre tareas manipulativas del entorno robosuite (coffee, hammer_cleanup, mug_cleanup, threading y three_piece_assembly) con observaciones de imagen y un horizonte de evaluacion de 600 pasos. Cada grupo se entrena con tres semillas (202601, 202602, 202603) y se evalua sobre las mismas 300 escenas de test, lo que permite medir variabilidad entre semillas.

La relevancia del repositorio es fundamentalmente de investigacion: sirve como material reproducible para comparar metodos de seleccion de checkpoints (por ejemplo, `ours-skillmix` frente a `official-none`) en tareas de manipulacion con imagen. No es un modelo generativo de texto ni un asistente conversacional, por lo que las secciones habituales de una ficha de LLM (contexto, cuantizacion, tool calling) no aplican y se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Politicas de aprendizaje por imitacion: BC-RNN (behavior cloning con RNN) y Diffusion Policy |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (horizonte de evaluacion de 600 pasos en robosuite) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de control roboticos, no linguistico) |
| Licencia | no disponible |
| Formato de pesos | safetensors, junto con `training_state.pt`, `checkpoint.json`, `stats.json`, `resolved_config.yaml` y otros artefactos |

## Arquitectura y entrenamiento

El repositorio agrupa ejecuciones de dos arquitecturas de politica para control roboticos. BC-RNN es un metodo de clonacion de comportamiento que procesa observaciones (imagenes de camara en todos los grupos presentes) mediante una red recurrente para producir acciones; Diffusion Policy modela la distribucion de acciones mediante un proceso de difusion condicionado por la observacion. Todas las ejecuciones incluidas en el repositorio son "image runs", es decir, usan observaciones visuales; la model card menciona tambien ejecuciones de baja dimension (`pool_factor_lowdim`, observacion `low_dim`) como otro tipo de experimento, pero indica que actualmente no hay ninguna en el repositorio.

El entrenamiento se organiza por politica, tarea, metodo de seleccion, generacion de datos, tipo de observacion y semilla. Cada ejecucion se entrena con tres semillas (202601, 202602, 202603) y se evalua sobre 300 escenas de test con horizonte 600. Los datos provienen de robosuite y se sirven desde el servidor Isaac con la raiz de datos `tmg_data`. La model card distingue entre el metodo de seleccion `official-none` (sin seleccion adicional) y `ours-skillmix`, una propuesta propia del autor para seleccionar el checkpoint final. No se especifican en la informacion disponible el numero de tokens, la composicion del dataset ni el uso de RLHF o DPO, que en cualquier caso no aplican a este tipo de modelos.

## Capacidades

- Control roboticos por imitacion en tareas de manipulacion: coffee, hammer_cleanup, mug_cleanup, threading y three_piece_assembly.
- Procesamiento de observaciones visuales (image runs) para generar acciones de control.
- Ejecucion de politicas BC-RNN y Diffusion Policy segun la tarea.
- Reproducibilidad experimental: checkpoints, configuraciones resueltas, estadisticas y resultados de evaluacion por escena.
- Comparacion de metodos de seleccion de checkpoint (`ours-skillmix` frente a `official-none`) con tres semillas.
- No soporta tool calling, function calling, agentes linguisticos, razonamiento multi-paso textual ni capacidades multilingues.

## Casos de uso

- Reproduccion de experimentos de aprendizaje por imitacion: el repositorio incluye `resolved_config.yaml`, `provenance.json` y `eval_summary.json`, lo que permite reconstruir cada ejecucion y verificar las tasas de exito publicadas.
- Comparacion de metodos de seleccion de checkpoint: usar los pares `official-none` y `ours-skillmix` sobre la misma tarea para medir la ganancia del metodo propuesto, por ejemplo en hammer_cleanup (2,6 % frente a 36,7 % en BC-RNN).
- Estudio de variabilidad entre semillas: las tres semillas por grupo permiten analizar la dispersion de la tasa de exito y detectar configuraciones inestables.
- Benchmark de politicas en robosuite: las 300 escenas de test con horizonte 600 sirven como protocolo de evaluacion comun para comparar BC-RNN y Diffusion Policy en las mismas tareas.
- Analisis de fallos por escena: los ficheros `episodes.jsonl` permiten inspeccionar que escenas fallan y correlacionarlas con la configuracion o el paso seleccionado.
- Base para transferencia o ajuste fino: los checkpoints en safetensors pueden cargarse como inicializacion para nuevas tareas de manipulacion con observacion visual.

## Benchmarks y rendimiento

Los resultados publicados en la model card son tasas de exito en test (tanto por ciento, media ± desviacion tipica muestral sobre las semillas 202601, 202602, 202603) sobre 300 escenas con horizonte 600.

| Politica | Tarea | Metodo de seleccion | Exito test % |
|---|---|---|---|
| BC-RNN | coffee | ours-skillmix | 20,3 ± 9,0 (24,7 / 26,3 / 10,0) |
| BC-RNN | hammer_cleanup | official-none | 2,6 ± 2,3 (3,3 / 4,3 / 0,0) |
| BC-RNN | hammer_cleanup | ours-skillmix | 36,7 ± 6,0 (31,7 / 35,0 / 43,3) |
| BC-RNN | mug_cleanup | official-none | 4,2 ± 4,2 (9,0 / 2,3 / 1,3) |
| BC-RNN | mug_cleanup | ours-skillmix | 13,8 ± 5,6 (17,0 / 17,0 / 7,3) |
| BC-RNN | threading | official-none | 7,7 ± 5,4 (13,7 / 6,0 / 3,3) |
| BC-RNN | threading | ours-skillmix (cw2) | 16,2 ± 2,7 (13,3 / 18,7 / 16,7) |
| BC-RNN | threading | ours-skillmix (wt) | 5,0 ± 4,7 (10,3 / 3,3 / 1,3) |
| BC-RNN | three_piece_assembly | official-none | 0,9 ± 1,5 (2,7 / 0,0 / 0,0) |
| BC-RNN | three_piece_assembly | ours-skillmix | 3,8 ± 2,5 (2,7 / 6,7 / 2,0) |
| Diffusion Policy | hammer_cleanup | official-none | 43,7 ± 3,4 (40,0 / 46,7 / 44,3) |
| Diffusion Policy | threading | ours-skillmix (cw2) | 23,1 ± 2,7 (20,7 / 26,0 / 22,7) |
| Diffusion Policy | three_piece_assembly | official-none | 26,6 ± 3,1 (23,0 / 28,0 / 28,7) |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamano del repositorio (40,6 GB) incluye multiples checkpoints, estados de entrenamiento y artefactos, por lo que no equivale al peso de un unico modelo cargado.
- GPU recomendadas: no disponible en la informacion proporcionada. Las tareas se ejecutan en robosuite con datos servidos desde Isaac, lo que sugiere infraestructura de simulacion con GPU, pero no se detalla el hardware.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no se documentan frameworks de serving especificos (vLLM, llama.cpp, Ollama o TGI no aplican a este tipo de politica). Los checkpoints se cargan con el codigo de entrenamiento del proyecto CP-Gen, no incluido en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Tareas | Contexto / horizonte | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CP-Gen policy checkpoints (este repo) | BC-RNN y Diffusion Policy sobre robosuite | coffee, hammer_cleanup, mug_cleanup, threading, three_piece_assembly | horizonte 600, 300 escenas de test | no disponible | Hugging Face, repo de 40,6 GB |
| Diffusion Policy (referencia original) | Diffusion Policy | manipulacion visual | no disponible | no disponible | publico (paper y codigo) |
| BC-RNN (referencia robomimic) | Behavior cloning con RNN | manipulacion visual | no disponible | no disponible | publico (robomimic) |

No se dispone de datos comparativos de rendimiento entre este repositorio y las implementaciones de referencia mas alla de los resultados internos de la model card.

## Limitaciones y advertencias

- El repositorio se declara como privado en la model card; la disponibilidad publica y las condiciones de uso no estan claras.
- No se especifica licencia, lo que impide determinar si el uso comercial esta permitido.
- Las tasas de exito son bajas en varias tareas (por ejemplo, 0,9 % en three_piece_assembly con BC-RNN y official-none), lo que limita su uso en produccion sin entrenamiento adicional.
- Alta varianza entre semillas en algunos grupos (coffee: 24,7 / 26,3 / 10,0), lo que indica sensibilidad a la inicializacion.
- Los resultados provienen de un unico protocolo de evaluacion (300 escenas, horizonte 600) y no se han validado en entornos reales.
- No hay informacion sobre sesgos, alucinacion ni comportamiento fuera de distribucion; en control roboticos el riesgo equivalente es la generalizacion deficiente a escenas no vistas.
- El repositorio contiene estados de entrenamiento y artefactos auxiliares, no solo pesos, por lo que su descarga e integracion requieren conocer el pipeline original.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Mayfull/cpgen-policy-ckpts
- No se han encontrado en la informacion proporcionada enlaces adicionales a papers, blogs, repositorios de codigo o demos.
