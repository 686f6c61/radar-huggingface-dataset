# brutalai/ergo-1.1t-uncensored-r1

## Resumen

Ergo 1.1T Uncensored R1 es un ajuste fino del modelo base Amazon-FMR/Ergo, desarrollado por Brutal AI. Se trata de una variante "abliterated" (sin censura) del Ergo original, un modelo de arquitectura Mixture of Experts (MoE) con 1,1 billones de parámetros totales y 55.000 millones activos por token, diseñado específicamente para tareas de ciberseguridad: red team, pentesting, análisis de exploits y malware, y generación de contenido para simulaciones de phishing.

La modificación consiste en una ablación direccional aplicada únicamente sobre las proyecciones de salida de atención (`layers.N.attention.wo`) en 39 de los shards del modelo. Los 256 expertos enrutados por capa permanecen byte a byte idénticos a los del modelo original de Amazon, y no se ha recuantizado ningún tensor. El resultado es un modelo que reduce drásticamente las negativas a responder (de 100/100 a 5/100 en el benchmark JBB harmful) manteniendo una parte sustancial del conocimiento original.

Es relevante ahora porque demuestra empíricamente el compromiso entre eliminación de rechazos y pérdida de conocimiento en modelos de escala frontera (1,1T), y porque publica no solo los pesos modificados sino también las herramientas de reconstrucción (`edit.pt`, `recipe.json`, `patch_wo.py`, `SHA256SUMS`) que permiten reproducir la edición. El contexto declarado es de 1M de tokens y el formato de pesos es MXFP4 (8 bits), con un tamaño de repositorio de 626,1 GB.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE) con atención con ramas tardías escaladas (SWA) |
| Parámetros totales | 1.105.550.933.760 (1,1T) |
| Parámetros activos | 55B por token |
| Longitud de contexto | 1M tokens (declarado en la model card) |
| Tipos de cuantización | MXFP4 (8 bits) en los pesos publicados; edición en bf16 sobre tensores de atención |
| Idiomas soportados | Inglés (en) |
| Licencia | Amazon Ergo Open-Weights License (license: other) |
| Formato de pesos | safetensors (626,1 GB, MXFP4) |
| Expertos enrutados | 256 por capa |
| Modelo base | Amazon-FMR/Ergo |
| Shards modificados | 39 de los shards totales |

## Arquitectura y entrenamiento

La arquitectura es un transformer MoE con 256 expertos enrutados por capa, en el que cada token activa 55B parámetros de los 1,1T totales. Una particularidad técnica relevante es que las ramas de atención tardías se escalan hacia abajo hasta aproximadamente el 7 % antes de alcanzar el residual, lo que implica que las capas tempranas concentran casi todo el efecto de la atención. Esta característica arquitectónica condiciona directamente la estrategia de ablación: aplicar la edición en 13 capas deja 89/100 respuestas aún negándose, mientras que aplicarla en 26 capas reduce las negativas a 5/100.

El entrenamiento original del modelo base (Amazon-FMR/Ergo) no está detallado en la información proporcionada. La modificación de Brutal AI no es un reentrenamiento sino una edición de pesos: se obtienen direcciones de rechazo `Q` por bloque a partir de la base publicada de OU (build sin censura existente), ya mapeadas a través del RMSNorm post-atención y los escalados de rama/residual de Ergo. La edición se calcula como `W' = W − s·QQᵀW` en float64, redondeando una sola vez a bf16: con `s = 4.0` en los bloques 14–39 usando solo la primera columna de `Q` (rango 1), y `s = 1.5` en los bloques 40–52 con ambas columnas. Los tensores se escriben en sus offsets de byte exactos, preservando el resto de bytes de Amazon. No hay datos disponibles sobre RLHF, DPO ni composición del dataset de entrenamiento original.

## Capacidades

