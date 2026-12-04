# desperati0n/smolvla-metaworld-cross-attn-lora

## Resumen

SmolVLA-450M Cross-Attention LoRA Adapters es un conjunto de adaptadores LoRA publicados por el usuario desperati0n sobre el modelo base `jadechoghari/smolvla_metaworld`, una variante de SmolVLA (Vision-Language-Action) de aproximadamente 450 millones de parametros construida sobre el VLM SmolVLM2-500M. El modelo resuelve el problema de adaptar un VLA preentrenado a tareas concretas de manipulacion robotica sin reentrenar todos los pesos y minimizando el olvido catastrofico en tareas no vistas. La innovacion clave es que congela tanto el VLM como los MLP del Action Expert y anade LoRA unicamente a las 32 proyecciones de atencion cruzada, lo que supone entre el 0,24 % y el 0,47 % de los parametros entrenables.

El entrenamiento se realiza mediante rollouts ODE diferenciables de 10 pasos sobre demostraciones offline oficiales del dataset `lerobot/metaworld_mt50`, sin datos online ni rollouts guionizados. En las 4 tareas vistas, la tasa de exito en bucle cerrado sube del 25,0 % al 47,5 % (p=0,0014) con un olvido minimo en 8 tareas no vistas (0 replay). Es relevante ahora porque demuestra que el ajuste fino parametrizado eficiente (PEFT) puede aplicarse a VLAs roboticos con resultados medibles y reproducibles, y porque publica un analisis de perturbacion que expone las limitaciones del aprendizaje por imitacion offline.

El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, el tamano del repo es de 0,0 GB (solo adaptadores en FP32 safetensors) y la licencia es MIT. La informacion disponible no incluye datos sobre idiomas soportados ni benchmarks estandar de NLP.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA (Vision-Language-Action) basada en SmolVLA: VLM SmolVLM2-500M + Action Expert con MLP y atencion cruzada; adaptadores LoRA sobre proyecciones de atencion cruzada |
| Parametros totales | no disponible (modelo base descrito como SmolVLA-450M; adaptadores de 1.064.960 a 2.129.920 parametros entrenables) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoints publicados en FP32 safetensors) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (FP32) |

## Arquitectura y entrenamiento

La arquitectura subyacente es SmolVLA, un modelo Vision-Language-Action que combina un VLM (SmolVLM2-500M) con un Action Expert que genera acciones mediante flow matching con un rollout ODE de Euler. Los adaptadores LoRA se insertan exclusivamente en las 32 proyecciones de atencion cruzada (Q, K, V y O), mientras que el VLM y los MLP del Action Expert permanecen congelados. Se publican tres variantes: `lora_qkvo_r16` (r=16, alpha=32, 2.129.920 parametros, 0,47 %), `lora_qk_only_r32` (solo Q y K, r=32, alpha=64, 2.129.920 parametros, 0,47 %) y `lora_qkvo_r8` (r=8, alpha=16, 1.064.960 parametros, 0,24 %).

El entrenamiento usa 45 episodios de entrenamiento y 5 de validacion por tarea en 4 tareas vistas (`coffee-push-v3`, `pick-place-v3`, `bin-picking-v3`, `push-v3`) del dataset `lerobot/metaworld_mt50`, sin rollouts guionizados ni datos online. El objetivo es un rollout ODE de Euler diferenciable de 10 pasos con perdida SmoothL1 uniforme de 50 pasos (beta=0,06), con 1.000 pasos de optimizacion y tamano de batch 8 (8.000 rollouts ODE para r=16 y r=32 QK-only), optimizador AdamW con lr=3e-4 y decaimiento coseno. Se verifico determinismo con desviacion 0,0 en la inicializacion, paridad exacta de gradientes con KV cacheado, B=1, TF32 desactivado, MSAA=0 y emparejamiento identico de `obs0_hash` frente al SmolVLA base.

## Capacidades

- Generacion de acciones roboticas de manipulacion (push, pick-place, bin-picking, apertura de puertas y cajones, etc.) a partir de observaciones visuales y estado proprioceptivo.
- Control en bucle cerrado sobre tareas de MetaWorld MT50.
- Aprendizaje por imitacion offline con flow matching y rollouts ODE diferenciables.
- Ajuste fino parametrizado eficiente (PEFT) mediante LoRA sobre atencion cruzada.
- Retencion de capacidades en tareas no vistas con cero replay (olvido minimo medido).
- No se documenta soporte de tool calling, function calling, agentes multi-paso, capacidades multilingues, modo thinking, vision general, audio ni generacion de texto libre; el modelo esta especializado en control robotico.

## Casos de uso

