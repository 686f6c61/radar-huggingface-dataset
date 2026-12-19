# eppingt/Valrico-2B-v1

## Resumen

Valrico-2B-v1 es un modelo de decisión calibrado desarrollado por Timothy Epping (usuario `eppingt`) a partir de `google/gemma-4-E2B-it`. Su propósito es realizar puntuación calibrada de opciones en una sola pasada, pensado para flujos de decisión estructurada con alta concurrencia: en lugar de generar texto libre, el modelo evalúa un conjunto de etiquetas de opción (hasta 62 etiquetas de un solo token) y devuelve probabilidades normalizadas mediante softmax sobre los logits de esas etiquetas.

El modelo conserva los pesos multimodales de visión, audio, embeddings/PLE y el `lm_head` atado del checkpoint base sin modificar, de modo que hereda las capacidades any-to-any de Gemma-4-E2B-it. Está entrenado específicamente para enrutamiento de herramientas, clasificación de intenciones, decisiones de política y otras tareas donde se requiere una salida discreta con confianza cuantificable. La versión v1 ha sido superada por `eppingt/Valrico-2B-v2`, que según el autor mejora la calibración de probabilidades, la predicción selectiva y la abstención.

Es relevante ahora porque propone un patrón distinto al habitual de los LLM generativos: usar el modelo como clasificador calibrado de bajo coste, con latencias de decenas de milisegundos por proceso, en lugar de como generador de texto. Su licencia Apache 2.0 facilita el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal derivado de Gemma-4-E2B-it (MoE con pesos de visión, audio y embeddings/PLE sin modificar) |
| Parametros totales | 5.104.297.539 (5,10 B) |
| Parametros activos | ~2,3 B efectivos en texto (según model card) |
| Longitud de contexto | 16.384 tokens |
| Tipos de cuantizacion | GGUF `IQ4_XS`–`Q8_0` (imatrix-calibrada) y `F16` para el proyector multimodal (`mmproj`); pesos originales en `bfloat16` |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); GGUF vía `eppingt/Valrico-2B-v1-GGUF` |

## Arquitectura y entrenamiento

Valrico-2B-v1 se construye sobre `google/gemma-4-E2B-it`, un modelo multimodal any-to-any de arquitectura MoE con aproximadamente 5,10 B de parámetros totales y unos 2,3 B activos en la rama de texto. El ajuste se centra en la cabeza de decisión: el modelo se entrena para asignar probabilidad a un conjunto de etiquetas de opción de un solo token (hasta 62 etiquetas), de forma que la inferencia consiste en un único forward pass sin generación autoregresiva y en aplicar softmax sobre los logits de las etiquetas candidatas.

Las ramas de visión y audio, los embeddings/PLE y el `lm_head` atado permanecen sin cambios respecto al checkpoint base, por lo que el modelo conserva la interfaz multimodal de Gemma-4-E2B-it. No se detalla en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. El autor indica que el objetivo del ajuste es la calibración de probabilidades y la puntuación de opciones en una sola pasada, con evaluación sobre el suite público Decision Index 0.3 (140.178 ítems).

## Capacidades

- Puntuación calibrada de opciones discretas: devuelve probabilidades normalizadas sobre hasta 62 etiquetas de un solo token.
- Decisiones estructuradas de una sola pasada (single-pass), sin generación autoregresiva.
- Enrutamiento de herramientas e intención (tool use / function calling) evaluado en BFCL, CLINC150+OOS, BANKING77, When2Call y ToolRet.
- Recuperación y seguridad documental: FinEntity, PhishNChips, BPoMP, ContractNLI y RAGTruth.
- Capacidades multimodales heredadas del base: visión (image-text-to-text) y audio, con pipeline `any-to-any`.
- Razonamiento y conocimiento general evaluado en ARC-Easy, ARC-Challenge, HellaSwag y MMLU.
- Soporte de etiquetas think heredado del modelo base (no verificado en la información disponible).
- Multilingüe: no; el modelo declara únicamente inglés.

## Casos de uso

- Enrutamiento de herramientas en agentes: el modelo puntúa qué herramienta o acción corresponde a una consulta entre un conjunto cerrado de opciones, con probabilidades calibradas que permiten umbralizar y derivar a un humano cuando la confianza es baja.
- Clasificación de intenciones en atención al cliente: con CLINC150+OOS y BANKING77 evaluados, puede asignar una consulta a una intención conocida o marcarla como fuera de dominio (OOS) en una sola pasada.
- Decisiones de política y cumplimiento: evaluar reglas tipo "aprobar solo si importe <= 500 USD y hay aprobador asignado" devolviendo Aprobar / Denegar / Información insuficiente con probabilidad asociada.
- Verificación de contratos y cláusulas (ContractNLI): determinar si una cláusula implica o contradice una hipótesis, útil en pipelines de revisión documental.
- Detección de alucinaciones en RAG (RAGTruth): puntuar si una respuesta generada está respaldada por el contexto recuperado antes de mostrarla al usuario.
- Filtrado de phishing y seguridad (PhishNChips, BPoMP): clasificar correos o mensajes como maliciosos o benignos con umbral de confianza configurable.
- Extracción de entidades financieras (FinEntity): etiquetar fragmentos como entidades de tipo conocido dentro de un pipeline de extracción estructurada.
- Evaluación multimodal de baja latencia: al conservar visión y audio, puede usarse para decisiones sobre imágenes o audio (por ejemplo, moderación o clasificación de contenido) sin cargar un segundo modelo.

