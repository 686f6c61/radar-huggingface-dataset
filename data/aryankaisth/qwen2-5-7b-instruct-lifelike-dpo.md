# Aryankaisth/Qwen2.5-7B-Instruct-LifeLike-DPO

## Resumen

Qwen2.5-7B-Instruct-LifeLike-DPO es un adaptador LoRA entrenado mediante DPO (Direct Preference Optimization) sobre el modelo base Qwen/Qwen2.5-7B-Instruct. Lo desarrolla el usuario Aryankaisth y su objetivo es ajustar el estilo conversacional del modelo para que las respuestas resulten mas calidas, naturales y humanas, reduciendo formulaciones tipicas de asistente ("As an AI...") y fomentando un tono mas cercano con preguntas de seguimiento.

El adaptador se entrena sobre una version limpia y deduplicada del dataset HumanLLMs/Human-Like-DPO-Dataset (7.589 pares de entrenamiento, 892 de validacion y 447 de test), siguiendo la receta del paper "Enhancing Human-Like Responses in Large Language Models" (arXiv:2501.05032). El modelo base Qwen2.5-7B-Instruct es un transformer decoder-only de 7.000 millones de parametros con 32.768 tokens de contexto, licencia Apache 2.0 y soporte multilingue (aunque el adaptador se ha entrenado solo en ingles).

Es relevante porque muestra un caso practico de personalizacion de estilo conversacional con un coste de entrenamiento muy bajo (QLoRA 4-bit en una A10G de 24 GB, un epoch, 475 pasos) y con retencion de capacidades demostrada en benchmarks como IFEval, BBH y MATH-hard, donde el adaptador incluso mejora ligeramente al modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Qwen2.5-7B-Instruct) + adaptador LoRA |
| Parametros totales | 7.000 millones (modelo base); adaptador LoRA con r=8 sobre q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj, down_proj |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens (heredada del modelo base Qwen2.5-7B-Instruct) |
| Tipos de cuantizacion | Base entrenada en 4-bit NF4 (QLoRA); inferencia probada en float16; el adaptador es compatible con cuantizaciones del modelo base (GGUF, AWQ, GPTQ, etc.) segun el runtime |
| Idiomas soportados | Ingles (entrenamiento del adaptador); el modelo base soporta multiples idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA, ~0,1 GB de repo) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA (PEFT) acoplado a Qwen2.5-7B-Instruct. El entrenamiento combina QLoRA (pesos base en 4-bit NF4 con computo en bfloat16) y DPO con `loss_type=sigmoid` y `beta=0.1`, ejecutado en una NVIDIA A10G de 24 GB. La configuracion LoRA emplea `r=8`, `lora_alpha=4`, `lora_dropout=0.05` y modulos objetivo `q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj, down_proj`. Se realizo un unico epoch (475 pasos) con `lr=2e-4`, batch efectivo de 16 (2 x 8), `warmup_steps=10`, optimizador `adamw_bnb_8bit` y `max_length=1024`.

Los datos provienen de HumanLLMs/Human-Like-DPO-Dataset tras deduplicacion normalizada de prompts y doble pasada de eliminacion de emojis y ZWJ: 7.589 pares de entrenamiento, 892 de validacion y 447 de test reservados. En el paso 475 se reportan `eval_loss=0.0`, `eval_rewards/accuracies=1.0`, `eval_rewards/margins=+30.24` y `eval_logps/chosen=-350.5` frente a `eval_logps/rejected=-614.7`, lo que indica una separacion muy marcada entre respuestas elegidas y rechazadas (posible sobreajuste al estilo preferido). El adaptador se entreno con PEFT 0.22.0, TRL 1.19.0, Transformers 5.27.0, PyTorch 2.15.0 y Datasets 5.2.0.

## Capacidades

- Generacion de texto conversacional con estilo calido, informal y natural, orientado a reducir disclaimers de IA.
- Razonamiento y seguimiento de instrucciones heredados de Qwen2.5-7B-Instruct, con retencion verificada en IFEval, BBH y MATH-hard.
- Generacion de codigo, matematicas y tareas tecnicas como capacidades heredadas del modelo base (no evaluadas especificamente en el adaptador).
- Soporte de tool calling y function calling heredado del modelo base Qwen2.5-7B-Instruct.
- Capacidad multilingue heredada del modelo base, aunque el adaptador solo se ha entrenado en ingles.
- Tono conversacional con alta frecuencia de preguntas de seguimiento (83,2 % de respuestas terminan en interrogacion en el test held-out).
- Respuestas mas concisas: longitud media de 124,5 palabras frente a 220,3 del base.

## Casos de uso

- Asistentes conversacionales de cara al publico: el adaptador reduce los disclaimers tipo "As an AI..." del 64,9 % al 0,7 %, lo que mejora la experiencia en chatbots de atencion al cliente o compania virtual donde el tono robotico penaliza la percepcion de calidad.
- Aplicaciones de bienestar y acompanamiento emocional: la combinacion de respuestas mas breves (124,5 palabras de media) y preguntas de seguimiento (83,2 %) encaja con conversaciones de apoyo donde se busca escucha activa y continuidad del dialogo.
- Prototipado rapido de personajes o agentes con personalidad: al ser un adaptador LoRA de ~0,1 GB sobre un modelo base publico, se puede cargar y descargar sobre Qwen2.5-7B-Instruct sin duplicar pesos, ideal para experimentar con variantes de estilo.
- Generacion de respuestas en foros, redes o contenido editorial con tono humano: el modelo produce texto mas natural y menos encorsetado, util para borradores de publicaciones o respuestas a comentarios.
- Evaluacion de tecnicas de DPO en investigacion: el repositorio documenta hiperparametros, metricas de validacion y comparativa base vs DPO en IFEval, BBH y MATH-hard, lo que sirve como referencia reproducible para estudiar alignment de estilo sin degradar capacidades.
- Pipelines de generacion de texto en produccion que requieran bajo coste de almacenamiento: al ser un adaptador PEFT, se puede servir con el modelo base compartido y multiples adaptadores intercambiables segun el tono deseado.

