# bluepanda/mad-spin

## Resumen

Mad Spin es un modelo de política de control (policy) para robótica publicado por el usuario bluepanda en Hugging Face. Se trata de un actor PPO de giro pivotante, entrenado originalmente con el framework Microduck RL de Pollen Robotics, que se ha adaptado a formato ONNX y combinado con la política de velocidad y bipedestación de Pollen Robotics (velstand) para su ejecución en el simulador web de Microduck.

El modelo no procesa texto ni imágenes: recibe un vector de observaciones de 61 flotantes que codifica el estado del robot y los comandos de movimiento, y devuelve 14 acciones de motor. Su propósito es controlar una caminata/carrera con giros sobre el eje vertical (pivot turn) en el Microduck, un robot薪资 tipo pato con diez articulaciones. La innovación principal es la fusión de dos redes entrenadas por separado más un adaptador de comandos ajustado mediante búsqueda por entropía cruzada para gestionar el frenado y el retorno a la postura erguida.

Su relevancia es acotada pero concreta: demuestra que un policy de locomoción entrenado en simulación puede desplegarse de forma ligera en navegador (ONNX Runtime Web), con una tasa de sostenimiento medida de 15,78 rad/s a la izquierda y 15,81 rad/s a la derecha (aproximadamente 151 rpm) y un 24 de 24 de aciertos en secuencias de giro con frenado. Las limitaciones son claras: solo ha sido validado en simulación y no en hardware físico.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Grafos neuronales combinados: actor PPO de giro pivotante + política de velocidad y bipedestación (velstand) + adaptador de comandos, exportados como grafo ONNX |
| Parámetros totales | No disponible |
| Parámetros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No aplica; la entrada es un vector fijo de observaciones de forma `[1,61]` |
| Tipos de cuantización | No disponible (entrada `obs` en float32) |
| Idiomas soportados | No aplica (modelo de control robótico) |
| Licencia | No disponible (la política base de Pollen Robotics se cita como Apache 2.0; la licencia de Mad Spin en sí no aparece especificada) |
| Formato de pesos | ONNX |
| Tarea (pipeline) | Robótica / locomoción |
| Entrada | `obs`, float32, forma `[1,61]` |
| Salida | `actions`, forma `[1,14]`, escala 1 |
| Bucle de control | 50 Hz |
| Fuente de observaciones | 10 fotogramas de observación y 15 motores en el actor original; normalizador y proyección de fotogramas plegados en la primera capa |

## Arquitectura y entrenamiento

Mad Spin parte de un actor PPO entrenado localmente para giro pivotante en el framework Microduck RL. El actor original trabaja con diez fotogramas de observación y 15 motores. Para la versión web se plegaron el normalizador de observaciones y la proyección de fotogramas repetidos dentro de la primera capa, de modo que el grafo ONNX recibe un único tensor `obs` de 61 elementos y produce `actions` de 14.

Sobre esa base se combinaron tres componentes: el actor de giro pivotante, la política de velocidad y bipedestación de Pollen Robotics (velstand, licencia Apache 2.0) y un adaptador de comandos ajustado mediante búsqueda por entropía cruzada a lo largo de ocho generaciones. El grafo espeja las articulaciones para los giros a la derecha y utiliza el objetivo anterior de roll de cabeza para rampar el comando de giro y el frenado. Solo se solicita un giro cuando se pide yaw completo (±1) con traducción nula; por debajo de ese umbral, el controlador de waypoint suaviza el yaw. La ganancia de movimiento y los objetivos direccionales se ajustaron con búsqueda por entropía cruzada sobre ambos sentidos de giro.

Los ensayos se realizaron con el código fuente oficial del simulador en ejecución headless, con el cargador de movimientos personalizado, geometría del robot, arena plana, bucle de control a 50 Hz, MuJoCo WASM 3.11.0 y ONNX Runtime Web 1.27.0.

## Capacidades

