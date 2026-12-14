# DevinWatson/qwen3-4b-invariant-lora

## Resumen

Qwen3-4B QwenInvariant-4B LoRA es un adaptador LoRA de bajo rango entrenado sobre el modelo base Qwen/Qwen3-4B-Instruct-2507. Lo desarrolla el equipo liderado por DevinWatson en el marco de la White Circle Halo Competition, empleando la herramienta Halo 1.3.0 y su implementación de GRPO offline. El adaptador se publica bajo licencia Apache 2.0 y ocupa 0.1 GB en el repositorio, con un fichero de pesos de 126.1 MB.

El modelo aborda el ajuste fino de un LLM de 4 mil millones de parámetros para tareas de razonamiento con invariantes: el adaptador busca mejorar la capacidad del modelo base para resolver problemas donde ciertas transformaciones no alteran la respuesta correcta. Se entrena con GRPO offline sobre un conjunto de datos específico y se evalúa con un arnés estricto de aserciones ejecutadas en contenedores sandbox de Modal.

La relevancia actual reside en su carácter experimental y de competición: demuestra un flujo completo de post-entrenamiento con RL (GRPO) sobre un modelo pequeño, con evaluación multi-semilla y métricas de significación estadística. No obstante, sus mejoras son modestas y el artefacto es un adaptador PEFT, no un modelo autónomo, por lo que requiere cargar el modelo base Qwen3-4B-Instruct-2507 para su uso.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Qwen3-4B-Instruct-2507 |
| Parámetros totales | no disponible (adaptador LoRA con r=32, alpha=64; fichero de 126.1 MB) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible (heredada del modelo base Qwen3-4B-Instruct-2507; no especificada en la información) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adapter_model.safetensors) |

## Arquitectura y entrenamiento

El adaptador aplica LoRA con rango r=32 y alpha=64 sobre las proyecciones de atención y MLP del modelo base: q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj y down_proj. El modelo base es Qwen/Qwen3-4B-Instruct-2507, en la revisión cdbee75f17c01a7cc42f958dc650907174af0554. El entrenamiento se realizó con la herramienta Halo 1.3.0 (whitehalo==1.3.0, commit db5cca3f2f529557a50dc9c76d116469dfbbdb32) en la pista ft-hf, usando el script stock scripts/training/grpo/offline.py.

El post-entrenamiento empleó GRPO offline con kl_beta=0.04, learning_rate=5.0e-6, max_steps=48 y penalización de longitud cero, sobre el dataset DevinWatson/qwen3-4b-invariant-grpo-train. Se ejecutó en 2x Hopper. La evaluación se hizo con vllm==0.32.0 a temperature=0.2, top_p=0.95 y max_tokens=2048, sobre 240 tareas held-out con calificación estricta de 24/24 aserciones en contenedores modal.Sandbox (block_network=True, 0 slots de GPU). No se detalla la composición del dataset de entrenamiento ni el número de tokens.

## Capacidades

- Generación de texto y razonamiento sobre el modelo base Qwen3-4B-Instruct-2507.
- Razonamiento con invariantes: el adaptador está entrenado para tareas donde transformaciones específicas no alteran la respuesta correcta (operadores invariantes).
- Razonamiento matemático y de código: la evaluación incluye anclas de codificación y matemáticas generales (general_anchor).
- Soporte de tool calling y function calling: no disponible en la información proporcionada (depende del modelo base).
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Investigación en RL para LLM: sirve como ejemplo reproducible de post-entrenamiento con GRPO offline sobre un modelo de 4B, útil para estudiar la dinámica de adaptadores LoRA en tareas de razonamiento con invariantes.
- Evaluación de robustez ante transformaciones: el adaptador puede emplearse para probar si un modelo mantiene respuestas correctas bajo parameterizaciones no vistas (id_inv) y operadores compuestos no vistos (ood_inv).
- Experimentación académica en competiciones: adecuado para replicar el pipeline de la White Circle Halo Competition y comparar configuraciones de GRPO.
- Prototipado de asistentes de código y matemáticas: al heredar las capacidades del modelo base, puede usarse en entornos de desarrollo para generar y revisar fragmentos de código, aunque con las limitaciones de un modelo de 4B.
- Base para ajustes posteriores: al ser un adaptador PEFT, puede combinarse o continuar entrenándose para tareas específicas sin reentrenar el modelo completo.
- Validación de pipelines de evaluación: el arnés con aserciones estrictas en sandbox es reutilizable para medir fiabilidad de modelos pequeños en producción.

