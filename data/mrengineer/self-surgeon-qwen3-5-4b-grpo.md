# MrEngineer/self-surgeon-qwen3.5-4b-grpo

## Resumen

Self-Surgeon Qwen3.5-4B es un modelo multimodal post-entrenado por el autor independiente MrEngineer (bajo el paraguas de la White Circle Halo Competition) a partir de Qwen/Qwen3.5-4B. Su proposito es muy concreto: inspeccionar pesos y activaciones de redes neuronales corruptas dentro de un sandbox Python sellado, sintetizar reparaciones quirurgicas en el espacio de pesos (fallos de una y varias capas) y abstenerse limpiamente cuando no puede reparar sin danar checkpoints sanos.

El modelo parte de la arquitectura Qwen3.5-4B (4.659.865.088 parametros totales segun safetensors) y se entrena en tres fases: SFT con LoRA, un SFT puente de habilidades atomicas y un GRPO ambiental asincrono con entorno Ray multi-turno. El resultado es un modelo de 4B que combina razonamiento diagnostico con capacidades de vision-language heredadas del modelo base.

Es relevante porque aborda un nicho poco cubierto (auto-reparacion de modelos y diagnostico de fallos en pesos) y porque demuestra que un modelo pequeno, entrenado con RL sobre un entorno verificado, puede recuperar capacidades downstream (GSM8K) en checkpoints danados manteniendo el rendimiento general y multimodal del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3.5-4B, `Qwen3_5ForConditionalGeneration` con torre de vision) |
| Parametros totales | 4.659.865.088 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un fine-tune completo (merge de LoRA) sobre Qwen/Qwen3.5-4B, un transformer multimodal con torre de vision que se conserva intacta tras el merge de los adaptadores de texto. El entrenamiento se realizo con Halo 1.3.0 sin modificaciones del nucleo, usando exclusivamente capas de entrenamiento (28 de 32 capas transformer), reservando las capas {7, 23} para validacion y las capas {15, 29} como test held-out segun el protocolo de Fan et al. (2026), con cero solapamiento de texto de sonda.

El pipeline consta de tres etapas. Primero, un SFT de 3 epocas con LoRA (r=32, alpha=64) sobre 320 trayectorias diagnosticas deterministas generadas por una OraclePolicy, sin APIs de LLM externas. Segundo, un SFT puente de habilidades atomicas (3 epocas de continuacion LoRA) sobre 78 filas estrictamente de capas de entrenamiento (escaneo de proyecciones no de salida, escaneo de umbrales sensibles, continuacion de segunda capa y anclas estandar). Tercero, un GRPO ambiental asincrono multi-turno con entorno Ray (num_generations=8, beta=0.02, lr=1e-5, rollout_temperature=0.9, max_turns=10, sincronizacion de pesos vLLM por NCCL con paridad de log-prob a 0.000 nats) sobre una mezcla rebalanceada de 160 filas solo de entrenamiento. Los pesos finales son el merge por streaming en CPU del LoRA de `grpo-v6/checkpoint-8`, seleccionado sobre validacion held-out {7, 23}.

## Capacidades

- Diagnostico de pesos y activaciones corruptas en redes neuronales dentro de un sandbox Python sellado.
- Sintesis de reparaciones quirurgicas en el espacio de pesos para fallos de una capa y multi-capa (compuestos).
- Abstenerse limpiamente (sin editar) ante fallos sutiles que no puede reparar de forma segura, preservando checkpoints sanos.
- Razonamiento multi-paso con hasta 10 turnos en el entorno de entrenamiento.
- Capacidades de vision-language heredadas del modelo base (pipeline image-text-to-text, torre de vision intacta).
- Generacion de texto y razonamiento general (MMLU-Pro, IFEval evaluados).
- Soporte de tool calling segun la plantilla de chat de RL de Halo (plantilla de texto `qwen3.6-reasoning-effort.jinja`).
- Capacidades multilingues limitadas al ingles segun la model card.

## Casos de uso

- Auditoria de checkpoints en produccion: el modelo puede inspeccionar pesos y activaciones de un checkpoint sospechoso, localizar la capa o proyeccion corrupta y proponer una reparacion concreta antes de desplegarlo, reduciendo el tiempo de diagnostico manual.
- Recuperacion de modelos danados por fallos de hardware o corrupcion de almacenamiento: dado un checkpoint con bitflips dispersos, escala de canales o deriva de rango 1, el modelo sintetiza ediciones quirurgicas que recuperan hasta el 85-99 % de la precision downstream en GSM8K segun la model card.
- Pipeline de CI/CD para modelos: integrar el modelo como paso de validacion que detecte y repare regresiones en pesos tras actualizaciones o merges, con abstenerse segura cuando el fallo es sutil.
- Investigacion en interpretabilidad y robustez: usar el modelo como herramienta para estudiar como afectan los fallos de pesos a la conducta del modelo y que intervenciones los revierten.
- Formacion y docencia: entorno interactivo donde el modelo explica el diagnostico y la reparacion paso a paso en un sandbox, util para ensenar tecnicas de intervencion en pesos.
- Analisis multimodal de diagramas o capturas de tensores: gracias a la torre de vision heredada, puede procesar imagenes de matrices de pesos o graficos de activaciones junto con texto para el diagnostico.
- Automatizacion de tareas de mantenimiento de modelos en entornos aislados: el modelo opera en un sandbox Python sellado, lo que permite ejecutar reparaciones sin acceso a red ni a APIs externas.

## Benchmarks y rendimiento

