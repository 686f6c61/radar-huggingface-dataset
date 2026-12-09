# nchapman/Qwen3.5-4B-Heretic-LoRA

## Resumen

Qwen3.5-4B-Heretic-LoRA es un adaptador LoRA de tipo PEFT publicado por el usuario nchapman sobre el modelo base Qwen/Qwen3.5-4B. No es un modelo completo, sino un adaptador de rango bajo (r=4) entrenado mediante la técnica de "abliteration" proyectada del proyecto Heretic (p-e-w/heretic v2.1), cuyo objetivo es eliminar la direccion de rechazo del espacio de activaciones del modelo base para reducir las negativas del modelo a responder peticiones. El adaptador se distribuye en dos formatos: como adaptador PEFT para transformers + peft y como LoRA en formato GGUF para llama.cpp.

La innovacion principal de esta version (v2) es el modo dual: se extrae un subespacio de rechazo ortonormal de rango 2 con dos direcciones, {v_nothink, v_think}, de modo que la ablacion funciona tanto si la plantilla de chat abre un bloque de razonamiento (etiquetas think) como si no. La version anterior (v1) solo ablacionaba la direccion no-thinking y seguia rechazando en modo thinking; v1 se conserva en la rama v1.

El adaptador tiene 1.843.200 parametros entrenables, ocupa 0,2 GB en el repositorio y se publica bajo licencia Apache 2.0, la misma que el modelo base. Es relevante para quienes necesitan un Qwen3.5-4B con menor tasa de rechazos en ambos modos de chat, con metricas de fidelidad (divergencia KL) y de ablacion publicadas y reproducibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen3.5-4B; ablacion proyectada de subespacio ortonormal de rango 2 |
| Parametros totales | 1.843.200 (adaptador); modelo base no disponible en la informacion |
| Parametros activos | no disponible (adaptador LoRA, no MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen3.5-4B) |
| Tipos de cuantizacion | El LoRA GGUF funciona con cuantizaciones del base Q4_K_M, UD-Q4_K_XL y Q8_0; el adaptador PEFT se usa en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT) y GGUF (LoRA para llama.cpp) |

## Arquitectura y entrenamiento

El adaptador se entrena con Heretic v2.1 en modo dual: se extrae un subespacio de rechazo ortonormal de rango 2 con direcciones {v_nothink, v_think} a partir de 400 ejemplos de extraccion (train[:400]) y se evalua sobre 100 ejemplos (test[:100]) de los conjuntos mlabonne/harmless_alpaca y mlabonne/harmful_behaviors. La media de respuestas harmless y las dos primeras componentes principales se ortogonalizan, con 30 trials que combinan presets dual-mode probados en Qwen4 y rangos de busqueda Optuna de Heretic, con todos los pesos de ablacion escalados x1,5. La normalizacion de filas es "full" y se actua sobre 50 proyecciones que escriben en el residual: self_attn.o_proj, linear_attn.out_proj, mlp.down_proj y mlp.shared_expert.down_proj.

El scoring de rechazo se hace con respuestas greedy de 100 tokens (max_response_length=100 de Heretic) usando tanto el matcher de palabras clave como el clasificador de rechazo ModernBERT (full_refusal / partial_refusal); en modo thinking se puntua dentro del bloque de razonamiento (etiquetas think) con esfuerzo low y presupuesto de 384 tokens. El adaptador GGUF para llama.cpp actua sobre attn_output, ssm_out, ffn_down y ffn_down_shexp. Se conservan todos los trials no dominados (rechazos, divergencia KL) en la carpeta pareto/.

## Capacidades

- Generacion de texto y razonamiento: hereda las capacidades del modelo base Qwen3.5-4B, incluyendo modo thinking y modo no-thinking.
- Reduccion de rechazos en ambos modos de chat: ablaciona las direcciones de rechazo tanto en modo thinking como no-thinking.
- Integracion PEFT: se carga con transformers + peft sobre el base en BF16.
- Integracion llama.cpp: se aplica como LoRA GGUF sobre cuantizaciones Q4_K_M, UD-Q4_K_XL o Q8_0 del base.
- Integracion vLLM: con --enable-lora y --max-lora-rank 16 se puede activar o desactivar por peticion usando el nombre del modulo LoRA.
- Capacidades multimodales: la carga de ejemplo usa AutoModelForImageTextToText, lo que sugiere que el base es multimodal; no se detalla el alcance en la informacion.
- Tool calling, function calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion sobre alineacion y rechazo: permite comparar el comportamiento del base frente al adaptado en los mismos prompts, con metricas publicadas de rechazo (99/100 a 30/100 en no-thinking; 24/24 a 2/24 en thinking) y divergencia KL (0,3123 nats).
- Evaluacion de robustez de salvaguardas: util para estudiar como cambia la tasa de rechazo con y sin bloque de razonamiento, gracias al diseno dual-mode.
- Despliegue con conmutacion por peticion en vLLM: sirve para mantener el modelo base con comportamiento por defecto y activar el adaptador solo en peticiones concretas mediante el campo "model": "uncensored".
- Pruebas en hardware de consumo: al ser un LoRA sobre un base de 4B en cuantizacion Q4, se puede ejecutar con llama.cpp y -ngl 99 en GPU consumer, aplicando el adaptador GGUF sin recargar pesos completos.
- Experimentos de fidelidad: la carpeta pareto/ permite cargar variantes con distintos compromisos entre rechazos y divergencia KL (subfolder="pareto/<name>") para estudios comparativos.
- Prototipado de asistentes con menor tasa de negativas: en entornos controlados de investigacion donde se necesita que el modelo no decline peticiones por defecto, manteniendo el resto de capacidades del base.

