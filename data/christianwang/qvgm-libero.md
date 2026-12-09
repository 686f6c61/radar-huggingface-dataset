# ChristianWang/qvgm-libero

## Resumen

Q-VGM LIBERO Base Assets es un conjunto de artefactos preentrenados publicado por ChristianWang para reproducir Q-VGM (Q-Guided Value-Gradient Matching), un metodo de reinforcement learning aplicado a manipulacion robotica sobre los cuatro benchmarks de LIBERO (`libero_spatial`, `libero_object`, `libero_goal`, `libero_10`). No es un modelo de lenguaje al uso, sino un paquete de pesos y estadisticas que sirve como punto de partida para entrenamiento y evaluacion en robotica con modelos vision-language-action (VLA).

El paquete incluye un checkpoint base de SFT few-shot del modelo pi0.5 (`pi05_libero_sft1500`), entrenado con 5 demostraciones por tarea sobre 40 tareas de LIBERO hasta el paso 1500, junto con sus estadisticas de normalizacion. Ademas incorpora un codificador visual congelado (RLT, RL Token) que comprime los tokens visuales de PaliGemma en un vector de estado de 512 dimensiones, y cuatro criticos Q offline Cal-IQL preentrenados en espacio de acciones normalizado, uno por suite de LIBERO.

El interes del lanzamiento radica en que permite reproducir el pipeline completo de Q-VGM sin tener que reentrenar desde cero ni el modelo base ni los criticos, lo que reduce de forma significativa el coste computacional de experimentar con value-gradient matching sobre tareas de manipulacion. El repositorio ocupa 12,8 GB y se distribuye bajo licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA pi0.5 (base SFT) + codificador visual RLT sobre PaliGemma + criticos Q Cal-IQL |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo orientado a robotica, no a texto) |
| Licencia | MIT |
| Formato de pesos | checkpoint pi0.5 (pesos + estadisticas de normalizacion), `.npz` para el encoder RLT, `.pt` para los criticos Q |

## Arquitectura y entrenamiento

El componente principal es un checkpoint de SFT few-shot del modelo pi0.5, entrenado hasta el paso 1500 con 5 demostraciones por tarea sobre las 40 tareas de LIBERO. El paquete incluye unicamente pesos y estadisticas de normalizacion, sin el codigo de entrenamiento. Sobre esta base, Q-VGM emplea un codificador visual congelado (RLT) que transforma los tokens visuales de PaliGemma en un vector de estado de 512 dimensiones, reduciendo la dimensionalidad de la representacion para el aprendizaje de valor.

Los criticos Q son modelos Cal-IQL offline preentrenados en espacio de acciones normalizado, uno por cada suite de LIBERO. Este diseno permite usar Q-VGM como metodo de RL guiado por gradiente de valor sobre las representaciones comprimidas. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Control de manipulacion robotica en los cuatro benchmarks de LIBERO (spatial, object, goal, libero_10).
- Aprendizaje por refuerzo offline y online guiado por valor (Q-Guided Value-Gradient Matching).
- Representacion visual comprimida de 512 dimensiones a partir de tokens de PaliGemma.
- Evaluacion de politicas con criticos Q preentrenados por suite.
- Reproduccion de experimentos few-shot con 5 demostraciones por tarea.
- No se documentan capacidades de generacion de texto, codigo, matematicas, vision general, tool calling ni agentes multi-paso.

## Casos de uso

- Reproduccion de resultados de Q-VGM: cargar el checkpoint `pi05_libero_sft1500` y los criticos de cada suite para replicar las curvas de aprendizaje publicadas sin reentrenar la base.
- Investigacion en RL offline para robotica: utilizar los criticos Cal-IQL como inicializacion para experimentos de value-gradient matching con menor coste de entrenamiento.
- Evaluacion few-shot de politicas VLA: comparar el rendimiento de pi0.5 con 5 demos por tarea frente a otras inicializaciones sobre las mismas 40 tareas.
- Desarrollo de metodos de compresion visual: emplear el encoder RLT congelado como modulo de reduccion de dimensionalidad en pipelines propios.
- Benchmarking de algoritmos de RL: usar los cuatro conjuntos de criticos como linea base estandarizada para comparar nuevos metodos en LIBERO.
- Transferencia a tareas de manipulacion propias: partir del checkpoint SFT y afinar con demostraciones adicionales en entornos que compartan la interfaz de observacion de LIBERO.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 12,8 GB, por lo que se requiere al menos esa capacidad de almacenamiento y una GPU con memoria suficiente para cargar el checkpoint pi0.5 y el encoder RLT.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Cabe en GPU consumer: no disponible; depende del tamano efectivo del checkpoint pi0.5, que no se detalla.
- Opciones de despliegue: no disponible; el paquete se distribuye como pesos y estadisticas para uso en pipelines de entrenamiento e investigacion, no como servidor de inferencia.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria ni datos de rendimiento que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- El paquete no incluye codigo de entrenamiento ni scripts de evaluacion, solo pesos, estadisticas y criticos.
- El checkpoint SFT se entreno con solo 5 demostraciones por tarea y 1500 pasos, por lo que su rendimiento esta acotado al regimen few-shot.
- Los criticos Q estan especializados por suite de LIBERO y no se garantiza su transferencia a otros entornos.
- No se documentan sesgos, riesgos de alucinacion ni limitaciones de idioma porque el modelo no es de lenguaje.
- La licencia MIT permite uso comercial, pero el autor no ofrece garantias sobre el rendimiento en produccion.
- El repositorio no incluye informacion sobre la procedencia exacta de los datos de entrenamiento ni sobre posibles restricciones de las demostraciones originales de LIBERO.

## Enlaces

- Hugging Face: https://huggingface.co/ChristianWang/qvgm-libero
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
