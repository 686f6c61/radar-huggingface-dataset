# cagataydev/microduck-vla-043-simon-says

## Resumen

MicroDuck VLA 043 (Simon Says) es un modelo de vision-language-action (VLA) de investigacion para robotica, desarrollado por el usuario cagataydev. Resuelve una tarea muy concreta: un robot simulado debe desplazarse hasta un marcador de suelo de un color nombrado en la instruccion, pero solo cuando la orden empieza por la coletilla "Simon says". Se trata de un experimento de imitacion supervisada en simulacion que aprende un controlador de alto nivel (waypoint planar y confianza de movimiento) a partir de ejemplos sinteticos.

El modelo es deliberadamente minimo: la model card indica 20.420 parametros entrenados desde cero (los metadatos del Hub reportan 25.028 parametros de pesos). Recibe una imagen RGB cenital sintetica de 48x48 pixeles que cubre un cuadrado de 1,8 m alrededor del robot y una instruccion en ingles tokenizada. Un encoder convolucional aprende una mascara por color, un GRU lee la instruccion, selecciona una caracteristica visual y predice un desplazamiento y un permiso de movimiento. La salida es un waypoint de alto nivel que un controlador externo (la marcha VelStand congelada) convierte en comandos a 50 Hz.

Su relevancia es metodologica mas que de producto: demuestra que un controlador diminuto y entrenado desde cero puede resolver una tarea condicional (seguir la orden solo si la instruccion lo autoriza) con 32/32 aciertos en simulacion, y publica de forma transparente pruebas de ablacion de modalidades, estres de iluminacion y oclusion. No hay validacion en hardware real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder convolucional (mascara por color) + GRU sobre texto tokenizado; salida de waypoint planar y confianza de movimiento |
| Parametros totales | 20.420 (segun model card); 25.028 segun metadatos de pesos del Hub |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (vocabulario restringido, instrucciones cortas en ingles) |
| Tipos de cuantizacion | no disponible (pesos safetensors en precision de entrenamiento) |
| Idiomas soportados | Ingles (gramatica muy restringida) |
| Licencia | MIT para pesos y codigo de la politica; componentes del simulador bajo CC BY-NC-SA 4.0 |
| Formato de pesos | safetensors (model.safetensors), libreria PyTorch |

## Arquitectura y entrenamiento

La politica es una red pequena con dos ramas de entrada: una imagen RGB cenital de 48x48 pixeles (vista calibrada de arriba hacia abajo, con el robot enmascarado) y una instruccion en ingles tokenizada. La rama visual es un encoder convolucional que aprende una mascara por cada color de marcador; la rama de lenguaje es un GRU que lee la instruccion y selecciona la caracteristica visual relevante. La cabeza de salida predice un offset (waypoint planar) y una probabilidad de permiso de movimiento, con un umbral de movimiento de 0,60. La salida no son comandos motores directos: el host convierte el desplazamiento predicho en velocidad y guinada usando el rumbo del robot y alimenta la marcha VelStand congelada a 50 Hz; el simulador MuJoCo integra la fisica a 200 Hz y el host solicita waypoints a 10 Hz.

El entrenamiento es imitacion supervisada desde cero, con objetivos auxiliares de mascara y de lenguaje. La model card indica una ejecucion de 2.000 pasos en una NVIDIA A10G que genero 192.000 ejemplos sinteticos de entrenamiento, con seleccion del paso 2.000 por validacion. El generador de escenas produce cuatro discos de colores en el suelo (tres para la variante Lost and Found). No se menciona RLHF ni DPO. Como innovacion practica, el autor publica ablaciones que miden si ambas modalidades aportan informacion (desplazando imagenes o prompts) y un script opcional de compensacion de exposicion que duplica la intensidad del recorte cuando la mediana cae por debajo de 0,15.

## Capacidades

- Decision condicional de movimiento: solo emite orden de desplazamiento si la instruccion empieza por "Simon says"; en caso contrario debe mantener posicion.
- Seleccion de objetivo por color: identifica el disco de suelo nombrado en la instruccion entre los presentes en la escena.
- Prediccion de waypoint planar: estima un desplazamiento en el plano a partir de la vista cenital.
- Control de retencion: emite cero comandos de caminata cuando la instruccion no autoriza moverse.
- Comprension de instrucciones en ingles con vocabulario restringido (verbos y sustantivos de color).
- Robustez parcial a iluminacion y oclusion: con compensacion de exposicion opcional, mantiene 1.536/1.536 aciertos en condiciones de iluminacion degradada; una franja vertical de seis pixeles simula obstruccion parcial.
- No soporta tool calling, function calling, agentes multi-paso, vision general, audio ni razonamiento abierto.

