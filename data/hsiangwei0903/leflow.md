# hsiangwei0903/LeFlow

## Resumen

LeFlow es un conjunto de checkpoints de un planificador de trayectorias latentes basado en flow matching, entrenado sobre backbones congelados de LeWorldModel (LeWM). Lo publica el usuario hsiangwei0903 y se asocia al articulo "LeFlow: Fast Planning with LeWorldModel via Flow Matching" (arXiv:2608.24855). Su funcion es generar rutas latentes hacia objetivos en entornos de robotica, sustituyendo la busqueda iterativa costosa por una generacion directa mediante flow matching.

El repositorio no contiene un modelo de lenguaje ni una red completa: almacena diccionarios de estado (state dict) del planificador latente y del modelo de dinamica inversa, metadatos de arquitectura del planificador y una referencia al checkpoint congelado de LeWM que debe cargarse aparte. Los checkpoints cubren cuatro tareas de referencia: TwoRoom, PushT, Reacher y OGBench Cube.

Su relevancia practica esta en la evaluacion de planificacion en espacio latente para robotica y control, con licencia MIT y un tamano de repositorio de 0,2 GB, lo que facilita su integracion en pipelines de investigacion y reproduccion de resultados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Planificador de trayectorias latentes con flow matching sobre backbone LeWorldModel congelado; incluye modelo de dinamica inversa |
| Parametros totales | No disponible (solo se publican state dicts; el backbone LeWM no se serializa) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (horizonte de planificacion H=5 en los checkpoints principales) |
| Tipos de cuantizacion | No disponible (pesos en PyTorch .pt, sin versiones cuantizadas) |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | PyTorch state dict (.pt) |

## Arquitectura y entrenamiento

Los checkpoints corresponden al planificador de trayectorias latentes LeFlow con horizonte H=5, entrenado sobre backbones LeWorldModel congelados. Cada archivo `latent_planner.pt` contiene el state dict del planificador latente, el state dict del modelo de dinamica inversa, los metadatos de arquitectura del planificador y la referencia de ruta o nombre del checkpoint LeWM congelado necesario para la inferencia.

La innovacion tecnica es el uso de flow matching para generar caminos latentes hacia el objetivo en lugar de optimizar una trayectoria paso a paso, lo que se traduce en planificacion mas rapida segun el titulo del articulo. No se detallan en la model card el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de refuerzo (RLHF/DPO); toda esa informacion queda como no disponible.

## Capacidades

- Planificacion de trayectorias en espacio latente para tareas de robotica y control.
- Generacion de caminos latentes mediante flow matching con horizonte de planificacion H=5.
- Modelado de dinamica inversa mediante el state dict de dinamica inversa incluido en cada checkpoint.
- Integracion con backbones LeWorldModel congelados para evaluacion end-to-end.
- Soporte para cuatro entornos de referencia: TwoRoom, PushT, Reacher y OGBench Cube.
- No dispone de capacidades de generacion de texto, vision general, codigo, tool calling ni razonamiento multilingue.

## Casos de uso

- Planificacion en TwoRoom: cargar `tworoom/latent_planner.pt` junto al backbone LeWM correspondiente para evaluar navegacion entre habitaciones en el entorno de referencia.
- Manipulacion PushT: usar `pusht/latent_planner.pt` con `plan_config.horizon=5` para generar trayectorias de empuje en la tarea PushT.
- Control de brazo Reacher: emplear `reacher/latent_planner.pt` para planificar movimientos de alcance en el entorno Reacher.
- Manipulacion de cubos OGBench: aplicar `cube/latent_planner.pt` como base de planificacion en escenarios de agarre y colocacion de cubos.
- Reproduccion de resultados de investigacion: el repositorio permite replicar la evaluacion del articulo con el codigo `eval.py` y las configuraciones `latent_flow`.
- Benchmarking de planificadores en espacio latente: comparar la velocidad y la calidad de las rutas generadas por flow matching frente a planificadores iterativos en los cuatro entornos.
- Desarrollo de nuevos solvers: usar los checkpoints como referencia para entrenar o ajustar planificadores con `train_latent_planner.py` sobre otros backbones LeWM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo enumera los entornos cubiertos (TwoRoom, PushT, Reacher, OGBench Cube) y el horizonte H=5; no incluye tasas de exito, tiempos de planificacion ni comparaciones numericas.

## Requisitos de hardware

- VRAM estimada: no disponible. El repositorio ocupa 0,2 GB, pero la memoria de inferencia depende del backbone LeWM congelado, cuyas dimensiones no se indican.
- GPU recomendadas: no disponible. Al tratarse de un planificador ligero con backbone congelado, es probable que quepa en GPU de consumo, pero no se confirma en la informacion proporcionada.
- Cabe en consumer GPU: no disponible.
- Opciones de despliegue: evaluacion con el codigo `eval.py` del repositorio `le-wm`, configuracion `solver=latent_flow` y `config/eval/solver/latent_flow.yaml`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LeFlow (hsiangwei0903) | No disponible | No disponible (H=5) | No disponible | MIT | Hugging Face y GitHub |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada.

## Limitaciones y advertencias

- Los checkpoints no serializan el objeto LeWM completo; es obligatorio disponer del backbone congelado referenciado para ejecutar la inferencia.
- Dependen del codigo del repositorio `le-wm` (`latent_planner.py`, `train_latent_planner.py` y la configuracion `latent_flow.yaml`); versiones distintas pueden romper la carga de los state dicts.
- No hay datos publicados de rendimiento ni de comparacion con planificadores alternativos, por lo que la eficacia real no puede verificarse con la informacion disponible.
- El horizonte de planificacion publicado es fijo en H=5; no se documenta como extenderlo.
- No es un modelo de lenguaje: no admite instrucciones en lenguaje natural, dialogo ni tool calling.
- No se especifican sesgos, riesgos de alucinacion ni limites de contexto.
- La licencia MIT permite uso comercial, pero el uso en produccion queda condicionado a la disponibilidad y a la licencia del backbone LeWM, no detallada en esta ficha.

## Enlaces

- Hugging Face: https://huggingface.co/hsiangwei0903/LeFlow
- Articulo (arXiv): https://huggingface.co/papers/2608.24855 (referencia arXiv:2608.24855)
- Pagina del proyecto: https://hsiangwei0903.github.io/LeFlow-website/
- Codigo: https://github.com/hsiangwei0903/LeFlow