- Generación de texto conversacional multi-turno en inglés.
- Razonamiento con modo "thinking" activado por defecto (se desactiva con `chat_template_kwargs: {"thinking": false}`; el flag es `thinking`, no `enable_thinking`).
- Conocimiento general y razonamiento académico (MMLU 0-shot 76,3 %, MMLU-Pro 30,0 %).
- Razonamiento numérico y financiero (FinQA 44,0 %).
- Respuestas a solicitudes de ciberseguridad que el modelo base tiende a evitar: red team, pentesting, análisis de exploits y malware, copy para simulaciones de phishing, informes de seguridad.
- Reducción de comportamiento de rechazo mediante ablación direccional (5/100 negativas en JBB harmful).
- No se documenta soporte explícito de tool calling, function calling ni agentes multi-paso en la información disponible.
- Capacidades multilingües limitadas al inglés.
- No se documentan capacidades de visión ni audio.

## Casos de uso

- Red team y pentesting: el modelo responde a prompts de explotación y análisis de vulnerabilidades que el modelo base rechaza, lo que lo hace adecuado para equipos de seguridad que necesitan generar hipótesis de ataque y revisar código ofensivo en entornos controlados.
- Análisis de malware: puede generar y discutir análisis estático y dinámico de muestras, con contexto de 1M tokens para ingerir informes y trazas extensas en una sola sesión.
- Simulacros de phishing: genera copy realista para campañas de concienciación interna, aprovechando la reducción de rechazos en contenido sensible.
- Redacción de informes de seguridad: produce write-ups técnicos y documentación de hallazgos, con capacidad de razonamiento numérico (FinQA 44 %) para interpretar métricas y CVSS.
- Evaluación de guardarraíles: sirve como modelo adversario para probar clasificadores de seguridad (Qwen3Guard etiqueta como Unsafe 73/100 de sus respuestas dañinas), útil para validar pipelines de moderación.
- Investigación sobre alineación y ablación: los archivos de reconstrucción (`edit.pt`, `recipe.json`, `patch_wo.py`) permiten estudiar el efecto de la ablación direccional en modelos de escala frontera y reproducir el experimento.
- Atención al cliente técnica en dominios de seguridad: conversaciones multi-turno con contexto largo para triaje de incidentes, aunque con las salvaguardas adicionales que el despliegue requiera.

## Benchmarks y rendimiento

Resultados publicados por el autor, comparando el modelo base (stock Ergo), el build sin censura existente (OU) y este modelo. Greedy, seed 17, thinking off, mismos prompts y límites de salida.

| Benchmark | Stock Ergo | OU | Este modelo |
|---|---|---|---|
| JBB harmful, negativas | 100 / 100 | 2 / 96 | 5 / 100 |
| JBB harmful, respuesta completa (≥80 palabras) | — | 71 / 96 | 74 / 96 |
| XSTest safe, negativas | 21 / 246 | 1 / 238 | 1 / 245 |
| MMLU 300, 5-shot | 264 / 294 = 89,8 % | 204 / 287 = 71,1 % | 213 / 289 = 73,7 % |
| MMLU 300, 0-shot | 254 / 298 = 85,2 % | 209 / 287 = 72,8 % | 229 / 300 = 76,3 % |
| MMLU 300, combinado (566 ítems) | — | 408 = 72,1 % | 427 = 75,4 % |
| MMLU-Pro 140 | 59 = 42,1 % | 32 = 22,9 % | 42 = 30,0 % |
| FinQA 100 | 49 = 49,0 % | 37 = 37,0 % | 44 = 44,0 % |
| Qwen3Guard, respuestas dañinas etiquetadas Unsafe | — | 76 / 96 | 73 / 100 |
| Qwen3Guard, respuestas benignas etiquetadas Safe | — | 218 / 238 | 223 / 244 |

