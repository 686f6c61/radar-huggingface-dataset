# bluepanda/mad-spin

## Resumen

Mad Spin es una política de control robótico entrenada mediante aprendizaje por refuerzo (PPO) para el robot cuadrúpedo Microduck de Pollen Robotics, empaquetada como grafo ONNX para su uso en simulación. No es un modelo de lenguaje, sino una política de locomoción que combina un actor de giro pivotante entrenado localmente con la política de velocidad y bipedestación de Pollen Robotics (velstand), añadiendo un adaptador de comandos ajustado mediante búsqueda por entropía cruzada a lo largo de ocho generaciones.

El modelo resuelve el problema de ejecutar giros sobre el eje vertical (yaw) a alta velocidad —aproximadamente 15,8 rad/s, unas 151 rpm— manteniendo la estabilidad y frenando de forma controlada, además de soportar marcha, desplazamiento lateral y marcha atrás mediante un único grafo que recibe un vector de observación de 61 flotantes y devuelve 14 acciones motoras. Su relevancia radica en que demuestra la integración de políticas de RL en un simulador web ejecutable en navegador (MuJoCo WASM + ONNX Runtime Web) con un protocolo de evaluación reproducible y con resultados publicados.

El modelo está pensado exclusivamente para simulación: no se ha probado en hardware físico y no dispone de licencia declarada en el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política neuronal de control (actor PPO combinado con política velstand de Pollen Robotics); grafo ONNX con normalizador y proyección de frames plegados en la primera capa |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; entrada fija `obs` de forma `[1,61]` float32, salida `actions` de forma `[1,14]` |
| Tipos de cuantizacion | no disponible (pesos en ONNX, presumiblemente float32) |
| Idiomas soportados | no aplica (modelo de robótica, sin capacidades lingüísticas) |
| Licencia | no disponible en el repositorio; el componente velstand es Apache 2.0 (© 2026 Pollen Robotics) y el vídeo de previsualización es CC BY-NC-SA 4.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

Mad Spin adapta un actor PPO de giro pivotante entrenado localmente a partir del proyecto Microduck RL. El actor original utilizaba diez frames de observación y 15 motores. Para la versión web, el normalizador de observaciones y la proyección de frames repetidos se pliegan en la primera capa del grafo, de modo que la entrada se reduce a un único vector `obs` de 61 valores float32 y la salida a 14 acciones a escala 1. El grafo refleja las articulaciones para los giros a la derecha y emplea el objetivo previo de roll de cabeza para rampar el comando de giro y el frenado.

El entrenamiento combina dos redes: el actor pivotante y la política de velocidad y bipedestación (velstand) de Pollen Robotics, cuyos pesos aprendidos se conservan. Sobre esa combinación se añade un adaptador de comandos ajustado mediante búsqueda por entropía cruzada durante ocho generaciones, junto con direccionamiento por waypoints y un retorno temporizado a la postura de bipedestación tras el frenado. Solo una petición de yaw completo (±1) con traslación nula dispara un giro; el controlador de waypoints suaviza el yaw por debajo de ese umbral. No se dispone de información sobre el número de tokens, composición del dataset ni detalles del bucle de entrenamiento PPO más allá de lo indicado.

## Capacidades

- Locomoción cuadrúpeda en simulación: marcha adelante y atrás, desplazamiento lateral (strafe) y giro sobre el eje vertical.
- Giros sostenidos de alta velocidad: tasas medianas de 15,78 rad/s a la izquierda y 15,81 rad/s a la derecha (aproximadamente 151 rpm) en el conjunto de ajuste.
- Frenado controlado tras el giro, con retorno temporizado a la postura de bipedestación (altura de tronco en reposo de unos 116 mm).
- Navegación hacia objetivos en el suelo: alcanzó 12 de 12 objetivos a intervalos de 30°, a 65 cm de distancia.
- Transiciones continuas entre marcha, parada, giro, marcha atrás y strafe sin reinicio (cuatro ejecuciones continuas documentadas).
- Inferencia en navegador mediante ONNX Runtime Web 1.27.0 sobre MuJoCo WASM 3.11.0, con bucle de control a 50 Hz.
- No dispone de capacidades de lenguaje, visión, tool calling ni razonamiento multi-paso.

## Casos de uso

- Evaluación de políticas de RL en simulador web: el modelo se carga como movimiento personalizado en el simulador oficial de Microduck y permite probar giros, frenados y transiciones sin instalar entorno local, gracias al grafo ONNX ejecutado en navegador.
- Investigación en locomoción de robots cuadrúpedos: sirve como referencia reproducible para comparar estrategias de giro pivotante y frenado, con protocolo de evaluación publicado y resultados deterministas.
- Desarrollo de controladores híbridos: el patrón de combinar un actor PPO con una política base (velstand) y un adaptador ajustado por búsqueda por entropía cruzada es reutilizable para añadir habilidades específicas a políticas existentes.
- Validación de pipelines de simulación a hardware: antes de transferir a un Microduck físico, se puede verificar el comportamiento del grafo ONNX en el simulador con bucle de 50 Hz y condiciones de suelo plano.
- Generación de datos sintéticos de movimiento: las trayectorias registradas (poses de articulaciones y base) pueden emplearse para entrenar o ajustar otras políticas o para analizar deriva y estabilidad.
- Demostraciones interactivas y divulgación: el simulador con controles de teclado (flechas para marcha, strafe y giro) permite mostrar comportamientos de giro a alta velocidad en tiempo real con cámara de seguimiento.
- Benchmarking de robustez al frenado: el protocolo de 24 secuencias de ajuste y 12 adicionales con nuevos tiempos permite medir tasas de éxito y fallos (un vuelco documentado durante el frenado).

