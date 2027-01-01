# ivelin/zk0-smolvla-fl

## Resumen
zk0-smolvla-fl es un checkpoint de SmolVLA (visión-lenguaje-acción compacto para robótica de manipulación) afinado mediante aprendizaje federado con el framework Flower y el optimizador FedProx, sobre el modelo base `lerobot/smolvla_base`. Lo mantiene el usuario de Hugging Face ivelin (organización/proyecto zk0, con repositorio en github.com/ivelin/zk0) y está diseñado para controlar brazos robóticos del ecosistema SO-100/SO-101 de LeRobot, cuyos datasets comunitarios se han usado para el entrenamiento distribuido.

El checkpoint va orientado a políticas de tipo "visión-lenguaje-acción" que reciben observaciones de cámara y una instrucción en lenguaje natural y emiten acciones de robot como secuencia temporal (action chunking), lo cual permite ejecutar tareas de pick-and-place, agarre de objetos o colocación en contenedores a partir de comandos verbales. La relevancia ahora radica en su enfoque experimental: en lugar de entrenar de forma centralizada sobre un dataset masivo, agrega actualizaciones de varios clientes propietarios de datos roboticos heterogéneos (papelera, cubos, plátanos, legos, recipientes) manteniendo los datos en las máquinas locales, lo que sirve como prueba de concepto de aprendizaje federado sobre robots de bajo coste.

Se trata, no obstante, de un checkpoint pequeño y de una sola ronda de federación registrada (round 0 con 2 clientes y 2 épocas locales por cliente), por lo que su comportamiento es el de un experimento inicial más que el de un modelo listo para producción. El repositorio ocupa 118 GB, pero eso se debe a la acumulación de artefactos del experimento; el modelo en sí tiene unos 450 millones de parámetros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SmolVLA (visión-lenguaje-acción sobre Lerobot, política de acción por chunks; detalles internos no disponibles en la card) |
| Parametros totales | 450.046.176 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (en; instrucciones en lenguaje natural) |
| Licencia | apache-2.0 (solo los pesos; los datasets mantienen sus licencias propias) |
| Formato de pesos | safetensors (librería lerobot) |

## Arquitectura y entrenamiento
El modelo parte de `lerobot/smolvla_base`, la política compacta SmolVLA de LeRobot (~450 M de parámetros) que combina un backbone de visión y lenguaje con un cabezal de acciones del estilo de las VLA (Vision-Language-Action). La card no publica detalles técnicos sobre la arquitectura interna (número de capas, dimensión del modelo, totales de tokens de entrenamiento ni composición del dataset base), por lo que esos datos deben consultarse en la card de `lerobot/smolvla_base`, no disponible en la información proporcionada.

El entrenamiento específico de este checkpoint se realizó con aprendizaje federado usando Flower y el algoritmo FedProx (parámetro de proximidad μ = 0.01 según la configuración original), con una tasa de aprendizaje inicial de 1e-4, batch size de 16 y 2 épocas locales. Según `metrics.json` (revisión `b400eea`), únicamente se registran 1 ronda del servidor (round 0) y 2 clientes con métricas, con una pérdida media de entrenamiento de cliente de ~4,49 (desviación típica ~3,61), norma media del gradiente ~16,93 y una pérdida de evaluación compuesta de 0,154 en un único dataset de evaluación (Hupy440/Two_Cubes_and_Two_Buckets_v2, 256 ejemplos). La card señala además que cifras anteriores publicadas (250 rondas, 4 clientes, pérdida de política final 0,495) no aparecían en ningún artefacto del repositorio y fueron retiradas.

Los datos usados provienen de 12 datasets de clientes en SO-100/SO-101 con tareas heterogéneas (pick-and-place de cubos, pen, lego, bloque, objetos sobre la mesa, tic-tac-toe, etc.) más un dataset de evaluación adicional. Se ha restado o retirado de la lista un dataset de entrenamiento (KeisukeSato1024/so101_pp_green_box) que ya no está disponible en el Hub (HTTP 404 verificado el 2026-11-16). Un dataset de entrenamiento (olingoudey/so101_stationary_mug445) aparece sin licencia declarada.

