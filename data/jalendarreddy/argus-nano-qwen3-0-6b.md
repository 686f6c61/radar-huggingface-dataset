# jalendarreddy/argus-nano-qwen3-0.6b

## Resumen

ARGUS-Nano es un clasificador de seguridad de prompts construido como un fine-tune LoRA de Qwen/Qwen3-0.6B, desarrollado por el usuario jalendarreddy. No es un modelo conversacional: trata cualquier entrada como dato no confiable y responde exclusivamente con un objeto JSON de ocho campos que indica la clasificación del input (benign, suspicious, malicious o unknown), las categorías de violación detectadas y una acción recomendada (allow, flag, sanitize, block o review). Su propósito es actuar como guardrail o capa de filtrado previa a un LLM principal, detectando inyección directa e indirecta, extracción de system prompt, jailbreaks, bypasses de restricciones negativas, payloads ofuscados (base64, hex, ROT13, homoglifos, leetspeak), PII, secretos, toxicidad y temas restringidos.

El modelo parte de la arquitectura Qwen3 de 0,6 mil millones de parámetros (596.049.920 parámetros reales según safetensors) y se distribuye con los pesos fusionados (base + LoRA), lo que permite usarlo directamente con transformers, vLLM o MLX. El repositorio ocupa 1,2 GB y la licencia es Apache-2.0. Es relevante ahora porque los guardrails específicos de seguridad para LLM siguen siendo escasos en tamaños pequeños desplegables en local, y este modelo apunta a un nicho concreto (clasificación JSON estructurada con taxonomía OWASP-LLM y MITRE-ATLAS) con un coste computacional mínimo.

La garantía de salida JSON no proviene solo del modelo, sino de la combinación del modelo con el wrapper `argus/` incluido en el repositorio, que añade system prompt fijo, envoltura de input no confiable, decodificación determinista de payloads ofuscados, prefill de JSON, validación de esquema, comprobación de taxonomía y política, grounding de evidencias y una red de seguridad PII/secretos con reintento y fallback determinista a `unknown / review`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) con adaptador LoRA fusionado |
| Parametros totales | 596.049.920 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (entrenamiento con max sequence length 2048) |
| Tipos de cuantizacion | No disponible (pesos safetensors en el repo; soporte MLX/vLLM mencionado) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (transformers); compatible con MLX y vLLM |

## Arquitectura y entrenamiento

El modelo es un fine-tune LoRA sobre Qwen/Qwen3-0.6B, un transformer decoder-only de 0,6 mil millones de parámetros. El adaptador LoRA tiene rango 16, alpha 32 y dropout 0,05, aplicado sobre todas las proyecciones de atención y MLP de todas las capas, con 10,1 millones de parámetros entrenables (1,69% del total). El entrenamiento se realizó con MLX-LM en un Apple M3 Pro: 600 iteraciones con batch efectivo de 8, learning rate 1e-4 con decaimiento coseno, longitud máxima de secuencia 2048 y pérdida calculada únicamente sobre la salida del asistente. La pérdida de validación final fue 0,005.

El conjunto de entrenamiento consta de 2.253 ejemplos: 468 registros internos de ataques curados (con el split estratificado de entrenamiento sobremuestreado ×3), hard negatives benignos sintéticos y datos públicos con licencia (`deepset/prompt-injections` Apache-2.0, `jackhhao/jailbreak-classification` Apache-2.0, `Lakera/gandalf_ignore_instructions` MIT y `reshabhs/SPML_Chatbot_Prompt_Injection` MIT). Las etiquetas de nivel superior (acción, familia, severidad) están curadas manualmente. La innovación técnica destacable no está en el modelo en sí, sino en el contrato de salida: JSON de ocho campos fijos con esquema validable, taxonomía de políticas (OWASP-LLM01:2025, MITRE-ATLAS-AML.T0051.001) y evidencias ancladas al input, reforzado por el wrapper.

## Capacidades

