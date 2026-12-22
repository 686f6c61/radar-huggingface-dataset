# muacha/pi05_real-twin_side_core14_t14_ep140-1260_rgb-v3

## Resumen

`pi05_real-twin_side_core14_t14_ep140-1260_rgb-v3` es una política de visión-lenguaje-acción (VLA) basada en pi0.5, publicada por el usuario `muacha` en Hugging Face y orientada a control robótico de escritorio. El modelo está entrenado para ejecutar 14 tareas de manipulación sobre un brazo Franka FR3 usando una única cámara RGB lateral, sin cámara de muñeca, lo que simplifica notablemente el hardware de percepción necesario en la celda robótica.

Su rasgo diferencial es la estrategia de datos: solo un 10 % de los episodios de entrenamiento son reales (140 episodios teleoperados) y el 90 % restante (1.260 episodios) procede de un gemelo digital en MuJoCo con iluminación, materiales y pose inicial aleatorizados. El modelo se compara en la tesis PolarBench con `muacha/pi05_real_side_core14_t14_ep657_rgb-v3`, la misma receta entrenada íntegramente con datos reales.

El repositorio ocupa 12,4 GB y se distribuye bajo licencia Gemma, con código de inferencia incluido para el stack público `openpi`. Es relevante ahora porque explora si el entrenamiento con datos sintéticos de gemelo digital puede reducir el coste de recolección real en políticas VLA, un cuello de botella habitual en robótica de manipulación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA pi0.5 (política de visión-lenguaje-acción sobre backbone PaliGemma) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (entrada de imagen 224 x 224; estado 7-D en el prompt) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Gemma |
| Formato de pesos | no disponible (repo de 12,4 GB con script `rgb_v3.py` y pesos para `openpi`) |

## Arquitectura y entrenamiento

El modelo parte de `pi05_base` y entrena todos los pesos. La entrada visual es una imagen lateral de 224 x 224 píxeles; el estado del robot (posición, vector de rotación y pinza, 7 dimensiones) se inyecta en el prompt textual junto con la instrucción en lenguaje natural. La salida es un tensor de acciones de forma (10, 8): diez objetivos absolutos de 0,1 s (10 Hz) con posición `x y z`, cuaternión `qx qy qz qw` y apertura de pinza en [0, 1].

El entrenamiento usa 1.400 episodios a 10 Hz, 100 por tarea: 10 episodios reales teleoperados por tarea (140 en total, muestreados con semilla 42 de los datasets `yuan1119/many_tasks_rgbdp_10fps_d435if_mu_comp` y `yuan1119/many_tasks_rgbdp_10fps_d455old_mu_comp`) y 90 episodios sintéticos por tarea (1.260, del dataset `muacha/stc_franka_twin_synth_core14`, generados con un experto scriptado en un gemelo MuJoCo de la celda). Se reservan 20 episodios reales para evaluación, los mismos que en el modelo entrenado solo con datos reales.

El schedule es de 30.000 actualizaciones con batch 128, 1.000 pasos de warm-up y learning rate constante de 5e-5, optimizador AdamW, clipping de gradiente a 1.0 y semilla 42. El muestreo equilibra las tareas y selecciona un episodio de cada una, de modo que aproximadamente el 10 % de las muestras son reales. La única aumentación aplicada es color jitter. Los pesos publicados corresponden a la media móvil exponencial (0,999) tras la última actualización.

## Capacidades

- Generación de acciones de manipulación a 10 Hz para 14 tareas de escritorio sobre Franka FR3.
- Control de pinza discrecional mediante umbral 0,5 sobre el valor continuo de apertura (1 = abierta).
- Comprensión de instrucciones en inglés con 14 formulaciones exactas predefinidas (por ejemplo, "put the lid on the pot" o "open the oven").
- Percepción con una sola cámara RGB lateral; no requiere cámara de muñeca.
- Calibración de cámara configurable por línea de comandos (`d455_current`, `d455`, `d435if`) o mediante fichero JSON externo con intrínsecos y transformación cámara-base.
- Servidor WebSocket con cliente Python (`openpi_client.websocket_client_policy`) para integración remota.
- Autotest (`selftest`) que compara la salida de la máquina local con acciones de referencia del código de entrenamiento.
- No se documentan capacidades de tool calling, agentes multi-paso, visión general, audio ni modos de razonamiento extendido.

## Casos de uso

