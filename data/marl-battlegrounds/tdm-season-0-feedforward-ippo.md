# MARL-BattleGrounds/tdm-season-0-feedforward-ippo

## Resumen

`tdm-season-0-feedforward-ippo` es el modelo entrenado con Feedforward IPPO (Independent Proximal Policy Optimization) que compitió en la temporada 0 del entorno de competición MARL-BattleGrounds (MARL-BGs), un benchmark de aprendizaje por refuerzo multiagente implementado en JAX. Lo publica el colectivo MARL-BattleGrounds y resuelve el problema de control descentralizado en partidas de Team Deathmatch de 5 contra 5, con cinco clases especialistas (Mage, Warrior, Hunter, Rogue y Priest). Cada agente decide su acción de forma independiente, sin intercambio de mensajes con sus compañeros de equipo.

El repositorio no contiene un único modelo, sino 642 ficheros portables correspondientes a cada guardado del entrenamiento, desde el paso 0 hasta el paso 250.675.200. El guardado utilizado en la temporada 0 corresponde al paso 219.103.232. Cada fichero encapsula la función de decisión de un agente exportada con `jax.export`, junto con sus pesos, y puede ejecutarse bajo `jit` y `vmap` sin el código de entrenamiento.

Su relevancia es doble: por un lado, sirve como referencia reproducible de un método base (feedforward IPPO) dentro de un benchmark competitivo con una tabla de clasificación pública; por otro, demuestra la posibilidad de exportar políticas de RL multiagente como programas portables y verificables, algo poco habitual en la literatura. El modelo obtuvo la posición 5 de 9 en la tabla de la temporada 0. El repositorio ocupa aproximadamente 2,3 GB y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política feedforward (red neuronal densa) entrenada con IPPO; función de decisión exportada con `jax.export` |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; no hay ventana de contexto) |
| Tipos de cuantizacion | no disponible (los ficheros no se distribuyen en formatos cuantizados) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje natural) |
| Licencia | Apache 2.0 |
| Formato de pesos | ficheros `.zip` portables con la función de decisión y los pesos exportados mediante `jax.export` |
| Metodo | Feedforward IPPO (`ff_ippo`) |
| Ejecucion | Descentralizada (cada agente decide por separado) |
| Mensajes entre companeros | Ninguno |
| Semilla de entrenamiento | 20261001 |
| Numero de guardados | 642 (paso 0 a 250.675.200) |
| Guardado de la temporada 0 | Paso 219.103.232 (`models/step-219_103_232.zip`) |
| Tamano del repositorio | ~2,3 GB |
| Libreria | `marl-battlegrounds` |
| Pipeline | `reinforcement-learning` |

## Arquitectura y entrenamiento

El modelo emplea una política feedforward, es decir, una red neuronal densa sin componente recurrente, entrenada mediante IPPO (Independent PPO) en el entorno MARL-BattleGrounds. En IPPO cada agente aprende su propia política de forma independiente, lo que simplifica el diseño y reduce el coste computacional frente a métodos con crítico centralizado o mezcladores tipo QMIX. La ejecución es completamente descentralizada y no existe canal de comunicación entre agentes del mismo equipo, de modo que la coordinación emerge implícitamente del entrenamiento.

El código del learner procede de Mava (adaptado), incorporando ValueNorm del código oficial de MAPPO; el repositorio documenta en `method_sources.md` los commits exactos, licencias y modificaciones aplicadas. El entrenamiento se realizó con semilla 20261001 en dos ejecuciones consecutivas: la primera cubre del paso 0 al 40.108.032 y la segunda, que la continúa, del paso 40.108.032 al 250.675.200. Un paso equivale a una transición del entorno, es decir, un tick de juego. Los registros de ambas ejecuciones (configuraciones, curvas de aprendizaje, registros de actualización y partidas de validación) se incluyen en `training-records/`, pero el estado de entrenamiento (crítico, mezclador y estado del optimizador) no se ha publicado, por lo que no es posible reanudar la ejecución original, solo iniciar una nueva a partir de cualquiera de los guardados.

La validación se realizó contra un panel fijo de oponentes (`Recurrent MAPPO`, `tdm-alpha`, `tdm-beta` y `tdm-gamma`), con 128 partidas por comprobación en los mapas de validación 42, 43, 44 y 46. La verificación de la release comparó el guardado de la temporada 0 con la carpeta original en 1.080 partidas sobre los mapas de test 47 a 51, en una RTX 5090 y en modo GPU normal con las mismas semillas, con coincidencia total. Los ficheros son compatibles con versiones de JAX hasta 6 meses posteriores a la que los generó.