## Capacidades
- Generación de acciones robóticas de manipulación a partir de instrucciones en lenguaje natural (visión-lenguaje-acción): los checkpoints SmolVLA reciben observaciones visuales y texto y emiten comandos de brazo en SO-100/SO-101.
- Control de tareas concretas aprendidas durante el entrenamiento federado: recoger y colocar objetos (bloques, cubos, plátanos, lego, bolígrafos) en recipientes, agarrar y clasificar utensilios, colocar una X en una casilla, etc.
- Soporte de múltiples cámaras en la observación (los datasets de entrada incluyen configuraciones con varias cámaras, p. ej. so100_cubes_three_cameras), sujeto a la implementación estándar de LeRobot.
- Capacidad de ser cargado y ejecutado con LeRobot con los pre/post-procesadores estándar de SmolVLA (`SmolVLAPolicy`), lo que permite integrarlo en pipelines existentes de LeRobot.
- Instrucciones en inglés; según los tags, solo inglés.

## Casos de uso
- Investigación en aprendizaje federado sobre robótica: el checkpoint sirve como referencia reproducible para evaluar combinaciones de Flower + FedProx sobre datasets LeRobot heterogéneos, agregando actualizaciones locales sin compartir datos entre clientes.
- Automatización de laboratorio de manipulación de bajo coste: integrar la política en un brazo SO-100/SO-101 para ejecutar tareas sencillas de pick-and-place con instrucciones en inglés (por ejemplo, "pick up the green cubes and place them in the black recipient").
- Evaluación reproducible en benchmark embebido: usar el dataset Hupy440/Two_Cubes_and_Two_Buckets_v2 (256 ejemplos) como conjunto de validación para medir la pérdida de la política y comparar futuras rondas federadas.
- Prototipo de clasificación/clasificación y colocación de objetos con varias cámaras: aplicar la política a configuraciones con dos o tres cámaras (por ejemplo, sebastiandavidlee/chopsticksTable2Organizer) para tareas de selección y clasificación de utensilios en ranuras.
- Punto de partida para reanudar o continuar el experimento federado: cargar el checkpoint como estado inicial en nuevas rondas de Flower, ampliando el número de clientes y de épocas locales sobre datasets LeRobot ya disponibles en el Hub.
- Docencia y divulgación técnica: usar el repositorio (118 GB con artefactos y métricas) como ejemplo real de cómo documentar y auditar procedencia de resultados en experimentos de IA federada, con trazabilidad a `metrics.json` y al historial de licencias.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los únicos datos medidos que aparecen en la card son los del experimento federado:

| Métrica | Valor |
|---|---|
| Rondas del servidor | 1 (round 0) |
| Clientes con métricas registradas | 2 |
| Épocas locales | 2 |
| μ proximal (FedProx) | 0,01 |
| LR inicial | 0,0001 |
| Batch size | 16 |
| Pérdida media de entrenamiento por cliente | 4,493 (std 3,613) |
| Norma media del gradiente por cliente | 16,934 |
| Pérdida de evaluación compuesta | 0,154 (1 dataset, 256 ejemplos) |

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible explícitamente en la card. Como referencia por tamaño (450 M parámetros): aproximadamente 1,8 GB en fp16 y del orden de 0,5 GB en cuantización de 4 bits, más los buffers de observación de imagen que añade la política.
- GPU recomendadas: al tratarse de un modelo compacto no se indican GPUs recomendadas. Por tamaño, debería ejecutarse en GPUs de consumo como RTX 4090, RTX 4080, RTX 3090 e incluso GPUs con 4-8 GB si se cuantiza; no hay datos oficiales que confirmen estas cifras para este checkpoint.
- Cabe en GPU de consumo: probablemente sí, por tamaño; sin confirmar en la documentación (no disponible).
- Opciones de despliegue: LeRobot con extra `smolvla` (`pip install 'lerobot[smolvla]'`), cargando `SmolVLAPolicy` junto con sus pre/post-procesadores; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a una política VLA de robot.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ivelin/zk0-smolvla-fl | 450.046.176 | no disponible | Pérdida eval 0,154 (1 dataset, 256 ejemplos) | Apache-2.0 | Hugging Face (59 descargas, 0 likes) |
| lerobot/smolvla_base | ~450 M (según la card del base, no disponible aquí) | no disponible | no disponible en la información proporcionada | Apache-2.0 | Hugging Face (modelo base) |
| Otros checkpoints SmolVLA/LeRobot para SO-100 | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de cifras de rendimiento de los modelos comparables, por lo que la comparación se limita a trazabilidad, licencia y disponibilidad.

