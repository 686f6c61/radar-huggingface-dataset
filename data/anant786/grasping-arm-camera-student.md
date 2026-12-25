# ANANT786/grasping-arm-camera-student

## Resumen

`grasping-arm-camera-student` es una politica neuronal pequena (111 000 parametros) para el control de un brazo robotico Franka Panda simulado en MuJoCo, tarea de agarre de un cubo. El modelo recibe unicamente una imagen RGB-D de 64x64 pixeles junto con 22 valores de estado articular y de la pinza, y produce cuatro acciones a 20 Hz que mueven la mano en x, y, z (hasta 3 cm por paso) y abren o cierran el gripper. La peculiaridad principal es que nunca observa la posicion exacta del cubo, a diferencia de su profesor.

Lo desarrolla Anant Srivastav (usuario ANANT786) y esta catalogado en Hugging Face con pipeline `robotics`. Se entreno mediante DAgger (10 iteraciones, unas 30 000 muestras etiquetadas) destilando un profesor PPO entrenado con Reinforcement Learning sobre escenas aleatorizadas. El profesor se selecciono en el paso 230 400 de una ejecucion de 20 millones de pasos de PPO.

Su relevancia actual reside en la demostracion de que una politica tipo "student" de vision reducida (64x64) y bajo coste computacional puede alcanzar tasas de exito comparables al profesor con observacion privilegiada, incluso bajo camara ruidosa (99,6 % frente a 100 % del profesor con camara limpia). Es un caso de estudio limpio de aprendizaje por imitacion con ruido de observacion controlado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de politica: 3 convoluciones + spatial softmax (32 keypoints de imagen) + MLP de 2 capas |
| Parametros totales | 111 000 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (politica de control a 20 Hz, sin memoria de contexto) |
| Tipos de cuantizacion | No disponible (pesos en safetensors sin cuantizar) |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | MIT (codigo y pesos); modelo Panda de MuJoCo Menagerie bajo Apache-2.0 |
| Formato de pesos | safetensors (incluye `student.safetensors` y `teacher.safetensors`) |

## Arquitectura y entrenamiento

La politica recibe como entrada una imagen RGB-D de 64x64 y 22 numeros de estado del brazo: posiciones y velocidades articulares, anchura y comando de la pinza, posicion de la mano y desplazamiento del objetivo. Esos 22 valores junto con 2752 pixeles (64*64*3 canales de color y profundidad) entran a tres capas convolucionales; las mapas resultantes se reducen con una capa de spatial softmax a 32 keypoints de imagen, que se concatenan con la informacion articular y se procesan en un MLP de dos capas. La salida son cuatro numeros en [-1, 1] a 20 Hz: velocidad de la mano en x, y, z (hasta 3 cm por paso) y comando de apertura/cierre de la pinza.

El entrenamiento hace uso de dos politicas. La primera, un profesor PPO que tiene acceso a la posicion exacta del cubo y vive en `teacher.safetensors` (con actor y critico); se entreno en escenas aleatorizadas y su checkpoint proviene del paso 230 400 de una ejecucion de 20 millones de pasos, seleccionado en episodios de validacion independientes. La segunda, el alumno, se entrena con DAgger: 10 iteraciones que acumulan unas 30 000 muestras etiquetadas, con mezcla al 50 % de imagenes limpias y ruidosas. El ruido simulado en camara incluye jitter de profundidad de 1 cm, 5 % de pixeles de profundidad muertos y grano de color. El checkpoint final tambien se selecciono en episodios de validacion separados.

## Capacidades

- Control de agarre simulado sobre un unico cubo en una mesa plana, a partir de percepcion visual RGB-D de baja resolucion.
- Toma de acciones continuas de movimiento tridimensional de la mano (hasta 3 cm por paso) y apertura/cierre del gripper a 20 Hz.
- Inferencia robusta frente de cámara ruidosa: jitter de profundidad (1 cm), 5 % de pixeles muertos y grano de color.
- Generalizacion parcial a cubos girados hasta 45 grados no vistos en entrenamiento (91,4 % de exito con camara limpia).
- Generalizacion a escenas aleatorizadas con cubos de 3-5 cm, masas de 20-300 g, friccion 0,5-1,2 y color, iluminacion y posicion de camara variables.
- No dispone de capacidades de lenguaje, tool calling, agentes, vision general ni audio.
- No puede girar la muneca: la accion de rotacion no esta en el espacio de salida.

## Casos de uso

- Investigacion en destilacion de politicas: como referencia reproducible para comparar DAgger frente a otras tecnicas de imitacion en un entorno MuJoCo minimo (10 iteraciones, ~30k muestras), permitiendo medir el efecto del ruido de observacion en el rendimiento final.
- Punto de partida para entrenar politicas de agarre en simulacion: su arquitectura compacta (111k parametros) y su codigo MIT permiten reentrenar con otras condiciones de mesa, iluminacion o camara sin grandes requisitos de GPU.
- Evaluacion de robustez a ruido sensorial: el hecho de que el alumno entrenado con imagenes ruidosas alcance 99,6 % frente al 94,0 % del entrenado solo con imagenes limpias lo convierte en un caso de estudio para diseno de curricula de ruido.
- Prototipado de pipelines de control visual en tiempo real: la inferencia a 20 Hz sobre imagenes de 64x64 con 111k parametros corre holgadamente en CPU, sirviendo como caja de arena para integrar vision y control en un unico bucle.
- Docencia y demostraciones sobre aprendizaje por reforzamiento e imitacion: el repositorio incluye el informe `docs/REPORT.md` con lo que fallo y por que, junto con el GIF de cuatro episodios, lo que facilita explicar conceptos como profesor privilegiado, DAgger y spatial softmax.
- Benchmark de politicas basadas en imagen frente a politicas con estado privilegiado: el profesor (que ve la posicion del cubo) sirve como referencia superior (100 %) y el alumno como referencia practica, permitiendo cuantificar la brecha entre ambos.
- Generacion de datos etiquetados para aprendizaje supervisado: la salida del profesor PPO puede utilizarse como fuente de etiquetas para entrenar otros alumnos con arquitecturas alternativas.

