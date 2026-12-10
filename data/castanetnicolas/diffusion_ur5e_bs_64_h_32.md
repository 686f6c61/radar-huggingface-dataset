# castanetnicolas/diffusion_UR5e_BS_64_H_32

## Resumen

Diffusion Policy para el robot UR5e entrenada con LeRobot, orientada a una tarea de ensamblaje de contacto rico: coger una tuerca cuadrada y encajarla en una clavija cuadrada. El modelo trata el control visuomotor como un proceso generativo de difusión, de modo que produce trayectorias de accion multim paso suaves y coherentes en lugar de una accion unica por paso, lo que mejora el comportamiento en tareas de insercion y contacto.

Lo desarrolla el usuario castanetnicolas y se publica bajo licencia Apache 2.0 en el Hub de Hugging Face. No es un modelo de lenguaje: es una politica de imitacion (imitation learning) que consume estado del robot e imagenes de dos camaras y emite un vector de accion de 7 dimensiones, pensado para ejecutarse sobre un UR5e real mediante el stack LeRobot.

Su relevancia es practica: sirve como referencia reproducible de un pipeline completo de LeRobot (grabacion de dataset, entrenamiento con difusion, despliegue en robot) para una tarea de manipulacion concreta. El checkpoint tiene 89.331.655 parametros y un tamano de repositorio de 0,4 GB, lo que lo hace ligero y facil de desplegar en un equipo con GPU de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Policy (politica de difusion para control visuomotor), implementada en LeRobot |
| Parametros totales | 89.331.655 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; politica de control por pasos, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan variantes GGUF u otras) |
| Idiomas soportados | no disponible (modelo de robotica, sin capacidades linguisticas) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria lerobot) |

## Arquitectura y entrenamiento

Se trata de una Diffusion Policy, el metodo descrito en el paper arXiv:2303.04137, que formula el control visuomotor como un proceso generativo de difusion. En lugar de predecir una accion unica, el modelo genera una secuencia de acciones (horizonte de accion) mediante un proceso de denoising, lo que produce trayectorias suaves y multim paso adecuadas para manipulacion con contacto. La politica consume `observation.state` de forma `(9,)` y dos imagenes RGB de `(3, 256, 256)` procedentes de `camera1` y `camera2`, y emite una accion de forma `(7,)`.

El entrenamiento se realizo con LeRobot 0.6.1 sobre el dataset `castanetnicolas/UR5e_nut_assembly_square`, compuesto por 100 episodios y 20.211 frames a 20 FPS para la tarea "Pick up the square nut and fit it onto the square peg.". La configuracion documentada es de 100.000 pasos de entrenamiento, batch size 64, optimizador Adam, learning rate 0,0001 y semilla 1000. El nombre del checkpoint (`BS_64_H_32`) sugiere batch size 64 y horizonte 32, aunque el horizonte no se detalla explicitamente en la model card. No se documentan fases de RLHF, DPO ni tecnicas adicionales de refinamiento.

## Capacidades

- Generacion de trayectorias de accion multim paso para control visuomotor de un UR5e.
- Manipulacion con contacto rico: insercion de una tuerca cuadrada en una clavija cuadrada.
- Fusion de estado proprioceptivo (9 dimensiones) con dos vistas de camara RGB a 256x256.
- Ejecucion en bucle cerrado sobre robot real mediante `lerobot-rollout`.
- Entrenamiento y reentrenamiento reproducibles con `lerobot-train` y el dataset asociado.
- No soporta tool calling, function calling, agentes, razonamiento textual ni capacidades multilingues: es una politica de robotica, no un modelo de lenguaje.
- No dispone de modo thinking, vision general, audio ni generacion de texto.

## Casos de uso

