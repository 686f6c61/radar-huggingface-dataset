# filesmuggler/pi05_cube_cup

## Resumen

pi05_cube_cup es un modelo de vision-lenguaje-accion (VLA) obtenido por ajuste fino de lerobot/pi05_base, la implementacion en LeRobot del modelo pi0.5 de Physical Intelligence. Lo publica el usuario filesmuggler y esta especializado en una unica tarea robotica: coger un cubo y colocarlo dentro de una taza. No es un modelo de proposito general, sino una politica de imitacion entrenada sobre 251 episodios teleoperados con un robot so_follower y dos camaras (top y wrist).

El modelo parte de una arquitectura VLA de aproximadamente 4.140 millones de parametros y consume observaciones multimodales (estado articular de 6 dimensiones e imagenes RGB de 480x640) para producir acciones de 6 dimensiones a 30 FPS. Su relevancia es practica: demuestra el flujo completo de LeRobot para ajustar pi0.5 a una tarea concreta y desplegarla con `lerobot-rollout` en hardware asequible tipo SO-100/SO-101.

La ficha se basa exclusivamente en la model card y los metadatos publicados. El autor no ha publicado resultados de evaluacion en robot real, por lo que el rendimiento efectivo de la politica no esta verificado de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-Language-Action (pi0.5), implementacion LeRobot |
| Parametros totales | 4.143.404.816 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo robotico; las instrucciones de tarea se expresan en ingles en los ejemplos) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria lerobot) |
| Modelo base | lerobot/pi05_base |
| Tipo de robot | so_follower |
| Camaras | top, wrist (3x480x640 cada una) |
| Entrada de estado | observation.state (6,) |
| Salida de accion | action (6,) |
| Frecuencia de control | 30 FPS (segun dataset) |
| Tamano del repositorio | 18,7 GB |
| Dataset de entrenamiento | filesmuggler/experiment-cube-cup-diagonal-merged-250 |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura pi0.5 de Physical Intelligence, un VLA que combina un backbone de vision-lenguaje con un cabezal de acciones, adaptado en la implementacion open source de LeRobot (derivada de OpenPI). La politica recibe dos flujos de imagen (camara superior y de muneca) junto con el estado articular del robot y emite directamente un vector de accion de 6 dimensiones, sin planificacion simbolica intermedia. La model card no detalla la composicion exacta del backbone, el numero de tokens de contexto ni si emplea mecanismos de atencion lineal o decodificacion especulativa.

El ajuste fino se realizo sobre el dataset experiment-cube-cup-diagonal-merged-250: 251 episodios, 72.107 frames a 30 FPS, con dos variantes de instruccion ("Grab the cube and put it in the cup" y "Grab the cube and place it in the cup"). La configuracion de entrenamiento fue de 20.000 pasos, batch size 16, optimizador AdamW, learning rate 2,5e-05 y semilla 1000, con LeRobot 0.6.2. No se documenta si hubo RLHF, DPO ni aumentos de datos adicionales; se trata de aprendizaje por imitacion supervisado sobre demostraciones.

## Capacidades

- Control robotico de imitacion para una tarea especifica de pick-and-place (cubo a taza) con un robot so_follower.
- Fusion multimodal de dos vistas de camara y estado proprioceptivo de 6 dimensiones.
- Generacion de acciones continuas de 6 dimensiones a 30 FPS para control en bucle cerrado.
- Condicionamiento por instruccion en lenguaje natural (las dos variantes de tarea del dataset).
- Generalizacion a nuevas posiciones y situaciones heredada del preentrenamiento pi0.5, aunque no verificada en esta politica.
- Despliegue mediante CLI de LeRobot (`lerobot-rollout`) y reentrenamiento con `lerobot-train`.
- No soporta tool calling, function calling, agentes multi-paso, vision general, audio ni modos de razonamiento tipo thinking; es una politica robotica, no un LLM conversacional.

## Casos de uso

