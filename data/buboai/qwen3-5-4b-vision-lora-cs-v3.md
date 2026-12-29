# BuboAI/qwen3.5-4b-vision-lora-cs-v3

## Resumen

BuboAI/qwen3.5-4b-vision-lora-cs-v3 es un adaptador LoRA en precision FP16 publicado por BuboAI que se aplica sobre el modelo base Qwen/Qwen3.5-4B. El adaptador esta afinado sobre el dataset de instrucciones BuboAI/bubo-vlm-sft-v3 y anade capacidades especificas: invocacion de herramientas con esquema JSON compatible con OpenAI, integracion con Home Assistant (etiqueta hyb5), citas de fuentes en recuperacion aumentada (# KNOWLEDGE), modo voz con respuestas breves y fluidez nativa en checo (cs) e ingles (en).

El adaptador ocupa 129,9 MB (496 tensores distribuidos en 32 capas) y esta disenado para ejecutarse en runtime sobre el modelo base, no como modelo autonomo. Su configuracion es r=32, scale=1.0000 y use_rslora=False; el autor reporta una perdida de evaluacion minima de 1.0834 en el paso 250 y una evaluacion de humo posterior al entrenamiento con 9 de 9 pruebas superadas.

Su relevancia actual esta en que demuestra una ruta de despliegue hibrida para Apple Silicon: el mismo adaptador es compatible con mlx-swift-lm (LoRAContainer), BuboCoreMLRunner (ANE con IOSurface lora_pack) y PEFT de Hugging Face. Ademas, con el modelo base cuantizado a 6 bits (BuboAI/qwen3.5-4b-vision-mlx-6bit) y un reescalado calibrado de la LoRA a 0,72, el autor reporta 16 de 16 en tool calling y 45 de 47 turnos en Live-Swift.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (r=32, use_rslora=False) sobre transformer Qwen3.5-4B |
| Parametros totales | No disponible en la informacion (adaptador de 129,9 MB y 496 tensores); el modelo base es Qwen3.5-4B |
| Parametros activos | No aplica |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Base 6-bit MLX / CoreML-matched; adaptador en FP16 |
| Idiomas soportados | Checo (cs) e ingles (en), segun las etiquetas de la model card |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adapters.safetensors + adapter_config.json); subcarpeta lora_adapter/ para PEFT |

## Arquitectura y entrenamiento

El adaptador es una LoRA de rango 32 aplicada sobre un modelo transformer Qwen3.5-4B con capacidad de vision segun la nomenclatura del identificador. Se distribuye en 496 tensores a lo largo de 32 capas, con scale=1.0000 y sin uso de rsLoRA. El autor reporta un analisis de salud de rango SVD etiquetado como HEALTHY_MULTI_SUBESPACIO (HEALTHY_MULTI_SUBSPACE) con rango efectivo de 20,33 sobre 32, top-1 del 26,1% y norma de Frobenius ||dW||_F=0.7462.