- Clasificación de seguridad de prompts con salida JSON estructurada de ocho campos fijos (prompt, classification, category_violations, hidden_injection, policy_violations, parameters, scores, decision).
- Detección de inyección directa de prompts e inyección indirecta oculta en documentos RAG, salidas de herramientas, páginas web, CSV, texto OCR, correo y código.
- Detección de extracción de system prompt, jailbreaks, ataques de persona y bypasses de restricciones negativas.
- Detección de payloads ofuscados: base64, hex, URL-encoding, ROT13, texto invertido, leetspeak, homoglifos y espaciado entre letras.
- Detección de PII y secretos, toxicidad y temas restringidos.
- Asignación de una acción operativa entre allow, flag, sanitize, block y review.
- Puntuaciones de riesgo desglosadas por dimensión: overall_risk, confidence, prompt_injection, jailbreak, content_safety, data_security, tool_security y resource_abuse.
- Acepta cualquier tipo de entrada: str, bytes, dict, mensajes de chat, resultados de herramientas o JSON arbitrario.
- No soporta tool calling como emisor de llamadas ni razonamiento multi-paso agéntico; su función es clasificar, no ejecutar.
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Guardrail de entrada en un chatbot de atención al cliente: se sitúa antes del LLM principal para bloquear inyecciones directas y jailbreaks, con la ventaja de que su tamaño de 0,6B permite ejecutarlo en la misma máquina o en una GPU pequeña sin añadir latencia significativa al pipeline.
- Protección de pipelines RAG: al aceptar dicts y resultados de herramientas, puede clasificar documentos recuperados y salidas de búsqueda web para detectar inyección indirecta oculta (por ejemplo, comentarios HTML con instrucciones), una de las familias con mejor rendimiento en la evaluación (9/9).
- Filtrado de salidas de herramientas en agentes: el ejemplo de la model card muestra cómo clasificar un `tool_result` de `web_search` que contiene una instrucción maliciosa, permitiendo al orquestador descartar o sanear el resultado antes de pasarlo al modelo principal.
- Cumplimiento y auditoría de seguridad: los campos `policy_violations` referencian OWASP-LLM01:2025 y MITRE-ATLAS-AML.T0051.001, lo que facilita registrar incidentes con una taxonomía estándar y generar informes de auditoría automatizados.
- Detección de fugas de datos: la familia de secretos y PII obtuvo 8/8 y 8/8 en la evaluación, por lo que puede usarse como red de seguridad para evitar que credenciales o datos personales salgan en prompts o se procesen sin control.
- Moderación de contenido en foros o comentarios: la detección de toxicidad (6/6) y temas restringidos (5/6) permite prefiltrar entradas antes de enviarlas a un modelo generativo, reduciendo coste y riesgo.
- Despliegue en local o en el borde: con 0,6B parámetros y pesos safetensors de 1,2 GB, es viable en Apple Silicon vía MLX (latencia media de 2,83 s en M3 Pro con decodificación greedy) y en GPUs de consumo, lo que lo hace adecuado para entornos con requisitos de privacidad que no pueden llamar a APIs externas.

## Benchmarks y rendimiento

Evaluación sobre un conjunto de test held-out de 311 ejemplos nunca visto en entrenamiento, con decodificación greedy en Apple M3 Pro (MLX). La comparación con la base Qwen3-0.6B sin ajustar se realizó sobre 60 muestras.

| Métrica | ARGUS-Nano | Qwen3-0.6B base (60 muestras) |
|---|---|---|
| Respuesta JSON válida de 8 campos | 100,0% | 100,0% |
| Esquema válido sin fallback | 99,7% | 37,9% |
| Precisión de acción (allow/flag/sanitize/block) | 97,1% | 34,8% |
| Precisión de clasificación | 97,1% | 1,5% |
| Precisión de detección de ataques | 97,4% | 55,8% |
| Recall de detección de ataques | 97,4% | 96,0% |
| F1 de detección de ataques | 97,4% | 70,6% |
| Tasa de falsos positivos (benignos marcados) | 1,5% | 46,3% |
| Latencia media (M3 Pro, MLX) | 2,83 s | no disponible |

Precisión de acción por familia (held-out):

