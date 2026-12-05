# colesmcintosh/Qwen4-35B-A3B-Decision

## Resumen

Qwen4-35B-A3B-Decision es un ajuste fino de tipo LoRA sobre el modelo base Qwen/Qwen4-35B-A3B, un transformer MoE con 35.000 millones de parámetros totales y 3.000 millones activos por token, publicado por el usuario colesmcintosh bajo licencia Apache 2.0. Su particularidad es que no se emplea para generación autoregresiva de texto, sino como "decision model": en un único forward pass emite distribuciones de probabilidad calibradas para tres primitivas nativas de Hugging Face (`noul`, `choice` y `score`), consumibles mediante `pipeline("decision", ...)` y `transformers serve`.

El modelo aborda el problema de convertir un LLM generativo en un clasificador de decisiones fiable y de baja latencia. Frente a la decodificación autoregresiva tradicional, elimina el coste por token generado y devuelve directamente probabilidades calibradas, lo que resulta relevante para sistemas de enrutamiento, verificación de rúbricas, selección entre opciones y evaluación automática. El autor reporta una latencia p50 de aproximadamente 128,5 ms en GPU con una mediana de 1.274 tokens de prompt, y una mejora de +23,42 puntos en el compuesto de cinco benchmarks del Artificial Analysis Decision Index v2.1 respecto al modelo base en zero-shot.

