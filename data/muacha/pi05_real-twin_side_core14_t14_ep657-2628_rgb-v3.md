# muacha/pi05_real-twin_side_core14_t14_ep657-2628_rgb-v3

## Resumen

`pi05_real-twin_side_core14_t14_ep657-2628_rgb-v3` es una politica de vision-lenguaje-accion (VLA) basada en pi0.5, desarrollada por el usuario muacha sobre el framework openpi de Physical Intelligence. Resuelve el control imitación de 14 tareas de manipulacion de sobremesa con un brazo Franka FR3, usando una unica camara RGB lateral (sin camara de muñeca) y estado del efector final como entrada, y produciendo 10 acciones absolutas a 10 Hz.

Su relevancia radica en la receta de "full co-training": combina 657 episodios reales teleguiados con 2.628 episodios sinteticos generados en un gemelo digital MuJoCo de la celula robotica (20 % real / 80 % sintetico), lo que permite evaluar el impacto del aumento de datos sinteticos en un modelo pi0.5 inicializado desde `pi05_base`. El repositorio de 12,4 GB contiene pesos en formato openpi/JAX con licencia Gemma.

El modelo esta pensado para experimentacion en investigacion robotica y **no ha sido probado todavia en un robot real**, segun advierte su propia model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA (vision-lenguaje-accion) pi0.5 de openpi, inicializada desde `pi05_base`; backbone JAX/OpenPI |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bfloat16 por defecto en JAX (no se documentan otras) |
| Idiomas soportados | no disponibles (instrucciones entrenadas unicamente en ingles, 14 frases fijas) |
| Licencia | gemma |
| Formato de pesos | openpi (JAX/Flax, gestionados por `huggingface_hub`), tamano de repo 12,4 GB |
| Entrada imagen | 1 camara RGB lateral, frame completo uint8 (H, W, 3), sin crop ni padding |
| Entrada estado | 15 valores: `x y z`, `qx qy qz qw` del efector en frame base (m), `fx fy fz tx ty tz` ignorados, `finger_0 finger_1` (m, 0.04 = abierto) |
| Salida | Tensor (10, 8) de objetivos absolutos `x y z qx qy qz qw gripper` a 10 Hz; gripper en [0,1], 1 = abierto |
| Datasets de entrenamiento | `yuan1119/many_tasks_rgbdp_10fps_d435if_mu_comp`, `yuan1119/many_tasks_rgbdp_10fps_d455old_mu_comp`, `muacha/stc_franka_twin_synth_core14` |
| Pipeline | robotics |

## Arquitectura y entrenamiento

Se trata de una politica pi0.5 de openpi (familia pi0 de Physical Intelligence, construida sobre un backbone vision-lenguaje tipo PaliGemma, segun se deduce del tokenizador PaliGemma mencionado en la model card) adaptada a robotica de manipulacion. El modelo parte de los pesos `pi05_base` y se entrena con todos los pesos actualizados. Genera directamente objetivos absolutos del efector final (posicion, cuaternion y gripper) decodificados respecto a la pose enviada en la observacion, en lugar de deltas.

El entrenamiento usa 3.285 episodios de 14 tareas a 10 Hz: 657 episodios reales teleguiados y 2.628 sinteticos (cuatro por cada episodio real) generados por un experto scriptado en un gemelo digital MuJoCo con iluminacion, materiales y pose inicial aleatorizados. El horario es de 30.000 actualizaciones con batch 128, 1.000 pasos de warm-up, learning rate constante de 5e-5, AdamW, clipping de gradiente a 1.0 y semilla 42. El muestreo equilibra las tareas y produce aproximadamente un 20 % de muestras reales; se mantienen apartados 20 episodios reales como conjunto de evaluacion. Los pesos publicados son la media movil exponencial (0.999) tras la ultima actualizacion.

## Capacidades

- Generacion de acciones de manipulacion para 14 tareas de sobremesa sobre Franka FR3 (pick-and-place, abrir/cerrar horno, colocar tapas, etc.).
- Control a partir de una unica imagen RGB lateral y del estado proprioceptivo del efector final.
- Ejecucion de instrucciones en lenguaje natural en ingles, restringidas a las 14 frases exactas de entrenamiento.
- Salida a 10 Hz de 10 objetivos absolutos por inferencia, con gripper continuo en [0,1] (umbral recomendado de 0.5).
- Servidor WebSocket compatible con `openpi_client` para integracion remota.
- Calibracion de camara configurable por perfil (`d455_current`, `d455`, `d435if`) o mediante fichero JSON de calibracion.
- Autotest de verificacion (`selftest`) que compara la salida local con acciones de referencia del codigo de entrenamiento.
- No soporta tool calling, agentes multi-paso, vision multi-camara ni audio.

## Casos de uso