## Capacidades

- Control de agentes en entornos multijugador de Team Deathmatch 5v5 con cinco clases especialistas (Mage, Warrior, Hunter, Rogue y Priest).
- Toma de decisiones descentralizada por agente, sin dependencia de mensajes entre compañeros.
- Ejecución bajo `jit` y `vmap` en JAX, lo que permite vectorizar partidas completas.
- Carga mediante la librería `marl-battlegrounds` con selección de guardado por alias (`@final`, `@100M`) o por número de paso exacto (`@99_942_400`).
- Uso como oponente, compañero de equipo, sistema a evaluar o cliente en `BattleClient`.
- Punto de partida para nuevo entrenamiento mediante `training.TrainConfig` con `initial_actor`, partiendo de los pesos del actor y reiniciando el resto del learner.
- Reproducibilidad determinista en CPU o en GPU en modo determinista, con la misma versión de MARL-BGs, las mismas entradas y los mismos ajustes.
- No dispone de capacidades de generación de texto, razonamiento simbólico, visión, audio ni tool calling.

## Casos de uso

- Evaluación estandarizada de algoritmos MARL: el modelo sirve como línea base feedforward frente a la que medir métodos recurrentes, con crítico centralizado o con comunicación entre agentes, usando el pipeline de `marl_bgs.evaluate` sobre los mapas del benchmark.
- Generación de oponentes para entrenamiento: cualquier guardado del repositorio puede emplearse como adversario en una escalera de dificultad creciente (`@100M`, `@final`, etc.), como describe la guía de modelos publicados.
- Estudio de la emergencia de coordinación sin comunicación: al no existir mensajes entre compañeros, este modelo permite analizar hasta qué punto IPPO desarrolla roles y conductas cooperativas implícitas en un equipo de cinco agentes.
- Investigación de la relación entre presupuesto de entrenamiento y rendimiento: los 642 guardados, con sus métricas de validación en `steps.csv` (margen de puntos, bajas y muertes por partida), permiten trazar curvas de rendimiento frente a pasos de entorno.
- Replicación y auditoría de resultados: los ficheros incluyen los pesos exactos y el programa de decisión, con verificación de coincidencia en 1.080 partidas, lo que facilita reproducir la clasificación de la temporada 0.
- Desarrollo de herramientas de exportación de políticas: el formato basado en `jax.export` sirve como ejemplo para portar políticas de RL a entornos de producción sin arrastrar el código de entrenamiento.
- Inicialización de nuevos experimentos: mediante `initial_actor` se puede arrancar un entrenamiento nuevo desde cualquier guardado, útil para estudiar fine-tuning, cambios de mapa o variantes del método.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible en el sentido habitual (MMLU, HumanEval, GSM8K y similares, que no aplican a un modelo de RL). El único dato de rendimiento disponible es la clasificación competitiva:

| Metrica | Valor |
|---|---|
| Posicion en la tabla de la temporada 0 | 5 de 9 |
| Guardado evaluado | Paso 219.103.232 |
| Verificacion de release | Coincidencia total en 1.080 partidas (mapas 47-51, oponentes TDM-Alpha, TDM-Beta y TDM-Gamma) |
| Oponentes de validacion | Recurrent MAPPO, tdm-alpha, tdm-beta, tdm-gamma |
| Partidas por comprobacion de validacion | 128 en mapas 42, 43, 44 y 46 |

Las metricas de validación por guardado (`validation_point_margin`, `validation_kills`, `validation_deaths`) se recogen en `steps.csv` y en `training-records/*/validation_results.json`, pero sus valores concretos no aparecen en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamaño exacto de los pesos no se detalla; el repositorio completo ocupa ~2,3 GB, pero incluye 642 guardados, los registros de entrenamiento y `steps.csv`, por lo que el peso de un guardado individual es muy inferior.
- GPU recomendadas: la verificación de la release se ejecutó en una RTX 5090 en modo GPU normal; el marco está implementado en JAX, por lo que es compatible con GPUs NVIDIA con soporte CUDA/XLA. No se especifican modelos concretos como A100 o H100.
- Ejecución en CPU: soportada. El modelo se puede ejecutar en CPU en modo determinista, con reproducción exacta de partidas para la misma versión de MARL-BGs, entradas y ajustes.
- Opciones de despliegue: la librería `marl-battlegrounds` (instalación con `pip install "marl-battlegrounds[training]>=1.1.0"` si se requiere entrenamiento), con carga de guardados por nombre y ejecución bajo `jit` y `vmap`. No se indican soportes para vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este tipo de modelo.
- Latencia y throughput: no disponibles. El README no publica tiempos de inferencia ni partidas por segundo.

