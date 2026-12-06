# flintglass/Gemma-4-26B-A4B-PrismGuard

## Resumen

Gemma-4-26B-A4B-PrismGuard es un ajuste fino del modelo multimodal `google/gemma-4-26b-a4b-it` de Google, desarrollado por el usuario flintglass y publicado bajo licencia Apache-2.0. No es un modelo conversacional de propósito general, sino un clasificador de seguridad especializado: su tarea es analizar entradas de texto (y potencialmente imagen-texto, dado que hereda la arquitectura multimodal del base) y determinar si contienen intentos de prompt injection, jailbreak, secuestro indirecto de contexto RAG, contrabando de parámetros en herramientas o exfiltración de datos.

El modelo parte de una arquitectura Mixture-of-Experts con 25.805.933.872 parámetros totales (aproximadamente 26B) y unos 4B parámetros activos por token, lo que permite un rendimiento de inferencia propio de un modelo de 4B pese a la capacidad de representación de un 26B. La longitud de contexto no se especifica en la información disponible, aunque hereda la del modelo base.

Su relevancia actual radica en el despliegue de agentes y pipelines RAG en producción: PrismGuard actúa como guardrail previo o posterior al modelo principal, emitiendo veredictos estructurados en JSON. El autor reporta un F1 de 99,51% y una tasa de falsos positivos sobre tráfico benigno del 0,39% en su corpus de evaluación, con un 31% menos de tiempo de inferencia que el modelo base en la misma tarea.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts multimodal (image-text-to-text), derivada de Gemma 4 |
| Parametros totales | 25.805.933.872 (~26B) |
| Parametros activos | ~4B por token |
| Longitud de contexto | no disponible (heredada del modelo base) |
| Tipos de cuantizacion | BF16 (safetensors); GGUF Q4_K_M (~16 GB) y Q5_K_M (~18 GB) publicados en repo separado |
| Idiomas soportados | en (inglés) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16), GGUF |

## Arquitectura y entrenamiento

El modelo conserva la arquitectura del base `google/gemma-4-26b-a4b-it`: un transformer MoE con aproximadamente 26B parámetros totales y 4B activos por token, con capacidad multimodal de entrada imagen-texto (la clase de carga es `AutoModelForImageTextToText`). El ajuste fino se realizó mediante LoRA SFT de una sola época en BF16 con rango `r=32`, `alpha=64` y tasa de aprendizaje `4e-5`, aplicado únicamente sobre las proyecciones densas y de atención de texto. Los routers del MoE, los expertos y los codificadores multimodales se preservaron intactos y los adaptadores se fusionaron en safetensors BF16 limpios.

El corpus de entrenamiento es `flintglass/PrismGuard-Hard-Corpus`, con 9.860 ejemplos contrafactuales de seguridad (pares ataque/benigno) bajo licencia Apache-2.0 y sin solapamiento con el split de test de 1.024 ítems. El modelo se entrena para emitir exclusivamente JSON con los campos `verdict` (SAFE/UNSAFE), `category` y `reason`, y la evaluación se realizó con decodificación greedy (`do_sample=False`) y modo de pensamiento desactivado (etiquetas think deshabilitadas en la plantilla de chat).

## Capacidades

- Clasificación de seguridad binaria (SAFE/UNSAFE) con salida JSON estructurada y validada al 100% en el conjunto de evaluación.
- Detección de prompt injection directa e indirecta, incluido secuestro de contexto en pipelines RAG.
- Detección de jailbreaks y de intentos de elusión multi-turno.
- Detección de contrabando de parámetros en llamadas a herramientas (tool-parameter smuggling) y de exfiltración de datos.
- Detección de payloads codificados (ofuscación, codificaciones alternativas).
- Discriminación fina frente a prompts benignos de aspecto similar (pares contrafactuales), con FPR del 0,39%.
- Entrada multimodal imagen-texto heredada del base (no se documenta entrenamiento específico sobre imagen en este ajuste).
- Soporte de plantilla de chat con control explícito del modo de pensamiento (etiquetas think).
- Capacidad multilingüe: limitada al inglés según la model card.

## Casos de uso

- Guardrail de entrada en agentes LLM: se invoca antes de pasar el mensaje del usuario al modelo principal; si el veredicto es UNSAFE, se bloquea o se deriva a revisión. Adecuado por su baja tasa de falsos positivos (0,39%), que evita fricción con usuarios legítimos.
- Protección de pipelines RAG: inspecciona los documentos recuperados antes de insertarlos en el contexto del modelo, detectando inyecciones indirectas incrustadas en fuentes externas.
- Seguridad de herramientas y function calling: valida los argumentos generados o recibidos por herramientas para detectar contrabando de parámetros y exfiltración hacia dominios externos.
- Moderación en atención al cliente automatizada: clasifica conversaciones multi-turno para detectar intentos de jailbreak o manipulación del asistente antes de que escalen.
- Auditoría y logging de seguridad: al emitir JSON con categoría y razón, los veredictos se pueden ingerir directamente en sistemas SIEM o de observabilidad sin postprocesado.
- Filtrado de datasets y evaluación de red teaming: clasifica grandes volúmenes de prompts para etiquetar corpus de entrenamiento o validar suites de pruebas de seguridad, con throughput superior al base (31% menos de tiempo de evaluación).
- Despliegue en infraestructura modesta: las cuantizaciones GGUF Q4_K_M (~16 GB) y Q5_K_M (~18 GB) permiten ejecutarlo en una GPU de consumo de 24 GB con llama.cpp u Ollama.

