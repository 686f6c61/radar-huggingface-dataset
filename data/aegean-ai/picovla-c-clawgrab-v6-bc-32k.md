# aegean-ai/picovla-c-clawgrab-v6-bc-32k

## Resumen

PicoVLA-C ClawGrab v6 BC 32k es un modelo de vision-language-action (VLA) desarrollado por aegean-ai, entrenado mediante clonacion de comportamiento sobre el simulador ClawGrab v6. El modelo recibe una imagen de 64 x 64 pixeles y una instruccion en lenguaje natural que nombra uno de tres cuadrados de colores, y debe controlar una pinza para depositar el cuadrado indicado en la tolva. Se trata de un modelo compacto de aproximadamente 4,17 millones de parametros, empaquetado en formato safetensors y compatible con la libreria LeRobot 0.7.1.

Su relevancia es fundamentalmente metodologica: sirve como referencia reproducible y ligera para investigar politicas VLA en entornos simulados de bajo coste computacional. El entrenamiento se realizo durante 32.000 actualizaciones con lotes de 512 muestras sobre las demostraciones del experto de ClawGrab v6, con un experto de accion de 256 unidades de ancho. El modelo alcanza una tasa de exito del 71,6 % (intervalo del 95 %: 67,9 a 73,9) en el conjunto de prueba de 500 layouts cuando parte de la posicion de referencia, pero cae al 16,0 % desde posiciones iniciales aleatorias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (PicoVLA-C) con experto de accion de 256 unidades; detalles internos no disponibles |
| Parametros totales | 4.167.907 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors sin cuantizar) |
| Idiomas soportados | no disponible; vocabulario de instrucciones muy reducido segun la model card |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (formato LeRobot 0.7.1) |

## Arquitectura y entrenamiento

El modelo pertenece a la familia PicoVLA-C y se describe como una politica VLA con un experto de accion de 256 unidades de ancho. La model card no detalla la arquitectura interna (backbone visual, codificador de lenguaje, mecanismo de fusion), por lo que estos datos no estan disponibles. La entrada consiste en una unica imagen de 64 x 64 pixeles junto con una instruccion textual; la salida es la accion de control de la pinza.

El entrenamiento se realizo por clonacion de comportamiento (BC) sobre las demostraciones del experto de ClawGrab v6, durante 32.000 actualizaciones con 512 muestras por lote. Se entrenaron cinco semillas (seed0 a seed4); la rama `main` contiene la seed 0, fijada antes del entrenamiento y no seleccionada por puntuacion. El fichero `training.json` del repositorio registra los ajustes, versiones y mediciones, y `scores.json` el resultado de cada episodio de prueba. No se menciona uso de RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Control de politica visuomotora en el simulador ClawGrab: interpreta una imagen de 64 x 64 y una instruccion para mover la pinza y soltar el cuadrado nombrado en la tolva.
- Comprension de instrucciones limitada a un vocabulario pequeno de palabras; la model card indica que rechaza instrucciones con palabras fuera de ese vocabulario.
- Ejecucion de tareas de un solo paso (seleccionar un cuadrado de color y depositarlo), sin razonamiento multi-paso documentado.
- No se documenta soporte de tool calling, function calling, agentes, vision general, audio ni modo de razonamiento extendido.
- Capacidades multilingues: no disponibles; el vocabulario de instrucciones es reducido y no se especifican idiomas.

## Casos de uso

- Investigacion en politicas VLA de bajo coste: el modelo tiene 4,17 millones de parametros y un repositorio de 0,1 GB, lo que permite entrenar y evaluar variantes en una sola GPU consumer y comparar semillas de forma reproducible.
- Banco de pruebas para clonacion de comportamiento: sirve como linea base para medir el efecto de hiperparametros (ancho del experto de accion, numero de actualizaciones, tamano de lote) sobre la tasa de exito en el conjunto de prueba de 500 layouts.
- Evaluacion de robustez ante condiciones iniciales: la brecha entre el 71,6 % desde posicion de referencia y el 16,0 % desde posicion aleatoria lo convierte en un caso de estudio util para disenar tecnicas de aumento de datos o curricula de entrenamiento.
- Docencia y formacion en robotica simulada: el entorno ClawGrab es un simulador pequeno y el pipeline de evaluacion con `lerobot-eval` se ejecuta con un comando, lo que facilita practicas reproducibles.
- Validacion de pipelines LeRobot: el checkpoint esta en formato LeRobot 0.7.1 y requiere el paquete `lerobot_policy_picovla`, por lo que sirve para verificar integraciones de politicas personalizadas en la herramienta.
- Estudio de generalizacion de instrucciones: al rechazar palabras fuera de su vocabulario, el modelo permite analizar los limites de la comprension linguistica en politicas VLA entrenadas solo con demostraciones.

