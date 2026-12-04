# hack202612/smolvla_fix8_40k_apple_v3

## Resumen

smolvla_fix8_40k_apple_v3 es un modelo de vision-lenguaje-accion (VLA) compacto, resultado del ajuste fino del modelo base lerobot/smolvla_base sobre el dataset hack202612/apple_v3_abc_fix8. Lo desarrolla el usuario hack202612 y esta disenado para controlar un brazo robotico MechArm 270 en una tarea concreta de manipulacion: coger una manzana y colocarla en una caja. El modelo consume el estado articular del robot (7 dimensiones) y una imagen de camara de 480x640 y produce una accion de 7 dimensiones por paso de control.

La relevancia de este modelo no esta en sus capacidades generales, sino en que demuestra el flujo de trabajo de LeRobot para el ajuste fino de politicas VLA en hardware de consumo. Con 450 millones de parametros, es lo bastante pequeno para ejecutarse en GPUs consumer y para desplegarse en un bucle de control a 30 FPS, que es la frecuencia a la que se grabo el dataset de entrenamiento.

Se trata de un modelo altamente especializado: 18 episodios y 16.190 fotogramas de una unica tarea. No es un modelo de proposito general ni un asistente conversacional; es una politica de imitacion entrenada para un robot y un entorno especificos. Cualquier uso fuera de ese contexto requerira un nuevo ajuste fino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) basada en smolvla, con codificador visual, modelo de lenguaje y cabeza de acciones; detalles internos de capas no disponibles |
| Parametros totales | 450.046.176 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible (el modelo no procesa lenguaje natural como salida; recibe una instruccion de tarea en texto) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria lerobot) |

## Arquitectura y entrenamiento

El modelo parte de lerobot/smolvla_base, un VLA compacto presentado en el paper arXiv:2506.01844, pensado para lograr rendimiento competitivo con coste computacional reducido y despliegue en hardware de consumo. La politica recibe observaciones multimodales (estado del robot de 7 dimensiones e imagen RGB de 3x480x640) y emite acciones de 7 dimensiones. Los detalles de la arquitectura interna (numero de capas, dimension del modelo de lenguaje, mecanismo de fusion vision-lenguaje) no se detallan en la informacion disponible.

El ajuste fino se realizo con LeRobot 0.6.0 durante 40.000 pasos, batch de 32, optimizador AdamW, learning rate 1e-4 y semilla 1000. El dataset de entrenamiento contiene 18 episodios y 16.190 fotogramas a 30 FPS de la tarea "Pick the apple and place it in the box", grabados con un robot MechArm 270 y una unica camara (Main_Camera). No se documenta el uso de RLHF, DPO ni tecnicas de refuerzo; se trata de aprendizaje por imitacion supervisado sobre demostraciones.

## Capacidades

- Control robotico de manipulacion: genera acciones de 7 dimensiones (posicion/orientacion y pinza) a partir del estado articular y una imagen.
- Percepcion visual: procesa imagenes RGB de 480x640 para localizar objetos y guiar el movimiento.
- Ejecucion de una tarea especifica: coger una manzana y depositarla en una caja, segun la instruccion de texto de la tarea.
- Inferencia en tiempo real: disenado para operar a 30 FPS, la frecuencia del dataset de entrenamiento.
- Ejecucion en hardware de consumo: el tamano de 450M parametros permite desplegarlo en GPUs no empresariales.
- No dispone de tool calling, function calling, razonamiento multi-paso, capacidad conversacional ni soporte multilingue; no es un modelo de lenguaje general.

## Casos de uso

