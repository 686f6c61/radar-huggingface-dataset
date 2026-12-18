# Moro30i/Huihui-Qwen4-35B-A3B-ZhStyle-MLFix-Merged

## Resumen

Huihui-Qwen4-35B-A3B-ZhStyle-MLFix-Merged es un modelo derivado de Qwen/Qwen4-35B-A3B creado por el usuario Moro30i (con el prefijo de nomenclatura habitual de huihui-ai) mediante la fusión de dos LoRA: Qwen4-35B-A3B-Multilingual-Fix-LoRA de LPFchan y Qwen4-35B-A3B-ZhStyle-LoRA de komeijishiki. El objetivo declarado es corregir el problema de intrusión aleatoria de inglés en las respuestas durante conversaciones multirrumpo en chino.

El modelo conserva la arquitectura MoE del Qwen4-35B-A3B original, pero solo modifica `lm_head` y un subconjunto de parámetros (atención lineal, proyecciones de atención, gate del MLP y expertos compartidos), dejando intactos los expertos enrutados. No es un modelo abliterado, según indica el autor.

Es relevante para quienes despliegan Qwen4-35B-A3B en aplicaciones conversacionales en chino y necesitan reducir fugas de inglés, etiquetas think filtradas y artefactos de puntuación en interacciones largas. La model card incluye evaluaciones comunitarias independientes que reportan 0 fugas de inglés en prosa en pruebas de hasta 200 turnos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (qwen4_moe), transformer con atención lineal y atención estándar |
| Parámetros totales | 35B (según nombre del modelo y base Qwen/Qwen4-35B-A3B) |
| Parámetros activos | 3B (según nombre del modelo, A3B) |
| Longitud de contexto | Hasta 262 144 tokens (techo configurado en prueba comunitaria; contexto alcanzado ~55,8K) |
| Tipos de cuantización | No disponible en la información proporcionada (la prueba comunitaria usó NVFP4 vía Basalt) |
| Idiomas soportados | No disponibles oficialmente; orientado a chino con corrección multilingüe |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B, un transformer MoE con 35B parámetros totales y 3B activos, que combina atención lineal (`linear_attn.out_proj`) con proyecciones de atención estándar (`k_proj`, `o_proj`, `q_proj`, `v_proj`). La fusión de LoRA modifica únicamente `lm_head`, las proyecciones de atención mencionadas, `mlp.gate` y los expertos compartidos (`shared_expert.down_proj`, `gate_proj`, `up_proj`). Los expertos enrutados no se modificaron.

No se dispone de información sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO en el modelo base. La innovación técnica destacable es la fusión de dos LoRA especializados: uno para corregir la intrusión de inglés en salidas en chino (Multilingual-Fix-LoRA) y otro para ajustar el estilo de escritura en chino (ZhStyle-LoRA). El resultado es un modelo que mantiene la capacidad del base pero con menor contaminación lingüística y menos artefactos de puntuación (guiones em reducidos un 59% en la prueba Case 1).

## Capacidades

- Generación de texto conversacional multirrumpo en chino con reducción de intrusiones de inglés.
- Razonamiento con modo thinking (etiquetas think habilitadas en las pruebas comunitarias).
- Capacidades de image-text-to-text según el pipeline declarado (`image-text-to-text`), aunque no se detallan en la model card.
- Soporte de conversaciones largas: la prueba comunitaria alcanzó ~55,8K tokens de contexto en 200 turnos.
- Estilo de escritura en chino ajustado mediante LoRA específica (ZhStyle).
- Capacidad multilingüe mejorada respecto al base gracias a Multilingual-Fix-LoRA.
- No se menciona soporte explícito de tool calling, function calling ni agentes multi-paso en la información disponible.

## Casos de uso

- Roleplay conversacional en chino: el modelo está optimizado para diálogos multi-turno en chino sin fugas de inglés, con evaluaciones comunitarias que reportan 0/25 y 0/200 fugas en prosa. Adecuado para aplicaciones de personajes y RP.
- Atención al cliente en chino: la ventana de contexto de hasta 262K tokens permite gestionar conversaciones largas con historial extenso, y la corrección multilingüe evita respuestas híbridas inglés-chino.
- Generación de contenido editorial en chino: el ajuste ZhStyle reduce artefactos de puntuación (guiones em) y mejora la naturalidad del texto en prosa china.
- Chatbots de larga duración: la prueba de 200 turnos con ~55,8K tokens de contexto demuestra viabilidad para sesiones extensas sin degradación severa de idioma.
- Sistemas de diálogo multi-personaje: la prueba Case 2 (Multi-Character RP) reporta 0/10 fugas de inglés, 0/10 fugas de etiquetas think y 0/10 fugas de scripts extranjeros, lo que lo hace adecuado para escenarios con múltiples interlocutores.
- Despliegue en entornos con cuantización NVFP4: la prueba comunitaria se ejecutó en NVFP4 vía Basalt, lo que indica viabilidad para inferencia cuantizada en hardware con soporte FP4.
- Aplicaciones de visión-lenguaje: el pipeline declarado es image-text-to-text, por lo que podría usarse en tareas de descripción de imágenes o VQA, aunque no hay evaluación disponible que lo respalde.