- Investigacion en co-training real/sintetico: comparar esta politica (20/80) con las variantes solo-real y 10/90 del mismo autor en el marco de la tesis PolarBench para medir el efecto del gemelo digital.
- Evaluacion de politicas VLA con una sola camara: escenario donde instalar una camara de muñeca no es viable, usando solo la vista lateral calibrda.
- Benchmarks de manipulacion de sobremesa: 14 tareas estandarizadas (bucket/lid, horno, tarros de cristal, etc.) que sirven como suite reproducible con 20 episodios reales retenidos.
- Prototipado de tuberias openpi: el servidor WebSocket con inferencia de ~0,2 s en A100 permite integrar la politica en bucles de control externos.
- Validacion de calibracion de camara y altura de mesa: el modelo sirve para estudiar sensibilidad del warp estereo-geometrico a cambios de montaje de la D455/D435if.
- Generacion de datos sinteticos para robotica: su receta (experto scriptado en MuJoCo con dominios aleatorizados) es replicable como plantilla para otras celdas.
- Pruebas de degradacion controlada en banco: al no estar probado en robot, se usa en simulacion o con limites de fuerza activados para validar rollouts iniciales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks numericos en la informacion disponible. La model card menciona una comparacion cualitativa futura en la tesis PolarBench frente a `muacha/pi05_real_side_core14_t14_ep657_rgb-v3` (solo real) y `muacha/pi05_real-twin_side_core14_t14_ep140-1260_rgb-v3` (10 % real / 90 % sintetico), pero sin cifras publicadas aqui. Se indica un tiempo de inferencia de aproximadamente 0,2 s por peticion en NVIDIA A100.

## Requisitos de hardware

- VRAM estimada: alrededor de 18 GB libres en GPU NVIDIA, segun la propia model card.
- GPU recomendadas: NVIDIA A100 (unico hardware probado por el autor para el autotest); tarjetas mas nuevas como RTX 5090 pueden tener problemas de compatibilidad con la version fijada de JAX, que el autotest detectara.
- No consta soporte para GPU de consumo de gama media; el modelo de 12,4 GB no cabe en GPUs con menos de ~18 GB libres.
- Disco: aproximadamente 25 GB (12 GB de modelo + 8 GB de entorno Python con `uv`).
- Despliegue: servidor propio de la libreria openpi (`rgb_v3.py serve`) sobre WebSocket en el puerto 8000, con cliente `openpi_client.websocket_client_policy.WebsocketClientPolicy`; requiere Linux y `uv`.
- Latencia: ~0,2 s por peticion en A100. Throughput no disponible.
- Variables de entorno recomendadas: `XLA_PYTHON_CLIENT_PREALLOCATE=false`.
- Version de codigo fijada: commit `215abfb217dbac7d5f1273282331b9b1866c0479` del repositorio openpi.

## Comparativa con modelos similares

| Modelo | Datos de entrenamiento | Entradas | Licencia | Estado |
|---|---|---|---|---|
| Este modelo (`pi05_real-twin_side_core14_t14_ep657-2628_rgb-v3`) | 657 reales + 2.628 sinteticos (20/80) | 1 RGB lateral + estado 15 | gemma | No probado en robot |
| `muacha/pi05_real_side_core14_t14_ep657_rgb-v3` | 657 reales | 1 RGB lateral + estado 15 | gemma | Mencionado en model card; estado no disponible |
| `muacha/pi05_real-twin_side_core14_t14_ep140-1260_rgb-v3` | 140 reales + 1.260 sinteticos (10/90) | 1 RGB lateral + estado 15 | gemma | Mencionado en model card; estado no disponible |

Los tres comparten la misma receta, entradas, salidas y codigo; solo cambia la proporcion real/sintetica del entrenamiento. Datos de parametros, contexto y benchmarks comparativos: no disponibles.

## Limitaciones y advertencias

- **No probado en un robot real**: la model card pide hacer los primeros rollouts lentamente, con limites de fuerza activados y la mano en el boton de parada.
- Solo funciona con las 14 frases de instruccion exactas del entrenamiento; el servidor avisa si se envia otra frase.
- Dependencia fuerte de la calibracion de camara y de la altura de la mesa: el warp es exacto a 5 cm sobre el plano base; movimientos de camara o mesa degradan el resultado.
- Requiere frame completo de camara; no se debe hacer crop ni padding.
- Las imagenes se warp con perfiles predefinidos (`d455_current`, `d455`, `d435if`) o con un JSON de calibracion fresco.
- Las acciones son absolutas decodificadas respecto a la pose observada; no se debe re-summar la pose actual.
- Licencia `gemma`: sujeta a los terminos de uso de la licencia Gemma; revisar restricciones de uso comercial.
- El parametro `fx fy fz tx ty tz` del estado es ignorado; drivers que solo exponen fuerza podrian romper el contrato.
- Riesgo de alucinacion no aplicable en el sentido de lenguaje libre, pero si de acciones suboptimas o inseguras fuera de distribucion.
- Autotest validado solo en A100; compatibilidad JAX con GPUs mas nuevas es incierta.
- Sesgos del dataset: un unico brazo Franka FR3, iluminacion y objetos del laboratorio del autor; la generalizacion a otras celdas o materiales no esta demostrada.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; modelo reciente (creado el 2026-12-24).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/muacha/pi05_real-twin_side_core14_t14_ep657-2628_rgb-v3
- Variante solo real: https://huggingface.co/muacha/pi05_real_side_core14_t14_ep657_rgb-v3
- Variante 10/90: https://huggingface.co/muacha/pi05_real-twin_side_core14_t14_ep140-1260_rgb-v3
- Repositorio openpi: https://github.com/Physical-Intelligence/openpi (commit `215abfb217dbac7d5f1273282331b9b1866c0479`)
- Documentacion de `uv`: https://docs.astral.sh/uv/
- Dataset sintetico: https://huggingface.co/datasets/muacha/stc_franka_twin_synth_core14
- Datasets reales (acceso bajo peticion): https://huggingface.co/datasets/yuan1119/many_tasks_rgbdp_10fps_d435if_mu_comp y https://huggingface.co/datasets/yuan1119/many_tasks_rgbdp_10fps_d455old_mu_comp
