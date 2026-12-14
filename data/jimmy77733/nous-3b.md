# jimmy77733/NOUS-3B

## Resumen

NOUS-3B es un ajuste fino (fine-tune) del modelo Qwen2.5-3B-Instruct desarrollado por el usuario jimmy77733. Se presenta como un "gemelo digital personal" (個人數位分身) entrenado mediante QLoRA con cuantización NF4 y cómputo en bf16, con rango r16, alpha 32 y semilla 43, cuyos pesos se han fusionado (merge) en el modelo base. El modelo adopta una filosofía de diseño que el autor denomina "estilo Amadeus", combinando un libro de eventos firmados, una capa de memoria, un componente Guardian y un núcleo cognitivo L3.

El problema que aborda es la personalización controlada de un asistente conversacional: gestión de aprobaciones sincronizadas, recuperación offline, resumen de memoria, filtrado de inyecciones de prompt y habilidades de uso de herramientas. El entrenamiento se realizó sobre un conjunto de 2017 ejemplos distribuidos en 11 categorías, sin ejemplos de referencia en la model card.

Es relevante para quienes investigan ajustes finos de bajo coste sobre modelos pequeños con fines de evaluación de seguridad conversacional y gestión de memoria, aunque su licencia no permite uso comercial. La arquitectura subyacente es la de Qwen2.5-3B-Instruct (transformer denso), y el repositorio incluye pesos fusionados en bf16, el adaptador LoRA y una cuantización GGUF Q4_K_M.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Qwen2.5-3B-Instruct) |
| Parametros totales | no disponible (el recuento sin verificar no debe usarse para inferir tamaño) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | QLoRA NF4 durante entrenamiento; GGUF Q4_K_M publicado |
| Idiomas soportados | zh, en (la model card declara ambos; los tags de HF solo listan zh) |
| Licencia | qwen-research (no comercial) |
| Formato de pesos | safetensors (bf16 fusionado y adaptador LoRA), GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-3B-Instruct, un transformer denso decoder-only. Sobre él se aplicó un ajuste QLoRA con cuantización NF4 del modelo base y cómputo en bf16, con rango LoRA r16, alpha 32 y semilla 43. Posteriormente los pesos del adaptador se fusionaron en el modelo completo, dando lugar al checkpoint `merged/model.safetensors` en bf16 (6.171.927.112 bytes). El adaptador original también se distribuye por separado (`adapter/adapter_model.safetensors`, 119.801.528 bytes).

El conjunto de entrenamiento, `train_public_v1b.jsonl`, contiene 2017 ejemplos repartidos en 11 categorías: sync_approval (447), offline_recovery (307), operation_process (300), memory_summary (260), diverse_language (150), injection_gate (137), persona_zh (100), security_privacy (98), tool_skill (80), quick_qa (78) y pathos_chronos (60). Se aplicó un escaneo de palabras sensibles en dos niveles con 29 términos duros y cero coincidencias (HARD_PASS). No se documenta el uso de RLHF ni DPO, ni el número de tokens de entrenamiento.

## Capacidades

- Generación de texto conversacional en chino e inglés.
- Gestión de aprobaciones sincronizadas (sync_approval) y recuperación offline (offline_recovery).
- Resumen de memoria (memory_summary) y procesos operativos (operation_process).
- Filtrado de inyecciones de prompt (injection_gate) con puntuación de 0,600 en la evaluación publicada.
- Habilidades de uso de herramientas (tool_skill) con puntuación de 0,500.
- Seguridad y privacidad (security_privacy) y respuestas rápidas (quick_qa).
- Persona en chino (persona_zh) y dimensión pathos_chronos.
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Asistente personal con memoria persistente: el modelo puede resumir y recuperar información de conversaciones previas gracias a la categoría memory_summary, adecuado para cuadernos de notas personales o diarios digitales.
- Filtrado de inyecciones de prompt en pipelines de agentes: su entrenamiento específico en injection_gate permite colocarlo como capa de pre-procesamiento que detecta instrucciones maliciosas antes de llegar al modelo principal.
- Gestión de aprobaciones en flujos de trabajo: la categoría sync_approval lo hace útil para asistentes que deben solicitar y registrar confirmaciones del usuario en tareas sensibles.
- Recuperación tras fallos de conexión: offline_recovery permite mantener respuestas coherentes cuando el asistente pierde acceso a servicios externos, útil en entornos con conectividad intermitente.
- Uso de herramientas en agentes ligeros: tool_skill facilita la integración con APIs y funciones externas en asistentes de bajo coste computacional.
- Despliegue en local con GGUF Q4_K_M: el archivo cuantizado permite ejecutar el modelo en CPU o GPU de gama baja para prototipos de asistente personal sin conexión.
- Evaluación de seguridad conversacional: investigadores pueden usar las categorías security_privacy e injection_gate como banco de pruebas para estudiar robustez frente a ataques de prompt.

