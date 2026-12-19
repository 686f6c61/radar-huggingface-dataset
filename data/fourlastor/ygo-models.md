# fourlastor/ygo-models

## Resumen

`fourlastor/ygo-models` es una coleccion de redes neuronales entrenadas por refuerzo para jugar duelos de Yu-Gi-Oh!, publicada por el desarrollador fourlastor bajo licencia Apache 2.0. No es un modelo de lenguaje: es un conjunto de politicas de juego (checkpoints de PyTorch) que reciben una representacion del estado de un duelo y producen una decision de accion. El repositorio ocupa 21,9 GB y agrupa dos generaciones de redes, desde campeones especificos de un mazo de 7M de pesos hasta una red estudiante de 37M que juega los 512 mazos del pool de la generacion 2.

El proyecto resuelve un problema concreto de investigacion en IA para juegos: entrenar agentes capaces de jugar un juego de cartas de informacion imperfecta y espacio de acciones enorme, con mazos muy heterogeneos, sin un motor de busqueda tipo MCTS. La relevancia actual reside en su metodologia reproducible (imitacion de pilotos scriptados seguida de PPO con self-play y destilacion de campeones en estudiantes) y en que publica los artefactos de entrenamiento, los mazos en formato `.ydk` y los ficheros `run.json` con los hiperparametros de cada ejecucion.

La informacion disponible no describe una arquitectura de transformer ni un modelo de lenguaje: el autor indica que la representacion de entrada esta definida por el repositorio `ygo-model-input` y que las redes se cargan con `ygo-training`. Los detalles de capas, atencion o contexto no se especifican en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de politica para aprendizaje por refuerzo (detalles de capas no disponibles; la entrada la define `ygo-model-input`) |
| Parametros totales | 7M, 16M y 37M segun la variante (p. ej. `512-37m` tiene 37M) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (no aplica: no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible; los pesos se distribuyen en `.pt` (PyTorch) y se pueden exportar a safetensors |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache 2.0 (redes y codigo de `ygo-training`); el motor de duelo y los scripts de cartas son AGPL-3.0 y no forman parte de los ficheros |
| Formato de pesos | PyTorch checkpoint (`.pt`, formato 15 de `ygo-training`) y exportacion a safetensors |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna (capas, funciones de activacion, mecanismo de atencion). Lo que si describe es el proceso de entrenamiento, organizado en generaciones. En la generacion 1 se entrena un campeon por cada uno de los 71 mazos de `ygo-policies`, cada uno con un piloto scriptado: 240 actualizaciones de imitacion del piloto seguidas de 720 actualizaciones de PPO, con 520 duelos por actualizacion, la mitad contra si mismo y la mitad contra los pilotos de trece mazos. Cada campeon tiene 7M de pesos y se entrena desde cero para su mazo.

Los estudiantes de la generacion 1 son redes que juegan todos los mazos: `seventy-one-champions` imita los duelos registrados de los campeones durante 11.360 actualizaciones y luego juega 21.900 actualizaciones de PPO contra si mismo (aproximadamente un cuarto de los duelos en espejo). `batch-seven` continua el entrenamiento de `seventy-one-champions` con PPO a medida que se incorporan mazos de los videojuegos de la epoca, en siete lotes y con destilacion para retener lo aprendido.

La generacion 2 amplia el pool a 512 mazos. Cada campeon parte de `batch-seven` y se entrena con PPO durante 960 actualizaciones de 520 duelos, todos contra si mismo, con el mazo del campeon en un asiento y un mazo del pool en el otro, muestreado para que cada cluster de mazos parecidos aparezca con la misma frecuencia. Desde la quinta ronda de campeones, `batch-seven` juega el otro asiento a su primera eleccion y solo aprende el asiento del campeon (`self_play_held` en `run.json`). El fichero publicado es la media de los ultimos seis checkpoints, separados por 60 actualizaciones. Los estudiantes destilan los campeones en una sola red por mazo: en cada decision de un mazo con campeon, el estudiante aprende las probabilidades del campeon sobre las respuestas, en duelos propios o en registros de los duelos de los campeones. Cada estudiante parte de `batch-seven` ensanchado a su tamano y aprende durante 4.096 actualizaciones (8.192 para `512-37m`). El nombre indica numero de campeones y tamano: 7M (identidad de carta de 96 dimensiones, decision de 192), 16M (192 y 384) y 37M (384 y 768).

## Capacidades

- Juego de duelos de Yu-Gi-Oh! mediante politica de decision sobre el estado del duelo.
- Campeones especializados por mazo: un checkpoint por mazo del pool (71 en la generacion 1, 512 en la generacion 2).
- Redes estudiantes que juegan todos los mazos del pool con una sola red.
- Aprendizaje por refuerzo con PPO y self-play, con modo de asiento congelado (`self_play_held`).
- Destilacion de campeones a estudiantes mediante supervision de las probabilidades del campeon.
- Exportacion de checkpoints a safetensors para inferencia sin PyTorch.
- No dispone de generacion de texto, tool calling, capacidades de agente, vision, audio ni multilingue: no es un modelo de lenguaje.

## Casos de uso

- Entrenamiento de agentes de juego: usar los campeones publicados como punto de partida o como referencia para entrenar nuevas politicas con `ygo-training` sobre mazos adicionales.
- Evaluacion de algoritmos de RL: comparar un nuevo algoritmo de PPO o de self-play contra `512-37m` como linea base en un entorno de informacion imperfecta con 512 mazos.
- Investigacion en destilacion de politicas: reproducir el esquema campeon-por-mazo a estudiante-unico y medir la retencion de rendimiento (el autor reporta 0.875 de la ganancia de cada campeon sobre `batch-seven`).
- Simulacion de duelos para analisis de mazos: enfrentar campeones de distintos mazos para estimar ventajas de matchup y frecuencia de uso de cartas.
- Inferencia ligera en produccion: exportar un checkpoint a safetensors y ejecutarlo en un asiento sin PyTorch, por ejemplo en un servidor de duelos o en un bot de pruebas.
- Generacion de datos de entrenamiento: usar los duelos registrados de los campeones como dataset de imitacion para nuevos estudiantes.
- Benchmarking de motores de duelo: emplear las redes como carga de trabajo reproducible para medir latencia y throughput de un motor compatible con YGOPro/EDOPro.

## Benchmarks y rendimiento

La model card solo reporta una metrica agregada: `512-37m`, ensenada por los 512 campeones, conserva 0.875 de lo que cada campeon de mazo gana sobre `batch-seven` cuando se enfrenta a `batch-seven` a su primera eleccion, sobre los mazos del pool. No se publican resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) porque no aplican a este tipo de modelo.

