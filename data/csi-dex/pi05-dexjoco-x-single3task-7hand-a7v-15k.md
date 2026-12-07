# CSI-Dex/pi05-dexjoco-x-single3task-7hand-a7v-15k

## Resumen

pi05-dexjoco-x-single3task-7hand-a7v-15k es un ajuste fino (fine-tuning) del modelo de robotica pi0.5, desarrollado por CSI-Dex, orientado a manipulacion diestra (dexterous manipulation) con manos roboticas. Se trata de un modelo de politica visomotora (vision-language-action, VLA) que combina un encoder de vision SigLIP, un modelo de lenguaje PaliGemma congelado y un modulo experto en acciones, entrenado sobre el dataset DexJoCo-X. El checkpoint corresponde a la etapa 1 de un estudio comparativo de recetas de fine-tuning, en concreto la configuracion A7v con 15.000 pasos.

El modelo cubre siete tipos de mano robotica (allegro, inspire, leap, linkerhand_l20, sharpa_wave, wuji y xhand) y tres tareas (hammer_nail, pick_bucket y single_hand_hanoi), sobre un total de 1.050 episodios y 433.777 frames. Su relevancia radica en que explora una variante de entrenamiento que anade una perdida de co-entrenamiento VQA (visual question answering) sobre el estado del propio frame, con el objetivo de mejorar la representacion visual sin descongelar el modelo de lenguaje.

Con 3.616.757.520 parametros y un tamano de repositorio de 7,5 GB, es un modelo grande para inferencia en robotica, pensado para evaluacion en hardware de datacenter (el recetario usa 4 GPU B200). La licencia y los idiomas no estan declarados en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA basada en pi0.5: encoder de vision SigLIP + modelo de lenguaje PaliGemma congelado + experto en acciones |
| Parametros totales | 3.616.757.520 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos almacenados en bf16 para evaluacion) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (bf16) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura pi0.5 implementada en LeRobot 0.4.4. Consta de un encoder de vision SigLIP, un modelo de lenguaje PaliGemma que permanece congelado en esta configuracion, un proyector multimodal, un experto en acciones y proyecciones de accion y estado. En la configuracion A7v se congelan el modelo de lenguaje y se entrenan el encoder de vision, el proyector multimodal, el experto en acciones y las proyecciones de accion y estado.

La innovacion de esta variante es una perdida de co-entrenamiento VQA: se generan preguntas a partir del estado del propio frame (mano robotica, estado por dedo abierto/semicerrado/curvado, dedos curvados, mano abierta/cerrada, altura de la muneca y etapa de la tarea) y se responden a traves del lm_head congelado de PaliGemma. Esta perdida tiene peso 0,02 y se aplica a 8 de cada 32 muestras por lote de GPU, de modo que el gradiente VQA solo alcanza al encoder de vision y al proyector.

Los datos de entrenamiento son el split training_v1 de DexJoCo-X, con un brazo, 7 manos y 3 tareas, 1.050 episodios y 433.777 frames. La receta es comun a todas las ejecuciones de etapa 1: batch global 128 (32 x 4 B200), 15.000 pasos (aproximadamente 4,4 epocas), learning rate 5e-5 con warmup de 1.000 pasos y decaimiento coseno hasta 5e-6, pesos en fp32 con autocast bf16, gradient checkpointing, chunk de 25 y mascara de perdida por coordenadas validas por mano con layout `single_right32`.

## Capacidades

- Generacion de acciones de manipulacion diestra para siete tipos de mano robotica.
- Control visomotor a partir de observaciones de camara y estado del robot.
- Razonamiento implicito sobre el estado de la mano (apertura/cierre, flexion por dedo, altura de muneca) gracias al co-entrenamiento VQA.
- Ejecucion de tres tareas concretas: hammer_nail, pick_bucket y single_hand_hanoi.
- Soporte de multiples morfologias de mano dentro de un mismo checkpoint.
- No se documenta soporte de tool calling, agentes, dialogo multilingue ni otras capacidades de texto general.
- No se documentan modos thinking, vision general, audio ni otras capacidades especiales fuera del dominio robotico.