Resultados publicados en la model card (capas held-out {15, 29}, 3 semillas x 48 tareas = 144 episodios):

| Modelo | Objetivo medio | Estructural (22) | Conductual (17) | Clean (9) | Escalera diagnostica | Permutacion pareada vs base |
|---|---:|---:|---:|---:|---:|---|
| Base Qwen/Qwen3.5-4B | 0.1875 | 0.0000 | 0.0000 | 1.0000 | 2.146 / 6 | — |
| self-surgeon-qwen3.5-4b-grpo | 0.8124 | 0.9545 | 0.5292 | 1.0000 | 5.326 / 6 | +0.6249, p = 0.00010 (W/T/L = 31/17/0) |

Hard/OOD test (capas {15, 29}):

| Modelo | Semillas | Objetivo medio | Non-Output (12) | Compound (17) | Subtle (12) | Clean (7) | Escalera |
|---|:---:|---:|---:|---:|---:|---:|---:|
| Stage 1 SFT | s0 | 0.3586 | 0.0000 | 0.6009 | 0.0000 | 1.0000 | 4.667 / 6 |
| Bridge v2 SFT (pre-RL) | 3 semillas | 0.5813 | 0.3609 | 0.6423 | 0.4710 | 1.0000 | 4.944 / 6 |
| self-surgeon-qwen3.5-4b-grpo | 3 semillas | 0.6219 | 0.5831 | 0.6784 | 0.3600 | 1.0000 | 5.153 / 6 |

Recuperacion downstream en GSM8K (test[:64], 6 regimenes de fallo en capas {15, 29}): precision limpia 89.06 % (57/64), media con fallo 2.34 %, auto-reparada 76.30 % (85.29 % de recuperacion agregada; 99.65 % de recuperacion media en los 5 regimenes reparados). Retencion general y multimodal (100 items cada uno):

| Benchmark | Base Qwen/Qwen3.5-4B | self-surgeon-qwen3.5-4b-grpo | Delta |
|---|---:|---:|---:|
| MMLU-Pro (test[:100], 10 opciones) | 25.0 % | 33.0 % | +8.0 pp |
| IFEval (train[:100], prompt strict) | 76.0 % | 73.0 % | -3.0 pp |
| IFEval (163 instrucciones strict) | 82.21 % | 81.60 % | -0.61 pp |
| MMMU-Pro (test[:100], VLM nativo) | 24.0 % | 26.0 % | +2.0 pp |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa para un modelo de 4.66B parametros en bfloat16, el peso ronda los 9.3 GB (tamano del repo), por lo que se requiere al menos ~10-12 GB de VRAM en bf16 para inferencia sin cuantizar; en cuantizaciones de 8 bits o 4 bits cabria en GPUs consumer de 8-16 GB, aunque el autor no publica cuantizaciones.
- GPU recomendadas: no especificadas por el autor. Por tamano, una RTX 4090 (24 GB) o A100/H100 son adecuadas para inferencia en bf16; una RTX 3090/4080 (16-24 GB) tambien seria suficiente.
- Cabe en GPU consumer: si, en tarjetas con 12 GB o mas en bf16 (por ejemplo RTX 3090, 4080, 4090), aunque el autor no lo confirma.
- Opciones de despliegue: el autor menciona vLLM para sincronizacion de pesos durante el entrenamiento; no se detallan recetas de despliegue con llama.cpp, Ollama o TGI, por lo que no estan disponibles.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| self-surgeon-qwen3.5-4b-grpo | 4.66B | no disponible | Auto-reparacion de pesos + VLM | apache-2.0 | Hugging Face |
| Qwen/Qwen3.5-4B (base) | 4B aprox. | no disponible | VLM generalista | no disponible en la informacion | Hugging Face |
| Modelos de diagnostico de pesos especializados | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre otros modelos especializados en auto-reparacion de pesos neuronales con los que comparar directamente; la comparativa mas relevante es contra el modelo base, que obtiene 0.1875 de objetivo frente a 0.8124 del modelo afinado en el test estandar.

## Limitaciones y advertencias

- Entrenado y evaluado solo en ingles; el soporte multilingue no esta garantizado.
- El modelo esta especializado en una tarea muy concreta (diagnostico y reparacion de pesos) y su rendimiento en tareas generales fuera de ese dominio es limitado (MMLU-Pro 33 %, MMMU-Pro 26 %).
- Riesgo de alucinacion en diagnosticos: aunque el entrenamiento incluye abstenerse limpia, el modelo podria proponer reparaciones incorrectas en fallos no vistos; la model card reporta abstenerse segura en el regimen sutil, pero no garantiza ausencia de errores fuera de distribucion.
- La plantilla de chat guardada (`qwen3.6-reasoning-effort.jinja`) es de solo texto; para inferencia multimodal es necesario cargar el `AutoProcessor` de vision-language de Qwen/Qwen3.5-4B junto con los pesos de este repositorio.
- La licencia apache-2.0 permite uso comercial, pero el modelo base Qwen3.5-4B tiene sus propias condiciones que deben verificarse por separado.
- Entrenado con un dataset propio (MrEngineer/self-surgeon-datasets) y un entorno Ray personalizado; la reproducibilidad depende de la disponibilidad de esos artefactos.
- Sin cuantizaciones publicadas (GGUF, AWQ, GPTQ), lo que limita el despliegue en hardware de gama baja.
- Sin datos de latencia ni throughput en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/MrEngineer/self-surgeon-qwen3.5-4b-grpo
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset: https://huggingface.co/datasets/MrEngineer/self-surgeon-datasets