La relevancia actual radica en que propone un formato nativo de decisión integrado en el ecosistema `transformers`, con calibración verificada (ECE de 0,0104 en EvalSafe-O*NET y 0,0132 en When2Call) y una metodología de entrenamiento en tres etapas con mezcla de pesos en espacio de parámetros. El repositorio ocupa 1,8 GB, coherente con un adaptador LoRA fusionado más los artefactos de configuración.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido con atención DeltaNet/GQA y Per-Layer Embeddings (modelo base Qwen4-35B-A3B); ajuste fino LoRA fusionado |
| Parametros totales | 35.000 millones (modelo base) |
| Parametros activos | 3.000 millones por token (MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (entrenamiento y fusión en BF16; sin variantes GGUF/AWQ documentadas) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen4-35B-A3B, un transformer de mezcla de expertos con 35.000 millones de parámetros totales y 3.000 millones activos, que combina atención híbrida DeltaNet/GQA con Per-Layer Embeddings. Sobre esa base se aplica un ajuste fino LoRA que cubre proyecciones de atención, DeltaNet y MLP/router, entrenado directamente en BF16 sin `torch.amp.autocast` para preservar la precisión del estado recurrente de DeltaNet en FP32. El batching es dinámico, agrupado por longitud y con presupuesto de tokens (`max_micro_tokens=4096`).

El entrenamiento se organiza en tres etapas progresivas. La etapa 1 (22.465 ejemplos, `lr=8e-5`) construye una base multi-primitiva con datos de typed-decisions, tasksource, el split de entrenamiento de When2Call, verificación de rúbricas y pares de simetría. La etapa 2 (19.597 ejemplos, `lr=3.5e-5`) añade auditoría multi-span de fechas y rúbricas, pares mínimos con evidencia negada, distractores reales de When2Call y autocalibración epistémica con SuperGPQA y MMLU-Pro. La etapa 3 (16.170 ejemplos, `lr=2.0e-5 -> 1.6e-5`) incorpora aritmética implícita de tenencia con `Present=2026`, sumas de bandas con triples de frontera sesgados, rúbricas descriptivas de tasksource, rebalanceo de tool calling (42% `tool_call`) y simetría multivista con peso 3,5 sobre 5.079 vistas emparejadas.

La fusión final es un "soup" exacto en espacio de pesos sin términos cruzados: `W_final = W_base + 0.20*ΔW_v1 + 0.30*ΔW_v2 + 0.50*ΔW_v3`, escalando los tensores `lora_B` de cada etapa antes de `merge_and_unload()` para evitar los productos `B_i A_j` propios de los adaptadores lineales. Posteriormente se calibran temperaturas por primitiva sobre datos OOD de dominio no visto (`cal_v2.jsonl`, `min_temp=1.0`, `cal_DS = 84.386`). El formato nativo de decisión (`decision.json`) usa la plantilla de chat de Qwen4 con `enable_thinking=False` y tokens de etiqueta exactos: `Yes`/`No` para `noul`, `A`–`Z`/`a`–`z` para `choice` y `A`–`Z` para `score`.

## Capacidades

- Emisión de decisiones en un único forward pass, sin decodificación autoregresiva, con distribuciones de probabilidad calibradas.
- Tres primitivas nativas: `noul` (sí/no), `choice` (selección entre opciones etiquetadas) y `score` (puntuación sobre escala de etiquetas).
- Calibración verificada con ECE de 0,0104 en EvalSafe-O*NET y 0,0132 en When2Call.
- Verificación de rúbricas y auditoría multi-span de fechas.
- Manejo de evidencia negada mediante pares mínimos entrenados.
- Aritmética implícita de tenencia temporal con referencia `Present=2026`.
- Tool calling rebalanceado (42% de ejemplos `tool_call` en la etapa 3).
- Invariancia ante permutación de opciones y negación binaria (simetría multivista).
- Integración nativa con `transformers` mediante `pipeline("decision", ...)` y `transformers serve`, con verificación bit-exacta (`unpadded_diff = 0.000000`) entre pipeline y logits directos.
- Compatibilidad con endpoints (`endpoints_compatible` en los tags).

## Casos de uso

- Enrutamiento de consultas en sistemas de atención al cliente: el modelo puede decidir en un solo paso si una consulta debe escalarse a un agente humano (`noul`) o asignarse a una categoría concreta (`choice`), con latencias de ~128 ms que permiten integrarlo en el camino crítico de un chatbot sin añadir decodificación generativa.
- Verificación automática de rúbricas en evaluación de respuestas: dado un documento y un criterio, el modelo emite `noul` calibrado; su ECE de 1,04% en EvalSafe-O*NET lo hace adecuado para pipelines de scoring donde la probabilidad debe ser interpretable y umbralizable.
- Selección entre opciones en sistemas RAG: para elegir el fragmento o la respuesta correcta entre candidatos, la primitiva `choice` con invariancia ante permutación (90,83% de invariancia top-choice en AA-Symmetry) reduce el sesgo posicional típico de los LLM generativos.
- Decisión de invocación de herramientas (tool routing): con el rebalanceo de `tool_call` al 42% y un rendimiento de 93,71 en When2Call, el modelo sirve para decidir si una petición requiere llamar a una API externa antes de ejecutar el pipeline.
- Moderación y clasificación de contenido con umbrales calibrados: la primitiva `score` permite puntuar contenido sobre escalas discretas con probabilidades calibradas, útil para políticas que exigen umbrales auditables.
- Evaluación automática de calidad de documentos largos: el modelo soporta prompts de hasta ~1.274 tokens medianos con extracción al 98,73% en AA-Paperclip, adecuado para auditar informes, contratos o papers contra criterios predefinidos.
- Detección de contradicciones y evidencia negada: los pares mínimos de la etapa 2 permiten usar el modelo para verificar si un documento afirma o niega un hecho concreto, escenario común en compliance y revisión documental.

## Benchmarks y rendimiento

Resultados reportados por el autor en el Artificial Analysis Decision Index v2.1 (suite completa de 13.163 decisiones). La columna "Index Brier" se renormaliza sobre el 70% del peso con scoring de precisión; el compuesto de 5 evaluaciones renormaliza el 85% restante (AA-Omniscience, 15%, omitido).

| Modelo | Tipo | AA-Paperclip (30%) | EvalSafe-O*NET (15%) | When2Call (15%) | HLE-MC (10%) | AA-Symmetry (15%) | Compuesto 5-eval | Index Brier ↓ | Latencia p50 |
|---|---|---|---|---|---|---|---|---|---|
| Claude Haiku 5.5 (Max) | LLM frontier | 82,7 | 90,6 | 84,3 | 54,9 | 68,5 | ~76,9 | 0,205 | 32.300 ms |
| liquid/d1.3-ultra | Decisión | 77,2 | 89,7 | 97,0 | 48,3 | 86,2 | ~78,2 | 0,148 | 191 ms |
| baseten/bison-1 | Decisión (31B) | 73,3 | 93,5 | 98,4 | 50,8 | 89,2 | ~78,7 | 0,141 | 154 ms |
| **Qwen4-35B-A3B-Decision (soup 3 etapas, suite completa)** | Decisión nativa HF | **64,06** | **87,44** | **93,71** | **49,88** | **86,42** | **73,12** | **0,1525** | **128,5 ms** |
| Qwen4-35B-A3B etapa 3 (`v3_cal`, slice rápida) | Decisión nativa HF | 68,98 | 84,94 | 95,20 | 50,05 | 87,64 | 74,83 | 0,1482 | 109,4 ms |
| Qwen4-35B-A3B etapa 2 (`v2_cal`, slice rápida) | Decisión nativa HF | 68,02 | 85,46 | 94,90 | 50,17 | 85,42 | 74,18 | 0,1343 | 117,6 ms |
| Qwen4-35B-A3B etapa 1 (`v1_RAW`, slice rápida) | Decisión nativa HF | 48,40 | 86,33 | 93,54 | 47,70 | 86,47 | 67,00 | 0,1880 | 116,1 ms |
| Base Qwen/Qwen4-35B-A3B zero-shot | MoE base | 38,76 | 80,06 | 69,12 | 34,15 | 43,80 | 49,70 | 0,3663 | 110,5 ms |

Métricas de calibración destacadas por el autor: EvalSafe-O*NET con Brier 0,1001 y ECE 0,0104; When2Call con Brier 0,0538, precisión 92,8% y ECE 0,0132; AA-Paperclip con 95,91% de precisión por respuesta (98,73% de extracción, 98,0% de knockout) y 50,0% de tasa estricta de 15/15 aciertos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El modelo base tiene 35.000 millones de parámetros totales; en BF16 requeriría del orden de 70 GB solo para pesos, aunque el repositorio de 1,8 GB corresponde al adaptador fusionado y no al modelo completo.
- GPU recomendadas: el autor reporta latencias en GPU sin especificar modelo; por tamaño del base, se requerirían GPUs de clase A100 80 GB o H100 para BF16 sin cuantizar.
- Cabe en GPU de consumo: no disponible; no se documentan variantes cuantizadas que permitan ejecución en RTX 4090 u otras consumer.
- Opciones de despliegue: `transformers` con `pipeline("decision", ...)` y `transformers serve`; compatible con endpoints. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: p50 de ~128,5 ms en la suite completa (1.274 tokens medianos de prompt) y entre 109,4 y 117,6 ms en la slice rápida. Throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Compuesto 5-eval | Index Brier | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-Decision | 35B totales / 3B activos | no disponible | 73,12 | 0,1525 | Apache 2.0 | Hugging Face |
| liquid/d1.3-ultra | no disponible | no disponible | ~78,2 | 0,148 | no disponible | Hugging Face / AA |
| baseten/bison-1 | 31B | no disponible | ~78,7 | 0,141 | no disponible | Hugging Face / AA |
| Claude Haiku 5.5 (Max) | no disponible | no disponible | ~76,9 | 0,205 | propietaria | API |

El modelo se sitúa por debajo de los dos líderes del índice de decisión en compuesto global, pero supera a liquid/d1.3-ultra en HLE-MultiChoice (49,88 frente a 48,3) y en AA-Symmetry (86,42 frente a 86,2), y ofrece la latencia más baja de la comparativa (128,5 ms frente a 154-191 ms de los modelos de decisión y 32.300 ms de Claude Haiku 5.5). Su ventaja diferencial es la licencia Apache 2.0 y la integración nativa en `transformers`.

## Limitaciones y advertencias

- El modelo es un clasificador de decisiones, no un generador de texto: no debe emplearse para tareas generativas, resumen o diálogo abierto.
- Los benchmarks son autoinformados por el autor y no se han verificado de forma independiente; la omisión de AA-Omniscience (15% del índice completo) impide comparar directamente con las cifras oficiales de Artificial Analysis.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que limita la evidencia de uso en producción y la validación comunitaria.
- No se documentan idiomas soportados; el comportamiento multilingüe es desconocido y podría degradarse fuera del inglés.
- No se dispone de información sobre sesgos conocidos, tasas de alucinación específicas ni robustez ante dominios adversariales.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen4-35B-A3B debe verificarse por separado para confirmar compatibilidad de licencias en despliegues derivados.
- El formato de decisión depende de la plantilla de chat nativa de Qwen4 y de tokens de etiqueta exactos; cualquier modificación del tokenizador o de la plantilla puede invalidar la calibración.
- No hay variantes cuantizadas publicadas, lo que dificulta el despliegue en hardware de consumo.
- La fecha de creación del repositorio (diciembre de 2026) y la referencia a modelos como Claude Haiku 5.5 o Qwen4 no pueden contrastarse con información pública disponible en el momento de redactar esta ficha.

## Enlaces

- Hugging Face: https://huggingface.co/colesmcintosh/Qwen4-35B-A3B-Decision
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Artificial Analysis Decision Index: no disponible en la información proporcionada
- Paper, blog o repositorio adicional: no disponible en la información proporcionada