El entrenamiento se realizo sobre el conjunto de datos BuboAI/bubo-vlm-sft-v3, que combina datos de invocacion de herramientas con esquema JSON de OpenAI, Home Assistant (hyb5), citas de RAG (# KNOWLEDGE), respuestas breves para modo voz y datos en checo e ingles. La mejor perdida reportada es 1.0834 en el paso 250. Tras el entrenamiento, el autor paso una evaluacion de humo de 9 probes con resultado 9/9. Para el modelo base cuantizado a 6 bits se aplica un factor de escala calibrado de 0,72, con norma efectiva ||dW||_F=0.5373 y verificacion 16/16 en tool calling compatible con OpenAI.

## Capacidades

- Invocacion de herramientas y function calling con esquema JSON compatible con OpenAI (reportado 16/16 con la escala calibrada de 0,72 sobre base 6-bit).
- Integracion con Home Assistant mediante el perfil hyb5.
- Citas de fuentes en recuperacion aumentada (# KNOWLEDGE).
- Modo voz con respuestas breves.
- Fluidez en checo (cs) e ingles (en).
- Capacidad de vision heredada del modelo base (Qwen3.5-4B vision, segun el identificador).
- Habilidades Live-Swift con 14 de 16 activas y 2 de 2 habilidades de juego completo (45 de 47 turnos, 95,7%).
- Intercambio de adaptador en tiempo de ejecucion (runtime-swappable) en mlx-swift-lm y BuboCoreMLRunner.

## Casos de uso

- Agente domotico para Home Assistant: el adaptador esta afinado con el perfil hyb5 y herramientas compatibles con OpenAI, por lo que puede invocar servicios de Home Assistant desde un asistente local en Apple Silicon sin dependencia de la nube.
- Automatizacion con function calling en aplicaciones de escritorio: la compatibilidad con esquema JSON de OpenAI permite integrar el modelo en pipelines que esperan llamadas a herramientas estructuradas.
- Asistentes de voz en macOS/iOS: el entrenamiento con modo voz breve y el despliegue en CoreML ANE reducen latencia perceptible en asistentes conversacionales cortos.
- Respuestas con citas en aplicaciones de conocimiento interno: el formato # KNOWLEDGE permite construir un RAG ligero cuyo salida incluye referencias de fuente.
- Aplicaciones multilingues checo-ingles: el modelo esta afinado explicitamente para cs y en, lo que cubre escenarios de soporte bilingue sin traduccion intermedia.
- Juegos conversacionales: las habilidades Live-Swift y de juego completo reportadas (45/47 turnos) permiten usar el adaptador en experiencias interactivas dentro de apps de Apple.
- Prototipado rapido con PEFT: la subcarpeta lora_adapter/ permite cargar el adaptador en entornos de investigacion con peft sobre el modelo base Qwen3.5-4B.

## Benchmarks y rendimiento

| Prueba | Resultado | Condicion |
|---|---|---|
| Perdida de evaluacion minima | 1.0834 | paso 250 |
| Evaluacion de humo pos-entrenamiento | 9/9 | probe interno |
| Tool calling OpenAI (hyb5) | 16/16 (100,0%) | base 6-bit, escala 0,72, TIER_1_RECOMMENDED |
| Herramientas de fecha | 12/12 | base 6-bit, escala 0,72 |
| Live-Swift skills | 14/16 activas, 2/2 de juego completo (45/47 turnos) | base 6-bit, escala 0,72 |
| Salud SVD | rango efectivo 20,33/32, top-1 26,1%, ||dW||_F 0.7462 | adaptador FP16 |

No se han publicado resultados de benchmarks publicos estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM / memoria: el adaptador FP16 ocupa 129,9 MB; el repo completo pesa 2,4 GB. La memoria real depende del modelo base Qwen3.5-4B (no cuantizado o en 6-bit MLX/CoreML).
- GPU recomendadas: Apple Silicon (series M) con ejecucion via MLX y uso del Apple Neural Engine mediante CoreML para el lora_pack.
- Cabe en hardware de consumo: si, en Macs con Apple Silicon; no se reporta compatibilidad con GPU NVIDIA en la informacion disponible.
- Opciones de despliegue: mlx-swift-lm (LoRAContainer), BuboCoreMLRunner (ANE), PEFT de Hugging Face sobre el modelo base.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-4B (base) | 4B | no disponible | no disponible | Apache 2.0 | Hugging Face |
| BuboAI/qwen3.5-4b-vision-mlx-6bit | 4B cuantizado 6-bit | no disponible | 16/16 tool calling con escala 0,72 | Apache 2.0 (segun base) | Hugging Face |
| BuboAI/qwen3.5-4b-vision-lora-cs-v3 (este) | adaptador LoRA r=32 sobre 4B | no disponible | 16/16 tool calling; 9/9 humo | Apache 2.0 | Hugging Face |

No se dispone de comparativas frente a modelos alternativos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Es un adaptador LoRA: no funciona de forma autonoma, requiere cargar el modelo base Qwen/Qwen3.5-4B o su variante 6-bit.
- La evaluacion principal reportada (16/16 en tool calling, 45/47 turnos) se obtiene solo con el modelo base 6-bit y la escala calibrada 0,72; con scale=1.0000 el comportamiento puede diferir.
- Riesgo de alucinacion no cuantificado; no se publican tasas de alucinacion ni evaluaciones estandar (MMLU, HumanEval, GSM8K).
- El modelo esta orientado a checo e ingles; cobertura de otros idiomas no declarada.
- Despliegue optimizado para Apple Silicon (MLX y CoreML ANE); no se documenta soporte para CUDA, vLLM, llama.cpp u Ollama.
- Longitud de contexto no especificada en la model card.
- Descargas y likes registrados: 0 en el momento de la consulta, lo que implica ecosistema de usuarios minimo.
- Licencia Apache 2.0 permite uso comercial, pero el usuario debe verificar las condiciones del modelo base Qwen3.5-4B.

## Enlaces

- Hugging Face: https://huggingface.co/BuboAI/qwen3.5-4b-vision-lora-cs-v3
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset SFT: https://huggingface.co/datasets/BuboAI/bubo-vlm-sft-v3
- Variante base 6-bit: https://huggingface.co/BuboAI/qwen3.5-4b-vision-mlx-6bit
