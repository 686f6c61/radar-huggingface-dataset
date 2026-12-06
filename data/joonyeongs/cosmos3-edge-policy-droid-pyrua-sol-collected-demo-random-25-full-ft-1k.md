# joonyeongs/cosmos3-edge-policy-droid-pyrua-sol-collected-demo-random-25-full-ft-1k

## Resumen

Cosmos3-Edge-Policy-DROID (variante `pyrua_sol_collected_demo_random_25_edge_full_bs64_1k`) es un ajuste fino del modelo de politica robotica `nvidia/Cosmos3-Edge-Policy-DROID` de NVIDIA, publicado por el usuario `joonyeongs`. Se trata de un checkpoint de investigacion orientado a la seleccion de datos de entrenamiento por aprendizaje supervisado (SFT), no de un modelo de proposito general. El modelo toma observaciones visuales y produce secuencias de acciones motoras (chunks de 32 pasos de posiciones articulares) para tareas de manipulacion robotica en el entorno RoboLab.

El modelo parte de la familia Cosmos3, que combina una torre de comprension (vision-lenguaje) con un generador de acciones; en este ajuste se congela la torre de comprension y se entrena a fondo el generador. Con 3.859.003.312 parametros totales y un repositorio de 9,2 GB en formato safetensors, es un modelo de escala media que requiere GPU de datacenter para su servicio (se entreno en 2x A100-80GB durante 7,8 horas).

Su relevancia es metodologica: forma parte de un conjunto de 24 ejecuciones que comparan estrategias de curacion de datos SFT (seleccion aleatoria, diversa, cercana y lejana respecto a la politica base). Este checkpoint concreto usa 25 demostraciones por tarea en 6 tareas, muestreadas uniformemente sin curriculum ni reponderacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cosmos3 (torre de comprension vision-lenguaje + generador de acciones; transformer) |
| Parametros totales | 3.859.003.312 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors sin cuantizar) |
| Idiomas soportados | no disponible |
| Licencia | OpenMDW License 1.1 (hereda la del modelo base) |
| Formato de pesos | safetensors (mismo layout que el checkpoint base; solo difieren los shards del transformer) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Cosmos3 de NVIDIA, que separa una torre de comprension (modelo vision-lenguaje que procesa las observaciones) de un generador de acciones. En este ajuste fino se entrena a fondo el generador (todos los pesos del lado generador) mientras la torre de comprension permanece congelada, con las claves y valores de texto en cache. La salida son chunks de 32 pasos de posiciones articulares (joint positions).

El entrenamiento se realizo sobre el dataset `joonyeongs/pyrua-sol-collected-demo-random-25` (25 demostraciones por tarea, 6 tareas), con seleccion aleatoria desde el conjunto PyRUA-Lean. Se usaron ventanas de trayectoria completa muestreadas uniformemente, sin curriculum ni reponderacion. Configuracion: learning rate 2e-5, 50 pasos de warmup lineal, decaimiento lineal, batch global de 64 (2 GPUs x 32 x acumulacion 1), 1000 actualizaciones, hardware 2x A100-80GB durante 7,8 horas. El codigo de entrenamiento esta en la rama `robolab-droid-train-edge-privileged-phases` del repositorio `joonyeongs/cosmos-framework` (commit `95bad15`).

## Capacidades

- Generacion de acciones roboticas: predice chunks de 32 pasos de posiciones articulares a partir de observaciones visuales.
- Control de manipulacion en el entorno RoboLab (tareas como apilar bloques, depositar objetos en contenedores).
- Procesamiento de instrucciones de tarea en lenguaje natural (las tareas se describen en texto, p. ej. "Put the lizard away in the bin").
- Ajuste fino especifico por tarea: el modelo esta especializado en el conjunto de 6 tareas del dataset de entrenamiento.
- No se documentan capacidades de tool calling, agentes multi-paso, vision general, audio ni modo de razonamiento explicito.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Investigacion en curacion de datos SFT: sirve como uno de los 24 puntos de comparacion para estudiar como la seleccion de demostraciones (aleatoria frente a diversa o cercana a la politica base) afecta al rendimiento de la politica; se usaria junto a los otros checkpoints del mismo grupo de W&B.
- Evaluacion de politicas en RoboLab: desplegado con `action_policy_server_robolab` para medir exito en bucle cerrado en las 6 tareas de manipulacion del dataset.
- Reproduccion de experimentos de ajuste fino: el checkpoint permite reproducir el entrenamiento descrito (lr 2e-5, 1000 pasos, batch 64) y verificar el efecto del muestreo uniforme sin curriculum.
- Punto de partida para ajustes posteriores: al conservar el layout exacto del checkpoint base, puede servir como inicializacion para nuevos fine-tunings sobre otros conjuntos de demostraciones.
- Analisis de error de prediccion de acciones: comparando los chunks predichos con las acciones demostradas (MAE en radianes) para diagnosticar sesgos del modelo en tareas concretas.
- Estudio de transferencia desde el modelo base DROID: permite aislar cuanto del rendimiento proviene del preentrenamiento de NVIDIA y cuanto del conjunto de datos reducido (25 demos por tarea).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card incluye una comprobacion de exportacion (no una evaluacion de politica) que compara los chunks predichos de 32 pasos con las acciones demostradas, medida como error absoluto medio (MAE) en radianes:

