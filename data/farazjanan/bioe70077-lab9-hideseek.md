# farazjanan/bioe70077-lab9-hideseek

## Resumen

Hide and Seek es un modelo de aprendizaje por refuerzo multiagente entrenado para jugar al clasico juego de escondite en un patio 2D. Lo desarrolla el Dr. Faraz Janan en el Imperial College London como parte del laboratorio 9 de la asignatura BIOE70077. No es un modelo de lenguaje, sino una politica de control entrenada con PPO multiagente en PyTorch: dos equipos (dos escondedores y dos buscadores) operan en un entorno propio con cajas, una rampa y una habitacion con puerta.

El modelo se distribuye como un unico checkpoint de 338 KB (`model/hideseek_ppo.pt`) acompanado del codigo del entorno (`hs_env.py`) y del entrenamiento (`train.py`). Cada equipo dispone de una red con critico centralizado que observa el estado completo, con tamano oculto de 128 y activacion tanh. El entrenamiento duro 13,5 horas en una NVIDIA Quadro RTX 6000 de 24 GB, con 5.645 iteraciones y 5,78 millones de episodios.

Es relevante como material docente y como ejemplo reproducible de PPO multiagente a pequena escala, no como modelo de produccion. El propio autor advierte que esta ejecucion no reprodujo las fases emergentes del trabajo publicado de hide-and-seek: los escondedores no aprendieron a bloquear la puerta ni a bloquear la rampa, y solo aparecio la fase de persecucion, ya presente en el arranque aleatorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal densa (MLP) con tamano oculto 128 y activacion tanh; una red por equipo con critico centralizado |
| Parametros totales | no disponible (checkpoint de 338 KB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; episodios de 120 pasos |
| Tipos de cuantizacion | no disponible (checkpoint PyTorch en coma flotante) |
| Idiomas soportados | no aplica (no es un modelo de lenguaje) |
| Licencia | CC BY 4.0 para los pesos; MIT para el codigo |
| Formato de pesos | PyTorch (`.pt`) |

## Arquitectura y entrenamiento

La arquitectura es una red neuronal totalmente conectada de tamano oculto 128 con activacion tanh, entrenada con PPO multiagente implementado desde cero en PyTorch (sin libreria de RL externa). Cada equipo (escondedores y buscadores) tiene su propia red y comparte un critico centralizado que ve el estado global. El entorno es un patio 2D por lotes escrito en PyTorch (`hs_env.py`): dos escondedores, dos buscadores, tres cajas, una rampa y una habitacion con puerta; 120 pasos por episodio y buscadores congelados durante los primeros 40.

Los hiperparametros del entrenamiento son: 1.024 entornos en paralelo, 4 epocas, 4 minibatches, gamma 0,99, GAE lambda 0,95, clip 0,2, tasa de aprendizaje 0,0003, coeficiente de entropia 0,01, coeficiente de valor 0,5 y recorte de gradiente 0,5. Se fijo semilla 0 para la inicializacion de la red y semilla 1 para el entorno. El entrenamiento se ejecuto en tres trabajos PBS consecutivos de 4 h 30 min (13,5 horas en total) sobre una NVIDIA Quadro RTX 6000 de 24 GB con 4 nucleos de CPU y 16 GB de memoria anfitriona, con Python 3.11.18 y torch 2.7.1+cu126. Se realizo una sola ejecucion, sin comparacion entre semillas.

## Capacidades

- Control multiagente en un entorno 2D de escondite con dos escondedores y dos buscadores.
- Persecucion y huida: los buscadores persiguen a los escondedores y estos se mueven para evitar ser vistos.
- Ocultacion basica: el resultado medido indica que los escondedores permanecen sin ser vistos el 0,75 del tiempo tras la liberacion de los buscadores.
- Interaccion con el entorno limitada: en la ejecucion publicada no se observo uso de la rampa ni bloqueo de la puerta.
- Reproducibilidad: el repositorio incluye el entorno, el codigo de entrenamiento y un script de carga y ejecucion (`load_and_run.py`).
- No soporta tool calling, agentes de lenguaje, vision, audio ni capacidades multilingues.

## Casos de uso

- Docencia en aprendizaje por refuerzo: el repositorio sirve como ejemplo completo y reproducible de PPO multiagente con critico centralizado, entorno propio y registro de metricas, adecuado para practicas de laboratorio.
- Estudio de emergencia de comportamientos: permite analizar por que no emergieron las fases de bloqueo de puerta y de rampa en una ejecucion de menor escala que el trabajo de referencia.
- Base para experimentos de escalado: el codigo del entorno y del entrenamiento puede reutilizarse para repetir el experimento con mas entornos en paralelo, mas iteraciones o varias semillas.
- Analisis de metricas de entrenamiento: el fichero `data/metrics.jsonl` (2,27 MB) permite estudiar curvas de recompensa, entropia y valor a lo largo de 5.645 iteraciones.
- Prototipado de entornos por lotes: `hs_env.py` demuestra como implementar un entorno 2D vectorizado directamente en PyTorch, reutilizable como plantilla para otros juegos multiagente.
- Verificacion de pipelines de RL: el script `load_and_run.py` permite comprobar de forma rapida que un checkpoint se carga y ejecuta un episodio completo de 120 pasos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor proporciona una unica medida de evaluacion del checkpoint final (iteracion 5.645): episodio de 120 pasos con escondedores vistos el 0,75 del tiempo tras la liberacion, buscadores atravesando la puerta 2,00 veces, rampa cruzada 0 y rampa bloqueada por los escondedores 0.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; el checkpoint ocupa 338 KB y la red es un MLP de tamano oculto 128.
- GPU recomendadas: cualquier GPU con CUDA; el entrenamiento se realizo en una NVIDIA Quadro RTX 6000 de 24 GB.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna, e incluso en CPU para inferencia.
- Opciones de despliegue: ejecucion directa con PyTorch mediante `python load_and_run.py 1`; no se contemplan vLLM, llama.cpp, Ollama ni TGI por no ser un modelo de lenguaje.
- Latencia y throughput: no disponibles; el entrenamiento completo requirio 13,5 horas para 5.645 iteraciones y 5,78 millones de episodios.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Entorno | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hide and Seek (este modelo) | PPO multiagente, MLP 128 | no disponible (338 KB) | Patio 2D propio, 120 pasos | CC BY 4.0 (pesos), MIT (codigo) | Hugging Face |
| OpenAI Hide-and-Seek (Baker et al., 2019) | PPO multiagente a gran escala | no disponible | Entorno 3D con cajas y rampas | no disponible | Publicacion y codigo asociado |
| Alternativas de RL multiagente genericas (p. ej., PettingZoo + RLlib) | Frameworks | no aplica | Multiples entornos | Apache 2.0 / MIT | Repositorios publicos |

La comparacion con el trabajo de OpenAI es la mas directa por tematica, pero este modelo opera a una escala mucho menor (una sola ejecucion, sin comparacion de semillas) y no reprodujo las fases emergentes de bloqueo de puerta ni de rampa.

## Limitaciones y advertencias

- Una sola ejecucion sin segunda semilla: no hay evidencia de robustez ni de reproducibilidad estadistica.
- No reprodujo las fases emergentes del trabajo publicado: no hubo bloqueo de puerta ni bloqueo de rampa; solo aparecio la fase de persecucion.
- Escala mucho menor que el trabajo de referencia, lo que limita cualquier conclusion sobre emergencia de comportamientos complejos.
- El checkpoint final no debe interpretarse como una politica de ocultacion sofisticada; las metricas de `data/film_numbers.json` reflejan exactamente lo medido.
- La model card advierte que los pesos, el codigo de entrenamiento y los ficheros de datos grandes se anaden en una segunda subida; hasta que aparezcan en la lista de ficheros, los tres pasos de carga y ejecucion no pueden completarse.
- No es un modelo de lenguaje: no genera texto, no razona en lenguaje natural y no soporta tool calling ni agentes.
- Licencia: los pesos son CC BY 4.0 (requiere atribucion al Dr. Faraz Janan, Imperial College London); el codigo es MIT. Verificar la compatibilidad antes de uso comercial.
- Sin datos publicados de sesgos, alucinacion o rendimiento fuera del entorno de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/farazjanan/bioe70077-lab9-hideseek
- Repositorio del curso (referenciado en la model card como origen de `experiment_cards.json`): no disponible como URL directa en la informacion proporcionada
- Trabajo de referencia sobre hide-and-seek (Baker et al., 2019): no disponible como URL directa en la informacion proporcionada
