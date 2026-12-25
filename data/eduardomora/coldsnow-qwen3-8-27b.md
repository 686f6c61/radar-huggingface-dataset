# EduardoMora/ColdSnow-Qwen3.8-27B

## Resumen

ColdSnow-Qwen3.8-27B es un ajuste fino (fine-tune) de Qwen/Qwen3.8-27B, publicado por el usuario EduardoMora bajo licencia Apache 2.0, orientado a la toma de decisiones probabilísticas tipadas. En lugar de generar texto libre, el modelo realiza una única pasada de prefill y lee directamente los logits en la posición final para emitir una distribución de probabilidad sobre un conjunto de opciones, con cero tokens generados (`output_tokens = 0`). El autor lo denomina modelo de decisión "System One", en contraposición a los modelos con razonamiento explícito o modo thinking.

El modelo está especializado en tres esquemas de decisión: `choice` (selección entre alternativas), `noul` (decisión binaria) y `score` (puntuación ordinal). Incluye una calibración post-hoc por tipo de decisión mediante un fichero `calibration.json`, de modo que las probabilidades emitidas sean fiables y no solo correctas. El pipeline declarado en el Hub es `text-classification`, aunque su interfaz real es la lectura de logits en un único forward pass.

Su relevancia radica en la combinación de precisión calibrada (baja tasa de error de calibración, ECE de 0,014 a 0,027 en validación) y coste de inferencia mínimo: al no generar tokens, la latencia se reduce a un prefill y el throughput es muy superior al de modelos que razonan paso a paso. El autor declara además que no se usaron ítems de JevBench (públicos ni sellados) durante el ajuste ni la calibración.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5 text, según tag `qwen3_5_text`); no se detalla si es denso o MoE en la información disponible |
| Parámetros totales | 26.895.998.464 (~26,9 mil millones) |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (el modelo se publica en BF16; no se listan cuantizaciones oficiales) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Pipeline declarado | text-classification |
| Tamaño del repositorio | 53,8 GB |
| Modelo base | Qwen/Qwen3.8-27B (finetune) |

## Arquitectura y entrenamiento

ColdSnow-Qwen3.8-27B es un ajuste fino fusionado en BF16 sobre Qwen/Qwen3.8-27B, con arquitectura transformer de tipo texto (el tag del Hub indica `qwen3_5_text`). El autor no documenta en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF, DPO o supervisión directa. Tampoco se detalla el tamaño o la naturaleza del conjunto de ajuste.

La innovación técnica principal no está en la arquitectura, sino en la interfaz de inferencia: el modelo ejecuta un único forward pass de prefill con el modo thinking desactivado (`enable_thinking=False`), añade el prefijo final `"Answer:\n"` y lee los logits en la última posición (`logits_to_keep=1`) para construir la distribución sobre las opciones candidatas, sin generar ningún token. Sobre esas probabilidades se aplica una calibración post-hoc por tipo de decisión (temperatura específica por esquema) almacenada en `calibration.json`, lo que corrige el sesgo de confianza del modelo base. El autor declara explícitamente que no se utilizaron ítems de JevBench, ni públicos ni sellados, durante el ajuste ni la calibración.

## Capacidades

- Decisión probabilística tipada en tres esquemas: `choice` (elección entre candidatos), `noul` (decisión binaria) y `score` (puntuación ordinal).
- Salida calibrada: distribuciones de probabilidad con error de calibración bajo (ECE de 0,014 a 0,027 en el conjunto de validación).
- Inferencia en un único forward pass sin generación de tokens (`output_tokens = 0`), lo que elimina la latencia de decodificación.
- Lectura directa de logits con top-64 logprobs soportada en el servidor vLLM recomendado.
- Interfaz compatible con JevBench/TypeSafe mediante un shim HTTP (`/v1/systemone`) y un adaptador en proceso (`Qwen38JevAdapter`).
- No se documentan capacidades de generación de texto libre, código, matemáticas, visión, audio, tool calling ni agentes multi-paso; el modelo está orientado exclusivamente a la tarea de decisión.

## Casos de uso

- Enrutamiento de consultas en un sistema multi-agente: el modelo evalúa en una sola pasada qué agente o herramienta debe atender una petición (`choice`), con probabilidades calibradas que permiten fijar umbrales de derivación a revisión humana cuando la confianza es baja.
- Clasificación binaria de contenido en pipelines de moderación: el esquema `noul` ofrece una decisión binaria con ECE de 0,0141 en validación, adecuada para filtrar lotes grandes con latencia mínima al no generar tokens.
- Puntuación ordinal de calidad (por ejemplo, relevancia de resultados de búsqueda o calidad de respuestas): el esquema `score` devuelve una distribución sobre niveles ordinales con RPS de 0,0844 en el slice de benchmark, útil para reordenar candidatos.
- Triaje de tickets de soporte: el modelo asigna cada ticket a una categoría o prioridad en un único prefill, integrándose en un shim HTTP compatible con la API de JevBench y evitando el coste de un LLM generativo.
- Evaluación automática de respuestas de otros modelos: dado un par pregunta-respuesta y una rúbrica, el modelo emite una puntuación calibrada que puede agregarse en pipelines de evaluación continua sin generar texto explicativo.
- Control de calidad en producción con presupuesto de latencia estricto: al requerir solo un prefill y soportar prefix caching en vLLM, el modelo puede servir decisiones síncronas dentro de flujos de petición-respuesta donde un modelo generativo excedería el SLA.
- Detección de abstención o "no sé": el esquema `noul` y la masa de vocabulario de candidatos (superior a 0,99 en validación) permiten distinguir decisiones firmes de casos ambiguos que conviene escalar.

