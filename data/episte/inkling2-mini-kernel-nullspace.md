# Episte/inkling2-mini-kernel-nullspace

## Resumen

Inkling-2-Mini Kernel Synthesis Adapter (NullSpaceEchelon Continual RL) es un adaptador LoRA (formato PEFT) entrenado sobre el modelo base `thinkingmachines/Inkling-2-Mini`, un transformer de 4.000 millones de parametros con atencion en bucle (looped transformer). Lo desarrolla el usuario Episte en el marco de la White Circle Halo Competition, en la pista `ft-inkling`. El objetivo concreto es la sintesis de kernels de GPU en Triton: generar codigo de kernel ejecutable y verificado, no solo texto plausible.

La innovacion central es el uso de NullSpaceEchelon, un optimizador que fija un subespacio nulo por la derecha de activaciones de replay sobre las 240 proyecciones LoRA de atencion en bucle, con el fin de evitar el olvido catastrofico durante el entrenamiento continuo (SFT multironda mas GRPO con verificacion de ejecucion en linea). El adaptador pesa unos 0,1 GB y se distribuye bajo licencia Apache 2.0.

Es relevante porque demuestra que un adaptador pequeno puede mejorar de forma sustancial una tarea de codigo altamente especializada (kernels Triton) sin degradar las capacidades generales del modelo base, algo que el control con AdamW no logra (colapso catastrofico en MBPP). La informacion disponible no detalla la longitud de contexto ni los idiomas soportados del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer de 4B con atencion en bucle (looped transformer) |
| Parametros totales | Modelo base de 4B; tamano del repo del adaptador: 0,1 GB (parametros del adaptador no disponibles) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (segun model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (PEFT) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `thinkingmachines/Inkling-2-Mini`, descrito en la model card como un transformer de 4B con atencion en bucle. El adaptador LoRA se inserta en 240 proyecciones de atencion en bucle. El entrenamiento combina SFT multironda con GRPO en linea (RLVR) donde la recompensa se verifica mediante ejecucion real de los kernels generados, es decir, solo se premia codigo Triton que compila y ejecuta correctamente.

La innovacion tecnica es NullSpaceEchelon (`halo/optimizers/nullspace_echelon.py`): fija un subespacio nulo por la derecha de las activaciones de replay sobre todas las proyecciones LoRA, de modo que las actualizaciones de pesos no interfieran con las representaciones previas. Esto mitiga el olvido catastrofico durante el aprendizaje continuo. La ablacion de control con AdamW (misma configuracion, un solo cambio de variable) colapsa: 0/12 en el arena y MBPP cae al 12,50 %, lo que evidencia que el beneficio proviene del optimizador y no de otros factores. No se detalla el volumen de tokens de entrenamiento ni la composicion exacta del dataset.

## Capacidades

- Sintesis de kernels de GPU en Triton: genera kernels ejecutables y verificados por ejecucion.
- Razonamiento de codigo especializado en optimizacion de bajo nivel (GPU).
- Generacion de texto conversacional (pipeline `text-generation`).
- Codigo general y matematicas: retencion medida en MBPP y GSM8K.
- Aprendizaje continuo sin olvido catastrofico gracias a NullSpaceEchelon.
- Idiomas: ingles.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision ni audio.

## Casos de uso

- Optimizacion de kernels en produccion: dado un kernel PyTorch de referencia, el adaptador genera una version Triton con speedups medios de 4,22x a 4,27x en los conjuntos evaluados, util para acelerar capas personalizadas en inferencia.
- Autocompletado de kernels en pipelines de CI: integrado como paso de generacion previo a tests de compilacion y ejecucion en GPU, reduce el trabajo manual de escribir kernels de bajo nivel.
- Migracion de codigo CUDA a Triton: el modelo traduce operaciones a Triton verificado por ejecucion, adecuado para equipos que quieren portar kernels sin escribir Triton a mano.
- Investigacion en aprendizaje continuo: sirve como referencia reproducible de NullSpaceEchelon frente a AdamW para estudiar mitigacion de olvido catastrofico en fine-tuning de codigo.
- Generacion asistida en entornos de competicion: pensado para tareas tipo KernelBench o arena de kernels, donde se requiere codigo que pase verificacion de ejecucion.
- Fine-tuning de codigo con retencion: el adaptador mantiene capacidades generales (MBPP 56,25 % a 81,25 %), por lo que puede desplegarse como asistente de codigo general con sesgo hacia kernels sin degradar tareas comunes.

## Benchmarks y rendimiento

Resultados canonicos en H200 (`python ft-inkling/eval.py --mode both --report_to none`):

| Benchmark | Base | Adaptador | Detalle |
|---|---|---|---|
| Held-out Kernel Arena (12) | 1/12 | 6/12 | 6/12 rapidos, speedup medio 4,22x |
| Fresh Unseen Kernels (8) | 0/8 | 5/8 | 5/8 rapidos, speedup medio 4,27x |
| KernelBench L1/L2 externo (12, verbatim) | 0/12 | 10/12 | 8/12 rapidos, speedup medio 4,26x |
| MBPP | 56,25 % | 81,25 % | Retencion general |
| GSM8K | 81,25 % | 84,38 % | Retencion general |
| White Circle Events API (2026-06-01) | - | 42/42, 0 marcados | 100 % pass |
| Control AdamW (ablacion) | - | 0/12 arena, MBPP 12,50 % | Colapso catastrofico |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el modelo base es de 4B, por lo que en FP16 requiere del orden de 8 GB y en cuantizaciones de 4 bits puede caber en GPUs consumer de 8-12 GB (estimacion orientativa, no confirmada por el autor).
- GPU recomendadas: los resultados canonicos se obtuvieron en NVIDIA H200; para evaluacion de kernels Triton se necesita GPU con soporte Triton.
- Cabe en GPU consumer: probablemente en RTX 3090/4090 y superiores segun cuantizacion, aunque no se documenta.
- Opciones de despliegue: al ser un adaptador PEFT, requiere cargar el modelo base `thinkingmachines/Inkling-2-Mini` y aplicar el adaptador; el autor no documenta vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (adaptadores de sintesis de kernels Triton o modelos de 4B especializados en codigo de bajo nivel). El unico punto de comparacion documentado es el modelo base sin adaptador y el control con AdamW, recogidos en la tabla de benchmarks.

## Limitaciones y advertencias

- Entrenado unicamente en ingles; el rendimiento en otros idiomas no esta garantizado.
- Especializado en kernels Triton; puede degradar la calidad en otras tareas de codigo o texto fuera de su dominio.
- Riesgo de alucinacion en codigo: la verificacion por ejecucion es necesaria; kernels plausibles pueden no compilar o producir resultados incorrectos.
- Los benchmarks se limitan a conjuntos pequenos (12 y 8 ejemplos); la varianza estadistica es alta y los resultados deben interpretarse con cautela.
- Requiere el modelo base `thinkingmachines/Inkling-2-Mini` y su tokenizador; no es un modelo autonomo.
- No se documentan sesgos conocidos ni limitaciones de contexto; no disponibles.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base.
- El adaptador tiene 0 likes y 364 descargas; es un artefacto de competicion sin validacion externa amplia.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/Episte/inkling2-mini-kernel-nullspace
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Dataset de entrenamiento: https://huggingface.co/datasets/Episte/inkling2-kernel-rlvr-data
- Suites de evaluacion: https://huggingface.co/datasets/Episte/inkling2-kernel-eval
