# anantk/llada_moe_gsm8k_adapter_capr

## Resumen

LLaDA-MoE-7B-A1B-Instruct con adaptador CAPR para GSM8K es un adaptador LoRA publicado por el usuario anantk sobre el modelo base de difusion inclusionAI/LLaDA-MoE-7B-A1B-Instruct. El adaptador implementa Cached-Amortized Path Refinement (CAPR), el metodo presentado en el articulo "Read the Trace, Steer the Path: Trajectory-Aware Reinforcement Learning for Diffusion Language Models", y corresponde al checkpoint especializado en GSM8K utilizado para los resultados del paper con dicho modelo base. No es un modelo autonomo: requiere cargar los pesos del modelo base por separado.

El modelo base es un transformer de difusion con arquitectura Mixture-of-Experts (MoE) de 7B parametros totales y 1B activos, disenado para generacion de texto mediante decodificacion por difusion en lugar de la generacion autorregresiva convencional. El adaptador anade un refinamiento de trayectoria entrenado con aprendizaje por refuerzo especificamente para resolver problemas aritmeticos de GSM8K, alcanzando un pass@1 del 79,4 % con 256 tokens generados.

La relevancia de esta publicacion es doble: por un lado, demuestra que los modelos de difusion de lenguaje pueden mejorarse con RL sobre trayectorias de decodificacion, un paradigma poco explorado frente al RLHF aplicado a modelos autorregresivos; por otro, libera un artefacto reproducible (adaptador, tokenizer y estado auxiliar CAPR) para que la comunidad investigue sobre decodificacion por difusion en tareas de razonamiento matematico. Es un artefacto de investigacion, no un producto listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer de difusion MoE (modelo base LLaDA-MoE-7B-A1B-Instruct) |
| Parametros totales | No disponible para el adaptador; modelo base: 7B |
| Parametros activos | No disponible para el adaptador; modelo base: 1B (MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos del adaptador en BF16) |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT (adaptador); modelo base: MIT para LLaDA denso, Apache-2.0 para LLaDA-MoE |
| Formato de pesos | safetensors (PEFT LoRA); estado auxiliar en .json y .pt |
| Rank / alpha del LoRA | 128 / 64 |
| Dtype de tensores | BF16 |
| Tamano del repositorio | 2,5 GB |
| Tarea | GSM8K (razonamiento aritmetico) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre LLaDA-MoE-7B-A1B-Instruct, un modelo de difusion de lenguaje con arquitectura Mixture-of-Experts: 7B parametros totales con 1B activos por paso. A diferencia de los transformers autorregresivos, la generacion se realiza mediante un proceso de denoising iterativo sobre bloques de tokens (block length 32 en la evaluacion del paper), con un numero de pasos de denoising igual a la mitad de la longitud de generacion. El adaptador LoRA tiene rank 128 y alpha 64, guardado en BF16.

El entrenamiento utiliza CAPR (Cached-Amortized Path Refinement), un metodo de aprendizaje por refuerzo con conciencia de trayectoria disenado especificamente para modelos de difusion. El repositorio incluye estado auxiliar CAPR (capr_state.json y td_value_head.pt) para flujos de investigacion compatibles; la evaluacion estandar de un solo camino usa unicamente la politica LoRA, no el critico. El release excluye deliberadamente particiones de optimizador, estado de scheduler/RNG, argumentos de entrenamiento serializados, logs y el snapshot grande de anclaje de competencia: es una release de inferencia, no un bundle exacto de reanudacion de entrenamiento. Se incluye release_metadata.json con checksums SHA-256 y validacion estructural.

## Capacidades

- Razonamiento aritmetico y resolucion de problemas de GSM8K mediante decodificacion por difusion.
- Generacion de texto en ingles a traves del modelo base LLaDA-MoE-7B-A1B-Instruct.
- Refinamiento de trayectoria de decodificacion (CAPR) que mejora la calidad del camino de denoising.
- Evaluacion multi-rollout/search opcional mediante un evaluador CAPR con protocolo de inferencia separado.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles segun la model card.
- Capacidades especiales: decodificacion por difusion no autorregresiva; el metodo `model.generate()` estandar no corresponde al protocolo de decodificacion por difusion.

## Casos de uso

