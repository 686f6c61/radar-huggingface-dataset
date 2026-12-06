# CSI-Dex/pi05-dexjoco-x-single3task-7hand-a6l-15k

## Resumen

pi05-dexjoco-x-single3task-7hand-a6l-15k es un modelo de politica visuomotora para manipulacion robotica diestra, desarrollado por CSI-Dex. Se trata de un fine-tune del modelo base pi05-dexjoco-x-single3task-7hand, que a su vez parte de la familia pi0.5 (Physical Intelligence) implementada en LeRobot. El modelo resuelve el problema de generar acciones de control de bajo nivel para manos roboticas de multiple dedo a partir de observaciones visuales y del estado del robot, en un contexto de manipulacion diestra con siete manos distintas.

El checkpoint corresponde a la etapa 1 de un estudio comparativo de recetas de fine-tuning. En concreto, la variante A6l aplica un ajuste completo del modelo pero reduce la tasa de aprendizaje del modelo de lenguaje PaliGemma (incluidas las embeddings atadas y la lm_head) a una decima parte (5e-6 con decaimiento coseno hasta 5e-7), mientras que el codificador visual, el proyector y el experto de acciones mantienen 5e-5. El objetivo es comparar el efecto de esta ralentizacion del LM sobre el rendimiento final de la politica.

El modelo tiene 3.616.757.520 parametros almacenados en bf16 (repo de 7,5 GB) y se ha entrenado sobre 1050 episodios y 433.777 frames del conjunto DexJoCo-X single arm, cubriendo siete manos (allegro, inspire, leap, linkerhand_l20, sharpa_wave, wuji, xhand) y tres tareas (hammer_nail, pick_bucket, single_hand_hanoi). Es relevante ahora porque documenta de forma reproducible una receta de fine-tuning de politicas VLA (vision-language-action) sobre hardware B200 y porque publica pesos evaluables con el script oficial de DexJoCo-X.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) pi0.5: PaliGemma (vision encoder + LM) con experto de acciones; flow matching para generacion de acciones |
| Parametros totales | 3.616.757.520 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | no disponible (modelo de control robotico, no conversacional) |
| Licencia | no disponible |
| Formato de pesos | safetensors (bf16); libreria lerobot |
| Chunk de acciones | 25 |
| Layout | single_right32 |
| Modelo base | CSI-Dex/pi05-dexjoco-x-single3task-7hand |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura pi0.5 implementada en LeRobot 0.4.4: un backbone PaliGemma que combina un codificador visual con un modelo de lenguaje, acoplado a un experto de acciones que genera trayectorias mediante flow matching. La salida es un chunk de 25 acciones por paso de inferencia, con un layout de coordenadas `single_right32` y una mascara de perdida por coordenadas validas especifica de cada mano, lo que permite entrenar conjuntamente manos con espacios de accion distintos.

El entrenamiento se realizo sobre DexJoCo-X training_v1 (single arm), con 1050 episodios y 433.777 frames que cubren siete manos y tres tareas. La receta: batch global de 128 (32 por GPU en 4 B200), 15.000 pasos (aproximadamente 4,4 epocas), learning rate base 5e-5 con warmup de 1000 pasos y decaimiento coseno hasta 5e-6, pesos en fp32 con autocast bf16, gradient checkpointing y chunk de 25. La innovacion de esta variante A6l es el escalado de la tasa de aprendizaje del LM (`DXJX_LM_LR_SCALE=0.1`): el LM y sus embeddings atadas usan 5e-6 -> 5e-7, mientras el resto del modelo mantiene 5e-5 -> 5e-6.

## Capacidades

- Generacion de acciones de manipulacion diestra a partir de observaciones visuales y estado del robot.
- Control de siete manos roboticas distintas bajo un unico checkpoint: allegro, inspire, leap, linkerhand_l20, sharpa_wave, wuji y xhand.
- Ejecucion de tres tareas concretas: martillear un clavo (hammer_nail), recoger un cubo (pick_bucket) y resolver la torre de Hanoi con una sola mano (single_hand_hanoi).
- Generacion de chunks de accion de 25 pasos, adecuada para control a frecuencia de politica.
- Mascara de perdida por coordenadas validas por mano, que permite manejar morfologias con dedos y grados de libertad diferentes.
- No dispone de tool calling, capacidades conversacionales, agentes multi-paso ni modo de razonamiento explicito.

## Casos de uso

