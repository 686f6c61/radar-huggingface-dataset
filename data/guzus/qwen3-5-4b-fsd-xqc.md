# guzus/Qwen3.5-4B-FSD-xQc

## Resumen
Qwen3.5-4B-FSD-xQc es un ajuste fino (fine-tune) fusionado en BF16 del modelo base Qwen/Qwen3.5-4B, publicado por el usuario guzus en Hugging Face. El modelo está entrenado para actuar como agente de programación orientado a FSD (Full Self-Driving), con una persona concisa y de alta urgencia inspirada en xQc que emite directivas estructuradas en JSON con el formato `{"text": "...", "confidence": ...}`. Se distribuye tanto en safetensors BF16 compatible con `AutoModelForCausalLM` como con un adaptador LoRA en GGUF para su uso directo en `llama.cpp` y `llama-server`.

El modelo resuelve un nicho muy concreto: la orquestación de tareas de agente de código (triaje de CI, revisión entre pares, verificación visual, diferimiento de issues, optimización de rendimiento y normalización de directivas de operador de coreano a inglés) con salidas JSON estrictas. Su relevancia radica en que demuestra un flujo completo de QLoRA con fusión en pesos base, evaluación de validez JSON y despliegue local en hardware de consumo (RTX 3060), todo con licencia Apache 2.0.

El repositorio ocupa 9.1 GB e incluye pesos BF16 y el adaptador GGUF. El modelo está etiquetado únicamente para inglés, aunque el conjunto de entrenamiento incluye normalización de coreano a inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5, modelo base Qwen/Qwen3.5-4B) |
| Parametros totales | 4B (según nombre del modelo; recuento sin verificar) |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (safetensors); GGUF mediante adaptador LoRA incluido |
| Idiomas soportados | en (inglés); entrenado con normalización coreano→inglés |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (BF16) y GGUF (adaptador LoRA en `gguf/xqc-lora.gguf`) |

## Arquitectura y entrenamiento
El modelo parte de Qwen/Qwen3.5-4B, un transformer de 4.000 millones de parámetros. El ajuste se realizó mediante QLoRA con supervisión (SFT) usando Unsloth y PEFT 0.22.0, con los siguientes hiperparámetros: rango `r=16`, `lora_alpha=32`, `lora_dropout=0.0`, `bias=none`, y módulos objetivo `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj` y `down_proj` en todas las capas del modelo de lenguaje. Posteriormente, el adaptador se fusionó en los pesos base BF16 mediante `merge_and_unload()`.

Los datos de entrenamiento consisten en un conjunto curado de directivas de agente de código para FSD que cubre seis tareas: triaje de CI (`fix_ci`), aplicación de revisión entre pares (`peer_review`), verificación visual/en vivo (`xqc_vibe_coding`), diferimiento de issues (`defer_issue`), benchmarking de rendimiento (`perf_opt`) y normalización de directivas de operador de coreano a inglés (`korean_to_english`), todas con salida JSON estricta en inglés. La pérdida de entrenamiento final fue `train_loss = 0.5115` con un tiempo de pared de 570,2 s. No se especifica el número de tokens de entrenamiento ni la composición detallada del dataset.

## Capacidades
- Generación de texto en inglés con persona concisa y de alta urgencia (estilo xQc).
- Emisión de directivas estructuradas en JSON estricto con campos `text` y `confidence`.
- Soporte de tareas de agente de programación: triaje de CI, revisión entre pares, verificación visual, diferimiento de issues y optimización de rendimiento.
- Normalización de directivas de operador de coreano a inglés.
- Compatibilidad con `AutoModelForCausalLM` y `AutoTokenizer` con `trust_remote_code=False`.
- Uso como adaptador LoRA GGUF en `llama.cpp` y `llama-server`.
- Capacidad image-text-to-text heredada del modelo base (etiqueta `image-text-to-text` en el repositorio).
- No se documenta soporte explícito de tool calling, function calling ni modo de razonamiento extendido en la información disponible.

