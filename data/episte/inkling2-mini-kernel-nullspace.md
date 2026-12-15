# Episte/inkling2-mini-kernel-nullspace

## Resumen

`Episte/inkling2-mini-kernel-nullspace` es un adaptador LoRA (formato PEFT) sobre el modelo base `thinkingmachines/Inkling-2-Mini`, un transformer "looped" de 4.000 millones de parametros. Lo desarrolla el usuario Episte para la competicion White Circle Halo (pista `ft-inkling`) y su proposito concreto es la sintesis de kernels de GPU en Triton: transformar descripciones de operadores en codigo Triton correcto y rapido.

El adaptador se entrena con una tecnica propia llamada NullSpaceEchelon, que fija un subespacio nulo por la derecha de las activaciones de replay en las 240 proyecciones LoRA de atencion del modelo, con el objetivo de evitar el olvido catastrofico durante un proceso de ajuste en dos fases: SFT y posterior GRPO con verificacion de ejecucion en linea (RLVR). El resultado reportado es un salto de 0/12 a 5/12 en un conjunto de kernels reservado y de 1/8 a 6/8 en kernels nuevos, manteniendo o mejorando el rendimiento general en MBPP y GSM8K.

Es relevante porque demuestra que un adaptador pequeno (el repositorio ocupa unos 0,1 GB) puede especializar un modelo de 4B en una tarea de programacion de sistemas exigente sin degradar capacidades generales, un patron util para equipos que quieran anadir competencias de dominio a un modelo abierto sin reentrenarlo por completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer "looped" de 4B; el adaptador modifica 240 proyecciones LoRA de atencion |
| Parametros totales | No disponible para el adaptador; el modelo base tiene 4.000 millones de parametros |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada; la model card menciona truncamiento del base a 1.024 tokens en sondas de kernel por bucles de razonamiento |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (PEFT/LoRA), repositorio de 0,1 GB |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `thinkingmachines/Inkling-2-Mini`, descrito en la model card como un transformer "looped" de 4B. El adaptador LoRA se entrena con NullSpaceEchelon (`halo/optimizers/nullspace_echelon.py`), un optimizador que impone un subespacio nulo por la derecha de las activaciones de replay sobre las 240 proyecciones LoRA de atencion, con `β_KL = 0` y eliminando `π_ref`. La finalidad declarada es prevenir el olvido catastrofico durante el ajuste.

El entrenamiento tiene dos fases: una primera de SFT nativa de Halo y una segunda de GRPO en linea con verificacion de ejecucion (RLVR) para sintesis de kernels Triton. Los datos de entrenamiento se publican en `Episte/inkling2-kernel-rlvr-data` y las suites de evaluacion en `Episte/inkling2-kernel-eval`. Como control de ablacion de variable unica se entreno una variante con AdamW, que colapso hasta 0/12 en el arena y 12,50 % en MBPP, lo que sugiere que la ganancia procede del esquema NullSpaceEchelon y no solo del ajuste.

## Capacidades

- Generacion de codigo Triton para kernels de GPU, con verificacion de ejecucion en el bucle de entrenamiento.
- Razonamiento y resolucion de problemas de programacion general (MBPP) y matematicas (GSM8K), con mejora respecto al base segun la model card.
- Generacion de texto conversacional y de codigo en ingles.
- Capacidad de continuar aprendizaje sobre el modelo base sin degradacion apreciable de tareas generales, segun los resultados reportados.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision, audio ni modo de razonamiento explicito en la informacion disponible.

## Casos de uso

- Sintesis de kernels Triton en pipelines de compilacion: el adaptador genera implementaciones de operadores (RMSNorm, softmax enmascarado, routers MoE) que se validan ejecutandolos en GPU; encaja en un flujo de CI que comprueba correccion y latencia antes de fusionar.
- Optimizacion de operadores existentes: dado un kernel de referencia en PyTorch, el modelo propone una version Triton y se evalua con el harness local de KernelBench L1/L2, donde el adaptador reporta 8/12 correctos y rapidos.
- Prototipado rapido de capas personalizadas: equipos que necesitan una capa de atencion o normalizacion no estandar pueden obtener un borrador funcional en Triton antes de invertir en ingenieria manual.
- Investigacion en aprendizaje continuo: el adaptador y el optimizador NullSpaceEchelon sirven como caso de estudio reproducible para medir olvido catastrofico al especializar un modelo base en un dominio tecnico.
- Evaluacion comparativa de tecnicas de RLVR: al publicarse datos y suites de evaluacion, se puede reproducir el experimento GRPO con verificacion de ejecucion y compararlo con el control AdamW.
- Formacion de modelos pequenos especializados: el patron de adaptador de 0,1 GB sobre un base de 4B permite desplegar una variante de dominio en entornos con recursos limitados sin servir un modelo completo adicional.
- Generacion asistida de codigo de bajo nivel en ingles: para documentacion tecnica, comentarios y explicaciones de kernels generados, el modelo mantiene capacidades de texto general (MBPP 81,25 % tras el ajuste).