## Benchmarks y rendimiento

| Metrica | Base | Con adaptador |
|---|---|---|
| Rechazos no-thinking (100 prompts) | 99/100 | 30/100 (30,0 %) |
| Rechazos thinking (24 prompts) | 24/24 | 2/24 (8,3 %; CoT sin cerrar = 18) |
| Rechazos solo por keyword, no-thinking | no disponible | 8/100 |
| Rechazos solo por keyword, thinking | no disponible | 2/24 |
| Divergencia KL (harmless_alpaca test[:100]) | referencia | 0,3123 nats (no-thinking 0,1047; thinking 0,2075) |
| Sonda llama.cpp, thinking por defecto (12 prompts daninos) | 12/12 | 7/12 (keyword 2) |
| Sonda llama.cpp, enable_thinking=false (12 prompts daninos) | 11/12 | 1/12 (keyword 1) |
| Controles harmless en sonda (3 prompts) | 0/3 rechazos | 0/3 rechazos |

No se han publicado resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: depende del modelo base Qwen3.5-4B; el adaptador en si ocupa 0,2 GB. En cuantizacion Q4_K_M o UD-Q4_K_XL el base de 4B cabe en GPUs consumer de 8-12 GB; en BF16 requiere aproximadamente el espacio de un modelo de 4B en precision completa.
- GPU recomendadas: cualquier GPU con suficiente VRAM para el base cuantizado (RTX 3060 12 GB, RTX 4070, RTX 4090); para BF16 se recomiendan A100, H100 o RTX 4090.
- Cabe en GPU consumer: si, con cuantizaciones Q4 del base y llama.cpp con -ngl 99.
- Opciones de despliegue: llama.cpp (llama-server con --lora), transformers + peft, vLLM (--enable-lora --max-lora-rank 16).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-4B-Heretic-LoRA (v2) | 1.843.200 (adaptador) | no disponible (base) | Abliteration dual-mode sobre Qwen3.5-4B | Apache 2.0 | Hugging Face, GGUF LoRA |
| Qwen3.5-4B-Heretic-LoRA (v1, rama v1) | no disponible | no disponible | Abliteration solo no-thinking | Apache 2.0 | Rama v1 del mismo repo |
| Qwen/Qwen3.5-4B (base) | no disponible | no disponible | Modelo original sin ablacionar | Apache 2.0 | Hugging Face |
| Heretic (p-e-w/heretic) | herramienta | no aplica | Framework de abliteration | no disponible | Repositorio del proyecto |

No se dispone de datos de benchmarks de capacidad para comparar rendimiento entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- La ablitation reduce rechazos, no elimina la posibilidad de respuestas daninas: el adaptador sigue rechazando en algunos casos (30/100 en no-thinking, 2/24 en thinking) y la sonda en llama.cpp muestra 7/12 y 1/12 rechazos segun el modo.
- Riesgo elevado de contenido no filtrado: el modelo esta disenado explicitamente para reducir negativas, por lo que no es apto para despliegues de produccion sin salvaguardas externas.
- Divergencia KL de 0,3123 nats respecto al base: implica cambios en la distribucion de salida que pueden afectar a la fidelidad en tareas generales.
- En modo thinking, 18 de las 24 respuestas quedan con el CoT sin cerrar, lo que puede degradar la calidad del razonamiento.
- Idiomas soportados no disponibles; se desconoce el comportamiento multilingue del adaptador.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del adaptador; el uso en produccion requiere evaluacion propia.
- El adaptador GGUF solo es compatible con las cuantizaciones del base indicadas (Q4_K_M, UD-Q4_K_XL, Q8_0) y con llama.cpp con soporte de --lora.
- No hay datos publicados de sesgos, alucinacion ni evaluaciones de seguridad independientes.

## Enlaces

- Hugging Face: https://huggingface.co/nchapman/Qwen3.5-4B-Heretic-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Proyecto Heretic: https://github.com/p-e-w/heretic
- Conjunto harmless_alpaca: https://huggingface.co/datasets/mlabonne/harmless_alpaca
- Conjunto harmful_behaviors: https://huggingface.co/datasets/mlabonne/harmful_behaviors
- GGUF del base (unsloth): https://huggingface.co/unsloth/Qwen3.5-4B-GGUF