## Casos de uso

- Investigacion en aprendizaje por imitacion para robotica: sirve como banco de pruebas minimo para estudiar como una politica pequena combina vision y lenguaje en tareas de navegacion condicional, con codigo de entrenamiento y evaluacion reproducible.
- Validacion de pipelines de simulacion: el repositorio incluye evaluador y pruebas de estres (vla_eval.py, vla_stress.py) que permiten verificar el comportamiento de la politica frente a cambios de iluminacion u oclusion antes de escalar a modelos mayores.
- Estudio de ablaciones de modalidad: las pruebas de imagenes y prompts desplazados permiten cuantificar la contribucion de cada entrada (por ejemplo, 1.536 aciertos con emparejamiento original frente a 792 con imagenes desplazadas y 510 con prompts desplazados), util para disenar experimentos de interpretabilidad.
- Control de alto nivel en robots caminantes simulados: el modelo produce waypoints que un controlador de marcha congelado (VelStand) convierte en comandos, lo que permite integrar una capa cognitiva ligera sobre un controlador locomotor ya existente.
- Docencia y formacion en VLA: por su tamano (unos 20.000 parametros) y su entrenamiento de 2.000 pasos en una sola GPU A10G, es adecuado para demostrar el ciclo completo de generacion de datos sinteticos, entrenamiento, evaluacion y analisis de fallos.
- Pruebas de seguridad condicional en simulacion: la tarea "Simon says" modela el respeto a una condicion de autorizacion en la instruccion, util como caso de estudio de comportamiento condicional antes de trasladar ideas a sistemas reales.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Aciertos en simulacion (16 layouts x 2 instrucciones) | 32/32 (16 approach, 16 hold) |
| Distancia final media en approach | 4,7 cm (umbral de exito: 8,5 cm) |
| Deriva maxima en hold | 0,1 cm (umbral: menos de 2 cm) |
| Condicion de exito adicional | Eje vertical del tronco por encima de 0,75 |
| Emparejamiento original (1.536 ejemplos no vistos) | 1.536 aciertos, 0 falsos movimientos |
| Imagenes desplazadas una posicion | 792 aciertos, 0 falsos movimientos |
| Prompts desplazados una posicion | 510 aciertos, 369 falsos movimientos |
| Iluminacion original | 1.536 aciertos sin correccion |
| Media luminosidad | 834 sin correccion, 1.536 con correccion |
| Luminosidad 40-80% | 1.174 sin correccion, 1.518 con correccion |
| Franja central (oclusion) | 1.443 aciertos, 0 falsos movimientos |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible; las metricas anteriores son especificas de la tarea simulada.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; con unos 20.000-25.000 parametros y una entrada de 48x48 pixeles, el modelo cabe holgadamente en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: cualquier GPU moderna es suficiente; el entrenamiento se realizo en una NVIDIA A10G durante 2.000 pasos.
- Cabe en GPU consumer: si, en practicamente cualquier tarjeta (RTX 4090, RTX 3060, integradas) y en CPU.
- Opciones de despliegue: inferencia PyTorch directa con el codigo del repositorio (vla_policy.py); la model card advierte de que el cargador ONNX estandar del dashboard espera un formato de entrada distinto. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles de forma explicita; el bucle de control solicita waypoints a 10 Hz, la marcha se ejecuta a 50 Hz y MuJoCo integra a 200 Hz, lo que sugiere que la inferencia es muy rapida en relacion con el bucle de control.
- Dependencias: Python 3.12, requirements.txt del repositorio, simulador MuJoCo con el modelo duck.xml y parametros de servo incluidos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MicroDuck VLA 043 (Simon Says) | 20.420 (card) / 25.028 (Hub) | Imagen 48x48 + instruccion corta en ingles | Waypoint planar condicional en simulacion | MIT (pesos y politica); simulador CC BY-NC-SA 4.0 | Hugging Face |
| MicroDuck VLA (coleccion del autor) | no disponible | no disponible | Variantes VLA de simulacion sobre MicroDuck | no disponible | Coleccion en Hugging Face |
| VelStand (pollen-robotics/microduck-policies) | no disponible | no disponible | Marcha / controlador locomotor congelado | no disponible | Hugging Face |
| Politicas VLA generalistas de robotica | ordenes de magnitud mayores | vision + lenguaje abierto | manipulacion y navegacion general | variable | variable |

