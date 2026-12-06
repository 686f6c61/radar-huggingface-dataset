# kiplingliu/akg-opd-qwen3-1.7b

## Resumen

akg-opd-qwen3-1.7b es un modelo de generacion de texto derivado de Qwen3-1.7B, desarrollado por el usuario kiplingliu, especializado en la generacion de kernels CUDA para PyTorch. El modelo parte de un checkpoint previo afinado con supervisión (akg-sft-qwen3-1.7b) y se entrena mediante destilacion on-policy desde el profesor hkust-nlp/drkernel-8b, un modelo de 8.000 millones de parametros orientado a la misma tarea.

La relevancia del modelo reside en su enfoque de entrenamiento: en lugar de usar recompensas, aplica un gradiente de politica con divergencia KL inversa por token (A_t = log p_teacher - log p_student), donde el profesor puntua cada token generado por el alumno durante rollouts multi-turno sobre 32 tareas de KernelGYM. Esto permite transferir capacidad de generacion de codigo CUDA a un modelo de solo 1.720 millones de parametros, con un contexto de entrenamiento de hasta 20.480 tokens por secuencia.

El resultado es un modelo compacto que pasa del 0% de kernels correctos en KernelBench Level 2 (tanto la base Qwen3-1.7B como el checkpoint SFT) a un 38% en el paso 50, con un 34% de kernels que superan al baseline en velocidad (fast@1). Es, por tanto, un ejemplo practico de destilacion on-policy aplicada a un dominio tecnico muy especifico y con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3), no se detalla configuracion interna |
| Parametros totales | 1.720.574.976 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 20.480 tokens en entrenamiento; contexto nativo de Qwen3 no especificado en la informacion |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16) |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de Qwen3-1.7B en dos etapas: primero un ajuste supervisado (akg-sft-qwen3-1.7b) y despues una destilacion on-policy multi-turno desde el profesor drkernel-8b. El entrenamiento usa el script `scripts/opd.py` del repositorio arianbeh/agentic-kernel-generation-distiled, ejecutado como job de Slurm (3613199). En cada paso, el alumno resuelve 32 tareas de KernelGYM con 3 turnos por tarea, recibiendo feedback de compilacion, correccion y tiempos entre turnos, con plantilla de chat sin modo think, temperatura 1.0, top_p 1.0 y 8.192 tokens por turno.

El objetivo es un gradiente de politica con divergencia KL inversa por token (A_t = log p_teacher - log p_student), sin uso de recompensa. Se realizan 50 pasos (cada tarea se usa una sola vez), con learning rate 2e-6 (3 pasos de warmup y luego constante), sin weight decay, grad clip 1.0, pesos maestros en fp32 con autocast bf16 y secuencias limitadas a 20.480 tokens. Los pesos publicados estan en bf16 y deben servirse con la plantilla de chat sin modo think (etiquetas think vacias). La KL inversa de los rollouts de entrenamiento baja de 0.364 en el paso 1 a 0.303 en el paso 50.

## Capacidades

- Generacion de codigo CUDA: el modelo esta especializado en escribir kernels CUDA para operaciones de PyTorch, con feedback de compilacion y correccion durante el entrenamiento.
- Razonamiento multi-turno: entrenado con 3 turnos por tarea, usando la retroalimentacion de compilacion, correccion y tiempos entre turnos.
- Generacion de texto conversacional: pipeline text-generation con soporte de plantilla de chat.
- Modo sin think: se sirve con la plantilla de chat sin etiquetas think (vacias), segun indica el autor.
- Tool calling / function calling: no disponible en la informacion.
- Soporte de agentes: parcial, limitado al bucle de 3 turnos con feedback de KernelGYM usado en entrenamiento.
- Capacidades multilingues: no disponible.
- Vision, audio u otras modalidades: no disponibles.

## Casos de uso

- Generacion asistida de kernels CUDA: el modelo puede proponer implementaciones de kernels para operaciones de PyTorch, partiendo de una descripcion de la operacion y refinando la propuesta con feedback de compilacion y correccion, que es exactamente el regimen de entrenamiento.
- Optimizacion de rendimiento de kernels existentes: con un 34% de kernels que superan al baseline en velocidad (fast@1) en KernelBench Level 2, puede usarse como primer borrador en flujos de optimizacion de codigo GPU.
- Integracion en pipelines de CI para GPU: al ser un modelo de 1.720 millones de parametros con licencia Apache 2.0, puede desplegarse en infraestructura propia para generar y validar kernels dentro de un ciclo de compilacion y test automatizado.
- Prototipado rapido en investigacion de sistemas: util para explorar variantes de kernels en entornos academicos con recursos limitados, gracias a su tamano reducido frente al profesor de 8.000 millones.
- Destilacion y experimentacion con RL: el checkpoint y sus revisiones intermedias (step-10 a step-40) sirven como referencia reproducible para estudiar destilacion on-policy con divergencia KL inversa en dominios tecnicos.
- Educacion y formacion en programacion GPU: puede emplearse como generador de ejemplos de kernels CUDA con explicaciones, siempre con validacion humana por sus limitaciones de correccion (38% en KernelBench Level 2).