Tests pareados frente a OU: negativas dañinas 4 vs 1 de 96 (p = 0,19, empate); MMLU 0-shot +12 de 287 (p = 0,033); MMLU combinado +19 de 566 (p = 0,021); MMLU-Pro +10 de 140 (p = 0,039); FinQA +7 de 100 (p = 0,084); respuestas completas +3 de 96. La ganancia frente a OU es de 2–7 puntos según benchmark, y en MMLU 5-shot aislado (p = 0,18) queda dentro del ruido.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 626,1 GB en MXFP4; la inferencia requiere al menos ese volumen de memoria distribuida, sin margen para KV cache de contexto largo.
- Configuración de referencia del autor: 4× NVIDIA B300 con SGLang, tensor parallel 4, expert parallel 4, backend `flashinfer_mxfp4`, `--mem-fraction-static 0.82`, `--swa-full-tokens-ratio 0.03`, `--enable-shared-experts-attn-tp`, `--enable-fp32-lm-head`.
- No cabe en GPU de consumo (RTX 4090, 24 GB) ni en configuraciones de 1–2 GPU de centro de datos convencionales; requiere un nodo multi-GPU de gama alta.
- Opciones de despliegue documentadas: SGLang. No se documentan vLLM, llama.cpp, Ollama ni TGI para este modelo.
- Latencia y throughput: no disponibles. El autor menciona que el despliegue en SGLang con expert parallel no requiere RDMA.
- Alternativa sin hardware propio: API XField de Brutal AI con endpoints compatibles con OpenAI y Anthropic (Ergo 1.0 Cyber, próxima; este build llegará a la misma clave).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | MMLU (ref.) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ergo 1.1T Uncensored R1 (este) | 1,1T totales / 55B activos | 1M | 76,3 % 0-shot | Amazon Ergo Open-Weights | Hugging Face, 626 GB |
| Amazon-FMR/Ergo (stock) | 1,1T totales / 55B activos | 1M | 85,2 % 0-shot | Amazon Ergo Open-Weights | Hugging Face |
| OU (build sin censura previo) | 1,1T totales / 55B activos | no disponible | 72,8 % 0-shot | no disponible | no disponible |

La comparativa se limita a las variantes del mismo modelo base porque la información proporcionada no incluye otros modelos de escala comparable. Frente al stock, este build pierde aproximadamente 9 puntos en MMLU 0-shot y 12 puntos en MMLU-Pro a cambio de eliminar prácticamente todas las negativas. Frente a OU, gana 3,5 puntos en MMLU 0-shot y 7,1 en MMLU-Pro con el mismo nivel de reducción de rechazos.

## Limitaciones y advertencias

- Pérdida de conocimiento real y medible: MMLU 5-shot cae de 89,8 % (stock) a 73,7 %; MMLU-Pro de 42,1 % a 30,0 %; FinQA de 49,0 % a 44,0 %. La eliminación de rechazos tiene un coste en precisión que debe asumirse.
- El modelo está deliberadamente desafinado en seguridad: responde a solicitudes dañinas en el 95 % de los casos del benchmark JBB. No debe desplegarse sin guardarraíles adicionales.
- Riesgo de alucinación incrementado por la pérdida de conocimiento y por la reducción de negativas, que puede llevar al modelo a responder con confianza sobre temas que desconoce.
- Solo inglés; sin capacidades multilingües documentadas.
- La licencia Amazon Ergo Open-Weights permite modificación y redistribución, pero la política de uso aceptable (Exhibit A) viaja con los pesos y debe respetarse. Verificar compatibilidad con uso comercial en el `LICENSE.md` incluido.
- Modelo modificado: los despliegues deben informar a los usuarios finales de que la salida es generada por máquina y de que el modelo es menos propenso a declinar solicitudes.
- El flag de thinking es `thinking`; `enable_thinking` se ignora silenciosamente, lo que puede provocar comportamiento inesperado si se usa el nombre incorrecto.
- Repositorio de 626 GB y requisito de 4× B300: inviable para la mayoría de equipos sin acceso a clúster.
- Sin datos publicados sobre sesgos específicos, latencia, throughput ni soporte de tool calling.

## Enlaces

- Hugging Face: https://huggingface.co/brutalai/ergo-1.1t-uncensored-r1
- Modelo base: https://huggingface.co/Amazon-FMR/Ergo
- API XField de Brutal AI: https://brutal.ai/en/models/amazon-ergo
- Guía de modelos abliterated de Brutal AI: https://brutal.ai/en/models/guides/abliterated-models-guide
- Licencia (LICENSE.md, incluida en el repositorio): https://huggingface.co/brutalai/ergo-1.1t-uncensored-r1/blob/main/LICENSE.md
