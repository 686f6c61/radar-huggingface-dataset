# alexhegit/microduck-sprint-stand

## Resumen

`alexhegit/microduck-sprint-stand` es una politica de control para el robot caminante Microduck, desarrollada por alexhegit y publicada como espejo de `sprint-stand-xl330-unilab-v1` dentro del repositorio `alexhegit/microduck-policies`. No es un modelo de lenguaje: es un controlador de tipo policy network entrenado con PPO sobre MuJoCo que convierte 61 observaciones en 14 objetivos de posicion articular a 50 Hz para que el robot se mantenga de pie, camine entre 0 y 1 m/s y gire.

El modelo resuelve el problema de seguimiento de comandos de locomocion en un robot cuadrupedo de bajo coste, y es relevante ahora porque participa en el evento `sock-heist-6m` de la Microduck Arena de Pollen Robotics, que sirve como referencia publica para comparar controladores entrenados por la comunidad. Se distribuye en formato ONNX con licencia Apache 2.0 y sin dependencia de un framework propietario para la inferencia.

No hay datos de parametros, contexto, idiomas ni cuantizacion en la informacion disponible: el artefacto es un fichero ONNX con una red de politica pequena cuyo tamano exacto no se declara (el repositorio figura con 0,0 GB).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red de politica entrenada con PPO (observaciones de 61 entradas, 14 salidas de posicion articular a 50 Hz) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no aplica; control reactivo sin memoria de contexto declarada) |
| Tipos de cuantizacion | no disponible (se distribuye en ONNX; no se declaran variantes cuantizadas) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`policy.onnx`) |

## Arquitectura y entrenamiento

La politica se entrena con PPO (Proximal Policy Optimization) en el simulador MuJoCo, mediante el entorno `microduck_rl_unilab` del proyecto rocPAI-Forge. El bucle de control es de 50 Hz: en cada paso recibe un vector de 61 observaciones y emite 14 objetivos de posicion articular. El entrenamiento se realizo en una GPU AMD con ROCm, lo que convierte al artefacto en una referencia util de flujo de trabajo RL sobre hardware AMD.

El checkpoint indicado en la model card es `sprint_stand/model_59000` y cubre un comportamiento general de seguimiento de comandos: mantenerse de pie, avanzar a velocidades de 0 a 1 m/s y girar. No se declara el numero de tokens, la composicion del dataset ni si hubo etapas de ajuste adicionales; al tratarse de RL sobre simulacion, no aplica RLHF.

## Capacidades

- Locomocion cuadrupeda: mantenerse de pie y transitar a marcha.
- Seguimiento de comandos de velocidad lineal en el rango de 0 a 1 m/s.
- Giro y direccionamiento (*steering*) comandado.
- Control reactivo a 50 Hz con 61 observaciones de entrada y 14 salidas de posicion articular.
- Ejecucion mediante ONNX Runtime, sin framework de RL en tiempo de inferencia.
- No dispone de generacion de texto, codigo, matematicas, vision, audio, tool calling, razonamiento multi-paso ni capacidades multilingues: no es un modelo de lenguaje.

## Casos de uso

