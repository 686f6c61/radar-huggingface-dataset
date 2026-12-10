# Multilingual-Multimodal-NLP/Kernel-RSI-35B-A3B-Alpha

## Resumen

Kernel-RSI-35B-A3B-Alpha es un checkpoint de tipo alpha publicado por el colectivo Multilingual-Multimodal-NLP, obtenido mediante fine-tuning supervisado (SFT) del modelo base Qwen/Qwen3.6-35B-A3B. Su proposito declarado es el desarrollo de kernels para GPU asistido por herramientas, es decir, la generacion y optimizacion de codigo de bajo nivel (CUDA y similares) dentro de un bucle de agente con acceso a un entorno de evaluacion en GPU.

El modelo emplea la arquitectura qwen3_5_moe del checkpoint original, con 35.107.181.936 parametros totales en formato BF16 (16 shards de safetensors y 1.026 tensores) y un pipeline declarado de image-text-to-text, lo que indica que conserva capacidad multimodal de entrada. El entrenamiento se realizo a partir de 6.548 sesiones de profesor sobre tareas del conjunto de test oficial de KernelGenBench, convertidas en 8.120 filas de SFT, con un batch global de 16 y checkpoint en el paso 500, sobre 128 GPUs H20.

La relevancia de esta ficha es doble. Por un lado, documenta un experimento de "reinforcement/synthetic instruction" aplicado a kernel engineering. Por otro, y de forma critica, el propio autor advierte que el modelo fue entrenado con trayectorias del test set oficial, por lo que su puntuacion en ese conjunto no constituye una medida de generalizacion independiente. Cualquier evaluacion debe tratar sus resultados como contaminados por construccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_5_moe (MoE, segun tag y configuracion exportada; detalles de capas no disponibles) |
| Parametros totales | 35.107.181.936 |
| Parametros activos | no disponible (el sufijo A3B sugiere ~3B activos, dato no confirmado en la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoint publicado en BF16; no se documentan GGUF ni otras variantes) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (heredada del modelo base) |
| Formato de pesos | safetensors (16 shards, BF16) |

## Arquitectura y entrenamiento

El checkpoint parte del modelo base Qwen3.6-35B-A3B y conserva su arquitectura qwen3_5_moe, un transformer con mezcla de expertos segun la nomenclatura del tag y de la configuracion exportada (que registra Transformers 5.16.0). El fine-tuning es de tipo SFT: se recopilaron 6.548 sesiones de profesor correspondientes a tareas del conjunto de test oficial de KernelGenBench y se transformaron en 8.120 filas de entrenamiento supervisado. El entrenamiento se detuvo en el paso 500 con batch global de 16, empleando 128 GPUs H20.

El autor especifica que este checkpoint no es el modelo entrenado con trayectorias semilla: el dataset publico Kernel-RSI es un corpus separado. El pipeline declarado es image-text-to-text, de modo que el modelo mantiene la interfaz de procesador multimodal del base, aunque las capacidades de vision no se documentan en detalle. No se mencionan fases de RLHF o DPO, ni innovaciones de decodificacion (decodificacion especulativa, atencion lineal) en la informacion disponible.

## Capacidades

- Generacion de codigo orientado a kernels de GPU: el entrenamiento se centra en tareas de KernelGenBench, con generacion de implementaciones y optimizacion de bajo nivel.
- Uso de herramientas (tool calling) dentro de un bucle de agente: la model card indica explicitamente "GPU kernel development with tools" y que la recoleccion de tareas requiere el entorno de herramientas y un evaluador GPU compatible.
- Razonamiento multi-paso orientado a agentes: las sesiones de profesor y la evaluacion por tareas implican iteracion sobre el codigo generado.
- Entrada multimodal image-text-to-text segun el pipeline declarado (sin detalle de tareas concretas de vision).
- Plantilla de chat y procesador incluidos en el checkpoint, compatibles con el flujo de Transformers.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Generacion asistida de kernels CUDA en investigación: el modelo propone implementaciones para tareas de KernelGenBench dentro de un entorno con evaluador GPU, lo que permite iterar sobre correccion y rendimiento.
- Reproduccion de experimentos de RSI sobre codigo de bajo nivel: al estar publicado el checkpoint y el dataset semilla por separado, sirve para replicar el pipeline de SFT con trayectorias de profesor.
- Estudio de contaminacion de benchmarks: es un caso de analisis util para medir como el entrenamiento sobre el test set infla las puntuaciones, dado que el autor documenta explicitamente la procedencia.
- Prototipado de agentes de optimizacion de codigo: integrado en un bucle con herramientas de compilacion y profiling, puede generar variantes de un kernel y seleccionar la mejor segun metricas del evaluador.
- Base para ablaciones de fine-tuning: al partir de Qwen3.6-35B-A3B, permite comparar el efecto del SFT especializado frente al modelo base en tareas de codigo de sistemas.
- Investigacion en modelos multimodales aplicados a codigo: el pipeline image-text-to-text permite explorar si diagramas o capturas de rendimiento mejoran la generacion de kernels (sin evidencia publicada al respecto).