## Limitaciones y advertencias
- El checkpoint corresponde a una sola ronda federada registrada con 2 clientes y 2 épocas locales; la pérdida media de entrenamiento por cliente es alta (4,49 con desviación 3,61) y el modelo difícilmente generaliza más allá de las tareas de entrenamiento.
- La card retira explícitamente cifras publicadas en versiones anteriores (250 rondas, 4 clientes, pérdida 0,495) por no estar respaldadas en ningún artefacto; cualquier referencia a esas cifras debe descartarse.
- La provenance de la lista de datasets procede de un registro del proyecto compilado el 2026-11-14, no de `metrics.json`; no se puede verificar por separado que cada dataset listado haya contribuido a este checkpoint.
- Un dataset de entrenamiento (KeisukeSato1024/so101_pp_green_box) ya no está disponible en el Hub (404 verificado el 2026-11-16) y su licencia no se pudo verificar; otro (olingoudey/so101_stationary_mug445) no declara licencia, con lo que su reutilización comercial es incierta.
- Las licencias del Hub son metadatos introducidos por los uploaders y no han sido verificadas de forma independiente según la propia card.
- Aunque los pesos son Apache-2.0, las licencias de los datasets no son homogéneas; si el uso comercial requiere inferencia sobre escenas o datos derivados de los datasets usados, conviene revisar cada licencia.
- Solo se documenta inglés como idioma; no se garantiza soporte multilingüe.
- Riesgo de alucinación no documentado en la card, pero inherente a modelos visión-lenguaje-acción: las instrucciones pueden interpretarse de forma incorrecta fuera de la distribución de las tareas de entrenamiento.
- Orientado exclusivamente a tareas robóticas y al ecosistema LeRobot/SO-100/SO-101; no es un modelo de propósito general de texto.
- Sesgos o dominios particulares no documentados; la card no aporta datos sobre cuántos ejemplos por cliente se usaron ni la distribución exacta de tareas.
- No se han publicado benchmarks estándar que permitan comparar su rendimiento con alternativas de forma objetiva.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/ivelin/zk0-smolvla-fl
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Proyecto zk0 (issues y correcciones de datos): https://github.com/ivelin/zk0
- Repositorio/benchmark de referencia para retirar datasets: no disponible
- Dataset de evaluación: https://huggingface.co/datasets/Hupy440/Two_Cubes_and_Two_Buckets_v2
- Dataset de entrenamiento (ejemplos citados en la card): https://huggingface.co/datasets/ethanCSL/direction_test , https://huggingface.co/datasets/gimarchetti/so101-winnie-us5 , https://huggingface.co/datasets/olingoudey/so101_stationary_mug445 , https://huggingface.co/datasets/sebastiandavidlee/chopsticksTable2Organizer , https://huggingface.co/datasets/VoicAndrei/so100_cubes_three_cameras , https://huggingface.co/datasets/qm30631122/so101_grab_pen_20sec_50ep_SCB_102725_2 , https://huggingface.co/datasets/wsi-dev/tictactoe , https://huggingface.co/datasets/stanl1y/record_60_simple , https://huggingface.co/datasets/RickRain/Imperio , https://huggingface.co/datasets/shaunkirby/record-test , https://huggingface.co/datasets/giovipeg/record-test
- Framework de aprendizaje federado: Flower (https://flower.ai)
- Librería de robótica: LeRobot (https://github.com/huggingface/lerobot)