## Benchmarks y rendimiento

Evaluacion en float16 sobre Kaggle 2x T4, segun la model card:

| Benchmark | Base | DPO | Delta |
|---|---|---|---|
| IFEval prompt_level_strict_acc (541) | 70,24 % | 71,53 % | +1,29 pts |
| IFEval media de 4 metricas (541) | 75,66 % | 76,72 % | +1,06 pts |
| BBH, 24 subtareas (5.761) | 55,22 % | 55,46 % | +0,24 pts |
| MATH-hard, 7 materias (1.324) | 37,61 % | 38,22 % | +0,60 pts |

Test conversacional held-out (447 prompts):

| Metrica | Base | DPO |
|---|---|---|
| Disclaimers de IA ("As an AI...", "Alibaba Cloud", etc.) | 64,9 % | 0,7 % |
| Longitud media de respuesta (palabras) | 220,3 | 124,5 |
| Termina con pregunta de seguimiento (?) | 17,2 % | 83,2 % |

Metricas de validacion en el paso 475: `eval_loss=0.0`, `eval_rewards/accuracies=1.0`, `eval_rewards/margins=+30.24`, `eval_logps/chosen=-350.5` frente a `eval_logps/rejected=-614.7`.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base Qwen2.5-7B-Instruct en float16 requiere aproximadamente 14-16 GB de VRAM (pesos mas overhead de KV cache); en cuantizacion 4-bit (NF4 o GGUF Q4) baja a unos 5-6 GB; el adaptador LoRA anade solo ~0,1 GB.
- GPU recomendadas: NVIDIA A10G (24 GB) para entrenamiento QLoRA; para inferencia en float16, A100 40/80 GB, H100 o RTX 4090 (24 GB) son adecuadas; en 4-bit cabe en RTX 3060/4060 Ti de 8-12 GB.
- Cabe en GPU consumer: si, en cuantizacion 4-bit en tarjetas de 8 GB o superiores; en float16 requiere 16 GB o mas (RTX 4080/4090, A10G).
- Opciones de despliegue: transformers + PEFT (como en el quick start de la model card), vLLM con soporte LoRA, TGI, llama.cpp u Ollama si se fusiona el adaptador o se convierte a GGUF, y text-generation-inference con adaptadores.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; el entrenamiento se realizo en una A10G y la evaluacion en 2x T4, pero no se reportan cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen2.5-7B-Instruct (base) | 7.000 M | 32.768 | Apache 2.0 | Sin adaptador de estilo; tono mas formal y con mas disclaimers de IA (64,9 %) |
| Aryankaisth/Qwen2.5-7B-Instruct-LifeLike-DPO | 7.000 M + LoRA r=8 | 32.768 | Apache 2.0 | Tono calido, respuestas mas breves, retencion de capacidades en IFEval/BBH/MATH-hard |
| HumanLike-DPO (paper arXiv:2501.05032) | Depende del base | Depende del base | Segun base | Receta y dataset de referencia seguidos por este adaptador; no hay pesos publicados en esta ficha |
| Otros adaptadores DPO sobre Qwen2.5-7B | 7.000 M + LoRA | 32.768 | Segun autor | No disponibles en la informacion proporcionada |

## Limitaciones y advertencias

- El adaptador solo se ha entrenado en ingles; el tono "humano" no esta garantizado en otros idiomas que el modelo base si soporta.
- Riesgo de invencion de anecdotas y preferencias personales en prompts de opinion: la model card advierte que el modelo puede inventar experiencias propias en lugar de declinar como IA, lo que es un riesgo de alucinacion y de falsa atribucion de identidad.
- `eval_rewards/accuracies=1.0` y margen de +30,24 sugieren un ajuste muy fuerte al dataset de preferencias; puede haber sobreajuste al estilo y perdida de diversidad o de capacidad de declinar peticiones inapropiadas.
- No hay evaluaciones de seguridad, toxicidad ni sesgos publicadas en la informacion disponible.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Qwen2.5-7B-Instruct tiene sus propios terminos (tambien Apache 2.0) que deben respetarse al distribuir.
- El repositorio tiene 0 descargas y 0 likes y fue creado en 2026-12-14: es un adaptador reciente y sin validacion externa por la comunidad.
- El adaptador requiere cargar el modelo base Qwen2.5-7B-Instruct por separado; no es un modelo autocontenido.
- No se han publicado resultados de benchmarks especificos de codigo, tool calling ni agentes para el adaptador; solo de retencion general y de estilo conversacional.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/Aryankaisth/Qwen2.5-7B-Instruct-LifeLike-DPO
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Dataset: https://huggingface.co/datasets/HumanLLMs/Human-Like-DPO-Dataset
- Paper de referencia: https://arxiv.org/abs/2501.05032
- Paper de DPO (Rafailov et al., NeurIPS 2023): https://arxiv.org/abs/2305.18290