## Benchmarks y rendimiento

Evaluación sobre el suite público Decision Index 0.3 (140.178 ítems), según la model card:

| Metrica | Valor |
|---|---|
| Decision Index | 39,43 (Raw: 54,39; Breadth Skill: 37,18) |
| Area Skills (K / L / R / T / A) | 18,64 / 43,18 / 52,39 / 54,36 / 30,26 |
| Latencia single-process (1× RTX PRO 6000) | 23,6 ms mediana · 50,5 ms p80 · 66,7 ms media |
| BFCL | 90,44 |
| CLINC150+OOS | 85,89 |
| BANKING77 | 82,11 |
| When2Call | 73,85 |
| ToolRet | 57,36 |
| FinEntity | 83,70 |
| PhishNChips | 66,80 |
| BPoMP | 66,58 |
| ContractNLI | 49,90 |
| RAGTruth | 42,17 |
| ARC-Easy | 90,52 |
| HellaSwag | 75,21 |
| ARC-Challenge | 74,97 |
| New Yorker Caption | 53,36 |
| MMLU | 48,87 |

No se han publicado en la información disponible resultados comparativos frente a otros modelos en estos mismos benchmarks.

## Requisitos de hardware

- VRAM estimada en `bfloat16` con pesos completos (5,10 B): aproximadamente 10-11 GB, más overhead de activaciones y caché KV para 16.384 tokens.
- VRAM estimada en GGUF: `IQ4_XS` alrededor de 3-4 GB; `Q8_0` alrededor de 6 GB; el proyector multimodal `F16` añade un consumo adicional no cuantificado en la información disponible.
- GPU recomendadas: el autor reporta latencias con una RTX PRO 6000; para producción con alta concurrencia se recomiendan A100, H100 o RTX PRO 6000. En consumer, cabe en RTX 4090 (24 GB) en `bfloat16` y en GPUs de 8-12 GB con cuantización GGUF.
- Opciones de despliegue: `transformers` (`AutoModelForMultimodalLM`), `vLLM` (con `--dtype bfloat16 --max-model-len 16384 --enable-prefix-caching --logprobs-mode processed_logprobs --return-tokens-as-token-ids --max-logprobs 64`), `llama.cpp`, Ollama y LM Studio mediante los GGUF publicados.
- Latencia y throughput: 23,6 ms de mediana, 50,5 ms p80 y 66,7 ms de media por proceso único en una RTX PRO 6000. No se proporciona throughput agregado con batching.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Valrico-2B-v1 | 5,10 B totales / ~2,3 B activos | 16.384 | Decisión calibrada multimodal sobre Gemma-4-E2B-it | Apache 2.0 | Hugging Face (safetensors + GGUF) |
| Valrico-2B-v2 | No disponible | No disponible | Decisión calibrada con mejor calibración, predicción selectiva y abstención | No disponible en la información | Hugging Face (`eppingt/Valrico-2B-v2`) |
| google/gemma-4-E2B-it | 5,10 B totales / ~2,3 B activos | 16.384 | LLM multimodal any-to-any generativo | Sujeta a los términos de Gemma | Hugging Face |

No se dispone de datos de benchmarks comparativos entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- El modelo está entrenado y evaluado únicamente en inglés; el rendimiento en otros idiomas no está caracterizado.
- Está diseñado para decisión sobre etiquetas de un solo token (hasta 62); no es un generador de texto general y no debe usarse para respuestas abiertas.
- La calibración de probabilidades es el objetivo del ajuste, pero el autor recomienda la versión v2 por mejoras en calibración y abstención; v1 puede ser menos fiable en umbrales de confianza estrictos.
- Riesgo de alucinación reducido frente a un LLM generativo, pero persiste en tareas de recuperación (RAGTruth 42,17 y ContractNLI 49,90 indican margen de mejora).
- El modelo hereda los sesgos y limitaciones del checkpoint base `google/gemma-4-E2B-it`.
- Aunque la licencia declarada es Apache 2.0, el modelo deriva de Gemma-4-E2B-it; conviene revisar los términos del modelo base antes de uso comercial.
- El contexto máximo es de 16.384 tokens; entradas más largas deben truncarse o dividirse.
- No se documentan datos de entrenamiento, composición del dataset ni técnicas de alineación, lo que dificulta auditar el comportamiento del modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/eppingt/Valrico-2B-v1
- GGUF cuantizados: https://huggingface.co/eppingt/Valrico-2B-v1-GGUF
- Versión v2: https://huggingface.co/eppingt/Valrico-2B-v2
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