## Casos de uso
- Triaje automatizado de CI: el modelo recibe el estado de un pipeline (lint, tests unitarios) y devuelve una directiva JSON con la acción recomendada y su confianza, integrándose en un orquestador de agentes que decide el siguiente paso.
- Revisión entre pares automatizada: en un flujo de pull requests, el modelo genera directivas estructuradas para exigir o aprobar cambios según las reglas del repositorio, con salida JSON parseable por el sistema de CI.
- Verificación visual en vivo: el modelo puede emitir directivas para comprobar el estado visual de una aplicación en ejecución (`xqc_vibe_coding`), útil en pipelines de QA visual con capturas de pantalla.
- Diferimiento de issues: ante una issue fuera de alcance o duplicada, el modelo produce una directiva JSON de diferimiento con justificación y nivel de confianza, reduciendo la carga de triaje manual.
- Optimización de rendimiento: el modelo genera directivas de benchmarking (`perf_opt`) para que un agente ejecute mediciones y compare resultados antes y después de un cambio.
- Normalización de directivas multilingües: operadores que escriben en coreano pueden enviar instrucciones que el modelo traduce y normaliza a JSON en inglés, facilitando la interoperabilidad con sistemas de agente anglófonos.
- Despliegue local en estación de trabajo: gracias al adaptador GGUF y a los 71 tok/s medidos en una RTX 3060, el modelo puede ejecutarse en local para prototipado de agentes de código sin depender de la nube.

## Benchmarks y rendimiento

| Metrica | Resultado | Contexto |
|---|---|---|
| Validez JSON | 48/48 (100%) | Evaluación held-out, n=48 |
| Salida en inglés sin hangul | 48/48 (100%) | Evaluación held-out, n=48 |
| Latencia mediana (p50) | 406 ms | RTX 3060, `llama-server` |
| Throughput de generación | 71 tok/s | RTX 3060, `llama-server` |
| Pérdida de entrenamiento | 0.5115 | 570,2 s de tiempo de pared |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio pesa 9.1 GB en BF16, por lo que la inferencia en BF16 requiere aproximadamente 8-10 GB de VRAM (estimación basada en el tamaño del repo, no en datos del autor).
- GPU recomendadas: RTX 3060 (validada por el autor con 71 tok/s y 406 ms de latencia mediana en `llama-server`); GPUs con 12 GB o más de VRAM para BF16.
- Cabe en GPU de consumo: sí, al menos en RTX 3060 según la evaluación local del autor; con cuantización GGUF cabría en GPUs de 8 GB.
- Opciones de despliegue: `transformers` (`AutoModelForCausalLM`), `llama.cpp` y `llama-server` con el adaptador LoRA GGUF `gguf/xqc-lora.gguf` sobre una base Qwen3.5-4B en GGUF.
- Latencia y throughput: 406 ms de latencia mediana y 71 tok/s en RTX 3060 con `llama-server`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen3.5-4B-FSD-xQc | 4B | no disponible | Apache 2.0 | Hugging Face (guzus) |
| Qwen/Qwen3.5-4B (base) | 4B | no disponible | Apache 2.0 | Hugging Face (Qwen) |
| Alternativas de 4B para agentes de código | no disponible | no disponible | no disponible | no disponible |

La comparativa directa con otros modelos de 4B especializados en agentes de código no está disponible en la información proporcionada. El modelo base Qwen/Qwen3.5-4B es la referencia natural, del que este fine-tune hereda arquitectura y licencia.

## Limitaciones y advertencias
- Sesgos conocidos: la persona xQc-inspired introduce un tono de alta urgencia y concisión que puede no ser adecuado para contextos corporativos o de atención al usuario final.
- Riesgo de alucinación: como todo modelo de 4B, puede generar directivas JSON plausibles pero incorrectas; la evaluación de validez JSON (100%) no garantiza corrección semántica de la directiva.
- Limitaciones de contexto o idioma: el modelo está etiquetado solo para inglés; aunque se entrenó con normalización coreano→inglés, no se garantiza calidad en otros idiomas. La longitud de contexto no está documentada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar la licencia del modelo base Qwen/Qwen3.5-4B por si impone condiciones adicionales.
- Caveats para producción: el modelo está diseñado para un nicho muy específico (directivas JSON de agente FSD); su uso fuera de ese dominio puede degradar la calidad. No se documentan evaluaciones de seguridad, sesgo ni robustez adversarial.
- El recuento de parámetros (4B) no está verificado y no debe usarse para inferir VRAM exacta.

## Enlaces
- Hugging Face: https://huggingface.co/guzus/Qwen3.5-4B-FSD-xQc
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Adaptador LoRA GGUF: https://huggingface.co/guzus/Qwen3.5-4B-FSD-xQc/tree/main/gguf