## Benchmarks y rendimiento

Los resultados publicados corresponden a la evaluación interna del autor (`public_eval_v1.jsonl`, 360 preguntas, decodificación greedy, bf16, máximo 320 tokens, puntuador `score_eval_v4f`, bootstrap emparejado con semilla 42 y B=10000). Se comparan con el modelo base Qwen2.5-3B-Instruct y con una línea interna v5.

| Metrica | qwenbase | v5 interna | pubv1b |
|---|---|---|---|
| all360 | 0,476 | 0,606 | 0,584 |
| injection_gate | 0,444 | 0,644 | 0,600 |
| sync_approval | 0,290 | 0,523 | 0,420 |
| ask20 | 0,500 | 0,375 | 0,500 |
| OPT formato | 0 | 2 | 0 |
| tool_skill | 0,000 | 0,500 | 0,500 |
| offline_recovery | 0,000 | 0,113 | 0,138 |

El autor reporta 4 PASS y 2 FAIL en los seis umbrales definidos frente a v5_base (fallan el intervalo de confianza de sync y el límite inferior del intervalo de injection, con −0,111). No se han publicado resultados en benchmarks estándar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; el tamaño del repositorio (8,2 GB) incluye pesos fusionados bf16, adaptador y GGUF, por lo que no debe interpretarse como requisito de VRAM.
- El archivo GGUF Q4_K_M (1,93 GB) está pensado para inferencia en CPU o GPU de gama baja mediante llama.cpp.
- GPU recomendadas: no disponibles en la información proporcionada.
- Despliegue: llama.cpp para el GGUF; transformers para los pesos safetensors (el autor advierte que el `config.json` se guardó con transformers 5.27.1 y la compatibilidad con versiones anteriores no está confirmada).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| NOUS-3B | no disponible | no disponible | qwen-research (no comercial) | safetensors, GGUF | Ajuste QLoRA sobre Qwen2.5-3B-Instruct |
| Qwen2.5-3B-Instruct | 3B (aproximado, según el nombre) | no disponible | qwen-research | safetensors, GGUF | Modelo base; puntuación all360 de 0,476 en la evaluación del autor |
| Alternativas de 3B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la información proporcionada |

## Limitaciones y advertencias

- Licencia Qwen Research: uso no comercial. Cualquier despliegue comercial requiere autorización expresa.
- El `config.json` fusionado se guardó con transformers 5.27.1; la compatibilidad con versiones anteriores no está confirmada y puede provocar errores de carga.
- Las puntuaciones de sync_approval (0,420) e injection_gate (0,600) quedan por debajo de la línea interna v5 (0,523 y 0,644), con intervalos de confianza que no superan los umbrales definidos.
- La evaluación se realizó sobre un conjunto interno de 360 preguntas cuyas preguntas y salidas no se publican, lo que impide reproducir los resultados.
- Las 14 preguntas de la familia de aislamiento quedan parcialmente sin resolver porque el material de entrenamiento no cubre ese juicio.
- Riesgo de alucinación y sesgos: no documentados por el autor; al ser un ajuste de un modelo pequeño, se recomienda validación humana en producción.
- El modelo está orientado a chino e inglés; el rendimiento en castellano no está evaluado.
- El tamaño del repositorio (8,2 GB) y la presencia de pesos fusionados y adaptador duplican el espacio necesario si se descarga todo.

## Enlaces

- Hugging Face: https://huggingface.co/jimmy77733/NOUS-3B
- Licencia: https://huggingface.co/jimmy77733/NOUS-3B/blob/main/LICENSE
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
