# chxing24/GOL

## Resumen

GOL es un conjunto de pesos preentrenados para el repositorio `Jirl-upenn/learning2sim2real`, desarrollado por el autor chxing24. Se trata de una hiperred que genera los pesos de una politica de control para un dominio nuevo a partir de una trayectoria corta: en tiempo de test se ejecuta la politica actual en el dominio no visto, se retroalimenta la trayectoria obtenida y la hiperred genera la siguiente politica. El modelo resuelve el problema de adaptacion sim-to-real y de generalizacion a cambios de dinamica en robotica, sin necesidad de reentrenar por dominio.

Tecnicamente, cada tarea se compone de dos etapas: un autoencoder que proyecta los pesos de la politica a un espacio latente y un hipernetwork implementado como diffusion transformer que opera en ese espacio latente. Los pesos publicados son los mejores de las semillas de entrenamiento de cada tarea y corresponden solo a los pesos EMA, por lo que permiten generar pero no reanudar el entrenamiento. El repositorio ocupa 3,9 GB y los checkpoints estan en formato orbax, escritos en TPUs de Google con JAX 0.6.2.

La relevancia actual reside en que aborda la adaptacion rapida de politicas de control en robotica mediante generacion de pesos condicionada por trayectorias, una alternativa a los metodos clasicos de meta-aprendizaje o de ajuste fino por dominio. Cubre tres tareas: un cuadrupedo ant en brax, un dron Crazyflie de carreras en MJX y un Go1 en MJX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hiperred con autoencoder de pesos y diffusion transformer en espacio latente; politicas de control tipo MLP |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; el prompt es una trayectoria de rollout) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de control robotico) |
| Licencia | BSD 2-Clause |
| Formato de pesos | directorios orbax (JAX) |

Especificaciones por tarea:

| Tarea | Carpeta | Simulador | Dominio | Arquitectura de politica |
|---|---|---|---|---|
| `ant_sac` | `ant` | brax | longitud de patas delanteras/traseras | 27 -> 32 -> 32 -> 8 |
| `crazyflie_racing_sac` | `racing` | MJX | perdida de empuje por rotor | 21 -> 64 -> 64 -> 4 |
| `go1_sac` | `go1` | MJX | longitud de pantorrilla delantera/trasera | 21 -> 64 -> 64 -> 12 |

## Arquitectura y entrenamiento

El sistema se estructura en dos etapas. La primera es un autoencoder que mapea los pesos de una politica de control a un espacio latente compacto. La segunda es una hiperred implementada como diffusion transformer que genera pesos en ese espacio latente condicionada por una trayectoria corta de rollout en el dominio objetivo. En inferencia el proceso es iterativo: se ejecuta la politica generada, se recoge la trayectoria resultante y se vuelve a condicionar la hiperred para producir la siguiente politica, hasta completar los pasos de prompting (los resultados publicados usan 10 pasos).

Las politicas base se entrenaron con SAC (Soft Actor-Critic) en los simuladores brax y MJX, y la hiperred se entrena sobre pares de pesos de politica y trayectorias. Los checkpoints publicados son los mejores de las semillas de entrenamiento de cada tarea. No se detalla en la informacion disponible el numero de tokens ni la composicion exacta del dataset de entrenamiento; los datasets de entrenamiento no se publican y no son necesarios para la inferencia, ya que el repositorio incluye en `assets/` las politicas iniciales, el normalizador de pesos, la tabla de dominios y los dominios de test.

## Capacidades

- Generacion de pesos de politica de control para un dominio nuevo a partir de una trayectoria corta, sin reentrenamiento.
- Adaptacion iterativa mediante prompting: rollouts sucesivos refinando la politica generada.
- Generalizacion a cambios de dinamica in-distribution y out-of-distribution (variaciones de longitud de patas en ant y go1, perdida de empuje por rotor en el dron).
- Soporte de tres tareas de robotica: locomotion cuadrupeda (ant), vuelo de dron de carreras (Crazyflie) y locomotion del cuadrupedo Go1.
- Integracion con simuladores brax y MJX.
- No dispone de capacidades de lenguaje, vision, audio, tool calling ni razonamiento multi-paso en el sentido de los LLM.