## Comparativa con modelos similares

| Modelo | Metodo | Ejecucion | Mensajes entre companeros | Guardado de referencia | Licencia | Clasificacion temporada 0 |
|---|---|---|---|---|---|---|
| `tdm-season-0-feedforward-ippo` (este) | Feedforward IPPO | Descentralizada | Ninguno | Paso 219.103.232 | Apache 2.0 | Puesto 5 de 9 |
| `recurrent-mappo-combat-support-pooled-step-250675200` | Recurrent MAPPO | no disponible | no disponible | Paso 250.675.200 | no disponible | Actua como oponente de validacion |
| Otras entradas de la tabla de la temporada 0 | no disponible | no disponible | no disponible | no disponible | no disponible | Los 8 oponentes restantes |

El único comparable identificado con nombre en la información proporcionada es el modelo de Recurrent MAPPO del conjunto de datos de resultados, empleado como oponente de validación. El resto de entrantes de la tabla de la temporada 0 no se detallan.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos en la información proporcionada; al tratarse de un modelo de RL sobre un entorno de juego sintético, las distribuciones del entorno determinan su comportamiento.
- Riesgo de alucinación: no aplica en el sentido habitual, pero la generalización fuera de los mapas y oponentes vistos durante el entrenamiento no está garantizada; la validación se restringe a los mapas 42, 43, 44 y 46.
- Limitaciones de contexto e idioma: no existen ventana de contexto ni capacidades lingüísticas; el modelo solo opera dentro del entorno MARL-BattleGrounds.
- Restricciones de licencia: Apache 2.0, que permite uso comercial y modificación con las obligaciones de atribución habituales. El código del learner se adapta de Mava y del código oficial de MAPPO, con sus propias licencias documentadas en `method_sources.md`, que conviene revisar antes de redistribuir.
- Reanudación imposible: no se publica el estado de entrenamiento (crítico, mezclador y optimizador), por lo que una ejecución original no puede continuarse; solo es posible iniciar una nueva desde un guardado.
- Acoplamiento de versión: la reproducción exacta de partidas requiere la misma versión de MARL-BGs, las mismas entradas y los mismos ajustes; con una versión distinta de JAX el modelo juega igual pero las partidas no se reproducen de forma idéntica.
- Compatibilidad temporal: los ficheros solo se garantizan en versiones de JAX hasta 6 meses posteriores a la que los generó, según la promesa de `jax.export`.
- Compatibilidad de configuración: al iniciar un entrenamiento nuevo desde un guardado, el método y el `input_scale` deben coincidir con los de este modelo.
- Resultado competitivo moderado: el puesto 5 de 9 en la temporada 0 indica que el método feedforward queda en una posición intermedia dentro del benchmark.
- Confusión de nomenclatura: el repositorio contiene 642 guardados y el nombre del modelo apunta por defecto al que jugó la temporada 0; es necesario usar los alias o el número de paso para seleccionar otro.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/MARL-BattleGrounds/tdm-season-0-feedforward-ippo
- Codigo del benchmark MARL-BattleGrounds: https://github.com/Ulixes-8/MARL-BattleGrounds
- Sitio del benchmark y reglas de la tabla de clasificacion: https://marl-battlegrounds.com/#leaderboard-rules~execution-and-teammate-messages
- Fuentes de los metodos empleados: https://github.com/Ulixes-8/MARL-BattleGrounds/blob/main/docs/method_sources.md
- Guia de modelos publicados: https://github.com/Ulixes-8/MARL-BattleGrounds/blob/main/docs/released_models.md
- Resultados de la temporada 0: https://huggingface.co/datasets/MARL-BattleGrounds/tdm-season-0-results/blob/main/season-0-ratings/RESULTS.md
- Mava (codigo del learner adaptado): https://github.com/instadeepai/Mava
- Codigo oficial de MAPPO (ValueNorm): https://github.com/marlbenchmark/on-policy
- Documentacion de `jax.export`: https://docs.jax.dev/en/latest/export/export.html#
