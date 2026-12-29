# appvoid/cortex-95m

## Resumen

cortex-95m es un "world model" de flow matching discreto entrenado desde cero por el usuario appvoid, con solo 95 millones de parametros. Su tarea principal es la generacion de video pixel-art condicionada por una imagen previa (pipeline image-to-video): simula el comportamiento fisico de una escena en movimiento produciendo completados de pixel a partir del frame anterior. Ademas, soporta de forma experimental la generacion texto-a-video.

El modelo se plantea como el primer "GPT" de world models 2D: preentrenado para ser general, esteticamente cuidado y centrado en fisica, con resoluciones de trabajo de 16x16, 32x32 y 64x64 pixeles. Su relevancia actual radica en que demuestra hasta donde llega el entrenamiento end-to-end a nivel de pixel con un presupuesto de parametros muy pequeno, y en que publica sus metricas de rollout abiertamente.

La ficha recoge unicamente los datos publicados por el autor: la model card no detalla arquitectura numerica, licencia, idiomas ni datos de entrenamiento, por lo que esos campos se marcan como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | World model de flow matching discreto con atencion espacial, flujo categorico, entrenamiento conjunto de texto y condicionamiento de movimiento basado en JEPA |
| Parametros totales | 95 millones (aproximado, segun el nombre y la model card) |
| Parametros activos | No es MoE; no disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | PyTorch (repo de 65,7 GB; checkpoint `latest.json` y metricas en el repo) |

## Arquitectura y entrenamiento

El modelo es un world model de flow matching discreto entrenado desde cero de extremo a extremo con 95 millones de parametros. La model card cita cuatro rasgos arquitectonicos principales: atencion espacial (spatial self-attention), flujo categorico (categorical flow), entrenamiento conjunto de texto (joint text training) y condicionamiento de movimiento basado en JEPA (jepa-based motion conditioning). Todos ellos se orientan a hacer viable el entrenamiento end-to-end de un world model a nivel de pixel con un modelo de este tamano.

El entrenamiento se realizo en el dominio pixel-art a tres resoluciones nativas: 16x16, 32x32 y 64x64, y el checkpoint publicado corresponde al paso 224.864 (`previews/step-000224864`). La model card menciona tambien "first-frame training" como opcion que habilita ejemplos condicionados por texto. No se indica el numero de tokens, la composicion del dataset ni si se emplearon etapas de RLHF o DPO. El autor afirma que el modelo esta preentrenado para ser general y estar centrado en fisica.

## Capacidades

- Generacion de video pixel-art por image-to-video: predice la evolucion de una escena a partir de una imagen observada.
- Generacion texto-a-video experimental, condicionada por descripciones textuales como "A wooden door swings inward while its frame stays fixed" o "A wheel rolls without slipping".
- Simulacion de fisica 2D a nivel de pixel: rebotes, colisiones en cadena, ocultaciones y reapariciones, caida de lluvia y reflexion de rayos.
- Capacidad de "completado de pixel" (pixel completions) a partir del frame anterior, trabajando en resoluciones nativas de 16x16, 32x32 y 64x64.
- Condicionamiento de movimiento mediante JEPA, lo que permite guiar la trayectoria del rollout.
- Entrenamiento conjunto de texto, lo que enfoquea la generacion condicionada por lenguaje.

## Casos de uso

- Generacion de sprites y animaciones para videojuegos pixel-art: dado un frame inicial de 16x16 o 32x32, el modelo produce la animacion del objeto o personaje, integrable en pipelines de arte de bajo presupuesto.
- Prototipado de mecanicas fisicas en videojuegos: simulacion de rebotes, colisiones y cadenas de movimiento en escenas reducidas para validar comportamiento antes de implementarlo en un motor.
- Investigacion en world models de baja escala: el modelo es un banco de pruebas economico para estudiar flow matching discreto y condicionamiento JEPA con 95 millones de parametros.
- Generacion de assets para demos tecnicas e interfaces: sprites animados minimalistas para prototipos de UI, visualizaciones embebidas o documentacion.
- Creacion de clips de pixel-art con texto: la via texto-a-video, aunque experimental y con artefactos de color documentados, sirve para privar de cero conceptos como "un objeto cae sobre otro y propaga movimiento".
- Dataset sintetico para entrenamiento: rollouts controlados con semillas fijas y metricas publicadas permiten generar pares de frames anotados para modelos de vision compactos.
- Validacion de metricas de world models: la gallery y las metricas de rollout (Motion F1, precision de pixel en movimiento, precision de rollout) permiten comparar checkpoints de forma reproducible.

