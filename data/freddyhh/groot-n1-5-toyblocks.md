# freddyhh/groot-n1.5-toyblocks

## Resumen

`freddyhh/groot-n1.5-toyblocks` es un ajuste fino (fine-tuning) del modelo fundacional de robotica `nvidia/GR00T-N1.5-3B`, publicado por el usuario freddyhh sobre la libreria LeRobot 0.4.4. El checkpoint se entreno para la tarea `HCIS-ToyBlocksCollection-SingleArm-v0` en Isaac Sim 5.1 con un brazo Franka Panda: introducir un puente, un cilindro y un triangulo en una caja de almacenamiento a partir de instrucciones en lenguaje natural. El autor lo publica explicitamente como un resultado negativo: el modelo no resuelve la tarea.

El interes tecnico del checkpoint no esta en su rendimiento, sino en la documentacion del fallo. El ajuste se limito al proyector de la cabeza de acciones (518 M de parametros de un total de 2,4 B en el modelo base), manteniendo congelados el tower de vision, el LLM y el diffusion transformer. Se entreno con 198 demos scripted (450.450 frames a 60 fps) durante 2000 pasos en una GPU Colab T4, y en evaluacion en bucle cerrado completo 0 de 7 episodios.

La utilidad practica es servir como referencia reproducible de un modo de fallo concreto: la politica queda dominada por el estado articular, ignora practicamente la instruccion en lenguaje y no se recupera de un agarre fallido. Es relevante para quien entrene politicas de imitacion con GR00T y quiera diagnosticar por que una perdida offline baja no se traduce en exito en bucle cerrado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-Language-Action (VLA) basada en `nvidia/GR00T-N1.5-3B`: tower de vision, LLM y diffusion transformer para la cabeza de acciones; en este checkpoint solo se ajusta el proyector de la cabeza de acciones |
| Parametros totales | 829.060.096 (pesos completos en metadatos del Hub); el modelo base tiene 2,4 B y el autor indica que el checkpoint guarda solo los parametros entrenables (2,6 GB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (entrenado e inferido en fp16) |
| Idiomas soportados | no disponible; las instrucciones se probaron en forma de nombre y de color en ingles ("green object, blue object, red object") |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria LeRobot; repo de 2,7 GB) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura VLA de GR00T N1.5, que combina un tower de vision, un LLM y un diffusion transformer que genera chunks de acciones. En este fine-tuning se congelan el tower de vision, el LLM y el diffusion transformer (`tune_diffusion_model=false`), y solo se entrena el proyector de la cabeza de acciones, 518 M de los 2,4 B del modelo base. La inferencia produce chunks de 16 acciones (`policy_action_horizon=16`).

Los datos son `Eric-Hong/toyblocks-collection-act-v6` (revision `288aa9f`): 198 demos scripted, 450.450 frames a 60 fps, con los episodios 196 y 197 reservados para validacion. Cada episodio impar se reetiqueto con la forma de color de la instruccion, porque el evaluador usa la forma de nombre y la de color al 50 %. El entrenamiento fueron 2000 pasos con batch 8 (0,035 epocas), lr 1e-4 con decaimiento a 1e-5 (valores por defecto de LeRobot GR00T), en fp16 sobre una Colab T4 (sin bf16 ni FlashAttention 2 en sm_75, con parches en `scripts/colab/groot_t4/`), 84 minutos y 14,4 GB de VRAM pico. La perdida bajo de 0,519 a 0,015 (minimo 0,008). El checkpoint guarda solo los parametros entrenables; los congelados se reconstruyen desde `nvidia/GR00T-N1.5-3B` al cargar.

## Capacidades

- Generacion de chunks de acciones de 16 pasos para un brazo Franka Panda en Isaac Sim 5.1, condicionada por estado articular, imagenes de camara e instruccion en lenguaje natural.
- Seguimiento de instrucciones en dos formas (nombre del objeto y color del objeto) en ingles.
- Manipulacion pick-and-place de tres objetos (puente, cilindro y triangulo) hacia una caja de almacenamiento.
- Capacidades de razonamiento, codigo, matematicas, vision general, tool calling y agentes: no disponibles; el modelo es una politica de robotica, no un asistente conversacional.
- Capacidades multilingues: no disponibles.
- Capacidad especial: ninguna; el autor documenta que la instruccion en lenguaje tiene un efecto de 0,002 rad en la prediccion frente a 0,33 rad del estado articular.

## Casos de uso

