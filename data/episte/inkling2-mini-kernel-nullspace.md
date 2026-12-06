# Episte/inkling2-mini-kernel-nullspace

## Resumen

Inkling-2-Mini Kernel Synthesis Adapter es un adaptador de ajuste fino sobre el modelo base thinkingmachines/Inkling-2-Mini, un transformer de 4B parametros con atencion en bucle (looped transformer). Lo desarrolla el usuario Episte en el marco de la White Circle Halo Competition, en la pista ft-inkling. El objetivo concreto del adaptador es la sintesis de kernels de GPU en Triton: generar codigo de kernel correcto y rapido a partir de especificaciones.

La innovacion principal es el uso de NullSpaceEchelon, un optimizador que vincula un subespacio nulo derecho de reactivacion de replay sobre las 240 proyecciones LoRA de atencion en bucle. Esto busca evitar el olvido catastrofico durante un entrenamiento en varias rondas que combina SFT y GRPO con verificacion de ejecucion en linea. El modelo resultante mejora de forma notable en tareas de kernels manteniendo capacidades generales de codigo y matematicas.

El adaptador es relevante porque demuestra una via de entrenamiento continuo con RL verificable aplicada a un dominio tecnico muy exigente, con resultados medidos en H200 y una ablacion de control con AdamW que colapsa. La licencia es Apache 2.0 y el repositorio ocupa 0.1 GB, lo que sugiere pesos en safetensors de un adaptador LoRA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atencion en bucle (looped transformer) sobre Inkling-2-Mini; adaptador LoRA |
| Parametros totales | 4B (modelo base); parametros del adaptador no disponibles |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El adaptador se aplica sobre thinkingmachines/Inkling-2-Mini, descrito en la model card como un transformer de 4B parametros con atencion en bucle. El ajuste fino introduce proyecciones LoRA en las capas de atencion en bucle (240 proyecciones segun la model card) y utiliza el optimizador NullSpaceEchelon, que fija un subespacio nulo derecho de reactivacion de replay para preservar el conocimiento previo durante el entrenamiento continuo.

El entrenamiento combina varias rondas de SFT con GRPO en linea con verificacion de ejecucion (RLVR) para la sintesis de kernels Triton. La model card reporta una ablacion de control con AdamW en la que el rendimiento en el arena cae a 0/12 y MBPP a 12.50%, lo que se describe como colapso catastrofico, frente a la mejora obtenida con NullSpaceEchelon. No se detallan el numero de tokens de entrenamiento ni la composicion exacta del dataset.

## Capacidades

- Generacion de codigo en Triton para kernels de GPU, con verificacion de ejecucion en el pipeline de entrenamiento.
- Razonamiento de codigo y matematicas heredado del modelo base, con retencion medida en MBPP y GSM8K.
- Entrenamiento continuo con RL verificable (GRPO) orientado a la correccion y velocidad de kernels.
- Capacidad de producir kernels con aceleraciones medias de aproximadamente 4.2x en los conjuntos evaluados.
- Soporte de tool calling y de agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Sintesis de kernels Triton para operaciones personalizadas: el adaptador genera kernels a partir de una especificacion y el pipeline de evaluacion verifica su ejecucion y su speedup, lo que encaja en flujos de optimizacion de operadores en produccion.
- Aceleracion de capas en modelos de aprendizaje profundo: se puede usar para proponer kernels alternativos a implementaciones de referencia y medir la mejora de latencia con la verificacion incluida en el repositorio.
- Integracion en pipelines de CI/CD de codigo GPU: el adaptador puede generar candidatos de kernel que se validan automaticamente antes de fusionarse, reduciendo el trabajo manual de optimizacion.
- Investigacion en entrenamiento continuo: sirve como referencia reproducible de NullSpaceEchelon y de la comparacion con AdamW para estudiar olvido catastrofico en ajuste fino de modelos de codigo.
- Evaluacion de RL verificable en dominios tecnicos: el adaptador y su script de evaluacion permiten medir la transferencia de GRPO con verificacion de ejecucion a tareas de kernels.
- Generacion de codigo general con retencion de capacidades: dado el mantenimiento en MBPP (81.25%) y GSM8K (84.38%), puede emplearse en tareas de codigo y matematicas donde se requiera un modelo pequeno de 4B.
- Reproduccion de resultados en H200: el comando de evaluacion documentado permite replicar las cifras del arena y de KernelBench en hardware H200.

## Benchmarks y rendimiento

| Benchmark | Base | Adaptador | Detalle |
|---|---|---|---|
| Held-out Kernel Arena (12) | 1/12 | 6/12 | 6/12 fast, 4.22x de speedup medio |
| Fresh Unseen Kernels (8) | 0/8 | 5/8 | 5/8 fast, 4.27x de speedup medio |
| External KernelBench L1/L2 (12) | 0/12 | 10/12 | 8/12 fast, 4.26x de speedup medio |
| MBPP | 56.25% | 81.25% | Retencion general |
| GSM8K | 81.25% | 84.38% | Retencion general |
| White Circle Events API (2026-06-01) | no disponible | 42/42, 0 flagged | 100% pass |
| Control AdamW | no disponible | 0/12 arena; MBPP 12.50% | Ablacion de una variable |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; al tratarse de un adaptador sobre un modelo de 4B, la VRAM dependera de la cuantizacion del modelo base.
- GPU recomendadas: los resultados canonicos se obtuvieron en NVIDIA H200; no se documentan otras GPU.
- Cabe en GPU de consumo: no disponible; no se especifica el soporte para GPUs de consumo.
- Opciones de despliegue: no disponible; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible; solo se reportan speedups medios de los kernels generados (aproximadamente 4.2x).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Episte/inkling2-mini-kernel-nullspace | 4B (base) | no disponible | Adaptador de sintesis de kernels Triton con NullSpaceEchelon | Apache 2.0 | Hugging Face |
| thinkingmachines/Inkling-2-Mini | 4B | no disponible | Modelo base de atencion en bucle | no disponible | Hugging Face |
| Alternativas de sintesis de kernels | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de otros adaptadores o modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador esta especializado en kernels Triton; su rendimiento fuera de ese dominio no esta documentado.
- La model card no detalla sesgos conocidos ni tasas de alucinacion del modelo base.
- No se especifican los idiomas soportados ni el comportamiento multilingue.
- La longitud de contexto del modelo base no se indica en la informacion disponible.
- El repositorio tiene 0 descargas y 0 likes, por lo que no hay validacion externa de la comunidad.
- Los resultados se obtuvieron en H200 y con un script de evaluacion concreto; la reproducibilidad en otro hardware no esta garantizada.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base thinkingmachines/Inkling-2-Mini.
- La ablacion con AdamW muestra un colapso severo, lo que sugiere que el metodo de entrenamiento es sensible al optimizador y a la configuracion.

## Enlaces

- Hugging Face: https://huggingface.co/Episte/inkling2-mini-kernel-nullspace
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