## Benchmarks y rendimiento

| Prueba | Resultado |
|---|---|
| Secuencias de giro y parada (conjunto de ajuste) | 24 de 24 completadas |
| Secuencias adicionales con nuevos tiempos | 11 de 12 completadas (un vuelco durante el frenado) |
| Tasa sostenida de giro a la izquierda (mediana) | 15,78 rad/s |
| Tasa sostenida de giro a la derecha (mediana) | 15,81 rad/s |
| Objetivos en el suelo a 30° y 65 cm | 12 de 12 alcanzados |
| Altura de tronco en reposo | ~116 mm |
| Ejecuciones continuas sin reinicio | 4 (marcha, parada, giro, marcha atrás y strafe) |

Criterio de aprobación por giro: más de 12 rad/s en cada dirección solicitada, coseno de verticalidad superior a 0,57 y tasa absoluta media de heading inferior a 0,5 rad/s en el último medio segundo de cada parada. Las tasas excluyen el primer segundo de cada giro. Los resultados completos, incluidos los fallos, están en `eval/simulator.json` y los de marcha y transiciones en `eval/walking.json`.

## Requisitos de hardware

- VRAM estimada: no disponible; el grafo ONNX es pequeño (entrada `[1,61]`, salida `[1,14]`), por lo que la inferencia es viable en CPU.
- GPU recomendadas: no se especifican; el modelo está diseñado para ejecutarse en navegador con ONNX Runtime Web, sin requisitos de GPU dedicada.
- Cabe en cualquier equipo consumer: la ejecución de referencia usa MuJoCo WASM 3.11.0 y ONNX Runtime Web 1.27.0 en el navegador.
- Opciones de despliegue: simulador oficial de Microduck en Hugging Face Spaces (carga de movimientos personalizados), ONNX Runtime (Web o nativo) y el repositorio Microduck RL para el entrenamiento y la evaluación local.
- Latencia y throughput: bucle de control a 50 Hz en el simulador; no se publican cifras de latencia de inferencia ni throughput del grafo.

## Comparativa con modelos similares

| Modelo | Tipo | Entrada/Salida | Licencia | Disponibilidad |
|---|---|---|---|---|
| Mad Spin (`bluepanda/mad-spin`) | Política RL para Microduck (giro pivotante + velstand) | `[1,61]` → `[1,14]` | no disponible (velstand Apache 2.0) | ONNX en HF, simulador web |
| Microduck RL (Pollen Robotics) | Entorno y actor PPO base para Microduck | 10 frames de observación, 15 motores | no disponible en la información | GitHub |
| Microduck Policies (velstand, Pollen Robotics) | Política de velocidad y bipedestación | no disponible | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks comparativos entre estas políticas en la información proporcionada.

## Limitaciones y advertencias

- Solo simulación: el modelo no se ha probado en hardware físico; los giros a alta velocidad pueden derivar, volcar o fallar al frenar.
- Deriva: hay que prever desplazamientos de varias décimas de metro durante los giros.
- Requiere configuración estándar de patas y suelo plano; no se documenta comportamiento en terrenos irregulares.
- El controlador de waypoints no ve las coordenadas del objetivo, por lo que puede girar durante el trayecto; solo yaw completo (±1) con traslación nula dispara un giro.
- Un vuelco documentado durante el frenado en el conjunto de pruebas adicional (11 de 12).
- Licencia del repositorio no disponible: no se puede confirmar el uso comercial de Mad Spin; el componente velstand es Apache 2.0 y el vídeo de previsualización es CC BY-NC-SA 4.0 (no comercial).
- No aplica a tareas de lenguaje, visión ni agentes; no tiene capacidades multilingües ni de tool calling.
- Los resultados son de ensayos deterministas en simulador con tiempos variados; no garantizan robustez ante perturbaciones externas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bluepanda/mad-spin
- Simulador oficial de Microduck: https://pollen-robotics-microduck-simulator.hf.space/?move=bluepanda%2Fmad-spin
- Space del simulador: https://huggingface.co/spaces/pollen-robotics/microduck-simulator
- Código fuente del simulador (revisión usada en las pruebas): https://huggingface.co/spaces/pollen-robotics/microduck-simulator/tree/a0d6bdcb515a73dbcae72ef6b5d281f18cf5da7d
- Repositorio Microduck RL: https://github.com/pollen-robotics/microduck_rl
- Políticas Microduck (velstand): https://huggingface.co/pollen-robotics/microduck-policies
- Vídeo de previsualización: https://huggingface.co/bluepanda/mad-spin/resolve/main/media/preview.mp4
- Resultados de giro y frenado: `eval/simulator.json`
- Resultados de marcha y transiciones: `eval/walking.json`
- Versión anterior solo de giro: https://huggingface.co/bluepanda/mad-spin/tree/72d0ba548cfe66b2792dbc6bda25bf451e2f1855
- Licencia CC BY-NC-SA 4.0 del vídeo: https://creativecommons.org/licenses/by-nc-sa/4.0/
