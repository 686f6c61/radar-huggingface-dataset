# advanced-control/act_piper_hang_cup_1227_n40

## Resumen

`advanced-control/act_piper_hang_cup_1227_n40` es una politica de imitacion para robotica real entrenada con LeRobot sobre el metodo Action Chunking with Transformers (ACT). En lugar de predecir una accion por paso, el modelo genera fragmentos cortos de acciones a partir de observaciones multimodales (tres camaras y estado propioceptivo del robot), lo que reduce el error acumulado en tareas de manipulacion. Lo publica el usuario `advanced-control` y esta etiquetado como pipeline de robotica, con licencia Apache 2.0.

El modelo ocupa 51.670.663 parametros y un repositorio de 0,2 GB en formato safetensors, y se entrenó sobre el dataset `advanced-control/piper_pickup_mug_to_tray` (100 episodios, 56.845 fotogramas a 15 FPS). Su entrada son tres imagenes RGB de 360x640 (`camera_hand`, `camera_chest`, `camera_top`) mas un vector de estado de 7 dimensiones, y su salida es un vector de accion de 7 dimensiones.

Es relevante ahora porque muestra el flujo completo de LeRobot 0.6.1 para politicas de imitacion listas para ejecutar con `lerobot-rollout`: un checkpoint pequeno, desplegable en GPU de consumo, que sirve como referencia reproducible para tareas de agarre y colocacion de objetos con un brazo Piper.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con action chunking (ACT, imitacion supervisada) |
| Parametros totales | 51.670.663 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (politica de horizonte de chunk; sin ventana de texto) |
| Tipos de cuantizacion | no disponible (pesos safetensors en precision de entrenamiento) |
| Idiomas soportados | no disponible (modelo de robotica, sin salida de texto) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria lerobot) |

## Arquitectura y entrenamiento

ACT es un metodo de aprendizaje por imitacion que combina un codificador visual (vision por cada camara) con un transformer que predice un chunk de acciones futuras, en lugar de una sola accion. Esto permite modelar la multimodalidad de las demostraciones humanas y suaviza la ejecucion en bucle cerrado. La politica consume `observation.state` de forma `(7,)` y tres imagenes de forma `(3, 360, 640)` por camara (`camera_hand`, `camera_chest`, `camera_top`), y emite `action` de forma `(7,)`.

El entrenamiento se realizo con LeRobot 0.6.1 durante 100.000 pasos, batch size 8, optimizador AdamW, learning rate 1e-5 y semilla 1000, sobre el dataset `advanced-control/piper_pickup_mug_to_tray` con 100 episodios y 56.845 fotogramas a 15 FPS. La model card indica que no se han publicado resultados de evaluacion en robot real para esta politica.

## Capacidades

- Generacion de acciones de manipulacion robotica en bucle cerrado a partir de observaciones visuales y propioceptivas.
- Prediccion de chunks de accion (action chunking) para reducir la acumulacion de errores frente a politicas paso a paso.
- Fusion de tres vistas de camara (mano, pecho y vista superior) para localizacion y seguimiento del objeto.
- Control de un espacio de accion de 7 dimensiones (tipicamente 6 grados de libertad mas pinza en brazos tipo Piper).
- Ejecucion mediante el CLI de LeRobot (`lerobot-rollout`) y reentrenamiento via `lerobot-train`.
- No soporta tool calling, agentes de texto, razonamiento simbolico ni generacion de lenguaje.
- No dispone de modo de pensamiento ni capacidades de audio.

## Casos de uso

