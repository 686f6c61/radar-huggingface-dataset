# CSI-Dex/smolvla-dexjoco-x-joint-single-cg-noemb

## Resumen

SmolVLA DexJoCo-X single, joint, cg (no hand name) es un modelo de politica visuolinguoaccion (VLA) para manipulacion robotica diestra, desarrollado por CSI-Dex. Se trata de un ajuste fino completo del modelo base lerobot/smolvla_base sobre el conjunto de datos DexJoCo-X, orientado a controlar siete manos roboticas distintas (allegro, inspire, leap, linkerhand_l20, sharpa_wave, wuji y xhand) mediante un espacio de acciones en el espacio articular de 32 dimensiones por brazo.

El modelo resuelve el problema de generalizacion de composicion entre morfologias de mano: se entrena en 18 celdas (combinaciones de tarea y mano) y se reservan tres combinaciones no vistas durante el entrenamiento (hammer_nail con xhand, pick_bucket con allegro y single_hand_hanoi con wuji). Una innovacion clave es la eliminacion del prefijo con el nombre de la mano en el prompt ("Embodiment: <hand>."), de modo que la politica debe inferir la morfologia a partir de la observacion visual en lugar de la etiqueta textual.

Con 450 millones de parametros y un ajuste fino de 30.000 pasos sobre una unica GPU B200, el modelo es relevante como referencia reproducible para investigacion en generalizacion de politicas VLA entre efectoras. El checkpoint incluye artefactos de normalizacion (latent_stats.json) y de preprocesado del prompt (prompt.json con strip_embodiment), lo que facilita su reutilizacion en evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA basada en smolvla_base (VLM + experto de acciones, flow matching) |
| Parametros totales | 450.046.176 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin variantes GGUF publicadas) |
| Idiomas soportados | no disponible (las instrucciones son texto en ingles segun el dataset DexJoCo-X) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Espacio de acciones | articular, 32-D por brazo (single_right32) |
| Manos soportadas | allegro, inspire, leap, linkerhand_l20, sharpa_wave, wuji, xhand |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura SmolVLA: un modelo de lenguaje y vision (VLM) que codifica la instruccion en lenguaje natural junto con las observaciones visuales, y un experto de acciones que genera trayectorias mediante flow matching. El ajuste es completo (FULLFT=1), es decir, se actualizan tanto el VLM como el experto de acciones, a diferencia de un ajuste solo de adaptadores. El espacio de acciones es articular con 32 dimensiones por brazo, bajo la etiqueta single_right32, lo que restringe el modelo a configuraciones de un solo brazo derecho.

El entrenamiento emplea el conjunto DexJoCo-X training_v1 con 50 demostraciones por celda, cubriendo tres tareas (hammer_nail, pick_bucket, single_hand_hanoi) sobre siete manos, con 18 celdas efectivas de entrenamiento y tres reservadas para evaluacion de generalizacion de composicion. Se ejecutaron 30.000 pasos con semilla 42 y batch global de 128 en una GPU B200. El preprocesado del prompt elimina el prefijo con el nombre de la mano mediante la funcion clean() de training/dexjoco_prompt.py; este mismo preprocesado debe aplicarse en evaluacion. El checkpoint incorpora latent_stats.json y prompt.json con la marca strip_embodiment para garantizar la coherencia entre entrenamiento e inferencia.

## Capacidades

- Control de manipulacion diestra en el espacio articular para un brazo derecho con siete morfologias de mano distintas.
- Ejecucion de tres tareas especificas: martilleo de clavo (hammer_nail), recogida en cubo (pick_bucket) y torre de Hanoi con una mano (single_hand_hanoi).
- Generalizacion de composicion: inferir la morfologia de la mano desde la observacion visual, sin recibir el nombre de la mano en el prompt.
- Condicionamiento por instruccion en lenguaje natural (texto de la tarea), sin etiqueta de efectora.
- No se documentan capacidades de tool calling, agentes multi-paso, vision general, audio ni modo de razonamiento explicito; se trata de una politica robotica, no de un asistente general.

## Casos de uso

- Investigacion en generalizacion entre morfologias: evaluar como una politica VLA transfiere a manos no vistas durante el entrenamiento (xhand, allegro, wuji) para estudiar la robustez de la representacion visual frente a la etiqueta textual del efector.
- Benchmark reproducible de manipulacion diestra: el checkpoint incluye estadisticas latentes y configuracion de prompt, lo que permite replicar exactamente el protocolo de evaluacion en las tres celdas reservadas.
- Base para ajuste fino en nuevos robots: al ser un ajuste completo sobre smolvla_base, sirve como punto de partida para adaptar la politica a otras tareas de manipulacion con un solo brazo.
- Estudio de eliminacion de metadatos en prompts: comparar el rendimiento de esta variante sin nombre de mano frente a variantes con el prefijo Embodiment para cuantificar la dependencia del texto en politicas VLA.
- Prototipado en laboratorio con manos comerciales: desplegar la politica en entornos simulados o reales con las siete manos cubiertas para tareas de pick-and-place y ensamblaje simple.
- Docencia y divulgacion: ejemplo compacto (450 M de parametros, 0,9 GB) de pipeline VLA completo, desde el preprocesado del prompt hasta la generacion de acciones por flow matching.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1-2 GB en precision completa (450 M de parametros, repo de 0,9 GB); el consumo real depende del codificador visual y del buffer de observaciones.
- GPU de entrenamiento documentada: una NVIDIA B200 para 30.000 pasos con batch global 128.
- GPU recomendadas para inferencia: cualquier GPU consumer con al menos 4 GB de VRAM (RTX 3060, RTX 4060, RTX 4090); tambien A100 o H100 para despliegues por lotes.
- Cabe en GPU consumer: si, dado el tamano reducido del modelo.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI; al ser una politica robotica, el despliegue esperado es mediante el codigo de entrenamiento de HyeonseokE/cross_dex y el ecosistema LeRobot.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tareas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SmolVLA DexJoCo-X single joint cg noemb (este) | 450 M | no disponible | 3 tareas, 7 manos, espacio articular 32-D | no disponible | Hugging Face (CSI-Dex) |
| lerobot/smolvla_base | no disponible en la informacion | no disponible | politica VLA general base | no disponible | Hugging Face (LeRobot) |
| Otras variantes DexJoCo-X de CSI-Dex | no disponible | no disponible | variantes con nombre de mano o multi-brazo | no disponible | Hugging Face (CSI-Dex) |

## Limitaciones y advertencias

- El modelo solo controla un brazo derecho (single_right32); no soporta configuraciones bimanuales ni espacios de acciones en cartesiano.
- Esta especializado en tres tareas concretas y siete manos; su comportamiento fuera de ese dominio no esta caracterizado.
- Requiere aplicar el mismo preprocesado de prompt (eliminacion del prefijo con el nombre de la mano) en evaluacion; omitirlo invalida las condiciones de entrenamiento.
- No se especifica licencia, por lo que el uso comercial queda sin garantias hasta confirmacion del autor.
- No hay resultados de benchmarks publicados en la informacion disponible; el rendimiento en las celdas reservadas no puede verificarse a partir de los datos proporcionados.
- Riesgo de sobreajuste a las condiciones visuales y fisicas del dataset DexJoCo-X; no se documenta robustez ante cambios de iluminacion, camara o friccion.
- No se documentan sesgos sociales ni de idioma, pero la instruccion de tarea esta en ingles y el modelo no es un asistente conversacional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CSI-Dex/smolvla-dexjoco-x-joint-single-cg-noemb
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Codigo de entrenamiento: https://github.com/HyeonseokE/cross_dex