| Episodio | Frame | Tarea | MAE (rad) |
|---|---|---|---|
| 0 | 0 | Put the lizard away in the bin | 0.0589 |
| 0 | 69 | Put the lizard away in the bin | 0.0464 |
| 25 | 0 | Put the canned food in the grey bin | 0.0350 |
| 25 | 60 | Put the canned food in the grey bin | 0.0562 |
| 50 | 0 | Stack the blocks red, blue, green, yellow | 0.0805 |
| 50 | 292 | Stack the blocks red, blue, green, yellow | 0.0547 |
| 75 | 0 | Put all the red things in the grey bin | 0.1763 |
| 75 | 225 | Put all the red things in the grey bin | 0.1430 |
| | | **Media** | **0.0814** |

El exito en bucle cerrado en RoboLab no se ha evaluado todavia. El autor advierte explicitamente que esta tabla no mide exito de tarea.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 3.859 millones de parametros en safetensors (aproximadamente 16 bits por peso), el peso del modelo ronda los 7,7 GB, por lo que se necesita margen adicional para activaciones y cache de la torre de comprension.
- GPU recomendadas: el entrenamiento se realizo en 2x A100-80GB; para servicio se recomienda al menos una GPU de datacenter (A100, H100) por la carga de la torre de vision-lenguaje y del generador.
- GPU de consumo: no se confirma compatibilidad con RTX 4090 u otras GPU de consumo; no hay datos publicados.
- Opciones de despliegue: servidor propio del framework Cosmos (`python -m cosmos_framework.scripts.action_policy_server_robolab`) con `--format-prompt-as-json True --guidance-interval 960 1001`. No se documentan vLLM, llama.cpp, Ollama ni TGI para este modelo.
- Latencia y throughput: no disponibles.
- Nota de servicio: debe servirse con el giro de pinza por defecto (no pasar `--no-flip-gripper`).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (`joonyeongs/...random-25-full-ft-1k`) | 3.859.003.312 | no disponible | MAE medio 0.0814 rad (comprobacion de exportacion) | OpenMDW 1.1 | Hugging Face, 0 descargas |
| `nvidia/Cosmos3-Edge-Policy-DROID` (base) | no disponible | no disponible | no disponible | OpenMDW 1.1 | Hugging Face (NVIDIA) |
| Otros checkpoints del mismo grupo (24 ejecuciones) | no disponible | no disponible | no disponible | OpenMDW 1.1 | Hugging Face (autor `joonyeongs`) |

No se dispone de datos de benchmarks ni de especificaciones completas de los modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de investigacion: es un checkpoint de un estudio de seleccion de datos, no un modelo listo para produccion.
- Sin evaluacion de exito en bucle cerrado: el rendimiento real en tareas RoboLab no se ha medido; la tabla de MAE no es una medida de exito.
- Especializacion estrecha: entrenado solo sobre 6 tareas y 25 demostraciones por tarea; probablemente no generaliza fuera de ese conjunto.
- Error variable por tarea: el MAE oscila entre 0.0350 y 0.1763 rad, con la tarea "Put all the red things in the grey bin" claramente peor.
- Sesgos conocidos: no documentados; al derivar de un modelo base de NVIDIA y de un dataset reducido, puede heredar sesgos de ambos.
- Riesgo de alucinacion en la prediccion de acciones: no documentado de forma especifica, pero inherente a los modelos generativos de acciones.
- Limitaciones de contexto e idioma: no disponibles.
- Licencia: OpenMDW License 1.1 (la del modelo base); deben revisarse sus terminos para uso comercial antes de cualquier despliegue.
- Requisito operativo: servir con el giro de pinza por defecto; omitirlo altera el comportamiento esperado.
- Repositorio con 0 descargas y 0 likes: sin validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/joonyeongs/cosmos3-edge-policy-droid-pyrua-sol-collected-demo-random-25-full-ft-1k
- Modelo base: https://huggingface.co/nvidia/Cosmos3-Edge-Policy-DROID
- Dataset de entrenamiento: https://huggingface.co/datasets/joonyeongs/pyrua-sol-collected-demo-random-25
- Dataset de comprobacion de exportacion: https://huggingface.co/datasets/joonyeongs/cosmos3-edge-pyrua-sol-fixed-150
- Codigo de entrenamiento: https://github.com/joonyeongs/cosmos-framework/tree/robolab-droid-train-edge-privileged-phases
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