- Adaptacion rapida de un VLA preentrenado a una nueva tarea de manipulacion: entrenar solo los adaptadores LoRA sobre demostraciones offline de una tarea concreta (por ejemplo `coffee-push-v3`) reduce el coste computacional frente al ajuste completo y mantiene el rendimiento en el resto de tareas.
- Investigacion en PEFT para robotica: comparar variantes `lora_qkvo_r16`, `lora_qk_only_r32` y `lora_qkvo_r8` permite estudiar que proyecciones de atencion cruzada son mas relevantes para el control motor.
- Evaluacion de olvido catastrofico: el conjunto de 8 tareas no vistas con 0 replay sirve como banco de pruebas para medir la retencion de habilidades tras el ajuste fino.
- Despliegue en entornos con recursos limitados: al congelar el VLM y el Action Expert y anadir menos del 0,5 % de parametros, el coste de almacenamiento y de inferencia adicional es minimo.
- Analisis de robustez ante perturbaciones: el estudio de desplazamiento de objetos de ±3 cm a mitad de aproximacion permite diagnosticar la dependencia de trayectorias proprioceptivas en politicas entrenadas offline.
- Reproducibilidad de experimentos roboticos: la verificacion de determinismo (desviacion 0,0, paridad de gradientes, `obs0_hash` identico) facilita replicar resultados en laboratorio.
- Formacion y docencia: el repositorio de diagnostico en GitHub incluye codigo, figuras y analisis de perturbacion que sirven como material didactico sobre VLAs y LoRA.

## Benchmarks y rendimiento

| Checkpoint | Tareas vistas (4, H=50, N=80) | Tareas no vistas (8, H=50, N=80, 0 replay) | Perturbacion t=15 ±3 cm (N=32) |
|---|---|---|---|
| `lora_qkvo_r16` | 47,5 % (+22,5 pp, p=0,0014) | 40,0 % (base 45,0 %, p=0,48) | 18,8 % (6/32) |
| `lora_qk_only_r32` | 40,0 % (+15,0 pp, p=0,0357) | 43,75 % (base 45,0 %, p=1,00) | 18,8 % (6/32) |
| `lora_qkvo_r8` | 40,0 % (+16,25 pp, p=0,0044) | no disponible | no disponible |
| Base (`jadechoghari/smolvla_metaworld`) | 25,0 % | 45,0 % | no disponible |

No se han publicado resultados de benchmarks estandar de NLP (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al tratarse de un modelo base de aproximadamente 450 millones de parametros en FP32, la inferencia requiere del orden de 2 GB solo para pesos, mas memoria para activaciones y observaciones visuales.
- GPU recomendadas: no disponible en la informacion proporcionada; por tamano, cabria en GPUs consumer con al menos 8 GB de VRAM, pero no se confirma.
- Compatibilidad con GPU consumer: probable por el tamano del modelo base, aunque no verificado en la documentacion.
- Opciones de despliegue: el autor proporciona codigo Python en `github.com/desperati0n/smolvla-cross-attn-lora-diagnostics` con la clase `SmolVLACrossAttnLoRA`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en MetaWorld MT50 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `desperati0n/smolvla-metaworld-cross-attn-lora` (este) | Base ~450M + LoRA 0,24-0,47 % | no disponible | 47,5 % en 4 tareas vistas; 40-43,75 % en 8 no vistas | MIT | Hugging Face |
| `jadechoghari/smolvla_metaworld` (base) | ~450M | no disponible | 25,0 % en 4 tareas vistas; 45,0 % en 8 no vistas | no disponible | Hugging Face |
| Otros VLA de la familia SmolVLA | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de otros VLAs comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El ajuste fino por imitacion offline sigue atando las acciones predichas al estado proprioceptivo: la relacion `|J_tcp| / J_obj` es de 16,5x para `lora_qkvo_r16` y de 7,1x para `lora_qk_only_r32` en t=15.
- Ante desplazamientos de objetos de ±3 cm a mitad de la aproximacion, ambos adaptadores principales solo tienen exito en 6 de 32 casos (18,8 %), lo que evidencia falta de robustez ante perturbaciones.
- El olvido en tareas no vistas es minimo pero no nulo: `lora_qkvo_r16` baja del 45,0 % al 40,0 % (p=0,48) y `lora_qk_only_r32` al 43,75 % (p=1,00).
- No se documentan sesgos conocidos ni riesgos de alucinacion en el sentido de generacion de texto, al ser un modelo de control roboticos.
- Limitaciones de contexto e idioma: no disponibles.
- Restricciones de licencia: licencia MIT, permite uso comercial, pero el modelo base `jadechoghari/smolvla_metaworld` tiene licencia no especificada en la informacion disponible, lo que conviene verificar antes de un despliegue comercial.
- Caveat para produccion: el modelo esta entrenado exclusivamente sobre tareas de MetaWorld MT50 y no se garantiza su generalizacion a otros entornos roboticos o morfologias.
- El repositorio tiene 0 descargas y 0 likes, por lo que no existe validacion externa de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/desperati0n/smolvla-metaworld-cross-attn-lora
- Modelo base: https://huggingface.co/jadechoghari/smolvla_metaworld
- Dataset: https://huggingface.co/datasets/lerobot/metaworld_mt50
- Codigo, figuras y analisis de perturbacion: https://github.com/desperati0n/smolvla-cross-attn-lora-diagnostics
