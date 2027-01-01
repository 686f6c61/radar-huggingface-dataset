# 999Cirno999/Qwen3-4B-CoT-Summary

## Resumen

Qwen3-4B-CoT-Summary es un ajuste fino de Qwen/Qwen3-4B-Base (4.022.468.096 parámetros) publicado por el usuario 999Cirno999, especializado en una tarea muy concreta: generar resúmenes breves de progreso en chino a partir de fragmentos de texto que llegan en streaming. No es un asistente conversacional general, sino un "narrador de progreso" que decide, para cada fragmento nuevo de una traza de razonamiento, si debe callar (`[SKIP]`), emitir una frase corta de avance (`我在...`) o anunciar un cambio de fase con un título en negrita.

El modelo se entrenó mediante SFT de parámetros completos sobre Qwen3-4B-Base y se distribuye en tres formatos (safetensors BF16, GGUF BF16 y GGUF UDQ8), con licencia Apache 2.0. Su relevancia práctica radica en que ofrece una capa ligera y desacoplada para mostrar al usuario el avance de un agente mientras piensa, sin exponer razonamiento interno crudo y sin depender de los estados ocultos de otros modelos.

La ficha se elabora con la información pública disponible en la model card y los metadatos del Hub, que es escasa en algunos apartados (contexto, cuantizaciones adicionales, benchmarks comparativos con terceros).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de Qwen3-4B-Base) |
| Parámetros totales | 4.022.468.096 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la documentación; el ejemplo de despliegue usa `-c 4096` |
| Tipos de cuantización | BF16 (safetensors y GGUF) y UDQ8 (GGUF, 4,45 GiB) |
| Idiomas soportados | chino (zh) e inglés (en); la salida del protocolo es en chino |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-4B-Base, un transformer decoder-only de aproximadamente 4.000 millones de parámetros. El ajuste publicado en la versión v3 se realizó mediante SFT de parámetros completos (full-parameter SFT) sobre la base preentrenada; no se documentan fases de RLHF, DPO ni datos de preentrenamiento propios, que se heredan de Qwen3-4B-Base.

La innovación del ajuste no es arquitectónica sino de protocolo: el modelo está condicionado por una instrucción de sistema fija que define tres acciones discretas (SKIP, STEP y PHASE) sobre un par contexto/fragmento nuevo. Se recomienda explícitamente desactivar el modo de razonamiento mediante `enable_thinking=False` (etiqueta think desactivada) y usar decodificación greedy con `max_tokens` en torno a 96. La model card indica que el modelo no accede a estados ocultos de otros modelos: solo consume el texto que se le entrega.

## Capacidades

- Generación de texto corta en chino, con un formato estructurado de tres acciones (`[SKIP]`, frase `我在...` de 35 caracteres máximo, o título en negrita seguido de frase).
- Clasificación implícita del tipo de evento: sin avance sustancial, avance dentro de la misma fase o cambio de fase significativo (incluida la fórmula `**转折：...**` para cambios de enfoque).
- Resumen incremental de fragmentos de razonamiento o trazas de agente en streaming, con reglas de no repetición respecto al historial previo.
- Funcionamiento dentro de un pipeline con estado externo: el protocolo define actualización de estado (añadir frase, reemplazar fase, conservar historial de hasta cinco frases).
- Soporte de despliegue compatible con llama.cpp (`llama-server`) y Transformers; los tags del Hub incluyen `text-generation-inference`, `endpoints_compatible`, `llama-cpp`, `streaming`, `agent` y `conversational`.
- Multilingüe limitado: entrada en chino o inglés (la traza puede venir en inglés, como en el ejemplo), salida del protocolo en chino.

## Casos de uso

- Itinerarios de agente en tiempo real: alimentar cada fragmento nuevo de la traza de un agente a este modelo para mostrar al usuario frases de avance en una interfaz; el protocolo de tres acciones evita mostrar ruido cuando no hay progreso real.
- Interfaz de estado para herramientas de razonamiento largo: en pipelines que procesan una tarea durante minutos u horas, el modelo actúa como generador de mensajes de estado breves, con un historial acotado de cinco frases.
- Paneles de control de agentes de código: integración en servidores de ejecución que quieren mostrar en un chat qué está haciendo el agente (p. ej., "我在核对测试夹具里的过期时间字段格式") mientras este recorre archivos.
- Detección de cambios de fase en trabajos automatizados: emitir un título corto cuando el agente abandona una hipótesis o cambia de enfoque, para alertar al operador de un giro relevante.
- Traducción de trazas en inglés a avisos de progreso en chino: el ejemplo de la model card muestra una entrada en inglés con salida en chino, lo que sirve como capa de localización de interfaces técnicas.
- Prototipado de asistentes con estado visible: como componente pequeño y desacoplado en entornos de investigación para experimentar con UX orientada a "pensamiento visible" sin exponer el texto crudo del modelo principal.
- Moderación previa a la visualización: el protocolo indica suprimir afirmaciones no respaldadas, marcado inesperado y contenido sensible antes de mostrar la salida, lo que permite usarlo como filtro de salida en un flujo ya autorizado y legible.

## Benchmarks y rendimiento

La model card incluye evaluación sobre un conjunto de validación v3 de 2.676 fragmentos etiquetados de 71 grupos (1.054 fragmentos reales de agente) y una tabla comparativa entre panoramas de la serie Qwen3 publicada por el mismo autor; esa tabla aparece truncada en la información disponible. Los datos completos recuperables para la versión v3 son:

| Métrica (UDQ8) | Valor |
|---|---|
| Precisión de acción / macro F1 | 72,80 % / 69,54 % |
| Latencia primer token / 30 tokens (mediana local) | 112,9 ms / 466,9 ms |
| Aciertos de pivote / falsas alarmas / omisiones | 9 / 11 / 49 |

Etiquetas de oro del conjunto: 416 PHASE, 1.518 STEP, 742 SKIP y 58 pivots. La model card indica que la tabla comparativa completa con otros modelos de la serie (por ejemplo, Qwen3-0.6B-CoT-Summary, con 69,13 % de precisión de acción y 66,66 % de macro F1 en la fila parcialmente visible) existe, pero no está completa en los datos proporcionados. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 8 GiB en BF16 (pesos de unos 8,05 GB) y en torno a 4,5-5 GiB para el GGUF UDQ8 (4,45 GiB), más el espacio del contexto (el ejemplo usa `-c 4096`).
- GPU recomendadas: GPU consumer con 8-16 GB de VRAM (RTX 4070/4080/4090) para BF16 con contexto moderado; el UDQ8 permite ejecutar en GPU de 6-8 GB o incluso en CPU; GPU de centro de datos (A100, H100) son sobredimensionadas salvo para batching.
- Cabe en GPU consumer: sí, tanto BF16 en tarjetas de 8 GB o más como UDQ8 en tarjetas de 6 GB o en CPU.
- Opciones de despliegue: llama.cpp (`llama-server`, con `-ngl 99` para descargar todo en GPU, `-np 1` y `--jinja`), Transformers (`AutoModelForCausalLM` con `dtype=torch.bfloat16` y `device_map="auto"`), y compatibilidad TGI/endpoints según los tags del Hub; Ollama no está mencionado.
- Latencia y throughput: el autor informa de medianas locales en UDQ8 de 112,9 ms al primer token y 466,9 ms para 30 tokens; no hay cifras de throughput agregado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-4B-CoT-Summary (este) | 4.022.468.096 | no disponible (ejemplo: 4096) | UDQ8: 72,80 % acción / 69,54 % macro F1 | Apache 2.0 | Hugging Face (autor 999Cirno999) |
| Qwen3-0.6B-CoT-Summary | no disponible (serie CoT-Summary) | no disponible | 69,13 % acción / 66,66 % macro F1 (fila parcialmente visible) | Apache 2.0 (según la serie) | Hugging Face (misma familia del autor) |
| Qwen3-4B-Base | ~4.000 millones | no disponible | no disponible en esta ficha | Apache 2.0 | Hugging Face (Qwen) |
| Qwen3-4B (instruct) | ~4.000 millones | no disponible | no disponible en esta ficha | Apache 2.0 | Hugging Face (Qwen) |

No hay comparativas publicadas frente a modelos de otras familias en la información disponible; la comparación relevante es interna a la serie CoT-Summary del mismo autor, en la que la versión de 4B supera a la de 0,6B en precisión de acción y macro F1.

## Limitaciones y advertencias

- No es un modelo de chat general: la model card indica explícitamente que no debe usarse para conversación libre, ejecución de herramientas ni para juzgar si una tarea está completa.
- Solo genera salida en chino siguiendo el protocolo; aunque la entrada puede ser en inglés, la interfaz de salida está pensada para hablantes de chino.
- Riesgo de alucinación relevante en el sentido de "adelantar conclusiones": el prompt insiste en no mostrar contenido que no aparezca en el fragmento, y el autor reporta 49 omisiones y 11 falsas alarmas en detección de pivotes sobre 58 pivotes de oro, lo que indica una sensibilidad baja en los cambios de fase.
- Depende fuertemente del prompt de sistema: sin la instrucción de sistema exacta, el formato de salida y la calidad decaen; se recomienda fijar la revisión del modelo al reproducir experimentos.
- La cuantización UDQ8 no está definida en la documentación recibida; conviene validar la calidad frente al BF16 si el caso de uso es sensible.
- La licencia Apache 2.0 permite uso comercial, pero las reglas del protocolo (suprimir contenido sensible, no mostrar marcado inesperado, respetar datos autorizados y legibles) son responsabilidad del integrador, no garantías técnicas del modelo.
- Los metadatos del Hub muestran 0 descargas y 0 likes en la fecha consultada; el modelo es muy reciente y no tiene validación comunitaria.
- Idioma y contexto no documentados para el tokenizador más allá de zh/en; no se garantiza un rendimiento uniforme en otros idiomas.

## Enlaces

- Hugging Face: https://huggingface.co/999Cirno999/Qwen3-4B-CoT-Summary
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Base
- GGUF UDQ8: https://huggingface.co/999Cirno999/Qwen3-4B-CoT-Summary/resolve/main/Qwen3-4B-cot-summary-UDQ8.gguf
- GGUF BF16: https://huggingface.co/999Cirno999/Qwen3-4B-CoT-Summary/resolve/main/Qwen3-4B-cot-summary-bf16.gguf
- Safetensors BF16: https://huggingface.co/999Cirno999/Qwen3-4B-CoT-Summary/resolve/main/model.safetensors
- Modelo hermano de la serie: https://huggingface.co/999Cirno999/Qwen3-0.6B-CoT-Summary