- Automatización de tareas de pick-and-place en laboratorio: el modelo ejecuta las 14 tareas entrenadas enviando observaciones a 10 Hz y reproduciendo los diez objetivos de acción devueltos por cada inferencia, con latencia de unos 0,2 s en A100.
- Validación de pipelines de datos sintéticos: sirve como referencia para medir cuánto rendimiento se pierde al sustituir el 90 % de los episodios reales por episodios de gemelo digital, comparándolo con `pi05_real_side_core14_t14_ep657_rgb-v3`.
- Investigación en sim-to-real para robótica de manipulación: permite estudiar la transferencia de políticas entrenadas con MuJoCo y renderizado aleatorizado a un brazo Franka FR3 físico.
- Prototipado de celdas robóticas con hardware mínimo: al necesitar solo una cámara lateral y un estado de 7 dimensiones, es adecuado para montajes donde no cabe una cámara de muñeca o donde el presupuesto de sensores es reducido.
- Evaluación comparativa de calibraciones de cámara: el servidor permite cambiar entre `d455_current`, `d455` y `d435if`, o pasar una calibración JSON propia, lo que facilita estudiar la sensibilidad del modelo a errores de extrínsecos.
- Integración en servidores de inferencia remotos: el servidor WebSocket escucha en `127.0.0.1:8000` (con opción `--host 0.0.0.0` para redes de confianza), lo que permite desacoplar el cliente robótico del nodo GPU.
- Docencia y reproducción de experimentos: el autotest y el pin exacto del commit de `openpi` (`215abfb217dbac7d5f1273282331b9b1866c0479`) facilitan reproducir el entorno y verificar que la inferencia coincide con las acciones de referencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que el modelo se compara en la tesis PolarBench con `muacha/pi05_real_side_core14_t14_ep657_rgb-v3` sobre el robot real, pero no incluye cifras de éxito ni métricas numéricas en la información proporcionada.

## Requisitos de hardware

- VRAM estimada: aproximadamente 18 GB libres en GPU NVIDIA, según la model card.
- GPU recomendadas: NVIDIA A100 (único hardware en el que se ha probado el autotest). En tarjetas más recientes como la RTX 5090, el autotest indica si la versión fijada de JAX funciona.
- Cabe en GPU de consumo: no confirmado; el requisito de 18 GB libres apunta a tarjetas de gama alta con al menos 24 GB, pero no se documenta ninguna prueba en RTX 4090 u otras consumer.
- Disco: unos 25 GB (12 GB de modelo y 8 GB de entorno Python, según la model card).
- Sistema operativo y dependencias: Linux, `uv` y el repositorio `openpi` en el commit `215abfb217dbac7d5f1273282331b9b1866c0479`.
- Despliegue: servidor propio `rgb_v3.py serve` con cliente WebSocket de `openpi_client`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia: aproximadamente 0,2 s por petición en A100, tras el calentamiento y compilación iniciales.
- Variables de entorno relevantes: `XLA_PYTHON_CLIENT_PREALLOCATE=false`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `muacha/pi05_real-twin_side_core14_t14_ep140-1260_rgb-v3` | no disponible | no disponible | no disponible (comparado en PolarBench, sin cifras publicadas) | Gemma | Hugging Face, 0 descargas, 0 likes |
| `muacha/pi05_real_side_core14_t14_ep657_rgb-v3` | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| `pi05_base` | no disponible | no disponible | no disponible | no disponible | Referenciado como punto de partida del entrenamiento |

## Limitaciones y advertencias

- El modelo no ha sido probado todavía en un robot real; la model card recomienda hacer los primeros rollouts despacio, con límites de fuerza activados y con la mano sobre el botón de parada.
- Solo acepta las 14 formulaciones de instrucción exactas listadas; el servidor emite un aviso para cualquier otra.
- La imagen debe ser el fotograma lateral completo: se permite redimensionar, pero no recortar ni rellenar.
- La deformación de la imagen es exacta a 5 cm por encima del plano base del robot, por lo que el resultado depende de que la altura de la mesa se mantenga.
- El estado de 15 valores incluye `fx fy fz tx ty tz` que el modelo ignora; enviar valores incorrectos en esos campos no debería afectar, pero conviene mantener el formato.
- Los objetivos de acción son absolutos y ya están decodificados respecto a la pose enviada; no deben sumarse a la pose actual.
- La calibración de cámara es crítica: usar `d455_current` o `d455` según el montaje real (unos 4° de diferencia) o pasar una calibración JSON propia si la cámara se ha movido.
- La licencia Gemma impone sus propios términos de uso; deben revisarse antes de cualquier despliegue comercial.
- El muestreo de entrenamiento hace que solo el 10 % de las muestras sean reales, lo que puede introducir sesgo hacia las condiciones del gemelo digital (iluminación, materiales y pose inicial aleatorizados) frente a la variabilidad del entorno físico.
- No se dispone de información sobre sesgos, tasas de alucinación, idiomas soportados ni cuantizaciones disponibles.
- El autotest solo se ha validado en A100; en GPU más recientes la compatibilidad de la versión fijada de JAX no está garantizada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/muacha/pi05_real-twin_side_core14_t14_ep140-1260_rgb-v3
- Modelo de comparación (solo datos reales): https://huggingface.co/muacha/pi05_real_side_core14_t14_ep657_rgb-v3
- Dataset sintético: https://huggingface.co/datasets/muacha/stc_franka_twin_synth_core14
- Dataset real (acceso bajo petición al propietario): `yuan1119/many_tasks_rgbdp_10fps_d435if_mu_comp`
- Dataset real (acceso bajo petición al propietario): `yuan1119/many_tasks_rgbdp_10fps_d455old_mu_comp`
- Repositorio openpi: https://github.com/Physical-Intelligence/openpi
- Documentación de uv: https://docs.astral.sh/uv/