- Locomoción de un robot tipo pato con patas y diez articulaciones en el simulador Microduck.
- Giro pivotante sobre el eje vertical a alta tasa angular (aproximadamente 15,8 rad/s, unas 151 rpm) en ambos sentidos.
- Frenado controlado tras el giro y retorno con temporizador a la postura erguida.
- Marcha adelante y atrás, y desplazamiento lateral (strafe), inferido por la política a partir de las señales de velocidad y dirección.
- Seguimiento de waypoints con suavizado de yaw por debajo del umbral de giro completo.
- Caminata dirigida por clic en el suelo en el simulador (el duck camina hacia el objetivo).
- Ejecución en navegador mediante ONNX Runtime Web, sin dependencias de servidor.
- No dispone de tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües: no es un modelo de lenguaje.

## Casos de uso

- Simulación de locomoción en navegador: el modelo se carga en el simulador web de Microduck en el espacio de Pollen Robotics y permite probar marchas y giros directamente en el navegador del investigador, útil para validar políticas sin infraestructura local.
- Investigación en control de robots de patas: sirve como referencia reproducible de un actor PPO de giro pivotante con métricas publicadas de sostenimiento angular y frenado.
- Evaluación de despliegue ONNX en el borde: al ser un grafo ONNX ligero, es un caso de estudio de exportación y ejecución de políticas de control en entornos sin GPU.
- Benchmark de cambio de marchas: permite probar transiciones entre caminar, parar, girar, retroceder y hacer strafe en una misma ejecución continua (los ensayos oficiales encadenaron estas maniobras sin reinicio).
- Docencia y demostraciones: el control por teclado (flechas para caminar y girar) y el zoom con rueda lo hacen adecuado para sesiones explicativas sobre control por aprendizaje por refuerzo.
- Integración como módulo de control en proyectos con Microduck RL: al seguir el formato de observaciones y acciones del proyecto Microduck RL, puede servir como capa de control en prototipos de robots similares.

## Benchmarks y rendimiento

Los resultados publicados corresponden a ensayos deterministas en el simulador oficial.

| Métrica | Resultado |
|---|---|
| Secuencias de giro completadas y frenadas (ajuste de frenado) | 24 de 24 |
| Secuencias de giro con timings nuevos (validación) | 11 de 12 |
| Tasa sostenida mediana de giro a la izquierda | 15,78 rad/s |
| Tasa sostenida mediana de giro a la derecha | 15,81 rad/s |
| Equivalente en rpm | Aproximadamente 151 rpm |
| Tasa aparente de sostenimiento en la izquierda | 15,78 rad/s |
| Objetivos de suelo alcanzados (12 a intervalos de 30° a 65 cm) | 12 de 12 |
| Altura del tronco en reposo | Aproximadamente 116 mm |
| Secuencias continuas combinando marchas | 4 ejecuciones sin reinicio |
| Fallo azul durante frenado | 1 ejecución adicional volcó al frenar |

Protocolo: cada prueba incluyó dos giros opuestos de 5,5 a 18 segundos, con distintos tiempos de inicio y ambos órdenes. Se excluyó el primer segundo de cada giro en el cálculo de tasa angular; para pasar, cada giro debía superar 12 rad/s en la dirección solicitada, con coseno de postura erguida superior a 0,57 y menos de 0,5 rad/s de tasa angular absoluta media en el último medio segundo de cada frenada.

No se han publicado resultados de benchmarks de modelos de lenguaje (no aplica a este tipo de modelo).

## Requisitos de hardware

- Inferencia en el navegador: se ejecuta con ONNX Runtime Web 1.27.0 sobre WASM y el simulador MuJoCo WASM 3.11.0, sin requisitos de GPU. El tamaño del repositorio es de 0,0 GB (no se dispone de cifras exactas de pesos).
- No requiere VRAM: no es un modelo de lenguaje y no está pensado para ejecutarse en GPU dedicada.
- GPU recomendadas: no aplica; cualquier equipo que ejecute un navegador moderno con WebAssembly debería poder cargarlo.
- Bucle de control: 50 Hz, lo que marca la latencia objetivo del sistema de control.
- Opciones de despliegue: carga como movimiento personalizado en el simulador web de Microduck; el grafo ONNX puede integrarse en pipelines con ONNX Runtime.
- Latencia y throughput: no disponibles más allá del bucle de control a 50 Hz y la ejecución en tiempo real descrita en la vista previa en vídeo.