- Control de locomocion en el robot Microduck real: la politica se ejecuta en el bucle de control a 50 Hz recibiendo las 61 observaciones del estado del robot y devolviendo los 14 objetivos articulares, lo que permite caminar y girar sin reentrenar.
- Entrada en la Microduck Arena (`sock-heist-6m`): el artefacto esta preparado para el evento de Pollen Robotics, de modo que sirve como participante listo para evaluar en un entorno comparable con el resto de politicas.
- Referencia base para experimentos de RL: al publicarse el pipeline `microduck_rl_unilab` y el checkpoint `model_59000`, se puede usar como linea base de rendimiento en marcha y giro antes de probar modificaciones del entorno o de la recompensa.
- Validacion de un flujo de entrenamiento sobre ROCm: es un ejemplo reproducible de entrenamiento PPO en MuJoCo sobre GPU AMD, util para equipos que quieran verificar su infraestructura antes de escalar a politicas mayores.
- Simulacion y pruebas de integracion: el fichero ONNX se puede cargar en un simulador o en un banco de pruebas para verificar la interfaz de 61 entradas y 14 salidas antes de desplegar en hardware.
- Comparativa de controladores en el repositorio `microduck-policies`: al estar el mantenimiento en `sprint-stand-xl330-unilab-v1`, este repo permite seguir usando entradas de Arena existentes que referencian el identificador antiguo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. No hay metricas de recompensa, velocidad media, tasa de caidas ni comparaciones cuantitativas con otras politicas en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. No se declara el numero de parametros de la red; por la naturaleza de una politica de 61 entradas y 14 salidas a 50 Hz, el requisito es bajo, pero no hay cifras confirmadas en la informacion.
- GPU recomendadas: no disponible. El entrenamiento se realizo en una GPU AMD con ROCm, pero no se especifica el modelo concreto.
- Cabe en GPU de consumo: previsiblemente si, dado el reducido tamano de entrada y salida, aunque no hay datos publicados que lo confirmen.
- Opciones de despliegue: ONNX Runtime, al ser el unico formato publicado (`policy.onnx`). No existen pesos en GGUF, safetensors ni checkpoints de vLLM o TGI.
- Latencia y throughput: la politica opera a 50 Hz (20 ms por paso) por diseno del controlador; no se publican mediciones de latencia real ni de tiempo de inferencia por paso.

## Comparativa con modelos similares

| Modelo | Tipo | Entrada/salida | Frecuencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| microduck-sprint-stand | Politica RL (PPO, MuJoCo), ONNX | 61 obs. / 14 objetivos articulares | 50 Hz | Apache 2.0 | Hugging Face (espejo de `sprint-stand-xl330-unilab-v1`) |
| sprint-stand-xl330-unilab-v1 | Politica RL (PPO, MuJoCo), ONNX | 61 obs. / 14 objetivos articulares | 50 Hz | Apache 2.0 | Hugging Face, `alexhegit/microduck-policies` (copia mantenida, mismo SHA-256) |
| Otras politicas de Microduck Arena | Politicas RL para el mismo robot | no disponible | no disponible | no disponible | Hugging Face Spaces `pollen-robotics/microduck-arena` |

No se dispone de datos de rendimiento de las alternativas en la informacion proporcionada, por lo que la comparativa se limita a formato, licencia y disponibilidad.

## Limitaciones y advertencias

- Es un espejo: la version mantenida es `sprint-stand-xl330-unilab-v1` en `alexhegit/microduck-policies`. Las nuevas versiones se publican alli; este repositorio se conserva solo por compatibilidad con entradas existentes de la Arena.
- Ambito acotado al robot Microduck y a las tareas de estar de pie, caminar de 0 a 1 m/s y girar. No se documentan capacidades fuera de ese rango, como saltos, terreno irregular o marcha por encima de 1 m/s.
- No hay informacion sobre robustez ante perturbaciones, deslizamiento, empujes laterales ni cambios de terreno; en una politica entrenada en simulacion, la brecha sim-to-real no se cuantifica en la model card.
- No se declaran sesgos en el sentido de modelos de lenguaje, pero si existe riesgo de fallo fuera de la distribucion de entrenamiento (comandos fuera de rango, estados no vistos).
- No hay datos de parametros, version de ONNX, opset ni dependencias exactas de ONNX Runtime, lo que complica fijar requisitos de despliegue reproducibles.
- La licencia Apache 2.0 permite uso comercial y redistribucion, pero no incluye garantias; cualquier despliegue en hardware real queda bajo responsabilidad del integrador.
- Al no existir etiquetado de idiomas ni tareas de texto, cualquier expectativa de uso como modelo conversacional o de generacion es inaplicable.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alexhegit/microduck-sprint-stand
- Repositorio mantenido de politicas: https://huggingface.co/alexhegit/microduck-policies
- Directorio de la version mantenida: https://huggingface.co/alexhegit/microduck-policies/tree/main/policies/sprint-stand-xl330-unilab-v1
- ONNX de la version mantenida: https://huggingface.co/alexhegit/microduck-policies/resolve/main/policies/sprint-stand-xl330-unilab-v1/sprint-stand-xl330-unilab-v1.onnx
- Microduck Arena: https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Entorno de entrenamiento `microduck_rl_unilab`: https://github.com/rocPAI-Forge/microduck_rl_unilab
