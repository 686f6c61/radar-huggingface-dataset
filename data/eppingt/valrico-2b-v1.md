# eppingt/Valrico-2B-v1

## Resumen

Valrico-2B-v1 es un modelo de decisión calibrado desarrollado por Timothy Epping (usuario `eppingt`) a partir del checkpoint `google/gemma-4-E2B-it`. Su propósito no es la generación libre de texto, sino la puntuación calibrada de opciones en una sola pasada: dado un contexto y un conjunto de hasta 62 etiquetas de opción de un solo token, el modelo devuelve probabilidades normalizadas sobre esas opciones. Está pensado para decisiones estructuradas de alta throughput en producción, como enrutamiento de intenciones, aprobación/denegación de operaciones o clasificación de documentos.

El modelo conserva la arquitectura multimodal del base (visión, audio y embeddings/PLE sin modificar), con 5.104.297.539 parámetros totales en safetensors y una ventana de contexto de 16.384 tokens. La model card indica aproximadamente 2.300 millones de parámetros efectivos activos en texto, lo que sugiere una arquitectura con componentes de mezcla de expertos o condicionales, aunque no se detalla su estructura interna.

Es relevante ahora porque ofrece una licencia Apache-2.0 sobre un derivado de Gemma, publica cuantizaciones GGUF calibradas con imatrix (IQ4_XS a Q8_0) y un proyector multimodal F16, y reporta latencias de decenas de milisegundos en una RTX PRO 6000, lo que lo sitúa como candidato para capas de decisión de baja latencia en pipelines agénticos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal derivado de Gemma 4 (visión, audio y texto); estructura interna de expertos no detallada |
| Parámetros totales | 5.104.297.539 |
| Parámetros activos | ~2.300 millones efectivos en texto (según model card) |
| Longitud de contexto | 16.384 tokens |
| Tipos de cuantización | GGUF IQ4_XS a Q8_0 (calibradas con imatrix); bfloat16 en safetensors; proyector multimodal F16 (mmproj) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); GGUF en el repo `eppingt/Valrico-2B-v1-GGUF` |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-E2B-it` y mantiene intactos los pesos de visión, audio, embeddings/PLE y el `lm_head` atado. El ajuste se centra en la capacidad de puntuar opciones de un solo token: la model card menciona 62 etiquetas de opción de un solo token y un entrenamiento orientado a "single-pass calibrated option scoring", es decir, obtener distribuciones de probabilidad bien calibradas sobre un conjunto cerrado de decisiones en una única pasada hacia delante, sin decodificación autoregresiva completa.

No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. Tampoco se detalla la innovación arquitectónica concreta que permite los ~2.300 millones de parámetros efectivos; la model card solo alude a esa cifra sin describir el mecanismo. El resultado es un modelo especializado en clasificación y decisión estructurada más que en generación abierta.

## Capacidades

- Puntuación calibrada de opciones: devuelve probabilidades softmax sobre hasta 62 etiquetas de un solo token en una sola pasada.
- Toma de decisiones estructuradas: aprobación/denegación, selección de categoría, enrutamiento.
- Tool calling e intención: evaluado en BFCL (90,44), CLINC150+OOS (85,89) y BANKING77 (82,11).
- Decisión de invocación de herramientas: métrica When2Call de 73,85 y ToolRet de 57,36.
- Capacidades multimodales heredadas del base: visión y audio (pesos sin modificar), con proyector mmproj en F16.
- Recuperación y seguridad: FinEntity (83,70), PhishNChips (66,80), BPoMP (66,58).
- Razonamiento general heredado: ARC-Easy (90,52), HellaSwag (75,21), ARC-Challenge (74,97).
- Idiomas: únicamente inglés declarado.
- No se documenta un modo de razonamiento extendido ni etiquetas think en la información disponible.

## Casos de uso

- Enrutamiento de intenciones en asistentes conversacionales: clasificar cada turno del usuario en una de decenas de intenciones predefinidas usando la puntuación calibrada sobre etiquetas de un token, con latencias de decenas de milisegundos.
- Aprobación automática de operaciones financieras: evaluar un registro (importe, aprobador asignado) contra reglas y devolver Aprobar/Denegar/Información insuficiente con probabilidad asociada, como muestra el ejemplo de la model card.
- Moderación y clasificación de seguridad: usar las métricas de PhishNChips y BPoMP para filtrar contenido sospechoso en pipelines de ingesta.
- Extracción y validación documental con visión: al conservar los pesos visuales, puede clasificar imágenes o documentos escaneados en categorías cerradas.
- Decisión de invocación de herramientas en agentes: determinar si un paso requiere llamar a una herramienta y cuál, apoyándose en When2Call y ToolRet.
- Clasificación de tickets de soporte: mapear consultas a categorías de producto o cola de atención mediante opciones de un token.
- Verificación de respuestas en RAG: usar RAGTruth (42,17) como señal complementaria de fidelidad, con cautela por el valor moderado.

## Benchmarks y rendimiento

Evaluado sobre el suite público Decision Index 0.3 (140.178 ítems):

| Métrica | Valor |
|---|---|
| Decision Index | 39,43 (Raw 54,39; Breadth Skill 37,18) |
| Area Skills K / L / R / T / A | 18,64 / 43,18 / 52,39 / 54,36 / 30,26 |
| Latencia mediana (1× RTX PRO 6000) | 23,6 ms |
| Latencia p80 | 50,5 ms |
| Latencia media | 66,7 ms |

| Benchmark | Resultado |
|---|---|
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

No se han publicado comparaciones directas con modelos de la misma categoría en la información disponible.

## Requisitos de hardware

- VRAM estimada en bfloat16: en torno a 10-11 GB para los 5,10 mil millones de parámetros (el repo pesa 10,2 GB).
- Cuantizaciones GGUF IQ4_XS a Q8_0: el rango IQ4_XS reduce la huella a aproximadamente 3-4 GB, mientras que Q8_0 se acerca a los 5,5 GB.
- GPU recomendadas: RTX PRO 6000 (referencia de latencia reportada), A100, H100 para producción; RTX 4090 y GPUs consumer de 12-16 GB o más para bfloat16.
- Cabe en GPU consumer: sí, con cuantización en GPUs de 8 GB o más; en bfloat16 requiere al menos 12 GB.
- Despliegue: transformers (`AutoModelForMultimodalLM`), vLLM (comando documentado con `--max-model-len 16384`, prefix caching y logprobs), llama.cpp, LM Studio y Ollama mediante los GGUF del repo compañero.
- Latencia: 23,6 ms mediana y 66,7 ms media por decisión en una RTX PRO 6000 según la model card.

## Comparativa con modelos similares

No se dispone de datos comparativos con modelos de decisión calibrada equivalentes en la información proporcionada. Como referencia estructural, el modelo base es `google/gemma-4-E2B-it` (5,10B totales, ~2,3B efectivos, contexto 16.384, licencia Gemma), del que Valrico-2B-v1 hereda arquitectura y pesos multimodales pero cambia la licencia a Apache 2.0 y especializa el comportamiento en puntuación de opciones. No se conocen alternativas de la misma categoría con métricas publicadas en el Decision Index 0.3.

## Limitaciones y advertencias

- Especializado en decisión cerrada: no está diseñado para generación libre de texto; su uso fuera de la puntuación de opciones puede degradar la calidad.
- Solo inglés declarado; el rendimiento en otros idiomas no está evaluado.
- MMLU de 48,87 y RAGTruth de 42,17 indican conocimiento general y fidelidad moderados; riesgo de respuestas incorrectas en tareas de conocimiento amplio.
- Decision Index global de 39,43 y Area Skill K de 18,64 sugieren debilidad en al menos un área del suite.
- Riesgo de alucinación y de calibración defectuosa fuera de la distribución de entrenamiento; las probabilidades deben validarse en el dominio de producción.
- Licencia Apache 2.0 sobre un derivado de Gemma: conviene revisar las obligaciones heredadas del modelo base antes de uso comercial.
- Los pesos de visión y audio no se han reentrenado; su calidad es la del checkpoint base y no está evaluada específicamente para esta variante.
- Sin datos públicos de sesgos; no se documentan evaluaciones de equidad.
- Adopción muy baja (36 descargas, 0 likes) y fecha de creación reciente; madurez en producción no contrastada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/eppingt/Valrico-2B-v1
- Cuantizaciones GGUF: https://huggingface.co/eppingt/Valrico-2B-v1-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