| Metrica | Valor |
|---|---|
| Retencion de `512-37m` frente a campeones por mazo (vs `batch-seven` a primera eleccion) | 0.875 de la ganancia de cada campeon |
| Actualizaciones PPO por campeon (gen 2) | 960 de 520 duelos |
| Actualizaciones de destilacion de estudiantes | 4.096 (8.192 para `512-37m`) |
| Mazos en el pool (gen 2) | 512 |
| Mazos en el pool (gen 1) | 71 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Por tamano de pesos, las variantes de 7M, 16M y 37M ocupan del orden de decenas de megabytes en punto flotante de 32 bits, por lo que caben en cualquier GPU consumer.
- GPU recomendadas: no se especifican. El cuello de botella previsible es el motor de duelo (AGPL-3.0, no incluido), no la red.
- Cabe en GPU consumer: si, en cualquiera con soporte de PyTorch o de safetensors.
- Opciones de despliegue: `ygo_training.checkpoints.load_inference_model(path)` para cargar el `.pt`; `tools/export_checkpoint.py` para exportar a safetensors y ejecutar sin PyTorch. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.
- Nota de almacenamiento: el repositorio completo ocupa 21,9 GB, pero cada checkpoint individual es pequeno comparado con el total.

## Comparativa con modelos similares

No se han publicado comparativas con otros modelos en la informacion disponible. Como referencia estructural, los campeones por mazo (7M) y los estudiantes (7M, 16M, 37M) son variantes del mismo proyecto, no alternativas externas.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Campeon por mazo (gen 1) | 7M | no aplica | Entrenado solo para su mazo | Apache 2.0 | Publicado en el repo |
| `seventy-one-champions` | 7M | no aplica | Juega los 71 mazos de gen 1 | Apache 2.0 | Publicado en el repo |
| `batch-seven` | 7M | no aplica | Base de gen 2; linea base de evaluacion | Apache 2.0 | Publicado en el repo |
| `512-37m` | 37M | no aplica | Retiene 0.875 de la ganancia de los campeones | Apache 2.0 | Publicado en el repo |

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no soporta tool calling ni razonamiento en lenguaje natural. Cualquier uso fuera del juego de Yu-Gi-Oh! no esta soportado.
- Los `.pt` son pickles de PyTorch: solo deben cargarse ficheros de fuentes de confianza.
- La licencia Apache 2.0 cubre las redes y el codigo de `ygo-training`, pero el motor de duelo y los scripts de cartas con los que se entrenaron estan bajo AGPL-3.0 y no se distribuyen en el repositorio; su uso en produccion requiere cumplir esa licencia por separado.
- Yu-Gi-Oh! y los nombres de sus cartas son marcas de Konami; el proyecto no esta afiliado ni respaldado por Konami y no incluye arte del juego.
- La model card no detalla la arquitectura interna ni los datos de entrenamiento mas alla de los mazos y los hiperparametros de RL; la reproducibilidad depende de los repositorios externos `ygo-training`, `ygo-model-input` y `ygo-policies`.
- El rendimiento reportado (0.875 de retencion) es una metrica interna frente a `batch-seven`, no una comparacion con agentes externos ni con jugadores humanos.
- El pool de mazos de la generacion 2 esta en construccion ("added as they are made"), por lo que el conjunto de campeones puede cambiar con el tiempo.
- Riesgo de alucinacion y sesgos: no aplican en el sentido habitual de un LLM; el riesgo equivalente es que la politica explote sesgos del piloto scriptado o del pool de mazos usado en el entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fourlastor/ygo-models
- Repositorio de entrenamiento: https://github.com/fourlastor/ygo-training
- Repositorio de representacion de entrada: https://github.com/fourlastor/ygo-model-input
- Repositorio de politicas y mazos: https://github.com/fourlastor/ygo-policies
