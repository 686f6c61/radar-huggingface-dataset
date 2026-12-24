# FCCYIN/SuTaR-SmolVLA

## Resumen

SuTaR-SmolVLA es una política de visión-lenguaje-acción (VLA) derivada de `lerobot/smolvla_base` y adaptada por el autor FCCYIN para manipulación robótica con contacto físico intenso (contact-rich manipulation). El modelo incorpora observaciones táctiles RGB (dos imágenes táctiles por paso) junto con instrucción de tarea, estado del robot y cámara de cabeza, y predice directamente acciones motoras. La innovación principal es el uso de un "response surrogate" durante el entrenamiento que ayuda a seleccionar correcciones táctiles útiles; en inferencia la política adaptada predice acciones sin necesidad de ese componente auxiliar.

La release cubre seis tareas de simulación del benchmark UniVTAC (Lift Bottle, Pull-out Key, Lift Can, Put Bottle in Shelf, Insert Hole e Insert Tube), cada una con su checkpoint completo que incluye el encoder T3 congelado y los adaptadores táctiles. No se incluyen checkpoints para robot real. El paper asociado reporta un 69,0 % de éxito medio en las seis tareas de simulación con 100 ensayos por tarea.

Es relevante ahora porque combina el ecosistema LeRobot/SmolVLA con percepción táctil RGB, un área poco cubierta en modelos VLA open source, y publica los pesos bajo licencia Apache 2.0 con código de evaluación reproducible sobre UniVTAC.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) basada en SmolVLA, con encoder táctil T3 congelado y adaptadores táctiles |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (componentes SmolVLA/SmolVLM2 y pesos T3 bajo licencia MIT segun T3_LICENSE) |
| Formato de pesos | safetensors (libreria `lerobot`) |

## Arquitectura y entrenamiento

SuTaR-SmolVLA parte de `lerobot/smolvla_base`, una política VLA que combina un modelo de visión-lenguaje (SmolVLM2) con un cabezal de acciones que emite chunks de acciones. Sobre esa base, el autor añade un encoder táctil T3 congelado y adaptadores específicos para incorporar dos imágenes táctiles RGB por paso. Las entradas de la política son: instrucción de tarea, estado del robot, RGB de cámara de cabeza y dos RGB táctiles; en las tareas Lift Can e Insert Tube se añade además RGB de cámara de muñeca.

La salida es un chunk de 50 acciones, cada una con siete objetivos relativos de articulaciones del brazo y un comando absoluto de pinza. Durante el entrenamiento se emplea un "response surrogate" que ayuda a seleccionar correcciones táctiles útiles; en inferencia ese componente no se usa y la política adaptada predice acciones directamente. No se dispone de datos sobre número de tokens de entrenamiento, composición del dataset ni uso de RLHF/DPO en la información proporcionada.

## Capacidades

- Generación de acciones motoras para manipulación robótica: chunks de 50 acciones con 7 objetivos relativos de articulaciones y comando absoluto de pinza por paso.
- Percepción multimodal: instrucción de tarea en lenguaje natural, estado del robot, RGB de cámara de cabeza, dos RGB táctiles y, en dos tareas, RGB de cámara de muñeca.
- Manipulación con contacto físico intenso: las tareas incluidas (Lift Bottle, Pull-out Key, Lift Can, Put Bottle in Shelf, Insert Hole, Insert Tube) requieren correcciones táctiles.
- Ejecución de políticas por tarea: cada checkpoint está especializado en una tarea concreta de UniVTAC.
- Integración con el ecosistema LeRobot y con el código de evaluación de SuTaR sobre UniVTAC.
- No se documentan capacidades de tool calling, agentes multi-paso, razonamiento textual general ni generación de código.

## Casos de uso

- Investigación en manipulación con contacto: usar los seis checkpoints como línea base reproducible en UniVTAC para comparar métodos de fusión táctil-visual en tareas como Insert Hole o Insert Tube, donde la señal táctil es crítica.
- Evaluación de adaptadores táctiles: el release separa encoder T3 congelado y adaptadores, lo que permite estudiar el efecto de distintas estrategias de adaptación táctil sobre el mismo backbone SmolVLA.
- Desarrollo de pipelines de simulación a real: los checkpoints de simulación sirven como punto de partida para experimentos de transferencia a robot físico, aunque los checkpoints de robot real no están incluidos en esta release.
- Benchmarking de políticas VLA: el código de evaluación de SuTaR ejecuta ensayos headless sobre UniVTAC con un número configurable de trials, útil para comparar políticas bajo protocolo común.
- Prototipado de tareas de pick-and-place con contacto: Lift Bottle, Lift Can y Put Bottle in Shelf cubren manipulaciones de agarre y colocación que pueden servir de referencia para diseñar tareas propias.
- Formación y docencia en robótica: el flujo de descarga, servidor de política y evaluación en dos terminales documentado en la model card facilita reproducir el experimento en un entorno controlado.

## Benchmarks y rendimiento

El paper asociado reporta un 69,0 % de éxito medio en las seis tareas de simulación de UniVTAC, con 100 ensayos por tarea. No se proporcionan resultados desglosados por tarea ni comparativas numéricas con otros modelos en la información disponible.

| Metrica | Valor |
|---|---|
| Éxito medio en 6 tareas UniVTAC (simulación) | 69,0 % |
| Ensayos por tarea | 100 |
| Resultados por tarea | no disponible |
| Comparativa con otros modelos | no disponible |

## Requisitos de hardware

- Tamaño del repositorio: 7,9 GB (incluye los seis checkpoints, encoder T3 y adaptadores).
- VRAM estimada para inferencia: no disponible en la información proporcionada; depende del checkpoint cargado y del entorno de simulación.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: servidor de política de SuTaR (`scripts/serve.py`) con backend SmolVLA y entorno Python 3.12; evaluación sobre UniVTAC con `scripts/evaluate.py`. No se documentan despliegues con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SuTaR-SmolVLA | VLA con fusión táctil RGB sobre SmolVLA | no disponible | 69,0 % medio en 6 tareas UniVTAC (simulación) | Apache 2.0 | Hugging Face, 6 checkpoints por tarea |
| lerobot/smolvla_base | VLA base sin módulo táctil | no disponible | no disponible | no disponible en la información | Hugging Face |
| Otros VLA táctiles | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para una comparativa numérica con alternativas concretas.

## Limitaciones y advertencias

- Solo se publican checkpoints de simulación (UniVTAC); no hay checkpoints para robot real en esta release.
- Cada checkpoint está especializado en una única tarea; no hay un modelo único que cubra las seis tareas.
- El rendimiento reportado (69,0 % medio) implica un 31 % de fallos en simulación, lo que limita su uso directo en producción sin ajuste adicional.
- No se documentan sesgos, comportamiento multilingüe ni evaluación fuera de las seis tareas de UniVTAC.
- La licencia Apache 2.0 aplica al conjunto, pero los componentes SmolVLA/SmolVLM2 y los pesos T3 tienen licencias propias (ver LICENSE, NOTICE y T3_LICENSE); es necesario revisarlas antes de uso comercial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria publicada.
- La inferencia requiere el entorno Python 3.12 de SmolVLA y el entorno UniVTAC para evaluación; no se documentan formatos alternativos de despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/FCCYIN/SuTaR-SmolVLA
- Repositorio de código SuTaR: https://github.com/FCCYIN/SuTaR
- Simulador UniVTAC: https://github.com/univtac/UniVTAC
- Modelo base: https://huggingface.co/lerobot/smolvla_base