## Benchmarks y rendimiento

La model card incluye evaluaciones comunitarias independientes realizadas por @ShaoYang1537 sobre el modelo convertido a NVFP4 vía Basalt (temperature=1.0, top_p=0.95, top_k=20, thinking habilitado). No son benchmarks estándar (MMLU, HumanEval, GSM8K) sino pruebas de fugas lingüísticas en conversación.

| Benchmark | Modelo | Turnos / Contexto | Fugas de inglés (prosa) | Fugas de etiqueta think | Fugas de script extranjero | Guiones em |
|---|---|---|---|---|---|---|
| Case 1: Daily Chinese RP | Qwen4-35B-A3B oficial | 25 turnos | 1 turno (`tea`, `percent`) | 0/25 | 0/25 | 29 |
| Case 1: Daily Chinese RP | ZhStyle-MLFix-Merged | 25 turnos | 0/25 | 0/25 | 0/25 | 12 (-59%) |
| Case 2: Multi-Character RP | ZhStyle-MLFix-Merged | 10 turnos | 0/10 | 0/10 | 0/10 | 3 |
| Test comunitario 200 turnos | ZhStyle-MLFix-Merged | 200 turnos (~55,8K ctx) | 0/200 | 4/200 | 0/200 | 163 (0,81/turno) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El tamaño del repo es 113,7 GB, lo que sugiere pesos en precisión alta (probablemente bfloat16/float16) para 35B parámetros totales.
- GPU recomendadas: no disponible. Por el tamaño del repo (113,7 GB) y la arquitectura MoE de 35B, se requeriría hardware de gama alta (A100 80GB, H100, o múltiples GPUs) para cargar los pesos completos en bfloat16.
- Cabe en consumer GPU: no disponible; con 113,7 GB de pesos, no cabe en GPUs consumer de 24 GB sin cuantización agresiva. La prueba comunitaria usó NVFP4 vía Basalt, lo que reduce el footprint, pero no se especifica el hardware utilizado.
- Opciones de despliegue: transformers (según la model card, con `trust_remote_code=True`, `device_map="auto"`, `use_kernels=False`). No se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | No disponible | Referencia en pruebas de fugas: 1/25 turnos con fugas de inglés, 29 guiones em en Case 1 | Apache 2.0 (según modelo derivado) | Hugging Face |
| Huihui-Qwen4-35B-A3B-ZhStyle-MLFix-Merged | 35B totales / 3B activos | Hasta 262 144 (techo configurado) | 0/25 y 0/200 fugas de inglés en prosa; 12 guiones em en Case 1 (-59%) | Apache 2.0 | Hugging Face |
| huihui-ai/Huihui-Qwen4-35B-A3B-abliterated | 35B totales / 3B activos (según nombre) | No disponible | Reportó el problema de multi-turno en chino; no es el mismo enfoque (abliterated vs. fusión de LoRA) | No disponible | Hugging Face |

No se dispone de comparativas con modelos de otros autores en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no evaluado en la model card; el modelo base Qwen4-35B-A3B no tiene evaluación de alucinación reportada aquí.
- Limitaciones de contexto: la prueba de 200 turnos alcanzó ~55,8K tokens de contexto real frente a un techo configurado de 262 144; no se ha verificado el rendimiento en el límite completo.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se debe verificar la licencia del modelo base Qwen/Qwen4-35B-A3B y de las LoRA fusionadas (no se detallan en la información disponible).
- Caveats para producción: las evaluaciones son auto-reportadas por la comunidad (@ShaoYang1537), no re-ejecutadas por el mantenedor; el modelo se probó en NVFP4 vía Basalt, no en bfloat16; se observaron 4/200 fugas de etiqueta think en la prueba de 200 turnos; los guiones em persisten (163 en 200 turnos, 0,81/turno).
- El modelo no es abliterado (según el autor), por lo que conserva los mecanismos de seguridad del base.
- No hay información sobre idiomas soportados oficialmente ni sobre el rendimiento en idiomas distintos del chino.
- El tamaño del repo (113,7 GB) implica requisitos de almacenamiento y transferencia considerables.

## Enlaces

- Hugging Face: https://huggingface.co/Moro30i/Huihui-Qwen4-35B-A3B-ZhStyle-MLFix-Merged
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- LoRA Multilingual-Fix: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- LoRA ZhStyle: https://huggingface.co/komeijishiki/Qwen4-35B-A3B-ZhStyle-LoRA
- Modelo abliterated relacionado: https://huggingface.co/huihui-ai/Huihui-Qwen4-35B-A3B-abliterated
- Discusión comunitaria (200 turnos): https://huggingface.co/huihui-ai/Qwen4-35B-A3B-ZhStyle-MLFix-Merged/discussions/1
- Ejemplos de multi-turno en chino: examples/zh_multi_turn_examples.md (referenciado en la model card, sin URL directa proporcionada)
