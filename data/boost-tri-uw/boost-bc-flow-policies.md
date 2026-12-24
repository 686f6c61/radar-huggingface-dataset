# boost-tri-uw/boost-bc-flow-policies

## Resumen
`boost-bc-flow-policies` es una coleccion de 19 politicas de comportamiento (behavior cloning) con regresion por flow matching, entrenadas para tareas de manipulacion robotica en simulacion. Mantiene el repositorio el usuario `boost-tri-uw` a traves del codebase `rfm_rl` (`GenerativeActor`, backend de flow). El modelo resuelve un problema muy especifico de la investigacion en aprendizaje por refuerzo y robotica: proporcionar bases de politicas ya entrenadas con tasas de exito calibradas (aproximadamente 10 / 25 / 50 / 75 y 90 %) para arrancar procesos de fine-tuning con RL en lugar de partir de cero o de una sola politica experta.

La relevancia radica en su utilidad metodologica: permite a investigadores reproducir experimentos de RL offline/online el control del datio de partida y comparar el rendimiento segun el nivel de habilidad inicial de la politica. No es un modelo de lenguaje ni multimodal generico: es un conjunto de checkpoints de politicas para cinco dominios de simulacion (MimicGen Stack D0/D1, ThreePieceAssembly D0, robosuite Tool Hang, FurnitureBench one_leg, Adroit Pen y Adroit Hammer).

El repositorio pesa 7,2 GB en total, aunque la model card indica ~1,6 GB para los 19 actores; la diferencia se explica por configuraciones, evaluaciones y metadatos. Cada politica se distribuye como `ema_actor.pt` junto con `config.yaml`, `deploy_metadata.json` y resultados de evaluacion.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Actor generativo con flow matching (GenerativeActor, backend flow, codebase `rfm_rl`) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no es un modelo autoregresivo de lenguaje; usa observaciones y acciones por paso) |
| Tipos de cuantizacion | no disponible (artefactos en PyTorch, `.pt`); normalizacion min-max en `norm.npz` para Adroit Pen |
| Idiomas soportados | no disponible (no aplica: politica de control) |
| Licencia | other (no se detalla la licencia concreta) |
| Formato de pesos | PyTorch (`ema_actor.pt`), configuracion YAML y metadatos JSON |

## Arquitectura y entrenamiento
El modelo se compone de 19 politicas entrenadas con la codebase `rfm_rl`, usando la clase `GenerativeActor` con backend de flow. Se trata de behaviour cloning con regresion por flow matching sobre demostraciones: el actor aprende una distribucion de acciones condicionada por observaciones, y la politica final se extrae del estado EMA (`ema_actor.pt`). No hay datos de parametros, dimensiones de red ni embeddings publicados en la model card; los detalles completos estan en el fichero `RSS_EXPERIMENTS.md` del repositorio `rfm_rl`, no incluido en esta ficha.

El entrenamiento se organiza por tarea y nivel de tasa de exito (`sr<level>`). Las tasas se miden con semillas de evaluacion frescas, no usadas para seleccionar checkpoint (`n` entre 200 y 500 episodios; ±7 puntos con n=200 y ±4,5 con n=500 a 2 sigma). Los niveles bajos corresponden a checkpoints mas tempranos del mismo entrenamiento (mismas demostraciones, manteniendo el scheduler completo de learning rate), salvo en Adroit Pen por encima del 75 %, que usa demos expertas. La model card impone una regla para RL: el fine-tuning desde una base debe usar exactamente el mismo conjunto de demostraciones que la base (mismas demos y mismo numero), salvo experimento explícito en contrario.

## Capacidades
- Control de simulacion robotica en cinco dominios: stacking de dos cubos (MimicGen Stack D0 y D1, este ultimo con inicializacion amplia), ensamblado de tres piezas (ThreePieceAssembly D0), Tool Hang (robosuite), FurnitureBench one_leg (simulacion, baja aleatoriedad), y manipulacion diestra en Adroit Pen y Adroit Hammer.
- Behaviour cloning con flow matching, no politicas deterministas de una sola accion: permite muestrear acciones de forma estocastica.
- Stratificacion por tasa de exito: niveles `sr10`, `sr25`, `sr50`, `sr75`, `sr90` y `srmax` (mejor checkpoint confirmado cuando no se alcanza el objetivo).
- Evaluaciones publicadas por tarea y nivel con semillas frescas, incluyendo `eval_summary.json` con la tasa agregada.
- Metadatos de despliegue (`deploy_metadata.json`) con claves y formas de observaciones y acciones.
- No dispone de generacion de texto, tool calling, agentes multilingues, vision, audio ni modo de razonamiento; no aplica.

## Casos de uso
- Investigacion de fine-tuning con RL desde distintas cuasi-orbitas de habilidad: se carga `stack_d0/sr10/ema_actor.pt` o `sr75` y se mide ganancia de RL en funcion del nivel inicial, manteniendo el mismo conjunto de demos.
- Reproduccion de experimentos de behaviour cloning con flow matching: las configs `config.yaml` y overrides permiten reconstruir la receta de entrenamiento en el codebase `rfm_rl`.
- Estudio de robustez y aceptacion de politicas de bajo rendimiento: los niveles `sr10` y `sr25` sirven como baseline debil para curvas de aprendizaje de RL.
- Simulacion de ensamblaje industrial en robosuite y FurnitureBench: politicas `sr50`/`sr75` ofrecen tasas de 49,5-76 % sin reentrenar, utiles para validar pipelines de simulacion end-to-end.
- Benchmark de algoritmos de RL en manipulacion diestra: Adroit Pen y Hammer con n=500 dan ±4,5 puntos a 2 sigma, se pueden medir diferencias pequenas entre metodos.
- Generacion de demos y evaluacion de generalizacion en MimicGen Stack D1 (inicializacion amplia) con `sr50` (55,0 %), como test de generalizacion espacial.
- Integracion como actor inicial en entornos de investigacion: los ficheros `deploy_metadata.json` permiten escribir wrappers que mapean observaciones del entorno a las claves esperadas por el actor.