- Agarre y colocacion de tazas en bandeja: el modelo esta entrenado especificamente sobre el dataset `piper_pickup_mug_to_tray`; se ejecuta con `lerobot-rollout --policy.path=advanced-control/act_piper_hang_cup_1227_n40 --task="task"` para repetir la tarea de recogida y deposito.
- Banco de pruebas de politicas de imitacion: sirve como referencia reproducible (semilla 1000, 100.000 pasos, LR 1e-5) para comparar nuevas configuraciones de ACT sobre el mismo dataset.
- Prototipado de estaciones de manipulacion en laboratorio: con 51,7 M de parametros y 0,2 GB de checkpoint se puede desplegar en un PC con GPU de consumo para validar el pipeline antes de escalar.
- Aprendizaje de flujos de teleoperacion: permite demostrar el ciclo completo grabar con LeRobot, entrenar y desplegar sobre un brazo Piper con tres camaras sincronizadas.
- Integracion en cadenas de evaluacion de robotica: al estar en formato safetensors y libreria lerobot, se carga directamente desde el Hub sin conversion previa.
- Formacion y divulgacion tecnica: util como ejemplo minimo de ACT con observaciones multi-camara para explicar el paradigma de action chunking en talleres y cursos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que todavia no hay resultados de evaluacion en robot real.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; un checkpoint de 51,7 M de parametros en safetensors ocupa del orden de 0,2 GB en pesos, a lo que se suma la cache de activaciones de tres imagenes 360x640 por paso.
- GPU recomendadas: cualquier GPU NVIDIA con CUDA y al menos unos pocos GB de VRAM; no se especifican modelos concretos en la documentacion.
- Cabe en GPU de consumo: si, previsiblemente en tarjetas tipo RTX 3060 o superiores, aunque el requisito exacto no esta documentado.
- Opciones de despliegue: LeRobot (`lerobot-rollout` con `--strategy.type=base`); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de politica.
- Latencia y throughput estimados: no disponibles. El dataset se grabo a 15 FPS y el ejemplo de rollout usa camaras configuradas a 30 FPS, pero no se publican cifras de inferencia.
- Tambien es necesario el hardware robotico: brazo Piper y tres camaras con nombres `camera_hand`, `camera_chest` y `camera_top`, con indices y puertos configurados por el usuario.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / horizonte | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `advanced-control/act_piper_hang_cup_1227_n40` | 51,7 M | action chunking (sin dato de tamano) | no disponible | apache-2.0 | Hugging Face (lerobot) |
| ACT original (paper 2304.13705) | no disponible en la informacion | action chunking | no disponible en la informacion | no disponible | paper |
| Otras politicas LeRobot para Piper | no disponible | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- No hay resultados de evaluacion en robot real: la tasa de exito de la tarea no esta verificada.
- El entrenamiento usa 100 episodios de una unica tarea ("task") y un unico montaje de camaras; se espera baja generalizacion a posiciones, iluminacion, objetos o robots distintos.
- Requiere que los nombres y la resolucion de las camaras coincidan exactamente con los de entrenamiento (`camera_hand`, `camera_chest`, `camera_top`, 360x640); un desajuste rompe la inferencia.
- No es un modelo de lenguaje: no genera texto, no razona de forma simbolica y no soporta tool calling.
- La licencia Apache 2.0 permite uso comercial, pero no se documentan sesgos ni garantias de seguridad fisica en entornos reales.
- El modelo se creo y actualizo el 2026-12-28, con 0 descargas y 0 likes: no hay evidencia comunitaria de uso en produccion.
- Advertencia operativa: al ejecutar politicas de robotica real deben existir paradas de emergencia y limites de par articulares; el modelo puede emitir acciones fuera de rango si la observacion se sale de la distribucion de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/advanced-control/act_piper_hang_cup_1227_n40
- Dataset de entrenamiento: https://huggingface.co/datasets/advanced-control/piper_pickup_mug_to_tray
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=advanced-control/piper_pickup_mug_to_tray
- Paper ACT: https://huggingface.co/papers/2304.13705
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guia de ACT en LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentacion de LeRobot: https://huggingface.co/docs/lerobot/index
- Instalacion de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guia de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabacion de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Chuleta de comandos CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentacion de inferencia: https://huggingface.co/docs/lerobot/main/en/inference