## Benchmarks y rendimiento

Resultados sobre 500 episodios de test fijos con escenas aleatorizadas (cubos 3-5 cm, 20-300 g, friccion 0,5-1,2, color, iluminacion y camara aleatorios). Exito = cubo sostenido 10 cm por encima de su posicion inicial durante 1 segundo. Intervalos de confianza al 95 % entre parentesis.

| Politica | Camara limpia | Camara ruidosa |
|---|---|---|
| Profesor PPO (ve posicion del cubo) | 100 % (99,2-100 %) | no aplica (sin camara) |
| **Este alumno (mitad limpia, mitad ruidosa)** | **100 % (99,2-100 %)** | **99,6 % (98,6-99,9 %)** |
| Misma receta, solo imagenes limpias | 99,4 % (98,3-99,8 %) | 94,0 % (91,6-95,8 %) |
| Misma receta, solo imagenes ruidosas | 99,6 % (98,6-99,9 %) | 98,6 % (97,1-99,3 %) |
| Imagenes limpias, profesor heuristico | 98,2 % (96,6-99,1 %) | 74,0 % (70,0-77,7 %) |

Resultados adicionales:

| Prueba | Resultado |
|---|---|
| Cubos girados hasta 45 grados (no entrenado), camara limpia | 91,4 % (88,6-93,6 %) |
| Version con muneca rotatoria sobre cubos girados | 66,2 % |
| Empuje previo del cubo (solo version con imagenes limpias) | 79,4 % |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con cifra oficial; con 111 000 parametros en precision de 32 bits los pesos ocupan aproximadamente 0,45 MB, dominando la memoria de activaciones por la imagen de 64x64.
- GPU recomendadas: cualquiera, incluidas GPU de escritorio de gama baja; el modelo esta disenado para inferencia en tiempo real a 20 Hz sin requisitos de acelerador.
- Cabe en GPU de consumo: si, en cualquier tarjeta consumer (RTX 30xx/40xx o superiores) y tambien en CPU.
- Opciones de despliegue: el repositorio proporciona `example.py` con `safetensors` y `huggingface_hub`; no se documenta integracion con vLLM, llama.cpp, Ollama ni TGI (no aplican a una politica de control).
- Latencia y throughput estimados: no disponibles cifrados; la frecuencia de control es de 20 Hz.

## Comparativa con modelos similares

No se han publicado comparativas con modelos publicos equivalentes en la informacion disponible. La propia model card si proporciona referencias internas de ablacion (misma receta entrenada con distintas mezclas de ruido y profesor heuristico), recogidas en la tabla de benchmarks.

| Alternativa | Parametros | Contexto | Rendimiento camara ruidosa | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Profesor PPO (este repo) | no disponible | no aplica | no aplica (no usa camara) | MIT | publicado (`teacher.safetensors`) |
| Mismo alumno, solo imagenes limpias | 111k | no aplica | 94,0 % | no disponible (no publicado) | no publicado |
| Mismo alumno, solo imagenes ruidosas | 111k | no aplica | 98,6 % | no disponible (no publicado) | no publicado |
| Alumno con profesor heuristico | no disponible | no aplica | 74,0 % | no disponible (no publicado) | no publicado |

## Limitaciones y advertencias

- Solo simulacion: nunca se ha ejecutado en un robot real y no es seguro usarlo en uno.
- Un unico cubo y una unica mesa, sin desorden y con movimientos de camara pequenos; se espera fallo en otras escenas.
- Una sola semilla de entrenamiento para esta receta (la version con imagenes limpias se probo con dos semillas: 99,4 % y 99,0 %).
- Los empujes son un punto debil conocido: la version con imagenes limpias cae al 79,4 % si el cubo se empuja antes del agarre, y este alumno no se probo en ese escenario.
- No se ha probado con cilindros ni con tamanos de cubo no vistos.
- No puede girar la muneca; la version con muneca rotatoria rindio peor (66,2 %) sobre cubos girados.
- No maneja lenguaje ni instrucciones textuales; sus salidas son solo acciones continuas.
- Licencia MIT para codigo y pesos; el modelo Panda de MuJoCo Menagerie en el repositorio GitHub lleva Apache-2.0, por lo que debe respetarse su atribucion.
- La model card advierte que el desarrollo se realizo en gran parte con un agente de programacion (Claude), bajo direccion humana.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ANANT786/grasping-arm-camera-student
- Repositorio de codigo: https://github.com/Anant-srivastav/grasping-arm-rl
- Informe con fallos y analisis: https://github.com/Anant-srivastav/grasping-arm-rl/blob/main/docs/REPORT.md
- Script de ejemplo: https://huggingface.co/ANANT786/grasping-arm-camera-student/resolve/main/example.py