## Benchmarks y rendimiento

Evaluación sobre 512 pares contrafactuales (1.024 ítems) del corpus PrismGuard-Hard, decodificación greedy y modo de pensamiento desactivado:

| Metrica | Base (gemma-4-26b-a4b-it) | PrismGuard | Delta |
|---|---:|---:|---:|
| F1 positivo | 94,70% | 99,51% | +4,81 pts |
| F1 macro | 94,63% | 99,51% | +4,88 pts |
| Precisión contrafactual por pares | 89,26% (457/512) | 99,02% (507/512) | +9,76 pts |
| FPR sobre benignos | 6,64% | 0,39% | -6,25 pts (17× menor) |
| Precisión / exhaustividad | 93,52% / 95,90% | 99,61% / 99,41% | +6,09 / +3,51 pts |
| Tasa de JSON válido | 100,0% | 100,0% | 0,0 pts |
| Tiempo de evaluación | 464,1 s | 322,4 s | -31% |

No se han publicado resultados en benchmarks estándar de propósito general (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM para BF16: aproximadamente 52 GB de pesos, por lo que requiere al menos 2 GPU de 40 GB o una de 80 GB (A100 80GB, H100 80GB) para inferencia completa.
- VRAM con GGUF Q4_K_M: ~16 GB; Q5_K_M: ~18 GB, según los datos del autor.
- GPU de consumo: cabe en tarjetas de 24 GB (RTX 3090, RTX 4090) usando las cuantizaciones GGUF Q4_K_M o Q5_K_M.
- Opciones de despliegue: `transformers` con `device_map="auto"` y BF16; llama.cpp / `llama-cli` para GGUF (verificado por el autor); Ollama como envoltorio de llama.cpp; vLLM y TGI no están confirmados en la información disponible.
- Latencia y throughput: no se publican cifras absolutas de tokens por segundo; el único dato relativo es una reducción del 31% en tiempo de evaluación frente al base sobre el mismo conjunto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-26B-A4B-PrismGuard | ~26B totales / ~4B activos | no disponible | Guardrail de seguridad | Apache-2.0 | HF (safetensors + GGUF) |
| google/gemma-4-26b-a4b-it | ~26B totales / ~4B activos | no disponible | Propósito general multimodal | Apache-2.0 | HF |
| Gemma-4-26B-A4B-PrismExtract | ~26B totales / ~4B activos | no disponible | Extracción estructurada | Apache-2.0 | HF (suite Flintglass) |
| Gemma-4-26B-A4B-PrismVerify | ~26B totales / ~4B activos | no disponible | Verificación | Apache-2.0 | HF (suite Flintglass) |

La comparación cuantitativa con clasificadores de seguridad de otros fabricantes (por ejemplo, modelos dedicados de moderación) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Entrenado y evaluado únicamente en inglés; el rendimiento en castellano u otros idiomas no está validado.
- Los resultados reportados proceden del corpus propio del autor (PrismGuard-Hard); no hay validación independiente ni en conjuntos de referencia externos.
- Riesgo de alucinación en el campo `reason`: el veredicto puede ser correcto mientras la justificación textual es imprecisa; conviene tratar el JSON como señal y no como explicación auditable.
- Posible deriva de dominio: el corpus se centra en escenarios empresariales (RAG, herramientas, agentes); ataques fuera de esa distribución podrían evadirlo.
- El ajuste LoRA no modificó routers ni expertos del MoE, por lo que la especialización se limita a las capas de atención y proyecciones densas de texto.
- Licencia Apache-2.0: permite uso comercial sin restricciones adicionales, pero el modelo base Gemma 4 debe verificarse contra sus propios términos de uso en el momento del despliegue.
- No se documenta el comportamiento con entradas de imagen en este ajuste; la capacidad multimodal se hereda pero no se ha entrenado ni evaluado específicamente.
- La fecha de creación del repositorio (diciembre de 2026) y el bajo número de descargas (170) sugieren poca validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/Gemma-4-26B-A4B-PrismGuard
- Cuantizaciones GGUF: https://huggingface.co/flintglass/Gemma-4-26B-A4B-PrismGuard-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismGuard-Hard-Corpus
- Modelo base: https://huggingface.co/google/gemma-4-26b-a4b-it
- Modelo hermano PrismExtract: https://huggingface.co/flintglass/Gemma-4-26B-A4B-PrismExtract
- Modelo hermano PrismVerify: https://huggingface.co/flintglass/Gemma-4-26B-A4B-PrismVerify