- Automatizacion de pick-and-place en laboratorio: ejecutar la tarea cubo-taza en un SO-100/SO-101 para validar pipelines de imitacion antes de escalar a tareas mas complejas.
- Banco de pruebas de LeRobot: usar la politica como referencia funcional para verificar instalacion, calibracion de camaras y flujo `lerobot-rollout` en un entorno controlado.
- Punto de partida para ajuste fino: reentrenar desde `lerobot/pi05_base` con un dataset propio y comparar contra esta politica como baseline de una tarea similar.
- Investigacion en generalizacion VLA: evaluar como se comporta pi0.5 ajustado con solo 251 episodios ante cambios de posicion del cubo, iluminacion o distractores.
- Docencia y demos de robotica: ilustrar el ciclo completo de teleoperacion, grabacion de dataset, entrenamiento y despliegue con hardware de bajo coste.
- Generacion de datos sinteticos de evaluacion: ejecutar rollouts repetidos para medir tasas de exito y alimentar estudios de robustez, dado que el autor no publico evaluacion.
- Integracion en celdas de manipulacion simples: como modulo de control para una unica tarea acotada donde no se requiera razonamiento abierto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye una seccion de evaluacion vacia con la nota "No evaluation results have been provided for this policy yet", por lo que no existen tasas de exito en robot real ni comparaciones numericas con otras politicas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Con 4.140 millones de parametros, en precision completa (fp32) los pesos ocupan aproximadamente 16,6 GB; en bf16, unos 8,3 GB. Estas cifras son calculadas a partir del recuento de parametros, no publicadas por el autor.
- GPU recomendadas: no especificadas. Por tamano, una GPU con 16-24 GB (RTX 4090, A100 40 GB, L40S) es un punto de partida razonable para inferencia en bf16; no confirmado por el autor.
- Cabe en GPU de consumo: probablemente en RTX 4090 (24 GB) en bf16; en tarjetas de 8-12 GB requeriria cuantizacion, para la que no hay formatos documentados.
- Opciones de despliegue: LeRobot (`lerobot-rollout` con `--policy.path=filesmuggler/pi05_cube_cup`), entrenamiento con `lerobot-train` en CUDA. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, que no son adecuados para una politica VLA de este tipo.
- Latencia y throughput: no disponibles. El control opera a 30 FPS segun el dataset, pero no se publica latencia de inferencia por paso.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| filesmuggler/pi05_cube_cup | 4.143.404.816 | no disponible | Pick-and-place cubo-taza (so_follower) | Apache 2.0 | Hugging Face, 6 descargas |
| lerobot/pi05_base | no disponible en esta ficha | no disponible | VLA general base para ajuste fino | no disponible en esta ficha | Hugging Face (modelo base) |
| Otras politicas LeRobot (p. ej. ACT, Diffusion Policy) | no disponible | no disponible | Manipulacion por imitacion | variable | Hugging Face / LeRobot |

La comparacion cuantitativa con alternativas no es posible: no hay benchmarks publicados para esta politica ni datos de rendimiento de los modelos comparables en la informacion disponible.

## Limitaciones y advertencias

- Especializacion extrema: la politica solo se ha entrenado para la tarea cubo-taza con un robot so_follower y dos camaras concretas; fuera de ese montaje su comportamiento no esta garantizado.
- Sin evaluacion publicada: no hay tasas de exito ni pruebas de robustez, por lo que no debe asumirse un rendimiento en produccion.
- Dataset pequeno: 251 episodios y 72.107 frames son insuficientes para cubrir variaciones amplias de iluminacion, posiciones de objetos o distractores.
- Riesgo de sobreajuste al entorno de grabacion: cambios en la camara, la mesa o el robot pueden degradar la politica.
- Dependencia de nombres de camaras: los nombres de las camaras deben coincidir con las claves de observacion (`top`, `wrist`) o la inferencia fallara.
- Idiomas: no hay informacion sobre soporte multilingue; las instrucciones de tarea del dataset estan en ingles.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias ni soporte; conviene revisar tambien las condiciones de los modelos y datasets base.
- Sin datos de cuantizacion ni de consumo de memoria publicados: el despliegue en hardware limitado requiere pruebas propias.
- No apto para tareas de lenguaje general, codigo, matematicas o conversacion: no es un LLM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/filesmuggler/pi05_cube_cup
- Modelo base: https://huggingface.co/lerobot/pi05_base
- Dataset de entrenamiento: https://huggingface.co/datasets/filesmuggler/experiment-cube-cup-diagonal-merged-250
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=filesmuggler/experiment-cube-cup-diagonal-merged-250
- Blog de pi0.5 (Physical Intelligence): https://www.physicalintelligence.company/blog/pi05
- Repositorio OpenPI: https://github.com/Physical-Intelligence/openpi
- LeRobot en GitHub: https://github.com/huggingface/lerobot
- Guia de pi05 en LeRobot: https://huggingface.co/docs/lerobot/main/en/pi05
- Documentacion de LeRobot: https://huggingface.co/docs/lerobot/index
- Instalacion de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guia de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabacion de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Referencia de comandos CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentacion de inferencia: https://huggingface.co/docs/lerobot/main/en/inference
