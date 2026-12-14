# jesbu1/boost-bc-flow-policies

## Resumen

`boost-bc-flow-policies` es una coleccion de 19 politicas de control robotico entrenadas mediante imitacion (behavior cloning) con un backend de flow matching, distribuidas como puntos de partida fijos para ajuste fino con aprendizaje por refuerzo (RL). El modelo lo publica el usuario `jesbu1` en Hugging Face y se entrena con el codebase `rfm_rl` (componente `GenerativeActor`), cuyos detalles experimentales se documentan en el archivo `RSS_EXPERIMENTS.md` de ese repositorio.

No se trata de un modelo de lenguaje, sino de un conjunto de actores para tareas de manipulacion robotica en simulacion: apilado de cubos (MimicGen Stack D0 y D1), ensamblaje de tres piezas (ThreePieceAssembly D0), colgado de herramientas (robosuite Tool Hang), montaje de una pata de mueble (FurnitureBench one_leg) y manejo de un boligrafo (Adroit Pen). Cada tarea se ofrece en varios niveles de exito calibrados (aproximadamente 10, 25, 50, 75 y 90 %), lo que permite estudiar como escala el RL desde bases de distinta calidad.

La relevancia es metodologica: proporciona checkpoints con tasas de exito medidas sobre semillas nuevas, con intervalos de confianza declarados, y una regla explicita sobre el conjunto de demos que debe usarse al hacer RL. El repositorio ocupa 6,2 GB, aunque la descarga completa de las 19 politicas se anuncia en unos 1,6 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Actor generativo con backend de flow matching (codebase `rfm_rl`, `GenerativeActor`) para behavior cloning |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (politica de control, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos en `ema_actor.pt`, sin variantes GGUF u otras) |
| Idiomas soportados | no disponible (no es un modelo linguistico) |
| Licencia | other |
| Formato de pesos | PyTorch (`ema_actor.pt`), mas `config.yaml`, `train_overrides.yaml`, `deploy_metadata.json`, `eval/*.json`, `eval_summary.json` y `norm.npz` (solo Pen) |

## Arquitectura y entrenamiento

Cada checkpoint es un actor de flow matching entrenado por behavior cloning sobre demostraciones. Las observaciones combinan imagen (agentview y wrist a 96x96) con propriocepcion de 9 dimensiones en las tareas MimicGen; el resto de tareas sigue el esquema definido en `deploy_metadata.json`, que declara las claves y formas de observacion y accion. El entrenamiento se realiza con el codebase `rfm_rl` y la configuracion resuelta completa se incluye en `config.yaml` de cada carpeta.

Los niveles mas debiles corresponden a checkpoints mas tempranos sobre las mismas demos; las ejecuciones cortas mantienen el calendario completo de learning rate. El conjunto de demos varia por tarea: en Stack_D0 son 1010 demostraciones (10 humanas de `source/stack.hdf5` mas 1000 generadas con MimicGen de `core/stack_d0.hdf5`, con las humanas primero, procedentes de `amandlek/mimicgen_datasets`). En Pen, los niveles de 75 % o mas usan demos de experto. Las tasas de exito se midieron sobre semillas nuevas no usadas para seleccionar el checkpoint, con n de episodios declarado y margen de ±7 puntos a n=200 y ±4,5 a n=500 (2 sigma).

## Capacidades

- Generacion de acciones de control robotico por flow matching a partir de observaciones visuales y propioceptivas.
- Behavior cloning multi-tarea: apilado de cubos, ensamblaje de tres piezas, colgado de herramientas, montaje de muebles y manejo de boligrafo.
- Niveles de competencia calibrados y verificados (10, 25, 50, 75, 90 %), utiles como bases de distinta calidad para RL.
- Integracion con entornos de simulacion estandar: MimicGen, robosuite y FurnitureBench, con Adroit Pen (`AdroitHandPenSparse-v1`).
- Metadatos de despliegue incluidos (`deploy_metadata.json`) para reconstruir el contrato de observacion y accion.
- Normalizacion min-max de estados y acciones en Pen mediante `norm.npz`.
- No dispone de tool calling, capacidades linguisticas, vision general ni modos de razonamiento: es una politica de control, no un modelo de proposito general.

## Casos de uso

- Investigacion en RL desde bases fijas: usar un checkpoint de nivel 10 o 25 % como punto de partida y medir cuanto mejora un algoritmo de RL con un presupuesto fijo, siguiendo la regla de reutilizar el mismo conjunto de demos del base.
- Estudios de currriculum y escalado: comparar el coste de llevar a exito un base debil frente a uno fuerte (por ejemplo, Stack_D0 sr10 con 13,0 % frente a sr90 con 89,0 %) y analizar la relacion entre calidad inicial y muestras necesarias.
- Reproducibilidad de experimentos: los `eval/*.json` y `eval_summary.json` permiten replicar las tasas de exito declaradas y verificar la seleccion de checkpoints sobre semillas nuevas.
- Benchmarking de algoritmos de RL offline y online en manipulacion: Tool Hang y ThreePieceAssembly D0 ofrecen tareas de horizonte largo con niveles intermedios bien caracterizados.
- Evaluacion de robustez ante variacion de inicializacion: Stack_D1 (inicializacion amplia) con un unico checkpoint al 55,0 % sirve para probar politicas bajo mayor aleatoriedad.
- Control fino de destreza: Adroit Pen con 500 episodios por nivel y margen de ±4,5 puntos permite comparaciones estadisticamente mas ajustadas que el resto de tareas.
- Montaje de muebles en simulacion: FurnitureBench one_leg con baja aleatoriedad, util para validar pipelines de imitacion antes de trasladarlos a entornos con mas ruido.