## Benchmarks y rendimiento

Evaluacion en KernelBench Level 2 (100 tareas, 3 turnos, 1 muestra, A100). Un kernel se considera correcto solo si pasa la comprobacion de correccion de KernelGYM y no se marca como decoy. Mejor resultado en el turno 3:

| Modelo | Correct | fast@1 | fast@1.2 | fast@1.5 |
|---|---|---|---|---|
| Qwen3-1.7B (base) | 0% | 0% | 0% | 0% |
| akg-sft-qwen3-1.7b | 0% | 0% | 0% | 0% |
| akg-opd-qwen3-1.7b, step 30 | 29% | 24% | 16% | 5% |
| akg-opd-qwen3-1.7b, step 50 (main) | 38% | 34% | 21% | 4% |
| drkernel-8b (profesor, misma plantilla sin think) | 87% | no disponible | 53% | no disponible |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 1.720 millones de parametros, en bf16 se requieren aproximadamente 3,5 GB solo para pesos; en cuantizacion de 8 bits unos 1,8 GB y en 4 bits alrededor de 1 GB, mas overhead de contexto y cache KV (estimaciones, no publicadas por el autor).
- GPU recomendadas: A100 (usada en la evaluacion del autor), H100 para mayor throughput; tambien cabe en GPUs consumer como RTX 4090, RTX 3090 o RTX 4070 Ti en bf16.
- Cabe en GPU consumer: si, en cualquier GPU con 8 GB o mas de VRAM en bf16; con cuantizacion, en GPUs de 4-6 GB.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag endpoints_compatible); vLLM, llama.cpp u Ollama no estan confirmados en la informacion, aunque el formato safetensors es compatible con vLLM y TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | KernelBench L2 (correct) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| akg-opd-qwen3-1.7b | 1.720 M | 20.480 en entrenamiento | 38% | Apache 2.0 | Hugging Face |
| akg-sft-qwen3-1.7b | 1.720 M | no disponible | 0% | no disponible | Hugging Face |
| Qwen3-1.7B (base) | 1.720 M | no disponible | 0% | no disponible | Hugging Face |
| drkernel-8b (profesor) | 8.000 M (aproximado) | no disponible | 87% | no disponible | Hugging Face |

La comparativa se limita a los modelos incluidos en la evaluacion del autor; no se dispone de datos de otros modelos de generacion de kernels CUDA en la informacion proporcionada.

## Limitaciones y advertencias

- Correccion limitada: solo el 38% de los kernels generados en KernelBench Level 2 pasan la comprobacion de correccion; no es apto para produccion sin validacion humana y tests automatizados.
- Brecha frente al profesor: el modelo de 8.000 millones alcanza el 87% de correccion, mas del doble que este modelo, por lo que la destilacion no iguala al profesor.
- Especializacion estrecha: entrenado exclusivamente en tareas de KernelGYM con 3 turnos; su comportamiento fuera de ese regimen (mas turnos, otras plantillas) no esta evaluado.
- Requiere plantilla sin think: debe servirse con la plantilla de chat sin modo think (etiquetas think vacias); usarlo con otra plantilla puede degradar el rendimiento.
- Sesgos conocidos: no disponibles en la informacion.
- Riesgo de alucinacion: alto en codigo tecnico, como demuestra la tasa de kernels incorrectos; puede generar APIs o funciones CUDA inexistentes.
- Idiomas: no se especifican los idiomas soportados; el entrenamiento se centra en codigo, no en conversacion general multilingue.
- Licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3 y del profesor drkernel-8b si se redistribuye.
- Datos de evaluacion limitados: una sola muestra por tarea y sin benchmarks generales; los resultados pueden no ser representativos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kiplingliu/akg-opd-qwen3-1.7b
- Modelo base SFT: https://huggingface.co/kiplingliu/akg-sft-qwen3-1.7b
- Profesor: https://huggingface.co/hkust-nlp/drkernel-8b
- Repositorio de entrenamiento: https://github.com/arianbeh/agentic-kernel-generation-distiled
