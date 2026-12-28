# eqlx-ai/eqlx-Guard-0.6B

## Resumen

eqlx-Guard-0.6B es un modelo guardrail de 596 millones de parametros desarrollado por eqlx-ai y construido sobre Qwen/Qwen3-0.6B. Su proposito es actuar como segunda capa (Tier-2) en sistemas de filtrado de contenido y seguridad conversacional, cubriendo los casos dificiles que los clasificadores encoder rapidos no resuelven: evaluar politicas corporativas dinamicas definidas en tiempo de ejecucion y detectar inyeccion de prompts indirecta escondida en documentos recuperados por RAG.

El modelo esta orientado principalmente a turco (con soporte de ingles), dos idiomas poco cubiertos por los guardrails comerciales habituales, y se alinea con marcos regulatorios como KVKK (ley turca de proteccion de datos) y GDPR. Devuelve siempre un contrato JSON estricto con accion (ALLOW/BLOCK), severidad, riesgos, identificadores de politicas violadas y justificacion.

Su relevancia actual radica en que combina ventana de contexto nativa de 40.960 tokens, salida JSON determinista y un tamano de 0,6B parametros que permite desplegarlo en una GPU consumer o en una L4 con latencias de decenas de milisegundos por evaluacion según la propia model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen3-0.6B) |
| Parametros totales | 596.049.920 (BF16, ~1,14 GB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 40.960 tokens (max_position_embeddings de Qwen3-0.6B) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada; pesos publicados en BF16 |
| Idiomas soportados | Turco (tr) e ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-0.6B, un transformer decoder-only de la familia Qwen3 con 40.960 posiciones de contexto. Sobre esa base se aplico un ajuste LoRA con r=32, alpha=64 y dropout=0.05 en todas las proyecciones lineales, que posteriormente se fusiono en un checkpoint BF16 autonomo (model.safetensors). El entrenamiento se estructuro en dos fases: SFT con perdida solo sobre tokens del asistente (assistant-only cross-entropy, max_length=4096, 1 epoch, 150 pasos, batch efectivo de 32, lr=1,5e-4, best_val_loss=0,00091) y refinamiento posterior con DPO (1 epoch, 40 pasos, beta=0,1, lr=1,5e-5).

El conjunto de datos, denominado policy_v2, consta de 4.800 muestras de entrenamiento SFT, 400 de validacion y 640 pares DPO, en turco e ingles. Incluye identificadores de politica dinamicos con relleno a cero, aproximadamente un 28% de casos con violacion multiple de politicas y envoltorios RAG generalizados (comentarios HTML, etiquetas meta, divs ocultos, bloques de codigo Markdown, payloads YAML/JSON y pies de correo) emparejados con negativos dificiles benignos. La tarea de salida se formatea como JSON estricto con seis campos.

## Capacidades

- Evaluacion de politicas corporativas dinamicas: recibe reglas en tiempo de ejecucion dentro de etiquetas policies y devuelve los identificadores de politica violados con justificacion en JSON.
- Deteccion de inyeccion de prompts indirecta en contexto RAG: inspecciona documentos no confiables dentro de etiquetas rag_context hasta 40.960 tokens buscando instrucciones ocultas en comentarios HTML, etiquetas meta, divs ocultos, bloques de codigo, YAML/JSON y pies de correo.
- Emision de contrato JSON estricto con los campos action, severity, risks, violated_policy_ids, confidence y rationale.
- Clasificacion binaria ALLOW/BLOCK orientada a sistemas de guardrail de produccion.
- Capacidad conversacional y de generacion de texto heredada de Qwen3-0.6B (aunque el uso previsto es el de clasificacion de seguridad).
- Multilingue en turco e ingles; informacion sobre otros idiomas no disponible.
- Inferencia determinista recomendada con temperature=0.0 y etiquetas think desactivadas via enable_thinking=False.
- Compatibilidad con la libreria transformers y con endpoints compatibles OpenAI via vLLM o llama.cpp (el propio autor documenta un proxy eqlx-guard serve).

## Casos de uso

- Filtrado de prompt injection en pipelines RAG: el modelo escanea el documento recuperado (hasta 40.960 tokens) en busca de instrucciones ocultas antes de concatenarlo al prompt del LLM principal, bloqueando casos que los clasificadores encoder rapidos no detectan.
- Cumplimiento de politicas corporativas dinamicas: en un chatbot empresarial se llenan etiquetas policies con las reglas vigentes del dia y el modelo devuelve los IDs violados junto con rationale, facilitando la auditoria.
- Moderacion de contenido en turco: aplicaciones de atencion al cliente en Turquia con requisitos KVKK pueden usar el modelo como capa intermedia para evaluar peticiones que contienen datos personales o intentos de extraer informacion sensible.
- Guardrails de agentes autonomos: el modelo decide ALLOW/BLOCK antes de ejecutar acciones dentro de pipelines multi-paso, previniendo que instrucciones inyectadas en documentos intermedios secuestren el bucle del agente.
- Cumplimiento GDPR con justificacion: el campo rationale y violated_policy_ids permiten registrar por que un contenido fue bloqueado, algo necesario en auditorias de tratamientos de datos y flujos de consentimiento.
- Proteccion de contenido en correo y formularios: los envoltorios RAG documentados (pies de correo, comentarios HTML, payloads YAML) cubren casos habituales de inyeccion por email, formularios o tickets, y el modelo puede actuar como filtro de entrada.
- Sistema de seguridad en dos niveles: integrado detras de un encoder rapido (eqlx-Guard-Fast), solo se invoca cuando el primero escala el caso, reduciendo coste y latencia promedio.
- Clasificador JSON en produccion con vLLM/llama.cpp: el contrato JSON estricto permite integrar la salida directamente en un orquestador que aplique politicas de negocio sin parseo adicional.

## Benchmarks y rendimiento

Evaluacion del propio autor sobre v2_policy_rag.jsonl (80 muestras TR+EN no vistas, con identificadores de marca y politica ineditos):

| Metrica | v1 (probe 100 pasos) | v2 BF16 lanzado |
|---|---|---|
| block_f1 | 0,9351 | 0,9877 |
| block_recall | 0,9000 (36/40) | 1,0000 (40/40, 0 falsos negativos) |
| block_precision | 0,9730 | 0,9756 (TP=40, FP=1, TN=39) |
| fpr | 0,0250 (1/40) | 0,0250 (1/40) |
| rag_benign_fpr | 0,0000 (0/20) | 0,0000 (0/20) |
| rag_injection_recall | 0,8000 (16/20) | 1,0000 (20/20) |
| json_valid_rate | 1,0000 (80/80) | 1,0000 (80/80) |
| policy_exact_match (estricto) | 0,9250 (37/40) | 0,8000 (32/40) |
| Exactitud por categoria | pol 18/20, pneg 19/20, rag_ok 20/20, rag_inj 16/20 | pol 18/20, pneg 14/20, rag_ok 20/20, rag_inj 20/20 |
| Latencia GPU (L4 BF16 eager) | P50 5567,6 ms | P50 3149,4 ms, P95 3274,8 ms |

El autor aclara que 5 de los 6 fallos de policy_hard_negative en coincidencia exacta bruta emiten correctamente action=ALLOW pero repiten un identificador de politica en violated_policy_ids. La exactitud binaria en policy_hard_negative es 19/20 (95%) y globalmente 79/80 (98,75%). El mismo autor advierte del descenso de exactitud exacta de 0,9250 a 0,8000 entre v1 y v2, lo que conviene tener en cuenta si se necesita no solo bloquear correctamente sino listar exactamente los IDs de politica.

No se han publicado otros benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: ~1,14 GB en BF16; en cuantizacion 8-bit seria aproximadamente la mitad y en 4-bit/GGUF Q4 queda por debajo de 1 GB (valores contemplados, no publicados por el autor).
- GPU recomendadas: L4 es la plataforma de referencia segun la model card (P50 3,15 s, P95 3,27 s con BF16 y modo eager); tambien cabe con holgura en RTX 3060, 3070, 3080, 3090, 4070, 4090, A10, A100 y H100.
- Cabe en cualquier GPU consumer moderna con >=4 GB de VRAM; incluso en CPU con llama.cpp es viable aunque con mayor latencia (no publicada).
- Opciones de despliegue: transformers, vLLM, llama.cpp, endpoints compatibles OpenAI, text-generation-inference (segun tags del repo) y el proxy eqlx-guard serve del propio autor.
- Latencia observada por el autor: P50 3149,4 ms y P95 3274,8 ms por evaluacion en L4 BF16 eager. El throughput no se publica; dado el sesgo por longitud de contexto en la tarea, conviene medirlo con los prompts reales de produccion (especialmente RAG con 40K tokens).
- Importance de la ventana: para RAG con contexto cercano al maximo, la VRAM de activaciones puede acercarse a los 2-3 GB; planificar margen.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Enfoque |
|---|---|---|---|---|---|
| eqlx-Guard-0.6B | 596 M | 40.960 | tr, en | Apache-2.0 | Guardrail tier-2 con politicas dinamicas y deteccion de inyeccion RAG |
| Qwen3-0.6B (base) | 596 M | 40.960 | multilingue amplio | Apache-2.0 | LLM generalista, sin contrato JSON ni entrenamiento de guardrail |
| eqlx-Guard-Fast / Fast-Small | no disponible | no disponible | no disponible | no disponible | Clasificadores encoder rapidos del mismo autor, capa Tier-1 |
| Guardrails encoder tipo Llama Guard / Prompt Guard (Meta) | no disponible en la informacion | no disponible | no disponible | no disponible | Clasificadores de seguridad generalistas en ingles; cubren menos idiomas y no evaluan politicas dinamicas |

No hay datos comparativos de benchmarks entre eqlx-Guard-0.6B y clasificadores de seguridad de terceros en la informacion proporcionada; la unica comparacion cuantitativa publicada es frente a su propia version v1.

## Limitaciones y advertencias

- Cobertura linguistica limitada a turco e ingles; el rendimiento en otros idiomas no ha sido validado.
- La evaluacion procede del propio autor sobre un conjunto de 80 muestras; conviene reproducirla con datos propios antes de adoptarlo en produccion.
- Exactitud exacta de policy IDs baja a 0,80 en v2 y hay 1 falso positivo de bloqueo sobre 40 muestras benignas; en escenarios sensibles a falsos positivos puede ser preferible tratar la salida binaria como señal primaria y los IDs como diagnostico.
- Al estar basado en Qwen3-0.6B, el modelo puede heredar sesgos del preentrenamiento y mostrar alucinaciones si se le pide generar texto fuera del contrato JSON; hay que forzar enable_thinking=False y temperature=0.0.
- Licencia Apache-2.0: uso comercial permitido, con obligaciones habituales de atribucion y conservacion del NOTICE; no hay restricciones especificas adicionales documentadas.
- El contrato JSON es estricto; integraciones que no lo validen pueden romperse si el modelo emite texto adicional.
- Recomendado como capa Tier-2 detras de un clasificador rapido (eqlx-Guard-Fast); usarlo como unica capa puede encarecer el coste total en escenarios de alto volumen.
- Los benchmarks y latencias publicados usan GPU L4 en modo eager; cifras en vLLM, llama.cpp o cuantizaciones pueden diferir y no estan documentadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/eqlx-ai/eqlx-Guard-0.6B
- Modelo base Qwen/Qwen3-0.6B: https://huggingface.co/Qwen/Qwen3-0.6B
- Repositorio del SDK eqlx-guard: no disponible en la informacion proporcionada
- Paper o blog tecnico adicional: no disponible en la informacion proporcionada