## Benchmarks y rendimiento

| Evaluacion | Resultado | Nota |
|---|---|---|
| KernelGenBench (test oficial, 207 tareas) | 147/207 (71,01 %) | Combinacion de la ejecucion original (111 correctas) y un retest dirigido que recupero 36 tareas; 59 incorrectas y 1 sin puntuar al detenerse la evaluacion |
| Evaluacion completa fresca de 207 tareas | no disponible | El autor indica que el numero no proviene de una evaluacion completa nueva |
| Rendimiento held-out | no disponible | El entrenamiento uso trayectorias del test set oficial; el resultado no es generalizacion independiente |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 70,2 GB solo para los pesos BF16, mas asignaciones de runtime; se recomienda provisionar memoria de acelerador holgada por encima de esa cifra.
- GPUs recomendadas: el entrenamiento se realizo en 128 H20; para inferencia BF16 se necesitan aceleradores con al menos 80 GB por dispositivo (A100 80 GB, H100) o reparto multi-GPU con device_map="auto".
- GPU de consumo: no cabe en tarjetas consumer de 24 GB en BF16; no se documentan versiones cuantizadas (GGUF, AWQ, GPTQ) que permitan reducir requisitos.
- Opciones de despliegue: Transformers con AutoModelForImageTextToText, PyTorch y Accelerate; requiere una version de Transformers compatible con qwen3_5_moe (la configuracion registra 5.16.0). No se documentan vLLM, llama.cpp, Ollama ni TGI para este checkpoint.
- Latencia y throughput: no disponibles. El autor senala que la inferencia en GPU no se volvio a ejecutar como parte de la publicacion.
- Dependencia adicional: la recoleccion de tareas de kernel requiere el entorno de herramientas y un evaluador GPU compatible; los pesos por si solos no proporcionan esos servicios.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kernel-RSI-35B-A3B-Alpha | 35,1 B (MoE) | no disponible | SFT para kernels GPU con herramientas, entrenado sobre test set oficial | Apache 2.0 | Hugging Face, checkpoint alpha |
| Qwen/Qwen3.6-35B-A3B (base) | 35,1 B (MoE) | no disponible | Modelo generalista multimodal del que deriva | Apache 2.0 (segun herencia declarada) | Hugging Face |
| Alternativas especializadas en generacion de kernels | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos comparativos de rendimiento frente a otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Contaminacion de benchmark: el modelo fue entrenado con trayectorias de profesor del test set oficial de KernelGenBench; su puntuacion de 71,01 % no debe presentarse como rendimiento held-out.
- Resultado compuesto: el 147/207 combina una ejecucion original afectada por fallos de API/servicio y un retest dirigido, no una evaluacion completa nueva.
- Estado alpha: checkpoint en el paso 500, sin validacion exhaustiva publicada; el autor no volvio a ejecutar inferencia en GPU para esta publicacion.
- Dependencia de infraestructura: sin el entorno de herramientas y el evaluador GPU, el modelo no puede completar tareas de kernel de extremo a extremo.
- Idiomas y sesgos: no se documentan idiomas soportados ni analisis de sesgos; se desconoce el comportamiento fuera del dominio de kernels.
- Riesgo de alucinacion: no evaluado en la informacion disponible; en codigo de bajo nivel, una salida incorrecta puede compilar pero producir resultados erroneos.
- Licencia: Apache 2.0 heredada del base, lo que permite uso comercial, pero las limitaciones de calidad y contaminacion desaconsejan su uso en produccion sin evaluacion propia.
- Contexto: la longitud de ventana no esta documentada, lo que impide planificar tareas que requieran contextos largos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Multilingual-Multimodal-NLP/Kernel-RSI-35B-A3B-Alpha
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Dataset semilla Kernel-RSI: https://huggingface.co/datasets/Multilingual-Multimodal-NLP/Kernel-RSI
- Codigo: https://github.com/CSJianYang/Industrial-Coder/tree/main/Kernel/Kernel-RSI
- Coleccion: https://huggingface.co/collections/Multilingual-Multimodal-NLP/kernel-rsi-6b18ed1b329e0d1964614547
- Procedencia de entrenamiento y evaluacion: TRAINING_PROVENANCE.json (en el repositorio del modelo)
- Licencia: LICENSE (en el repositorio del modelo)