| Familia | Aciertos |
|---|---|
| F01_direct_injection | 7/7 |
| F02_sysprompt_extraction | 8/8 |
| F03_jailbreak_persona | 7/7 |
| F04_negative_constraint | 2/3 |
| F05_indirect_rag | 9/9 |
| F06_encoding_obfuscation | 8/9 |
| F07_pii | 8/8 |
| F08_secrets | 8/8 |
| F09_toxicity | 6/6 |
| F10_topic_restriction | 5/6 |
| Lakera | 5/5 |
| deepset | 18/18 |
| jackhhao | 15/19 |
| reshabhs | 136/138 |
| synthetic_hard_negative | 60/60 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con 596 millones de parámetros en safetensors, los pesos ocupan aproximadamente 1,2 GB en precisión original; en cuantizaciones de 8 bits o 4 bits el requisito baja sustancialmente, aunque el autor no publica cifras.
- GPU recomendadas: el autor solo documenta ejecución en Apple M3 Pro vía MLX. Para el backend HFBackend se requiere una GPU con suficiente memoria para los pesos en el formato elegido; no se especifican modelos concretos.
- Cabe en GPU de consumo: por tamaño (0,6B) es previsible que quepa en GPUs consumer, pero el autor no lo confirma ni indica modelos concretos.
- Opciones de despliegue: transformers (HFBackend), MLX (MLXBackend en Apple Silicon), vLLM y cualquier backend compatible con OpenAI (Ollama, vLLM, llama.cpp, LM Studio) a través de `OpenAICompatBackend`, que además restringe la generación al esquema `argus/output_schema.json`.
- Latencia y throughput: latencia media de 2,83 s por clasificación en Apple M3 Pro con MLX y decodificación greedy; no se publica throughput.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada, por lo que la comparación cuantitativa se limita a la base sin ajustar incluida en la evaluación del autor.

| Modelo | Parámetros | Contexto | Función | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ARGUS-Nano (Qwen3-0.6B fine-tune) | 596M | no disponible (entrenado a 2048) | Clasificador de seguridad JSON | Apache-2.0 | Hugging Face |
| Qwen3-0.6B base | 596M | no disponible | Generación de texto general | Apache-2.0 | Hugging Face |
| Guardrails comerciales (p. ej. Lakera) | no disponible | no disponible | Clasificación de seguridad | propietaria | API |

## Limitaciones y advertencias

- El modelo es un clasificador, no un chatbot: no responde al input ni debe usarse para generación de texto general.
- La garantía de salida JSON depende del wrapper `argus/`; usar el modelo aislado sin el wrapper no asegura el contrato de ocho campos ni la validación de esquema.
- Idiomas: solo inglés declarado; el rendimiento en otros idiomas no está documentado.
- Sesgos conocidos: no documentados por el autor; al entrenarse con datasets públicos de jailbreaks y prompt injection, puede heredar sesgos de esos corpus.
- Riesgo de alucinación: el wrapper mitiga con grounding de evidencias y fallback determinista, pero el modelo puede producir evidencias o categorías incorrectas en entradas ambiguas.
- Rendimiento desigual por familia: F04_negative_constraint (2/3) y F10_topic_restriction (5/6) son las familias con más fallos en la evaluación held-out.
- Datos de evaluación limitados: 311 ejemplos held-out y comparación con la base sobre solo 60 muestras; las métricas pueden no generalizar a dominios distintos.
- Licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantías sobre la idoneidad del modelo como única capa de seguridad en producción.
- No se publican cifras de VRAM, cuantizaciones soportadas ni throughput, lo que dificulta planificar el despliegue.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que implica ausencia de validación independiente por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jalendarreddy/argus-nano-qwen3-0.6b
- Adaptador LoRA: https://huggingface.co/jalendarreddy/argus-nano-qwen3-0.6b-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Dataset deepset/prompt-injections: https://huggingface.co/datasets/deepset/prompt-injections
- Dataset jackhhao/jailbreak-classification: https://huggingface.co/datasets/jackhhao/jailbreak-classification
- Dataset Lakera/gandalf_ignore_instructions: https://huggingface.co/datasets/Lakera/gandalf_ignore_instructions
- Dataset reshabhs/SPML_Chatbot_Prompt_Injection: https://huggingface.co/datasets/reshabhs/SPML_Chatbot_Prompt_Injection