## Benchmarks y rendimiento

El autor publica resultados en un slice de benchmark retenido de 450 ítems (temperatura T=1,0 sin calibrar) comparando el modelo base con el ajuste fino:

| Esquema | Precisión (base → ajustado) | Error de calibración (base → ajustado) | Tasa de cambio (base → ajustado) | Masa mínima de vocabulario de candidatos |
|---|---:|---:|---:|---:|
| CHOICE | 80,0 % → 83,3 % (+3,3 pts) | Brier 0,2818 → 0,2482 (−11,9 %) | 18,7 % → 8,0 % (−10,7 pts) | 0,495 → 0,998 |
| NOUL | 58,0 % → 78,0 % (+20,0 pts) | Brier 0,5897 → 0,3623 (−38,6 %) | 8,7 % → 3,3 % (−5,3 pts) | 0,777 → 0,995 |
| SCORE | 46,7 % → 62,7 % (+16,0 pts) | RPS 0,1145 → 0,0844 (−26,3 %) | 32,7 % → 10,7 % (−22,0 pts) | 0,699 → 0,999 |

Resumen de calibración en un conjunto de validación disjunto de 1.199 ítems retenidos:

| Esquema | Precisión | ECE (10 bins) | Masa de vocabulario de candidatos (media / mínima) |
|---|---:|---:|---:|
| CHOICE | 87,5 % | 0,0240 | 0,9997 / 0,9919 |
| NOUL (binario) | 92,0 % | 0,0141 (sin calibrar) | 0,9994 / 0,9969 |
| SCORE | 64,8 % | 0,0271 | 0,9996 / 0,9967 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 54 GB solo para pesos (26,9 mil millones de parámetros a 2 bytes), más overhead de KV cache y activaciones; el repositorio ocupa 53,8 GB en disco.
- GPU recomendadas: una GPU con 80 GB (A100 80GB, H100 80GB) permite cargar el modelo en BF16 con margen para contexto y prefix caching. En GPUs de 48 GB no cabe en BF16 sin cuantización.
- GPU de consumo: no cabe en GPUs de consumo en BF16; requeriría cuantización a 8 o 4 bits (no se ofrecen versiones cuantizadas oficiales en la información disponible), lo que podría situarlo en el rango de 24 GB (RTX 3090/4090) con cuantización de 8 bits, aunque no está verificado por el autor.
- Despliegue: el autor documenta vLLM con `--dtype bfloat16 --enable-prefix-caching --max-logprobs 64`, más un shim HTTP (`shim.py`) que aplica `calibration.json` y expone `/v1/systemone`. También hay un adaptador en proceso (`jevbench_adapter.py`, clase `Qwen38JevAdapter`) con `logits_to_keep=1`. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no se publican cifras concretas; al no generar tokens, la latencia equivale a un único prefill y el throughput es sustancialmente mayor que el de un modelo generativo del mismo tamaño.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la información proporcionada. La única referencia directa es el modelo base:

| Modelo | Parámetros | Contexto | Precisión CHOICE (slice 450) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| ColdSnow-Qwen3.8-27B | ~26,9 B | No disponible | 83,3 % | Apache 2.0 | Hugging Face (0 descargas, 0 likes) |
| Qwen/Qwen3.8-27B (base) | No disponible | No disponible | 80,0 % | No disponible | Hugging Face |
| Otros modelos de decisión calibrada | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El modelo no está diseñado para generar texto: cualquier uso como LLM conversacional o de código queda fuera de su interfaz documentada.
- La precisión en el esquema `score` es la más baja (64,8 % en validación, 62,7 % en el slice de benchmark), por lo que las decisiones de puntuación ordinal son menos fiables que `choice` o `noul`.
- Los benchmarks publicados provienen de un slice pequeño (450 ítems) y de un conjunto de validación propio del autor; no hay evaluación independiente ni comparación con modelos de terceros.
- El modelo tiene 0 descargas y 0 likes en el Hub y fue creado en diciembre de 2026, sin historial de uso en producción; conviene tratarlo como experimental.
- No se documentan sesgos conocidos, idiomas soportados ni longitud de contexto; la ausencia de esta información impide evaluar riesgos de sesgo lingüístico o de truncamiento.
- La calibración depende de aplicar correctamente `calibration.json` por esquema; usar el modelo sin el shim o el adaptador produce probabilidades sin calibrar (T=1,0), con el consiguiente aumento del error de calibración.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.8-27B tiene su propia licencia y condiciones que deben verificarse antes de desplegar; no se detallan en la información disponible.
- El autor declara ausencia de contaminación con JevBench, pero no se aporta metodología de verificación independiente.

## Enlaces

- Hugging Face: https://huggingface.co/EduardoMora/ColdSnow-Qwen3.8-27B
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- No se han encontrado en la información disponible enlaces adicionales a papers, blogs, repositorios o demos.