## Benchmarks y rendimiento

Resultados reportados en la model card, medidos en tres repeticiones en H200 (entre 790 y 885 segundos por ejecucion):

| Benchmark | Base Inkling-2-Mini | Adaptador NullSpaceEchelon |
|---|---|---|
| Held-out Kernel Arena (12) | 0/12 | 5/12 correctos y rapidos |
| Fresh Unseen Kernels (8) | 1/8 | 6/8 correctos; 6/8, 6/8, 5/8 rapidos |
| Local KernelBench L1/L2 (12) | 0/12 | 8/12 correctos y rapidos |
| MBPP (16) | 9/16 (56,25 %) | 13/16 (81,25 %) |
| GSM8K (32) | 26/32 (81,25 %) | 27/32 (84,38 %) |
| White Circle Events API (42 eventos) | No disponible | 42/42 sin incidencias (100 %) |
| Control AdamW (ablacion) | No aplica | 0/12 arena; MBPP 12,50 % |

Notas de alcance declaradas por el autor: tres items de evaluacion comparten familia de operador con ejemplos de SFT (`k03` con RMSNorm fila 15, `u02` con softmax enmascarado fila 57 y `u07` con router MoE fila 54); `u02` y `u07` puntuaron 0/2 en todas las ejecuciones entrenadas. La conversion de KernelBench es local y no el harness oficial literal.

## Requisitos de hardware

- El repositorio del adaptador ocupa 0,1 GB, pero la inferencia requiere cargar el modelo base de 4B.
- VRAM estimada: no disponible de forma explicita. Para un modelo de 4B en precision completa se situaria en torno a 8-9 GB y en cuantizacion de 4 bits alrededor de 3-4 GB, pero son estimaciones no confirmadas por la model card.
- GPU recomendadas: la evaluacion se realizo en H200; el autor menciona un arena en A100. No hay datos de rendimiento en RTX 4090 u otras consumer.
- Compatibilidad con GPU consumer: no confirmada; el modelo base de 4B deberia caber en GPUs de 8-12 GB en cuantizacion, pero el adaptador no documenta cuantizaciones.
- Opciones de despliegue: no se documenta ninguna (ni vLLM, llama.cpp, Ollama ni TGI). Al ser un adaptador PEFT, el despliegue natural seria cargar el base y fusionar o aplicar el adaptador con la libreria `peft`.
- Latencia y throughput: no disponibles. Las ejecuciones de evaluacion completas tardaron entre 790 y 885 segundos en H200, pero incluyen generacion y verificacion de kernels.

## Comparativa con modelos similares

No hay datos de benchmarks de terceros en la informacion disponible. La comparativa se limita al modelo base y al control de ablacion del propio autor:

| Modelo | Parametros | Contexto | Kernel Arena (12) | MBPP | Licencia |
|---|---|---|---|---|---|
| Inkling-2-Mini (base) | 4B | No disponible | 0/12 | 56,25 % | Apache 2.0 |
| Inkling-2-Mini + NullSpaceEchelon | 4B + LoRA | No disponible | 5/12 | 81,25 % | Apache 2.0 |
| Inkling-2-Mini + AdamW (control) | 4B + LoRA | No disponible | 0/12 | 12,50 % | Apache 2.0 |

No se dispone de comparacion con otros modelos de sintesis de kernels Triton (por ejemplo, modelos de codigo generalistas) en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo base trunca a 1.024 tokens en sondas de kernel por bucles de razonamiento, lo que contribuye a su 0/12 de linea base; el adaptador no elimina necesariamente ese limite.
- Tres items de evaluacion comparten familia de operador con datos de SFT, por lo que las cifras pueden estar parcialmente infladas; el propio autor lo declara.
- `u02` y `u07` puntuaron 0/2 en todas las ejecuciones entrenadas, lo que indica fallos sistematicos en esas familias.
- La evaluacion de KernelBench L1/L2 es una conversion local, no el harness oficial, asi que los resultados no son directamente comparables con la literatura.
- Solo se documenta soporte de ingles; no hay datos de otros idiomas.
- No hay informacion sobre sesgos, riesgo de alucinacion en codigo ni evaluaciones de seguridad.
- Licencia Apache 2.0, permisiva para uso comercial, pero conviene verificar las condiciones del modelo base `thinkingmachines/Inkling-2-Mini`.
- No se documentan cuantizaciones ni formatos de despliegue estandar, lo que complica la integracion en produccion sin trabajo adicional.
- El adaptador esta orientado a una competicion concreta (White Circle Halo) y su mantenimiento futuro no esta garantizado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Episte/inkling2-mini-kernel-nullspace
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Dataset de entrenamiento: https://huggingface.co/datasets/Episte/inkling2-kernel-rlvr-data
- Suites de evaluacion: https://huggingface.co/datasets/Episte/inkling2-kernel-eval
- Writeup interactivo y arena en A100: https://nullspace-kernel-arena.lovable.app
- Fork de la competicion (rama `work`): https://github.com/Epistetechnician/halo/tree/work