## Casos de uso

- Adaptacion sim-to-real de politicas de locomotion: dado un robot cuadrupedo con patas de longitud distinta a la del simulador de entrenamiento, la hiperred genera una politica adaptada a partir de unos pocos rollouts en el dominio real o en un simulador ajustado, evitando reentrenar con SAC desde cero.
- Control robusto de drones con fallo de rotor: en la tarea `racing` la hiperred compensa perdidas de empuje por rotor generando politicas de control especificas para cada configuracion de fallo, util en tolerancia a fallos de UAVs.
- Investigacion en meta-aprendizaje de pesos: el par autoencoder + diffusion transformer sirve como banco de pruebas para estudiar la generacion de parametros de redes condicionada por datos de comportamiento.
- Prototipado rapido en robotica con simuladores: al integrarse con brax y MJX, permite evaluar rapidamente politicas generadas sobre dominios parametrizados sin lanzar entrenamientos largos.
- Benchmark de generalizacion out-of-distribution: los dominios de test incluidos en `assets/` permiten medir la capacidad de adaptacion de nuevas variantes de hiperred frente a las publicadas.
- Docencia y reproduccion de resultados: el repositorio y los pesos permiten reproducir las cifras publicadas en simuladores de acceso libre con JAX en GPU o TPU.

## Benchmarks y rendimiento

Retorno medio sobre 256 dominios de test y 16 politicas iniciales, tras 10 pasos de prompting:

| Tarea | In-distribution | Out-of-distribution |
|---|---|---|
| ant | 5285.9 | 1927.8 |
| racing | 113.7 | 94.3 |
| go1 | 32.3 | 12.1 |

No se han publicado en la informacion disponible resultados de benchmarks estandar de robotica (por ejemplo, retornos de referencia de SAC sin adaptacion) que permitan una comparacion directa.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio completo ocupa 3,9 GB, por lo que el conjunto de checkpoints cabe holgadamente en GPUs de consumo, aunque el consumo en ejecucion depende del simulador (brax/MJX) y del numero de entornos paralelos.
- GPU recomendadas: no especificadas por el autor; al estar implementado en JAX, es compatible con GPUs NVIDIA y con TPUs. Los checkpoints se escribieron en TPUs de Google con jax 0.6.2.
- Cabe en GPU de consumo: previsiblemente si, dado el tamano reducido de las politicas (MLP de hasta 64 unidades por capa) y del repositorio, aunque no se aportan cifras de VRAM medidas.
- Opciones de despliegue: JAX con orbax para cargar los checkpoints, junto con el repositorio `learning2sim2real`; los simuladores brax y MJX para los rollouts. No se contemplan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye otros modelos de generacion de pesos de politica comparables ni datos que permitan una comparacion con alternativas de meta-aprendizaje o adaptacion de dominio en robotica.

## Limitaciones y advertencias

- Solo se publican los pesos EMA de la hiperred, por lo que el modelo puede generar pero no reanudar el entrenamiento.
- Los datasets de entrenamiento no se publican; la reproducibilidad del entrenamiento completo no esta garantizada.
- El modelo esta limitado a las tres tareas y arquitecturas de politica incluidas (ant, racing, go1); no es un modelo general de robotica.
- Los resultados out-of-distribution son notablemente inferiores a los in-distribution, especialmente en go1 (12.1 frente a 32.3), lo que indica degradacion en dominios alejados del entrenamiento.
- Depende del ecosistema JAX, orbax, brax y MJX; la integracion con otros frameworks requiere conversion no documentada.
- No es un modelo de lenguaje ni soporta texto, vision ni audio; no debe evaluarse con criterios de LLM.
- Licencia BSD 2-Clause: permite uso comercial y modificacion con atribucion y sin garantias; conviene revisar los terminos del repositorio de codigo asociado.
- No se dispone de informacion sobre sesgos, alucinacion o comportamiento fuera de los dominios de test publicados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/chxing24/GOL
- Repositorio de codigo: https://github.com/Jirl-upenn/learning2sim2real
- Orbax (formato de checkpoints): https://github.com/google/orbax
