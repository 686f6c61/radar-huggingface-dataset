# hliabie/daiwa-scarlet-2b-gguf

## Resumen
Daiwa Scarlet 2B v2 es un modelo de lenguaje de 1.942 millones de parámetros (aproximadamente 2B) especializado en roleplay del personaje Daiwa Scarlet, perteneciente a la franquicia Umamusume: Pretty Derby. Lo desarrolla el usuario hliabie (hlibi17 en GitHub) y se distribuye únicamente en formato GGUF cuantizado a Q4_0, pensado para inferencia local en CPU mediante llama.cpp. Deriva del modelo base huihui-ai/Huihui-Qwen3.5-2B-abliterated, una variante "abliterated" (sin rechazos de seguridad) de la familia Qwen 3.5 de 2B.

El modelo combina un ajuste fino por LoRA SFT sobre 102 conversaciones con un objetivo doble: mantener una voz de personaje auténtica y, al mismo tiempo, conservar utilidad técnica (explicaciones de programación) y bilingüe (inglés e indonesio). Incluye lo que el autor denomina "canon hallucination guardrails", ejemplos de entrenamiento destinados a que el modelo rechace inventar datos no establecidos del canon del personaje.

Es relevante ahora por su enfoque de despliegue extremadamente ligero: un único archivo de 1,15 GB que corre en CPU con un rendimiento medido de unas 19 tokens/s de generación en un Intel Core i7-7700HQ. No obstante, se trata de un modelo de nicho, con 514 descargas y 1 like en el momento de la consulta, orientado a aficionados al roleplay más que a uso generalista en producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen 3.5, según tags del repositorio); detalles internos no disponibles |
| Parámetros totales | 1.942.653.248 (aproximadamente 2B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 4096 tokens en inferencia; entrenado hasta 2048 tokens con modo no-thinking |
| Tipos de cuantización | Q4_0 (único archivo publicado, 1.179,45 MB) |
| Idiomas soportados | Inglés (en), indonesio (id) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento
El modelo base es Huihui-Qwen3.5-2B-abliterated, una variante de la familia Qwen 3.5 de 2B parámetros a la que se ha aplicado "abliteration" para eliminar los mecanismos de rechazo. Sobre esa base se aplicó un ajuste fino supervisado (SFT) mediante LoRA de 16 bits con Unsloth (versión 2026.12.5) y trl (0.22.2), usando enmascaramiento de pérdida solo en las respuestas (train_on_responses_only). La configuración fue r=16, lora_alpha=32, lora_dropout=0, con un 0,49% de parámetros entrenables, aplicada a los módulos q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj y down_proj.

El entrenamiento se realizó en una GPU Tesla T4 de Google Colab durante 3 épocas (39 pasos), con tamaño de lote efectivo 8, learning rate 1,2e-4, scheduler coseno, warmup_steps=4, adamw_8bit y weight_decay=0,01. El conjunto de datos consta de 102 conversaciones de entrenamiento (90 de roleplay, código y bilingües, más 12 ejemplos de parche anti-alucinación de canon), 18 de validación y 18 de test. El mejor checkpoint fue el paso 36 (época ~2,77), con pérdida de entrenamiento 1,3800 y pérdida de validación 2,1375. No se menciona RLHF ni DPO; el proceso es exclusivamente SFT.

## Capacidades
- Generación de texto conversacional en primera persona con la voz del personaje Daiwa Scarlet (confiada, competitiva, orgullosa, disciplinada y fácil de incomodar ante elogios sinceros).
- Roleplay multi-turno con instrucciones de sistema para mantener el personaje.
- Asistencia técnica básica: explicaciones de programación (el autor cita gestión de memoria en C como ejemplo).
- Conversación bilingüe en inglés e indonesio.
- Guardarraíles anti-alucinación de canon: rechaza inventar datos no establecidos (por ejemplo, peso en kilogramos) y recuerda datos confirmados (163 cm de altura, cumpleaños el 13 de mayo).
- Modo no-thinking: el autor recomienda desactivar el razonamiento (enable_thinking=False, --reasoning-budget 0) para el uso previsto.
- No se documenta soporte de tool calling, function calling, agentes, visión ni audio.

## Casos de uso
- Roleplay conversacional de personaje: el modelo está entrenado específicamente para interpretar a Daiwa Scarlet con una voz consistente y guardarraíles de canon, por lo que sirve para chatbots de entretenimiento o demos de personaje en local.
- Asistente técnico ligero en CPU: puede resolver dudas básicas de programación (por ejemplo, memoria en C) en equipos sin GPU, gracias a sus 1,15 GB en Q4_0 y ~19 tokens/s en un i7-7700HQ.
- Práctica de conversación bilingüe inglés-indonesio: útil para usuarios que quieran mantener diálogos en ambos idiomas con un modelo pequeño y local.
- Prototipado de pipelines llama.cpp: sirve como banco de pruebas de plantillas ChatML, parámetros de muestreo y presupuesto de razonamiento en entornos con recursos limitados.
- Demos educativas de ajuste fino: el repositorio companion publica los datasets JSONL y el notebook de Colab, por lo que puede usarse como ejemplo reproducible de LoRA SFT con Unsloth.
- Experimentación con modelos "abliterated": permite estudiar el comportamiento de una variante sin rechazos en un tamaño reducido, con fines de investigación sobre alineamiento y seguridad.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. El autor solo reporta métricas de rendimiento de inferencia en CPU:

| Métrica | Valor | Hardware |
|---|---|---|
| Throughput de generación | ~19 tokens/s | Intel Core i7-7700HQ, 8 GB RAM, --reasoning-budget 0 |
| Evaluación de prompt | ~67 tokens/s | Intel Core i7-7700HQ, 8 GB RAM |

## Requisitos de hardware
- VRAM estimada: no aplica para la versión publicada, que es de CPU; el archivo Q4_0 ocupa 1,15 GB y cabe holgadamente en RAM de sistema.
- GPU recomendadas: no especificadas por el autor; el modelo se distribuye para llama.cpp en CPU. Cualquier GPU con al menos ~2 GB de memoria libre podría ejecutar el GGUF mediante offload, aunque no hay datos medidos.
- GPU de consumo: cabe en cualquier GPU de consumo moderna con al menos 2 GB de VRAM (por ejemplo, GTX 1050 Ti o superior), aunque no está verificado por el autor.
- Despliegue: llama.cpp (llama-cli y presumiblemente llama-server); compatible con endpoints según los tags. No se documenta vLLM, TGI ni Ollama.
- Latencia y throughput: ~19 tokens/s de generación y ~67 tokens/s de evaluación de prompt en un i7-7700HQ con 8 GB de RAM.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Daiwa Scarlet 2B v2 | ~2B | 4096 | Apache 2.0 | GGUF Q4_0 | Roleplay especializado, bilingüe en/id, sin benchmarks |
| huihui-ai/Huihui-Qwen3.5-2B-abliterated (base) | ~2B | No disponible | No disponible en la información | No disponible | Modelo base sin ajuste de personaje |
| Qwen 3.5 2B (original) | ~2B | No disponible | No disponible en la información | No disponible | Modelo generalista de referencia de la familia |

No se dispone de datos de benchmarks que permitan comparar rendimiento entre estas opciones; la comparación se limita a parámetros, licencia y formato.

## Limitaciones y advertencias
- Modelo de nicho: entrenado sobre solo 102 conversaciones, lo que limita la generalización fuera del dominio de roleplay y asistencia básica.
- Riesgo de alucinación: aunque incorpora guardarraíles de canon, sigue siendo un modelo de 2B y puede inventar datos en temas no cubiertos por los ejemplos de entrenamiento.
- Contexto limitado: 4096 tokens en inferencia y 2048 en entrenamiento; no es adecuado para documentos largos ni conversaciones muy extensas.
- Idiomas: solo inglés e indonesio documentados; el rendimiento en castellano no está verificado y probablemente sea deficiente.
- Ausencia de benchmarks: no hay datos de MMLU, HumanEval, GSM8K ni similares, por lo que no se puede evaluar su calidad objetiva frente a alternativas.
- Modelo "abliterated": la eliminación de rechazos del modelo base implica que puede generar contenido no filtrado; requiere supervisión en despliegues públicos.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base y los datos de entrenamiento pueden tener condiciones adicionales no detalladas en la información disponible.
- Formato único: solo se publica Q4_0 en GGUF; no hay safetensors ni otras cuantizaciones para ajuste posterior o despliegue en otros frameworks.
- Uso previsto de entretenimiento: no está validado para producción en tareas críticas.

## Enlaces
- Hugging Face: https://huggingface.co/hliabie/daiwa-scarlet-2b-gguf
- Modelo base: https://huggingface.co/huihui-ai/Huihui-Qwen3.5-2B-abliterated
- Repositorio GitHub: https://github.com/hlibi17/daiwa-scarlet-2b-gguf
- llama.cpp: https://github.com/ggerganov/llama.cpp
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Imagen del personaje (referencia de la model card): https://gametora.com/images/umamusume/characters/chara_stand_1009_100901.png