## Comparativa con modelos similares

| Modelo | Tipo | Tamaño | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mad Spin | Actor PPO de locomoción y giro pivotante en ONNX para Microduck | No disponible | No aplica | No disponible | Hugging Face (bluepanda/mad-spin) |
| Microduck Policies (velstand) | Política de velocidad y bipedestación de Pollen Robotics | No disponible | No aplica | Apache 2.0 | Hugging Face (pollen-robotics/microduck-policies) |
| Microduck RL | Framework de entrenamiento RL para el robot Microduck | No disponible | No aplica | No disponible | GitHub (pollen-robotics/microduck_rl) |

Pollen Robotics velstand es la política base sobre la que se construye Mad Spin; Microduck RL es el entorno de entrenamiento que produjo el actor original. No se dispone de datos comparativos de rendimiento entre ellos en la información proporcionada.

## Limitaciones y advertencias

- Solo simulación: el autor indica explícitamente que Mad Spin no ha sido probado en hardware físico.
- Los giros a alta velocidad pueden producir deriva, volcadura o fallo de frenado; se documenta al menos un caso de vuelco durante el frenado.
- El solapamiento latente con el navegador no plantea problemas de control, pero la tasa angular depende del bucle a 50 Hz del simulador.
- El giro de 24 de 24 y 11 de 12 corresponde a pruebas deterministas con timings variados; no garantiza generalización a condiciones fuera de la arena plana ni a configuración de patas distinta de la estándar.
- La política base (velstand) es Apache 2.0 según la cita del autor; la licencia del propio modelo Mad Spin no está disponible, por lo que no puede confirmarse el uso comercial.
- El controlador de waypoint no ve las coordenadas del objetivo, por lo que puede girar durante el recorrido; para una marcha concreta deben usarse las teclas del simulador.
- Los giros requieren yaw completo (±1) con traducción nula; por debajo de ese umbral el controlador suaviza el yaw y no se ejecuta el giro pivotante.
- La vista previa en vídeo se comparte bajo CC BY-NC-SA 4.0 (no comercial), y las mallas del robot pertenecen a Pollen Robotics.
- No es un modelo de lenguaje: no tiene capacidades de texto, idiomas, agentes ni razonamiento.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/bluepanda/mad-spin)
- [Simulador oficial Microduck](https://pollen-robotics-microduck-simulator.hf.space/?move=bluepanda%2Fmad-spin)
- [Espacio del simulador en Hugging Face](https://huggingface.co/spaces/pollen-robotics/microduck-simulator)
- [Políticas de Microduck (velstand) en Hugging Face](https://huggingface.co/pollen-robotics/microduck-policies)
- [Repositorio Microduck RL](https://github.com/pollen-robotics/microduck_rl)
- [Código fuente del simulador (revisión usada en las pruebas)](https://huggingface.co/spaces/pollen-robotics/microduck-simulator/tree/a0d6bdcb515a73dbcae72ef6b5d281f18cf5da7d)
- [Versión anterior spin-only de Mad Spin](https://huggingface.co/bluepanda/mad-spin/tree/72d0ba548cfe66b2792dbc6bda25bf451e2f1855)
- [Resultados de caminata y transiciones (eval/walking.json)](eval/walking.json)
- [Resultados completos y protocolo de pruebas (eval/simulator.json)](eval/simulator.json)
- [Licencia Apache 2.0 de la política base](LICENSE)
- [Licencia CC BY-NC-SA 4.0 del vídeo](https://creativecommons.org/licenses/by-nc-sa/4.0/)