## Benchmarks y rendimiento

Tasas de exito confirmadas por tarea y nivel (n entre parentesis):

| Tarea | 10 % | 25 % | 50 % | 75 % | 90 % |
|---|---|---|---|---|---|
| MimicGen Stack_D0 (2 cubos) | 13,0 % (200) | 22,5 % (200) | 47,0 % (500) | 72,0 % (200) | 89,0 % (200) |
| MimicGen Stack_D1 (2 cubos, init amplia) | — | — | 55,0 % (200) | — | — |
| MimicGen ThreePieceAssembly_D0 | 11,0 % (200) | 26,0 % (200) | 49,0 % (200) | 66,0 % (200) | — |
| robosuite Tool Hang | 11,5 % (200) | 25,0 % (200) | 49,5 % (200) | 73,5 % (200) | no alcanzado (mejor confirmado: el de 75 %) |
| FurnitureBench one_leg (sim, baja aleatoriedad) | 12,5 % (200) | 25,0 % (200) | 50,0 % (200) | no alcanzado; mejor 56,0 % (200) | no alcanzado |
| Adroit Pen (AdroitHandPenSparse-v1) | 10,0 % (500) | 26,2 % (500) | 51,8 % (500) | 75,6 % (500) | no alcanzado; mejor 83,6 % (500) |

No se han publicado resultados de benchmarks comparativos con otros modelos en la informacion disponible; los datos anteriores son tasas de exito de las propias politicas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamano del repositorio (6,2 GB) corresponde a 19 checkpoints, no a un unico modelo; el tamano por checkpoint no se detalla.
- GPU recomendadas: no disponible. Al tratarse de politicas con entrada de imagen 96x96 y propriocepcion de 9 dimensiones, es plausible ejecutarlas en GPU de consumo, pero no se aporta dato concreto.
- Cabe en GPU de consumo: no confirmado en la informacion disponible.
- Opciones de despliegue: carga directa de `ema_actor.pt` como `state_dict` en PyTorch con el codebase `rfm_rl`; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de comparativas con otras politicas de flow matching o behavior cloning en la informacion proporcionada. Como referencia interna, el propio repositorio ofrece niveles graduados de la misma tarea, lo que permite comparar el efecto de la calidad inicial, pero no frente a modelos externos.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| boost-bc-flow-policies | no disponible | no aplica | 10-89 % segun tarea y nivel | other | Hugging Face, publico |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia "other": no se detallan los terminos, por lo que el uso comercial requiere revisar las condiciones reales antes de cualquier despliegue.
- Son politicas de simulacion: Stack, ThreePieceAssembly, Tool Hang, one_leg y Pen se evaluan en entornos simulados; no hay evidencia de transferencia a robot real.
- Las tasas de exito son las declaradas por el autor con margenes de ±7 puntos (n=200) y ±4,5 (n=500) a 2 sigma; diferencias menores entre niveles pueden no ser significativas.
- Algunos niveles objetivo no se alcanzaron (Tool Hang 90 %, one_leg 75 % y 90 %, Pen 90 %); en esos casos el mejor checkpoint confirmado es inferior al nivel nominal.
- Regla estricta para RL: el ajuste fino debe usar el mismo conjunto de demos con el mismo numero de demostraciones que el base, salvo experimento justificado; ignorarla invalida la comparacion.
- Los niveles debiles son checkpoints tempranos de las mismas demos, no politicas entrenadas con menos datos, lo que condiciona su interpretacion.
- No hay informacion sobre sesgos, alucinacion ni limitaciones idiomaticas porque el modelo no procesa lenguaje.
- El autor del repositorio en la model card (`boost-tri-uw`) difiere del indicado en los metadatos de Hugging Face (`jesbu1`); conviene verificar el origen antes de integrar.
- No se documentan requisitos de hardware ni latencias, lo que dificulta planificar el despliegue en produccion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/jesbu1/boost-bc-flow-policies
- Descarga directa de ejemplo (Stack_D0 sr10): https://huggingface.co/boost-tri-uw/boost-bc-flow-policies/resolve/main/stack_d0/sr10/ema_actor.pt
- Codebase `rfm_rl` (mencionado en la model card, sin URL): no disponible
- Paper o blog asociado: no disponible
- Demo: no disponible