La comparativa con modelos VLA generalistas no es directa: MicroDuck VLA 043 es un controlador de juguete para una tarea unica en simulacion, no un modelo de proposito general. No se dispone de datos de benchmarks comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Alcance muy restringido: solo cubre una gramatica pequena en ingles y cuatro colores sinteticos; no hay comprension de lenguaje abierto.
- Entradas sinteticas: requiere una vista cenital calibrada con el robot enmascarado y marcadores de suelo proyectados; no hay camara en vivo, captura de voz, agarre, evitacion de obstaculos ni calibracion a una arena real.
- Sin validacion en hardware: la model card indica explicitamente que no hay pruebas fisicas y recomienda mantener el experimento en simulacion.
- Dependencia de un controlador externo: la salida es un waypoint de alto nivel con umbral de movimiento de 0,60 que necesita la marcha VelStand congelada; no es un controlador autonomo.
- Riesgo de fallo ante cambios de iluminacion: sin la compensacion de exposicion opcional, los aciertos caen de 1.536 a 834 con media luminosidad y a 1.174 en el rango 40-80%; la regla de compensacion asume la paleta sintetica del suelo.
- Sensibilidad a desalineacion de entradas: con prompts desplazados se producen 369 falsos movimientos, lo que indica que la condicion "Simon says" puede romperse si el emparejamiento texto-imagen no es correcto.
- Restricciones de licencia: los pesos y la politica son MIT, pero el simulador incluye geometria de Pollen Robotics bajo CC BY-NC-SA 4.0 con restriccion no comercial; hay que revisar los creditos antes de uso comercial del entorno.
- Compatibilidad: el cargador ONNX estandar del dashboard espera un formato de entrada diferente, por lo que la integracion directa puede requerir adaptaciones.
- Sesgos: no se documentan sesgos especificos, pero el modelo solo ha visto escenas sinteticas generadas por el autor, con colores y disposiciones limitados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cagataydev/microduck-vla-043-simon-says
- Coleccion MicroDuck VLA: https://huggingface.co/collections/cagataydev/microduck-vla-6b25d25d4f572e3dc34f0d03
- Pesos: https://huggingface.co/cagataydev/microduck-vla-043-simon-says/resolve/main/model.safetensors
- Video de replay: https://huggingface.co/cagataydev/microduck-vla-043-simon-says/resolve/main/replay.mp4
- Poster: https://huggingface.co/cagataydev/microduck-vla-043-simon-says/resolve/main/poster.jpg
- Trials: https://huggingface.co/cagataydev/microduck-vla-043-simon-says/resolve/main/trials.json
- Pruebas de iluminacion: https://huggingface.co/cagataydev/microduck-vla-043-simon-says/resolve/main/stress.json
- Metricas de entrenamiento: https://huggingface.co/cagataydev/microduck-vla-043-simon-says/resolve/main/metrics.json
- Checksums: https://huggingface.co/cagataydev/microduck-vla-043-simon-says/resolve/main/SHA256SUMS
- Politica: https://huggingface.co/cagataydev/microduck-vla-043-simon-says/resolve/main/vla_policy.py
- Generador y entrenamiento: https://huggingface.co/cagataydev/microduck-vla-043-simon-says/resolve/main/vla_train.py
- Evaluacion: https://huggingface.co/cagataydev/microduck-vla-043-simon-says/resolve/main/vla_eval.py
- Pruebas de estres: https://huggingface.co/cagataydev/microduck-vla-043-simon-says/resolve/main/vla_stress.py
- Compensacion de exposicion: https://huggingface.co/cagataydev/microduck-vla-043-simon-says/resolve/main/vla_exposure.py
- Modelo del robot en el simulador: https://huggingface.co/cagataydev/microduck-vla-043-simon-says/resolve/main/app/physics/duck.xml
- Parametros de servo: https://huggingface.co/cagataydev/microduck-vla-043-simon-says/resolve/main/app/physics/servos.json
- Creditos y licencias de componentes: https://huggingface.co/cagataydev/microduck-vla-043-simon-says/resolve/main/licenses/README.md
- Licencia MIT: https://huggingface.co/cagataydev/microduck-vla-043-simon-says/resolve/main/LICENSE
- Marcha VelStand (dependencia): https://huggingface.co/pollen-robotics/microduck-policies
- Repositorio MicroDuck RL de Pollen Robotics: https://github.com/pollen-robotics/microduck_rl
- Licencia CC BY-NC-SA 4.0: https://creativecommons.org/licenses/by-nc-sa/4.0/