- Investigacion en manipulacion diestra: servir como checkpoint de referencia para comparar recetas de fine-tuning (por ejemplo, A6l frente a A6) sobre el mismo conjunto DexJoCo-X y aislar el efecto de la tasa de aprendizaje del LM.
- Benchmark reproducible de politicas VLA: evaluar con `evaluation/evaluate.py --diagnostic` (8 episodios por mano y tarea, 168 por modelo) para obtener metricas comparables entre variantes.
- Transferencia entre morfologias de mano: reutilizar el checkpoint como inicializacion para una mano nueva, aprovechando que el modelo ya ha visto siete morfologias con mascara de coordenadas validas.
- Tareas de pick-and-place industrial: la tarea pick_bucket permite probar el modelo en recogida y deposito de objetos con manos antropomorficas en entornos de laboratorio.
- Manipulacion precisa con herramienta: la tarea hammer_nail ejercita el control fino y la coordinacion visomotora requeridos para golpear con un martillo.
- Secuenciacion de destrezas: la tarea single_hand_hanoi evalua planificacion motora de varios pasos con una sola mano, util para estudiar el horizonte efectivo del chunk de acciones.
- Base para estudios de scaling de datos: al cubrir 433.777 frames y 1050 episodios, sirve para analizar el efecto del volumen de datos y del numero de manos en el rendimiento por tarea.

## Benchmarks y rendimiento

La model card indica que el modelo se evaluo con el script oficial de DexJoCo-X (`evaluation/evaluate.py --diagnostic`) sobre 8 episodios por mano y tarea (168 episodios por modelo), pero no se han publicado los resultados numericos en la informacion disponible.

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en bf16 ocupan aproximadamente 7,2 GB; con overhead de activaciones y del codificador visual, se estima un minimo de 10-12 GB en bf16 (estimacion a partir del tamano del checkpoint, no confirmada por el autor).
- GPU recomendadas: por el regimen de entrenamiento documentado, B200 (4 unidades, 32 por GPU); para inferencia, cualquier GPU con al menos 12-16 GB, como RTX 4090, L40S, A100 o H100.
- Cabe en GPU de consumo: si, previsiblemente en RTX 4090 (24 GB) y en tarjetas de 16 GB con margen ajustado; no confirmado por el autor.
- Opciones de despliegue: LeRobot 0.4.4 (libreria nativa del checkpoint); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no estan orientados a politicas VLA.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tareas | Manos | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| pi05-dexjoco-x-single3task-7hand-a6l-15k (este) | 3.616.757.520 | no disponible | 3 | 7 | no disponible | Hugging Face, lerobot |
| pi05-dexjoco-x-single3task-7hand (base) | no disponible | no disponible | 3 | 7 | no disponible | Hugging Face |
| Otras variantes de etapa 1 del estudio CSI-Dex (p. ej. A6) | no disponible | no disponible | 3 | 7 | no disponible | no disponible en la informacion proporcionada |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo especializado: solo genera acciones para las tres tareas y las siete manos del conjunto DexJoCo-X; no es un modelo de proposito general ni conversacional.
- Riesgo de sobreajuste al entorno de entrenamiento: con 1050 episodios y aproximadamente 4,4 epocas, la generalizacion a objetos, iluminacion o configuraciones no vistas no esta documentada.
- Sin datos de benchmarks publicados: no es posible afirmar si la variante A6l mejora o empeora respecto a A6 u otras recetas.
- Licencia no disponible: no se puede confirmar el uso comercial; conviene contactar con el autor antes de cualquier despliegue en produccion.
- Idiomas no aplicables: el modelo no procesa lenguaje natural de forma conversacional, aunque herede el LM PaliGemma.
- Sesgos: no documentados; en robótica los sesgos se manifiestan como preferencias por posiciones, objetos o trayectorias del dataset de entrenamiento.
- Requiere el stack LeRobot 0.4.4 y el layout `single_right32`; integraciones fuera de ese entorno pueden requerir adaptaciones.
- El checkpoint es de etapa 1 de un estudio comparativo; puede no ser el mejor modelo final del estudio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CSI-Dex/pi05-dexjoco-x-single3task-7hand-a6l-15k
- Modelo base: https://huggingface.co/CSI-Dex/pi05-dexjoco-x-single3task-7hand
- LeRobot (libreria): https://github.com/huggingface/lerobot
- Perfil del autor en Hugging Face: https://huggingface.co/CSI-Dex