## Casos de uso

- Manipulacion robotica con mano Allegro: el modelo puede generar trayectorias de accion para las tres tareas entrenadas usando observaciones visuales y el estado de la mano, aprovechando el entrenamiento especifico sobre esta morfologia.
- Manipulacion con mano Inspire: permite desplegar la misma politica sobre una mano de cinco dedos distinta, ya que el checkpoint cubre las siete manos de DexJoCo-X con una mascara de perdida por coordenadas validas.
- Manipulacion con mano Leap: util para experimentos de agarre y colocacion en entornos de laboratorio, con la ventaja de que el modelo ya ha visto esta morfologia durante el entrenamiento.
- Manipulacion con mano LinkerHand L20: adecuado para tareas de precision como single_hand_hanoi, donde el estado por dedo es relevante.
- Manipulacion con mano Sharpa Wave: pensado para tareas de pick_bucket y hammer_nail en configuraciones de banco de pruebas.
- Manipulacion con manos Wuji y Xhand: permite comparar el rendimiento de una misma politica entre morfologias y validar la transferibilidad del co-entrenamiento VQA.
- Investigacion en recetas de fine-tuning: sirve como referencia de la configuracion A7v para comparar contra otras variantes de la etapa 1 del estudio.

## Benchmarks y rendimiento

No se han publicado resultados numericos de benchmarks en la informacion disponible. La model card indica que la evaluacion se realiza con el script oficial `evaluation/evaluate.py --diagnostic` de DexJoCo-X, con 8 episodios por mano y tarea (168 por modelo), pero no se incluyen las metricas obtenidas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 3.616.757.520 parametros en bf16, los pesos ocupan aproximadamente 7,2 GB, mas el estado de activaciones y buffers del pipeline VLA.
- GPU recomendadas: el entrenamiento se realizo con 4 GPU B200; para inferencia se recomienda hardware de datacenter (A100, H100, B200) por el tamano del modelo y el pipeline multimodal.
- Cabe en GPU de consumo: no disponible; no se documenta soporte para GPUs consumer como RTX 4090.
- Opciones de despliegue: LeRobot 0.4.4 es la libreria declarada; no se documentan vLLM, llama.cpp, Ollama ni TGI para este modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tareas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pi05-dexjoco-x-single3task-7hand-a7v-15k | 3.616.757.520 | no disponible | 3 tareas x 7 manos | no disponible | Hugging Face |
| pi05-dexjoco-x-single3task-7hand (base) | no disponible | no disponible | 3 tareas x 7 manos | no disponible | Hugging Face |
| Otras variantes de etapa 1 del estudio A7v | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento ni de especificaciones completas de los modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de dominio muy restringido: solo cubre tres tareas y siete manos roboticas del dataset DexJoCo-X; no es un modelo de proposito general.
- No se declara licencia, por lo que el uso comercial queda sin regularizar y requiere consulta al autor.
- No se declaran idiomas soportados; el componente de lenguaje PaliGemma esta congelado y su uso linguistico no se documenta.
- Riesgo de sobreajuste a las condiciones de laboratorio del dataset (iluminacion, disposicion de objetos, morfologias concretas).
- La perdida VQA se aplica solo al encoder de vision y al proyector, por lo que la mejora esperada se limita a la representacion visual.
- No se publican metricas de evaluacion, lo que impide validar el rendimiento real frente al modelo base.
- El checkpoint corresponde a la etapa 1 de un estudio comparativo; puede no ser el modelo final recomendado para produccion.
- Requiere el stack LeRobot 0.4.4 y posiblemente el script de evaluacion oficial de DexJoCo-X para reproducir resultados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CSI-Dex/pi05-dexjoco-x-single3task-7hand-a7v-15k
- Modelo base: https://huggingface.co/CSI-Dex/pi05-dexjoco-x-single3task-7hand
- LeRobot: https://github.com/huggingface/lerobot
- No se han encontrado en la informacion disponible enlaces adicionales a papers, blogs, repositorios o demos.