## Benchmarks y rendimiento

La model card publica metricas de rollout por resolucion, con semillas fijas y sin seleccion de ejemplos. No se han publicado benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) ni comparaciones con modelos de terceros.

| Resolucion | Motion F1 | Precision de pixel en movimiento | Precision de rollout | Copia de primer frame |
|---|---:|---:|---:|---:|
| 16x16 | 0.9967 | 0.9867 | 0.9990 | 0.9618 |
| 32x32 | 0.7845 | 0.8213 | 0.9902 | 0.9372 |
| 64x64 | 0.6105 | 0.7291 | 0.9852 | 0.9460 |

La lectura de estos datos debe ser cautelosa: la precision de rollout se mantiene muy alta en las tres resoluciones (0,9990 a 0,9852), mientras que la copia del primer frame oscila entre 0,9372 y 0,9618, lo que sugiere que el modelo retiene gran parte de la informacion del frame inicial. Las metricas de movimiento (Motion F1 y precision de pixel en movimiento) caen de forma marcada al aumentar la resolucion, de 0,9967 en 16x16 a 0,6105 en 64x64, lo que concuerda con la limitacion declarada por el autor de un "muro" de calidad mas alla de 32x32.

## Requisitos de hardware

- VRAM para inferencia: no disponible de forma explicita. Con 95 millones de parametros, el peso en fp16 ronda los 190 MB mas overhead de activaciones; el repo completo ocupa 65,7 GB por los checkpoints y previews, no por el modelo en si.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4070, RTX 4090) deberia poder ejecutar el modelo por tamano; no hay datos oficiales de requisitos ni de tiempos.
- Cabe en GPU consumer: si, por tamano de parametros, aunque el autor no publica perfiles de VRAM.
- Opciones de despliegue: libreria PyTorch (unico formato declarado). No se mencionan vLLM, llama.cpp, Ollama ni TGI, y no se han publicado pesos GGUF.
- Latencia y throughput: no disponibles. La model card menciona `gallery.json`, `metrics.jsonl` y `latest.json` como artefactos de trazabilidad, sin datos de rendimiento de inferencia.

## Comparativa con modelos similares

No se dispone de comparaciones publicadas con otros modelos de la misma categoria en la informacion proporcionada. Por tanto, los campos de comparativa se marcan como no disponibles.

| Modelo | Parametros | Contexto / resolucion | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cortex-95m | 95 M (aprox.) | 16x16, 32x32, 64x64 | Motion F1 0,6105-0,9967 segun resolucion | no disponible | Hugging Face (appvoid/cortex-95m) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El autor identifica como problema principal el entrenamiento end-to-end con un codificador de texto tan pequeno.
- La generacion texto-a-video produce versiones en color "negativo" de las animaciones originales; la causa raiz no ha sido identificada, aunque parece relacionada con el tamano del codificador.
- El rendimiento parece chocar con un muro mas alla de 32x32; se requiere entrenamiento a mayor escala para confirmarlo.
- La licencia no esta publicada: no hay autorizacion explicita de uso comercial y debe verse como no apta para produccion hasta que el autor la aclare.
- La ficha no reporta sesgos, idiomas soportados ni evaluaciones de alucinacion; el dominio se limita a pixel-art y a escenas fisicas muy simples.
- La precision de rollout alta (0,9852-0,9990) va acompanada de una copia de primer frame muy elevada (0,9372-0,9618), lo que sugiere que parte del exito se debe a la persistencia del frame inicial y no a la generacion de movimiento nuevo.
- Es un modelo de investigacion de primera generacion, con demos y galerias de ejemplos; no hay garantias de robustez en escenas fuera del dominio de entrenamiento.
- El repositorio completo pesa 65,7 GB por los artefactos de galeria y checkpoints; no es un despliegue ligero pese al tamano del modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/appvoid/cortex-95m
- Demo (Space): https://huggingface.co/spaces/appvoid/cortex-95m
- Notebook de entrenamiento: enlace listado en la model card como "Training notebook" (URL parcial: https://huggingface. sin completar en la informacion proporcionada)
- Galeria de previews y metadatos: `./previews/step-000224864/gallery.json`
- Metricas de entrenamiento: `./metrics.jsonl`
- Metadatos del checkpoint: `./latest.json`