- Replicacion de la tarea de picking: ejecutar la politica en un MechArm 270 con la camara Main_Camera para recoger una manzana y colocarla en una caja, usando el comando `lerobot-rollout` documentado en la model card.
- Base para nuevos ajustes finos: servir como punto de partida o referencia para entrenar politicas similares en otros objetos o contenedores con el mismo robot y configuracion de camara.
- Docencia y formacion en robotica de imitacion: ilustrar el ciclo completo de LeRobot (grabacion de datos, entrenamiento y despliegue) con un caso reproducible y de bajo coste.
- Validacion de pipelines de control: probar la integracion de un VLA de 450M en un bucle de control a 30 FPS y medir latencia y estabilidad antes de escalar a tareas mas complejas.
- Investigacion en generalizacion: evaluar cuanto generaliza una politica entrenada con solo 18 episodios ante cambios de posicion, iluminacion o distractores (la model card no reporta dichos resultados).
- Prototipado de automatizacion de laboratorio: adaptar la politica a tareas de recogida y deposito de objetos en entornos controlados con un brazo de sobremesa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no se han proporcionado resultados de evaluacion para esta politica ("No evaluation results have been provided for this policy yet").

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 450M parametros, en precision completa (fp32, ~1,8 GB de pesos) mas activaciones y buffers de imagen, es esperable que quepa en GPUs consumer con 8 GB o mas, aunque no se documenta una cifra oficial.
- GPU recomendadas: no disponible. El modelo base smolvla se describe como desplegable en hardware de consumo; se recomienda una GPU NVIDIA con CUDA para `--policy.device=cuda`.
- GPU consumer: previsiblemente compatible con RTX 3060/4060 y superiores por el tamano del modelo, si bien no hay confirmacion en la informacion proporcionada.
- Opciones de despliegue: LeRobot 0.6.0 con el comando `lerobot-rollout` (estrategia base) y `lerobot-train` para reentrenamiento. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, que no aplican a una politica robotica de este tipo.
- Latencia y throughput: no disponible. El bucle de control de referencia opera a 30 FPS, pero no se publican medidas de latencia por inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hack202612/smolvla_fix8_40k_apple_v3 | 450M | no disponible | Picking manzana-caja en MechArm 270 | apache-2.0 | Hugging Face |
| lerobot/smolvla_base | no disponible | no disponible | VLA generalista base para ajuste fino | no disponible en la informacion | Hugging Face |
| Otras politicas VLA (p. ej. OpenVLA, pi0) | no disponible | no disponible | Manipulacion generalista | no disponible | no disponible |

La comparacion cuantitativa con alternativas no esta disponible en la informacion proporcionada; los unicos datos verificables son los del modelo base y este ajuste.

## Limitaciones y advertencias

- Especializacion extrema: entrenado con 18 episodios de una unica tarea; no generalizara a otros objetos, tareas o entornos sin nuevo ajuste fino.
- Sin evaluacion publicada: no hay tasas de exito ni pruebas en robot real, por lo que su fiabilidad en produccion es desconocida.
- Dependencia del hardware: requiere un MechArm 270 y una camara con el nombre de observacion `Main_Camera`; cambios de camara, calibracion o montaje pueden degradar el rendimiento.
- Riesgo de sobreajuste: con tan pocos episodios, es probable que la politica memorice posiciones y condiciones de iluminacion del dataset; no se documenta ninguna medida de aumentacion o regularizacion.
- Sin capacidades de lenguaje: no es un asistente ni un modelo conversacional; no debe evaluarse con benchmarks de texto.
- Sesgos: no se documentan sesgos especificos, pero al ser una politica de imitacion hereda los sesgos de las demostraciones humanas (trayectorias, velocidades, posiciones preferidas).
- Licencia apache-2.0: permite uso comercial y modificacion, pero el autor no ofrece garantias ni soporte; conviene conservar la atribucion y citar LeRobot y el paper de smolvla.
- Idiomas: no aplica; la unica entrada textual es la instruccion de tarea, en ingles en los ejemplos de la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hack202612/smolvla_fix8_40k_apple_v3
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Dataset de entrenamiento: https://huggingface.co/datasets/hack202612/apple_v3_abc_fix8
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=hack202612/apple_v3_abc_fix8
- Paper de smolvla: https://huggingface.co/papers/2506.01844
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guia de smolvla en LeRobot: https://huggingface.co/docs/lerobot/main/en/smolvla
- Documentacion de LeRobot: https://huggingface.co/docs/lerobot/index
- Documentacion de inferencia (rollout): https://huggingface.co/docs/lerobot/main/en/inference