- Ensamblaje de tuerca y clavija en laboratorio: ejecutar la politica sobre un UR5e para insertar una tuerca cuadrada en una clavija cuadrada, aprovechando la generacion de trayectorias suaves de la difusion en una tarea de contacto.
- Base reproducible para imitacion de bajo coste: usar el checkpoint y el dataset como referencia para validar un pipeline completo de LeRobot (grabacion, entrenamiento, rollout) antes de escalar a otras tareas.
- Benchmark interno de politicas de difusion: comparar variantes de hiperparametros (batch size, horizonte) contra este checkpoint con la misma tarea y dataset.
- Fine-tuning sobre nuevos objetos: reentrenar con `lerobot-train` cambiando el dataset por uno propio de insercion de piezas geometricas similares.
- Docencia y formacion en robotica: demostrar el flujo de una politica de difusion en un robot industrial UR5e con dos camaras y estado de 9 dimensiones.
- Pruebas de integracion hardware/software: validar calibracion de camaras, puertos y frecuencias de control con `lerobot-rollout` antes de desplegar politicas mas complejas.
- Prototipado de celulas de ensamblaje: evaluar si la politica generaliza a ligeras variaciones de posicion o iluminacion, siempre que se validen con ensayos reales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no se han proporcionado resultados de evaluacion para esta politica.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 89,3 M de parametros y pesos en safetensors, la huella en memoria es del orden de cientos de MB en precision completa, muy por debajo de las GPU de consumo actuales.
- GPU recomendadas: cualquier GPU con soporte CUDA suficiente para LeRobot; una RTX 4090, A100 o H100 cubren sobradamente la inferencia y el reentrenamiento. La model card usa `--policy.device=cuda` sin especificar modelo de GPU.
- Cabe en GPU de consumo: si, por el tamano del checkpoint (0,4 GB de repositorio) y el numero de parametros; no se documenta una GPU minima concreta.
- Opciones de despliegue: LeRobot (`lerobot-rollout` para ejecucion en robot y `lerobot-train` para entrenamiento). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de politica.
- Latencia y throughput estimados: no disponibles. La captura de datos se realizo a 20 FPS y las camaras de ejemplo se configuran a 30 FPS, pero no se publican cifras de latencia de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| castanetnicolas/diffusion_UR5e_BS_64_H_32 | 89.331.655 | no aplica | Insercion tuerca-clavija en UR5e | apache-2.0 | Hugging Face Hub |
| Otras politicas LeRobot Diffusion Policy | no disponible | no aplica | Manipulacion robotica varia | habitualmente apache-2.0 | Hugging Face Hub |
| Politicas ACT en LeRobot | no disponible | no aplica | Manipulacion robotica varia | habitualmente apache-2.0 | Hugging Face Hub |

No se dispone de datos publicados de rendimiento que permitan una comparacion cuantitativa con alternativas concretas; la comparativa se limita a categoria, licencia y disponibilidad.

## Limitaciones y advertencias

- No hay resultados de evaluacion publicados: se desconoce la tasa de exito real de la politica en la tarea.
- Entrenada exclusivamente para la tarea "Pick up the square nut and fit it onto the square peg." con un UR5e; no se garantiza generalizacion a otros objetos, posiciones, iluminacion o robots.
- Requiere que los nombres y la configuracion de las camaras coincidan con las claves de observacion del entrenamiento (`camera1`, `camera2`) y que el estado tenga 9 dimensiones.
- Dataset pequeno (100 episodios, 20.211 frames), lo que limita la robustez ante variaciones no vistas.
- Riesgo de sobreajuste a las condiciones de grabacion (posiciones, iluminacion, distractores) y de fallos en inserciones con tolerancias distintas.
- No es un modelo de lenguaje: no admite prompts textuales, tool calling ni razonamiento simbolico; la unica entrada de tarea es la cadena de tarea usada en el rollout.
- Licencia Apache 2.0 permite uso comercial, pero la responsabilidad de validar el comportamiento en un robot real y en entornos de produccion recae en el integrador.
- No se documentan sesgos, pero al ser una politica de imitacion puede reproducir sesgos presentes en las demostraciones humanas.
- El checkpoint se creo y actualizo en septiembre de 2026 segun los metadatos del Hub; conviene verificar compatibilidad con la version de LeRobot instalada (entrenado con 0.6.1).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/castanetnicolas/diffusion_UR5e_BS_64_H_32
- Dataset de entrenamiento: https://huggingface.co/datasets/castanetnicolas/UR5e_nut_assembly_square
- Visualizacion del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=castanetnicolas/UR5e_nut_assembly_square
- Paper Diffusion Policy: https://huggingface.co/papers/2303.04137
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Documentacion de LeRobot: https://huggingface.co/docs/lerobot/index
- Instalacion de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guia de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabacion de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Referencia de comandos CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentacion de inferencia y rollout: https://huggingface.co/docs/lerobot/main/en/inference