## Benchmarks y rendimiento

Resultados de la evaluación multi-semilla (seeds 42, 43 y 44) sobre 240 tareas held-out, con calificación estricta 24/24:

| Conjunto | Tareas | Antes | Después | Delta |
|---|---|---|---|---|
| Overall (720 evals) | 240 | 48.47% | 50.56% | +2.09 pp |
| id_inv (parameterizaciones no vistas) | 120 | 35.00% | 36.94% | +1.94 pp |
| ood_inv (operadores invariantes compuestos no vistos) | 80 | 55.00% | 55.42% | +0.42 pp |
| general_anchor (código y matemáticas) | 40 | 75.83% | 81.67% | +5.84 pp |

El resultado overall es positivo en las tres semillas (+2.50, +3.34, +0.42) con McNemar exacto p=0.0489. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; al requerir el modelo base Qwen3-4B-Instruct-2507, se estima en torno a 8-10 GB en FP16 y 4-6 GB en cuantización de 4 bits, aunque no se confirma en la información.
- GPU recomendadas: el entrenamiento se realizó en 2x Hopper; para inferencia no se especifican GPU concretas.
- Cabe en GPU de consumo: probablemente sí en tarjetas con 8-12 GB de VRAM para el modelo base cuantizado, si bien no se confirma.
- Opciones de despliegue: vllm==0.32.0 (usado en la evaluación); otras opciones no disponibles.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen3-4B QwenInvariant-4B LoRA (este) | Adaptador sobre 4B | no disponible | Apache 2.0 | Hugging Face | Adaptador LoRA experimental de competición |
| Qwen/Qwen3-4B-Instruct-2507 (base) | 4B | no disponible | Apache 2.0 | Hugging Face | Modelo base sin adaptador |
| Otros adaptadores LoRA de la competición | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos |

No se dispone de información sobre modelos comparables adicionales en la información proporcionada.

## Limitaciones y advertencias

- Mejoras modestas: el incremento overall es de +2.09 pp con p=0.0489, en el límite de significación estadística; la mejora en ood_inv es de solo +0.42 pp.
- Naturaleza de adaptador: no es un modelo autónomo; requiere cargar Qwen/Qwen3-4B-Instruct-2507 y la librería PEFT.
- Sesgos conocidos: no disponibles en la información proporcionada; hereda los del modelo base.
- Riesgo de alucinación: no evaluado en la información disponible; inherente a modelos de 4B.
- Limitaciones de contexto e idioma: no especificadas; dependen del modelo base.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero debe verificarse la licencia del modelo base y de los datos de entrenamiento.
- Caveat para producción: el adaptador está entrenado con solo 48 pasos y sobre un dataset específico de competición; su generalización fuera de ese dominio no está demostrada.
- Fecha de creación futura (2026-12-14) en los metadatos: conviene verificar la procedencia y vigencia del artefacto.

## Enlaces

- Hugging Face: https://huggingface.co/DevinWatson/qwen3-4b-invariant-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Dataset de entrenamiento: https://huggingface.co/datasets/DevinWatson/qwen3-4b-invariant-grpo-train
- Dataset de evaluación: https://huggingface.co/datasets/DevinWatson/qwen3-4b-invariant-eval
- Herramienta Halo (whitehalo 1.3.0, commit db5cca3f2f529557a50dc9c76d116469dfbbdb32): no disponible como enlace directo en la información
- White Circle Halo Competition: no disponible como enlace directo en la información
- vLLM: https://github.com/vllm-project/vllm
- PEFT: https://github.com/huggingface/peft