- Referencia de resultado negativo en investigacion: el checkpoint permite reproducir y comparar un fallo concreto de ajuste de GR00T (0/7 episodios) frente a otros experimentos, gracias a que el autor documenta semillas, hiperparametros y metricas.
- Diagnostico de dominancia de estado: sirve para validar metodologias de sondeo (probes) que miden cuanto pesa cada modalidad de entrada en la prediccion de acciones, comparando perturbaciones de estado, imagen e instruccion.
- Auditoria de metricas offline frente a bucle cerrado: es un caso de estudio de por que una perdida offline baja (0,015) y una L1 de primera accion de 0,016 rad no implican exito en evaluacion cerrada.
- Pruebas de infraestructura en GPU consumer: el autor documenta los parches necesarios para ejecutar GR00T en una T4 (sm_75, sin bf16 ni FlashAttention 2), utiles para montar entornos de evaluacion de bajo coste.
- Base para experimentos de correccion: al estar congelado el resto de la red, se puede partir de este proyector y probar tecnicas de recuperacion ante agarres fallidos o de aumento del peso de la instruccion en el condicionamiento.
- Evaluacion de pipelines de LeRobot: el checkpoint incluye los preprocesadores y postprocesadores de normalizacion de estado y accion del dataset, por lo que sirve para probar el flujo completo `--policy.type=groot` con datos propios.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Evaluacion offline (episodios 196-197 retenidos) | L1 de primera accion articular: 0,016 rad; acuerdo de pinza: 1,00; 200 ms por chunk de 16 acciones en T4 |
| Evaluacion en bucle cerrado (evaluador de 60 s) | 0 de 7 episodios completados (semilla 42: 0/5; semilla 0: 0/2) |
| Tiempo de pared por episodio de 60 s en T4 | aproximadamente 10,5 minutos |
| Perdida de entrenamiento | 0,519 a 0,015 (minimo 0,008) |
| Sonda de sensibilidad | estado articular: 0,33 rad; imagenes: 0,11-0,20 rad; instruccion: 0,002 rad |

El autor advierte que la L1 de primera accion no demuestra que la politica funcione, porque la primera accion esta cerca del estado articular actual. En todos los episodios cerrados el brazo se queda aparcado junto a o por encima de la caja entre los 4 y los 15 s hasta agotar el tiempo; en uno de ellos coloco primero el puente verde en la caja (a los 11 s, cerca del tiempo del experto scripted) y luego tiro el cilindro azul fuera de la mesa. No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el entrenamiento en fp16 alcanzo 14,4 GB de VRAM pico en una T4, y la carga completa de los 3 B parametros mas el estado del optimizador provoco OOM en una VM de Colab de 12 GB.
- GPU recomendadas: el autor uso una NVIDIA T4 de Colab (sm_75) con parches especificos; no se documentan pruebas en A100, H100 ni RTX 4090.
- GPU consumer: la T4 es una GPU de gama de servidor de bajo consumo; no hay datos de ejecucion en RTX 4090 u otras consumer.
- Opciones de despliegue: LeRobot 0.4.4 con `--policy.type=groot`; la carga requiere los parches `scripts/colab/groot_t4/` en `PYTHONPATH` y `GROOT_T4_PATCH=1`, que tambien restauran los pesos congelados desde `nvidia/GR00T-N1.5-3B`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 200 ms por chunk de 16 acciones en T4; aproximadamente 10,5 minutos de tiempo de pared por episodio de 60 s en el evaluador.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `freddyhh/groot-n1.5-toyblocks` | 829 M en el Hub (2,4 B en el base) | no disponible | 0/7 episodios en bucle cerrado | apache-2.0 | Hugging Face, 0 descargas, 0 likes |
| `nvidia/GR00T-N1.5-3B` | 3 B (2,4 B segun el autor) | no disponible | no disponible en esta tarea | no disponible en la informacion | Hugging Face (modelo base) |
| Politica experta scripted del entorno `HCIS-ToyBlocksCollection-SingleArm-v0` | no aplica | no aplica | referencia de tiempo: coloca el puente verde a los 11 s | no disponible | Isaac Sim 5.1 |

No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo no resuelve la tarea: 0 de 7 episodios completados en bucle cerrado.
- Dominancia del estado articular: la sonda muestra 0,33 rad de efecto del estado frente a 0,002 rad de la instruccion, por lo que el lenguaje se ignora en la practica.
- No hay recuperacion ante un agarre fallido; la politica aparca el brazo junto a la caja hasta el time-out.
- Sesgos conocidos: no disponibles; el autor no documenta analisis de sesgo.
- Riesgo de alucinacion: no aplica en el sentido conversacional, pero si existe el riesgo de interpretar la baja perdida offline como senal de exito.
- Limitaciones de idioma: solo se probaron instrucciones en ingles, en forma de nombre y de color.
- Restricciones de licencia: apache-2.0 en el checkpoint; el modelo base `nvidia/GR00T-N1.5-3B` tiene su propia licencia, no detallada en la informacion disponible, que debe verificarse antes de uso comercial.
- Caveat de produccion: la carga exige los parches de T4 del repositorio del autor y reconstruir los pesos congelados desde el modelo base; el checkpoint no es autocontenido.
- El entrenamiento se hizo en fp16 sobre sm_75 sin bf16 ni FlashAttention 2; no hay garantia de que los parches se comporten igual en otras arquitecturas.
- El checkpoint se entreno con 0,035 epocas (2000 pasos, batch 8) sobre 198 demos, lo que puede ser insuficiente para la tarea.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/freddyhh/groot-n1.5-toyblocks
- Modelo base: https://huggingface.co/nvidia/GR00T-N1.5-3B
- Dataset: https://huggingface.co/datasets/Eric-Hong/toyblocks-collection-act-v6
- Informe de resultados: `experiments/groot_toy_blocks/RESULTS.md` en el repositorio del proyecto del curso, rama `groot-toy-blocks` (no se proporciona URL)
- Parches para T4: `scripts/colab/groot_t4/` en el repositorio del proyecto del curso (no se proporciona URL)
- Evaluador: `eval/toy_blocks_collection_eval.py` en el repositorio del proyecto del curso (no se proporciona URL)