## Benchmarks y rendimiento
Las tasas de exito estan confirmadas sobre semillas frescas y n indicado por nivel:

| Tarea | 10 % | 25 % | 50 % | 75 % | 90 % |
|---|---|---|---|---|---|
| MimicGen Stack D0 (2 cubos) | 13,0 % (n=200) | 22,5 % (n=200) | 47,0 % (n=500) | 72,0 % (n=200) | 89,0 % (n=200) |
| MimicGen Stack D1 (2 cubos, init amplia) | — | — | 55,0 % (n=200) | — | — |
| MimicGen ThreePieceAssembly D0 | 11,0 % (n=200) | 26,0 % (n=200) | 49,0 % (n=200) | 66,0 % (n=200) | — |
| robosuite Tool Hang | 11,5 % (n=200) | 25,0 % (n=200) | 49,5 % (n=200) | 73,5 % (n=200) | no alcanzado (mejor confirmado: `sr75`) |
| FurnitureBench one_leg (sim, baja aleatoriedad) | 12,5 % (n=200) | 25,0 % (n=200) | 50,0 % (n=200) | no alcanzado; mejor 56,0 % (n=200, `srmax`) | no alcanzado |
| Adroit Pen | 10,0 % (n=500) | 26,2 % (n=500) | 51,8 % (n=500) | 75,6 % (n=500) | no alcanzado; mejor 83,6 % (n=500, `srmax`) |
| Adroit Hammer | 6,6 % (n=500) | 26,6 % (n=500) | 50,0 % (n=500) | 76,8 % (n=500) | no disponible |

La model card no publica comparaciones con otras politicas externas ni curvas de aprendizaje de RL; los datos anteriores son las tasas que definen cada nivel.

## Requisitos de hardware
- VRAM de inferencia: no disponible en la informacion proporcionada; los actores se distribuyen como `ema_actor.pt` por politica, y el conjunto completo ocupa ~1,6 GB segun la model card.
- GPU recomendadas: no disponibles. Al ser politicas de simulacion (robosuite, MimicGen, FurnitureBench, Adroit), la carga es mayor para el simulador fisico que para la red.
- Cabe en GPU consumer: presumiblemente si, dado el tamano de los ficheros (~1,6 GB para 19 politicas), aunque no se detallan requisitos concretos.
- Opciones de despliegue: inferencia PyTorch desde el codebase `rfm_rl` (`GenerativeActor`); descarga via `huggingface_hub` (`hf download` o `snapshot_download` con `allow_patterns`).
- Latencia y throughput: no disponibles.
- Nota practica: el repositorio completo pesa 7,2 GB, pero la descarga parcial por tarea (por ejemplo, `--include "tool_hang/*"`) reduce sustancialmente el uso de disco.

## Comparativa con modelos similares
No se dispone de comparativas publicadas con otras politicas en la informacion proporcionada; en la busqueda web no aparecen referencias academicas asociadas. Como referencia cualitativa, los baselines tipicos en estos entornos son politicas de behaviour cloning deterministas (MimicGen, robosuite) y actores de RL entrenados desde cero, pero no se han publicado resultados comparativos en esta ficha.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| boost-bc-flow-policies | no disponible | no aplica | tasas de exito del 6,6 % al 89 % segun tarea y nivel | other | Hugging Face, publico |
| Actores de MimicGen (referencia) | no disponible | no aplica | no disponible | no disponible | no disponible |
| Politicas de Adroit en benchmarks | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- Licencia `other`: no se especifican condiciones de uso comercial; hay que consultar el fichero de licencia del repositorio antes de produccion.
- Politica de evaluacion: las tasas tienen incertidumbre estadistica (±7 puntos con n=200 y ±4,5 con n=500 a 2 sigma); las diferencias por debajo de ese margen no son significativas.
- Uso previsto como base para RL: la model card exige usar el mismo conjunto de demos que la base salvo justificacion explicita; ignorarlo invalida la comparativa.
- Cobertura incompleta: no hay checkpoint `sr90` para Tool Hang, one_leg, Pen, Hammer ni ThreePieceAssembly; en su lugar existe `srmax` o no hay nivel.
- Adroit Pen 75 %+ proviene de demostraciones expertas, lo que puede sesgar comparaciones con niveles inferiores entrenados con demos distintas.
- Dependencia del simulador: los resultados solo son validos en los entornos simulados y configuraciones indicadas; no hay evidencia de transferencia a robot real.
- Sin informacion de sesgos, alucinacion o comportamiento fuera de distribucion; no aplica el marco de LLM.
- El repositorio ocupa 7,2 GB mientras la model card declara ~1,6 GB para las politicas: revisar el perfil de descarga antes de clonar en espacio limitado.
- `rfm_rl` y `RSS_EXPERIMENTS.md` no se enlazan en la informacion proporcionada: faltan enlaces directos al codigo y al informe experimental.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/boost-tri-uw/boost-bc-flow-policies
- Checkpoint de ejemplo (Stack D0, sr10): https://huggingface.co/boost-tri-uw/boost-bc-flow-policies/resolve/main/stack_d0/sr10/ema_actor.pt
- Codebase `rfm_rl` y `RSS_EXPERIMENTS.md`: no disponible (citados en la model card sin enlace)
- Paper asociado: no disponible
- Busqueda web: resultados no relacionados con el modelo (webs de empresas homonimas y Boost C++); no se han encontrado enlaces relevantes.
