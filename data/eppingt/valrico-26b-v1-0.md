# eppingt/Valrico-26B-v1.0

## Resumen

Valrico-26B-v1.0 es un modelo de decisión calibrado desarrollado por Timothy Epping (usuario `eppingt`) y derivado del checkpoint base `google/gemma-4-26B-A4B-it`. Se trata de un ajuste fino orientado a una tarea muy concreta: la puntuación calibrada de opciones en una sola pasada, con razonamiento selectivo opcional. El modelo conserva la arquitectura multimodal y el esquema Mixture-of-Experts del original, con 25.805.933.872 parámetros totales (aproximadamente 26B) y unos 4B activos por token.

El problema que aborda es el de los sistemas que necesitan tomar decisiones estructuradas (aprobar o denegar, clasificar intenciones, seleccionar herramientas) sin generar texto libre. Para ello, el modelo puntúa hasta 255 etiquetas de opción de un solo token y expone probabilidades calibradas directamente en la cabeza de salida, lo que permite integrarlo en pipelines deterministas con umbrales de confianza.

Es relevante ahora porque combina una ventana de contexto de 16.384 tokens con capacidades multimodales y de uso de herramientas, y porque se publica bajo licencia Apache 2.0 con cuantizaciones GGUF calibradas por imatrix. El modelo declara únicamente inglés como idioma soportado y su uso principal es la evaluación de opciones, no la generación abierta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con Mixture-of-Experts (MoE), derivado de Gemma 4 |
| Parámetros totales | 25.805.933.872 (aproximadamente 26B) |
| Parámetros activos | Aproximadamente 4B (esquema A4B del modelo base) |
| Longitud de contexto | 16.384 tokens |
| Tipos de cuantización | GGUF `IQ4_XS` a `Q8_0` (calibradas con imatrix); `F16` para el proyector multimodal (`mmproj`); bfloat16 para pesos completos |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); GGUF en el repositorio `eppingt/Valrico-26B-v1.0-GGUF` |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-26B-A4B-it`, un transformer multimodal con capas MoE que activa unos 4B parámetros por token sobre un total de aproximadamente 26B. El ajuste realizado por el autor modifica únicamente la cabeza de decisión y el comportamiento de puntuación: según la model card, los pesos de visión, los routers MoE, los embeddings de tokens y el `lm_head` atado permanecen sin modificar respecto al checkpoint base.

El entrenamiento se orienta a la puntuación calibrada de opciones en una sola pasada y al razonamiento selectivo, con hasta 255 etiquetas de opción de un solo token. La model card no detalla el volumen de tokens de ajuste, la composición del dataset ni si se emplearon técnicas de RLHF o DPO; esos datos no están disponibles. La innovación principal es el uso de logprobs procesados sobre los identificadores de las etiquetas de opción para obtener distribuciones de probabilidad calibradas, apoyándose en la etiqueta de canal de pensamiento del modelo base para el razonamiento selectivo.

## Capacidades

- Puntuación calibrada de opciones: devuelve probabilidades normalizadas sobre hasta 255 etiquetas de un solo token en una única pasada.
- Razonamiento selectivo: puede activar el canal de pensamiento del modelo base para decisiones que lo requieran.
- Uso de herramientas e intención: soporta tool calling y detección de intención, con resultados destacados en BFCL, CLINC150+OOS y API-Bank.
- Multimodal: conserva los pesos de visión del modelo base, por lo que acepta entradas de imagen y texto.
- Verificación y NLI: evaluación de afirmaciones, detección de contradicciones y comprobación de contratos.
- Razonamiento matemático y de código: GSM8K, CRUXEval y BBH entre las evaluaciones reportadas.
- Capacidades multilingües: limitadas al inglés según la model card.
- Salida estructurada: pensada para decisiones tipo aprobar/denegar/clasificar con umbrales de confianza.

## Casos de uso

- Aprobación automatizada de solicitudes: el modelo puntúa opciones como "Approve", "Deny" o "Insufficient info" con probabilidades calibradas, lo que permite fijar umbrales de confianza y derivar casos dudosos a revisión humana.
- Enrutamiento de intención en asistentes: con resultados de 90,39 en CLINC150+OOS, puede clasificar la intención del usuario entre un conjunto acotado de opciones antes de invocar el servicio correspondiente.
- Selección de herramientas en agentes: con 94,90 en BFCL y 85,56 en API-Bank, es adecuado para decidir qué función invocar en un pipeline de agentes con tool calling.
- Verificación de afirmaciones en RAG: con 52,83 en RAGTruth y 64,33 en ANLI, puede evaluar si una respuesta generada está respaldada por el contexto recuperado.
- Moderación y clasificación de contenido: la puntuación calibrada sobre etiquetas de un solo token permite construir clasificadores deterministas con umbrales explícitos.
- Extracción de decisiones en documentos: combinando la entrada multimodal y la ventana de 16.384 tokens, puede procesar documentos con imagen y texto para emitir una decisión estructurada.
- Validación de contratos y cumplimiento: con 66,38 en ContractNLI, puede asistir en la comprobación de cláusulas y condiciones frente a un conjunto de opciones predefinidas.

## Benchmarks y rendimiento

Evaluado sobre el suite público Decision Index 0.3 (140.178 ítems en 43 benchmarks):

| Métrica | Valor |
|---|---|
| Decision Index | 61,27 (Raw: 70,69; Breadth Skill: 60,87) |
| Area Skills (K / L / R / T / A) | 56,22 / 63,68 / 61,10 / 73,36 / 46,36 |
| Latencia en una pasada (1× RTX PRO 6000) | 76,9 ms mediana · 830,5 ms p80 · 906,3 ms media |

| Benchmark | Resultado |
|---|---|
| BFCL | 94,90 |
| CLINC150+OOS | 90,39 |
| API-Bank | 85,56 |
| BANKING77 | 79,61 |
| ToolRet | 60,53 |
| GSM8K | 97,24 |
| HellaSwag | 91,09 |
| CRUXEval | 84,41 |
| MMLU | 83,31 |
| BBH | 79,91 |
| MMLU-Pro | 76,30 |
| BPoMP | 91,99 |
| ContractNLI | 66,38 |
| ANLI | 64,33 |
| PhishNChips | 54,30 |
| RAGTruth | 52,83 |

No se han publicado comparaciones directas con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada: en bfloat16, los aproximadamente 25,8B parámetros requieren del orden de 52 GB de VRAM; las cuantizaciones GGUF reducen el requisito, con `IQ4_XS` en torno a 14-15 GB y `Q8_0` en torno a 27 GB (estimaciones orientativas según el tamaño del repositorio de 51,6 GB).
- GPU recomendadas: RTX PRO 6000 (usada en la medición de latencia reportada), A100 80 GB, H100 80 GB para pesos completos en bfloat16.
- GPU de consumo: las cuantizaciones `IQ4_XS` y `Q4` caben en GPUs de 16-24 GB como RTX 4080/4090; el proyector multimodal `F16` añade unos pocos GB adicionales.
- Despliegue: vLLM (con `--logprobs-mode processed_logprobs` y `--return-tokens-as-token-ids`), llama.cpp, LM Studio y Ollama mediante los GGUF publicados.
- Latencia: 76,9 ms de mediana por decisión en una RTX PRO 6000; 830,5 ms en p80 y 906,3 ms de media. El throughput no está disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| Valrico-26B-v1.0 | 26B totales / 4B activos | 16.384 | Apache 2.0 | Decisión calibrada multimodal |
| google/gemma-4-26B-A4B-it | 26B totales / 4B activos | no disponible | Gemma (uso condicionado) | Modelo base multimodal generalista |
| Alternativas de clasificación calibrada | no disponible | no disponible | no disponible | no disponible |

El modelo base es la referencia directa; no se dispone de comparaciones con otros modelos de decisión calibrada en la información proporcionada.

## Limitaciones y advertencias

- Idioma: solo declara soporte de inglés; el rendimiento en castellano u otros idiomas no está evaluado.
- Alucinación: aunque orientado a puntuación de opciones, el canal de razonamiento selectivo puede producir justificaciones incorrectas; conviene validar las decisiones con umbrales de confianza.
- Sesgos: no se documentan análisis de sesgo en la model card; hereda los del checkpoint base Gemma 4.
- Contexto limitado a 16.384 tokens, inferior al de otros modelos de la misma categoría.
- Uso comercial: la licencia Apache 2.0 se declara, pero al derivar de Gemma conviene revisar las condiciones del modelo base de Google.
- Latencia variable: la diferencia entre mediana (76,9 ms) y p80 (830,5 ms) indica colas largas que pueden afectar a sistemas con requisitos de tiempo real.
- Madurez: el modelo tiene 0 descargas y 0 likes en el momento de la consulta, sin validación independiente de la comunidad.
- Especialización: no está pensado para generación abierta de texto; su uso óptimo es la puntuación de opciones acotadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/eppingt/Valrico-26B-v1.0
- Cuantizaciones GGUF: https://huggingface.co/eppingt/Valrico-26B-v1.0-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