- Investigacion en RL para modelos de difusion de lenguaje: el adaptador y el estado CAPR permiten reproducir y extender los experimentos del paper sobre refinamiento de trayectorias, comparando politicas entrenadas frente a la linea base.
- Evaluacion de decodificacion por difusion en razonamiento matematico: util para medir pass@1 en GSM8K con protocolos controlados (temperatura 0, block length 32, pasos de denoising definidos) y estudiar el efecto del presupuesto de tokens (256 frente a 512).
- Estudio de la relacion entre longitud de generacion y precision: los resultados del paper muestran una caida de 79,4 % a 77,5 % al pasar de 256 a 512 tokens, lo que permite analizar el coste/beneficio del presupuesto de tokens en decodificacion por difusion.
- Base para adaptadores especializados en otras tareas: el pipeline CAPR y el formato PEFT LoRA sirven como plantilla para entrenar adaptadores en dominios distintos de GSM8K, reutilizando el modelo base MoE.
- Comparacion de paradigmas de entrenamiento: permite contrastar RL sobre trayectorias de difusion frente a RLHF/DPO clasico en tareas de razonamiento, aislando el efecto del metodo CAPR.
- Docencia e investigacion academica: artefacto reproducible con checksums y metadatos para cursos o laboratorios sobre modelos de difusion y PEFT.

## Benchmarks y rendimiento

Resultados reportados en el paper para este checkpoint (pass@1 determinista zero-shot, decodificacion por difusion de un solo camino, temperatura 0, block length 32, pasos de denoising igual a la mitad de la longitud de generacion):

| Protocolo | 256 tokens generados | 512 tokens generados |
|---|---:|---:|
| Pass@1 (%) | 79,4 | 77,5 |

No se han publicado en la informacion disponible resultados comparativos con otros modelos (MMLU, HumanEval, etc.) ni cifras del evaluador multi-rollout/search de CAPR.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el modelo base es de 7B parametros totales con 1B activos, lo que sugiere requisitos moderados en BF16 (aproximadamente 14-16 GB para los pesos del modelo base, estimacion orientativa no confirmada en la informacion).
- El repositorio del adaptador ocupa 2,5 GB (incluye tokenizer, estado auxiliar y pesos LoRA en BF16).
- GPU recomendadas: no disponible en la informacion proporcionada; por tamano del modelo base, cabria esperar GPUs de 24 GB o superiores, pero no se confirma.
- ¿Cabe en GPU de consumo? No confirmado en la informacion disponible.
- Opciones de despliegue: carga via `transformers` + `peft` con `trust_remote_code=True`; el repositorio indica un entorno Linux/CUDA fijado y un evaluador documentado en el repositorio de codigo. No se mencionan vLLM, llama.cpp, Ollama ni TGI, y es poco probable que soporten el protocolo de decodificacion por difusion sin adaptaciones.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye comparaciones con otros adaptadores o modelos de la misma categoria, ni datos de rendimiento de alternativas.

## Limitaciones y advertencias

- No es un modelo autonomo: requiere cargar el modelo base inclusionAI/LLaDA-MoE-7B-A1B-Instruct por separado.
- Es un checkpoint especializado en GSM8K, no un adaptador CAPR multitarea de proposito general.
- Solo soporta ingles.
- Puede producir razonamiento incorrecto; la model card advierte explicitamente contra su uso como autoridad no supervisada en entornos de alto riesgo.
- Los resultados dependen de prompts, parser, split del dataset, calendario de decodificacion y presupuesto de tokens; no son directamente comparables entre protocolos distintos.
- `trust_remote_code=True` ejecuta la implementacion del repositorio del modelo base; se recomienda revisar el codigo y fijar una revision auditada para despliegues.
- El archivo auxiliar `td_value_head.pt` es un checkpoint PyTorch: cargarlo solo desde fuentes de confianza con un loader weights-only.
- El release no incluye estado completo de entrenamiento (optimizador, scheduler, RNG, logs); un warm start con el estado auxiliar no equivale a una reanudacion exacta.
- Licencia: adaptador MIT; el modelo base conserva sus terminos upstream (MIT para LLaDA denso, Apache-2.0 para LLaDA-MoE). Verificar el cumplimiento de ambas licencias en uso comercial.
- Sin descargas ni likes en el momento de la consulta; ecosistema de validacion limitado.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/anantk/llada_moe_gsm8k_adapter_capr
- Modelo base: https://huggingface.co/inclusionAI/LLaDA-MoE-7B-A1B-Instruct
- Codigo y evaluacion CAPR: https://github.com/infusion-zero-edit/CAPR
- Coleccion de checkpoints CAPR: https://huggingface.co/collections/anantk/capr-checkpoints-6a1da89dcff89db09a7400ab