## Benchmarks y rendimiento

Resultados sobre los 500 layouts de prueba de ClawGrab v6 en el ultimo checkpoint. La metrica es la proporcion de episodios que terminan con el cuadrado nombrado en la tolva.

| Revision | Inicio de referencia | Inicio aleatorio |
|---|---|---|
| seed0 | 72,0 % | 15,2 % |
| seed1 | 72,8 % | 17,0 % |
| seed2 | 66,8 % | 14,8 % |
| seed3 | 70,0 % | 18,6 % |
| seed4 | 74,4 % | 15,8 % |
| Media intercuartil (intervalo del 95 %) | 71,6 % (67,9 a 73,9) | 16,0 % (14,9 a 18,1) |
| Experto programado | 70,4 % | 80,8 % |
| Politica aleatoria | 0,0 % | 0,0 % |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; con 4,17 millones de parametros en safetensors y un repositorio de 0,1 GB, la huella de pesos es de decenas de megabytes y cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no se especifican; por tamano, cualquier GPU consumer (por ejemplo RTX 3060 o superiores) es suficiente, aunque no hay datos oficiales.
- Cabe en GPU consumer: si, segun el tamano de los pesos; no hay confirmacion oficial en la model card.
- Opciones de despliegue: evaluacion mediante `lerobot-eval` con `lerobot[evaluation]==0.7.1`, el paquete `lerobot_policy_picovla` y el entorno `clawgrab` instalados desde el repositorio `pantelis/eng-ai-agents` (commit dfdc1dd76343e64249ec0c33d1cb32ad907c8c26). No se documentan opciones como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. El unico punto de referencia documentado es el experto programado del simulador ClawGrab, que obtiene 70,4 % desde inicio de referencia y 80,8 % desde inicio aleatorio, frente al 71,6 % y 16,0 % del modelo. No hay comparacion con otras politicas VLA publicadas.

## Limitaciones y advertencias

- Entrenado unicamente desde la posicion de referencia (pinza suspendida sobre la tolva); desde inicio aleatorio falla en la mayoria de episodios (16,0 % de exito).
- Rechaza instrucciones que contengan palabras fuera de su vocabulario reducido.
- Funciona solo en el simulador ClawGrab, no en un robot real.
- No se documentan sesgos conocidos ni tasas de alucinacion; en una politica de control, el riesgo principal es la ejecucion de acciones incorrectas cuando la instruccion o la imagen quedan fuera de la distribucion de entrenamiento.
- Licencia apache-2.0: permite uso comercial segun los terminos de la licencia, aunque el modelo solo tiene sentido dentro del simulador ClawGrab.
- Requiere versiones concretas de dependencias (LeRobot 0.7.1 y paquetes desde un commit especifico de GitHub), lo que puede complicar la reproducibilidad en produccion.
- El repositorio tiene 1 descarga y 0 likes en el momento de la consulta, sin validacion externa de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aegean-ai/picovla-c-clawgrab-v6-bc-32k
- Dataset ClawGrab v6: https://huggingface.co/datasets/aegean-ai/clawgrab
- Entorno ClawGrab: https://huggingface.co/aegean-ai/clawgrab-env (revision e5039c9ca61b95748a6ef9b74ef1b3e150b72413)
- Repositorio con los paquetes `lerobot_policy_picovla` y `clawgrab`: https://github.com/pantelis/eng-ai-agents (commit dfdc1dd76343e64249ec0c33d1cb32ad907c8c26)
