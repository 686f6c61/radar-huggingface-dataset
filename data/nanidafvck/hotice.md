# nanidafvck/HOTICE

## Resumen

HOTICE es una coleccion de checkpoints y escenas para el entrenamiento y la evaluacion de politicas de control de cuerpo completo en robots humanoides, orientada a la tarea de transportar objetos por entornos con obstaculos. Lo publica el autor nanidafvck en Hugging Face con licencia Apache 2.0, y el repositorio ocupa 0,6 GB. El trabajo asociado es el articulo arXiv 2609.25363, titulado "HOTICE: Whole-Body Humanoid Object Transportation in Cluttered Environments", firmado por Toan Nguyen, Weiduo Yuan, Siheng Zhao, Yue Wang y Daniel Seita.

No es un modelo de lenguaje ni una red neuronal generativa de texto: es un conjunto de pesos de reinforcement learning para control motor, empaquetado en dos archivos ZIP. El paquete de checkpoints contiene una politica estudiante generalista, 75 politicas profesor (una por escena de entrenamiento) y estados de pre-recorrido en `data/logs/` y `data/warmstart/`. El paquete de escenas contiene las 75 escenas de entrenamiento con sus campos de potencial en `data/assets/`.

Su relevancia actual radica en que expone de forma abierta el pipeline completo de un sistema de destilacion profesor-estudiante para locomocion y manipulacion humanoides en MuJoCo, lo que permite reproducir el entrenamiento y la evaluacion sin partir de cero. La informacion disponible no especifica parametros, arquitectura de red ni contexto, por lo que esos datos figuran como no disponibles en la ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (politicas de reinforcement learning para control de cuerpo completo; framework de simulacion: MuJoCo) |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No aplica (modelo de control motor, no de lenguaje) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | Checkpoints empaquetados en ZIP (`hotice_checkpoints.zip`, `hotice_scenes.zip`); formato interno de los ficheros no disponible |

## Arquitectura y entrenamiento

La model card no describe la arquitectura de las redes. Lo que si se deduce de los artefactos publicados es un esquema de aprendizaje por refuerzo con destilacion: existen 75 politicas profesor, una por cada escena de entrenamiento, y una politica estudiante generalista que las destila en un unico controlador. Las politicas operan sobre un humanoide simulado en MuJoCo y la tarea es el transporte de objetos por entornos con obstaculos.

Las escenas de entrenamiento se distribuyen con campos de potencial en `data/assets/`, lo que sugiere que la recompensa o la guia de navegacion se define mediante funciones de potencial sobre el entorno. Tambien se incluyen estados de pre-recorrido en `data/logs/` y `data/warmstart/`, utilizados presumiblemente para inicializar el entrenamiento o la evaluacion. No se dispone de datos sobre numero de pasos de entrenamiento, algoritmos concretos (PPO, SAC, etc.), arquitectura de red (MLP, transformer, politica recurrente) ni proceso de destilacion.

## Capacidades

- Control de cuerpo completo de un robot humanoide simulado en MuJoCo.
- Transporte de objetos en entornos con obstaculos, con 75 escenas de entrenamiento distintas.
- Politica estudiante generalista que cubre las 75 escenas mediante una sola red.
- Politicas profesor especializadas, una por escena, utiles como referencia o para destilacion adicional.
- Estados de pre-recorrido (`data/warmstart/`, `data/logs/`) para inicializar rollouts.
- Campos de potencial por escena para definir recompensas o guias de navegacion.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no aplica.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Investigacion en locomocion humanoide: usar la politica estudiante generalista como linea base para comparar nuevos algoritmos de RL en la tarea de transporte de objetos con obstaculos, aprovechando las 75 escenas ya definidas.
- Destilacion profesor-estudiante: reentrenar o mejorar la politica estudiante a partir de las 75 politicas profesor publicadas, evaluando el impacto de distintas estrategias de agregacion.
- Evaluacion reproducible en MuJoCo: cargar las escenas con sus campos de potencial y los estados de warmstart para obtener resultados comparables entre metodos sin redefinir el banco de pruebas.
- Estudio de generalizacion entre escenas: medir cuanto degrada la politica estudiante al pasar de una escena de entrenamiento a otra, usando las politicas profesor como techo de rendimiento por escena.
- Desarrollo de planificadores de navegacion: combinar los campos de potencial de `data/assets/` con el controlador aprendido para probar planificadores clasicos sobre un humanoide simulado.
- Simulacion de tareas de logistica en almacen: emplear las escenas de obstaculos como aproximacion a pasillos y estanterias para estudiar el transporte de cargas antes de trasladar el controlador a hardware real.
- Benchmark de sim-a-real: usar los checkpoints como punto de partida para experimentos de transferencia a un humanoide fisico, comparando dominios de simulacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repositorio ocupa 0,6 GB, por lo que el almacenamiento necesario es inferior a 1 GB para los dos archivos ZIP descomprimidos, mas el espacio del repositorio de codigo.
- VRAM estimada para inferencia: no disponible. Al tratarse de politicas de control de un humanoide simulado, el cuello de botella habitual es la simulacion fisica en MuJoCo, no la inferencia de la red.
- GPU recomendadas: no disponible. No se especifica si el entrenamiento o la evaluacion requieren GPU.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no se documentan servidores de inferencia (vLLM, llama.cpp, Ollama, TGI no aplican). El despliegue consiste en descomprimir ambos ZIP en la raiz del repositorio de codigo y ejecutar el pipeline de MuJoCo segun el README del repositorio.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. La model card no cita alternativas ni tablas comparativas con otros controladores humanoides.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HOTICE | No disponible | No aplica | No disponible | Apache 2.0 | Hugging Face (0 descargas, 0 likes) |
| Alternativas | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, codigo ni mantiene conversaciones; cualquier uso en ese sentido es inadecuado.
- Los pesos corresponden a politicas entrenadas en simulacion (MuJoCo); el rendimiento en un robot fisico no esta documentado y la transferencia sim-a-real puede degradarse.
- La politica estudiante generalista cubre las 75 escenas de entrenamiento; no hay datos sobre su comportamiento fuera de esa distribucion.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia publica de validacion por terceros.
- La documentacion es minima: no se detallan arquitectura de red, hiperparametros, algoritmos ni metricas de exito.
- La licencia Apache 2.0 permite uso comercial y modificacion, pero el codigo de entrenamiento y evaluacion vive en un repositorio externo cuyo README no se ha incluido en la informacion disponible; conviene revisar su licencia por separado.
- El articulo asociado es un preprint de arXiv (2609.25363); no consta revision por pares en la informacion disponible.
- No se indican sesgos ni riesgos de alucinacion por no tratarse de un modelo generativo; el riesgo principal es de seguridad fisica si se traslada a hardware real sin validacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nanidafvck/HOTICE
- Articulo arXiv: https://arxiv.org/abs/2609.25363
- Sitio web del proyecto: https://hotice2027.github.io
