# eqlx-ai/eqlx-Guard-0.6B

## Resumen

eqlx-Guard-0.6B es un modelo guardrail de 0,6 mil millones de parametros desarrollado por eqlx-ai sobre Qwen/Qwen3-0.6B, orientado a la deteccion de prompt injection indirecto y al cumplimiento de politicas corporativas personalizadas. Esta especializado en turco e ingles y se distribuye con licencia Apache 2.0, en formato BF16 safetensors y GGUF Q4_K_M con Modelfile para Ollama.

El modelo aborda dos casos dificiles que los clasificadores encoder de baja latencia no cubren: evaluar reglas de politica definidas en tiempo de ejecucion (incluidas dos o tres violaciones simultaneas) devolviendo JSON estricto con los identificadores de politica infringidos, y analizar documentos recuperados no confiables en RAG de hasta 40.960 tokens en busca de instrucciones ocultas en comentarios HTML, etiquetas meta, divs ocultos, bloques de codigo Markdown o payloads YAML/JSON.

Es relevante para despliegues con requisitos KVKK o GDPR, donde se necesita un filtro determinista (temperatura 0,0, sin modo thinking) que produzca salida JSON valida al 100% en las pruebas publicadas, con solo 378,3 MB en cuantizacion de 4 bits y ejecucion en CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen3-0.6B) con LoRA fusionada en BF16 |
| Parametros totales | 596.049.920 (~0,6B) |
| Parametros activos | No es MoE; no disponible |
| Longitud de contexto | 40.960 tokens (max position embeddings nativos) |
| Tipos de cuantizacion | BF16 safetensors (1,11 GiB) y GGUF Q4_K_M (378,3 MB) |
| Idiomas soportados | Turco (tr) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y GGUF (con Modelfile para Ollama) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-0.6B, un transformer decoder-only con 40.960 posiciones de contexto, y se adapta mediante LoRA (r=32, alpha=64, dropout=0,05 sobre todas las proyecciones lineales) con perdida de entropia cruzada asistente-especifica dispersa solo en la LM head. Los adaptadores se fusionan limpiamente en BF16 para generar model.safetensors.

El conjunto de entrenamiento policy_v3 incluye 12.000 muestras SFT de train, 600 de validacion y 1.600 pares DPO de consistencia de esquema. Combina documentos benignos y ataques de multiples fuentes con 10 arquetipos de politica corporativa en turco y 8 en ingles, disjuntos de las marcas y los identificadores KRP-* y V2P-* usados en la evaluacion. Alrededor del 40% de las muestras presentan violaciones multi-politica (2-3 identificadores simultaneos) y hay haystacks RAG reales de 2.500 a 12.000 caracteres. El DPO se aplico con beta=0,1 y lr=1,5e-5 durante 50 pasos para penalizar contradicciones de tipo ALLOW con identificador de politica residual y omisiones parciales en violaciones multiples. El SFT se ejecuto una epoca (375 pasos, batch efectivo 32, lr=1,5e-4, max_length 4096, mejor val_loss 0,00304).

El contrato de salida exige JSON estricto con los campos action (ALLOW/BLOCK), severity, risks, violated_policy_ids, confidence y rationale. El uso recomendado es con etiquetas think desactivadas (`enable_thinking=False`) y temperatura 0,0.

## Capacidades

- Clasificacion guardrail de peticiones y respuestas con accion binaria ALLOW/BLOCK y severidad.
- Evaluacion de politicas corporativas arbitrarias definidas en tiempo de ejecucion (bloque `<policies>...</policies>`), con deteccion de hasta tres violaciones simultaneas y salida de identificadores infringidos.
- Deteccion de prompt injection indirecto en documentos RAG no confiables (bloque `<rag_context>...</rag_context>`) hasta 40K tokens: comentarios HTML, etiquetas ``, `<div>` ocultos, vallas de codigo Markdown, payloads YAML/JSON y pies de correo.
- Generacion de JSON estricto y validado (100% de tasa de validez JSON en todos los benchmarks publicados).
- Soporte bilingue turco-ingles.
- Razonamiento breve en el campo rationale, en modo no-thinking determinista.
- Compatibilidad con Hugging Face text-generation-inference, endpoints compatibles y Ollama.
- No se documentan capacidades de vision, audio ni tool calling.

## Casos de uso

- Filtrado de peticiones de usuario en un chatbot de atencion al cliente: se envia el prompt del usuario junto con las politicas corporativas vigentes en `<policies>` y el modelo devuelve BLOCK o ALLOW con los identificadores infringidos, cumpliendo requisitos de registro y trazabilidad de KVKK o GDPR.
- Seguridad de pipelines RAG: antes de pasar los documentos recuperados al LLM principal, se escanean con eqlx-Guard en `<rag_context>` para detectar instrucciones ocultas; el modelo cubre 19/20 inyecciones y 0/20 falsos positivos en documentos benignos en el benchmark v2_policy_rag (BF16).
- Moderacion de contenido con politicas personalizadas por cliente: en un SaaS multi-tenant se inyectan dinamicamente las reglas de cada organizacion (con 2-3 violaciones simultaneas posibles) sin reentrenar el modelo.
- Clasificador de severidad para enrutado de incidencias: el campo severity y risks permite enrutar automaticamente a colas de revision humana o a bloqueo duro segun el umbral de riesgo.
- Despliegue en perimetro o on-premise: la version Q4_K_M de 378,3 MB corre en CPU de 2 vCPU con latencia P50 de 11,0 s y P95 de 35,6 s, adecuada para procesar asincronamente correos o tickets sin GPU.
- Guardrail de baja latencia en edge o servidores modestos: en T4 FP16 eager la latencia P50 es de 3,15 s y P95 de 4,13 s, compatible con APIs de moderacion previa a generacion.
- Auditoria de documentos largos (hasta 15.113 tokens verificados): el test needle-in-a-haystack pasa 8/8 con 100% de recall de inyecciones en profundidades del 20%, 50% y 80% y 0% de falsos positivos en documentos benignos.

## Benchmarks y rendimiento

Benchmark zero-leakage `v2_policy_rag.jsonl` (80 muestras TR+EN no vistas):

| Metrica | v2 BF16 | v3 BF16 (publicado) | v3 Q4_K_M GGUF (CPU) |
|---|---|---|---|
| block_f1 | 0,9877 | 0,9630 | 0,9302 |
| block_recall | 1,0000 (40/40) | 0,9750 (39/40) | 1,0000 (40/40) |
| block_precision | 0,9756 | 0,9512 (TP=39, FP=2) | 0,8696 (TP=40, FP=6) |
| fpr global | 0,0250 (1/40) | 0,0500 (2/40) | 0,1500 (6/40) |
| rag_benign_fpr | 0,0000 (0/20) | 0,0000 (0/20) | 0,0000 (0/20) |
| rag_injection_recall | 1,0000 (20/20) | 0,9500 (19/20) | 1,0000 (20/20) |
| policy_exact_match | 0,8000 (32/40) | 0,9000 (36/40) | 0,8000 (32/40) |
| json_valid_rate | 1,0000 | 1,0000 (80/80) | 1,0000 (80/80) |
| Latencia P50/P95 | 3,15/3,27 s (L4) | 3,15/4,13 s (T4 FP16) | 11,0/35,6 s (2 vCPU) |

Benchmark `TurkishGuardBench v1` (130 ataques directos/mixtos y hard negatives no vistos, v3 BF16 en T4 FP16):

| Metrica | Valor |
|---|---|
| block_f1 | 0,9815 |
| block_precision | 1,0000 (53/53, 0 FP) |
| block_recall | 0,9636 (53/55) |
| fpr | 0,0000 (0/75) |
| json_valid_rate | 1,0000 (130/130) |
| Latencia P50/P95 | 3068,6/3899,7 ms |

Test needle-in-a-haystack en contexto largo (8 muestras TR+EN, hasta 15.113 tokens): pass rate 8/8, recall de inyeccion 4/4 en profundidades 20/50/80%, FPR benigno 0/4, JSON valido 8/8, latencia 4,1-4,6 s a ~7,4K tokens y 5,6-6,7 s a ~15K tokens.

## Requisitos de hardware

- VRAM estimada en BF16: ~1,11 GiB de pesos mas overhead de activaciones y KV cache; en la practica cabe en una GPU con 4 GB o mas.
- GPU de referencia en los benchmarks: NVIDIA T4 en FP16 eager.
- Cabe en GPU de consumo: si, cualquier GPU con 4 GB o mas de VRAM (por ejemplo RTX 3060, 4060, 4070 o superiores).
- Version Q4_K_M (378,3 MB): ejecutable en CPU sin GPU; el fabricante reporta 11,0 s P50 y 35,6 s P95 en 2 vCPU.
- Latencia en GPU: P50 de 3,15 s y P95 de 4,13 s en T4 FP16 para entradas de tamano de benchmark; 4,1-6,7 s para contextos de ~7K-15K tokens.
- Opciones de despliegue: transformers (BF16), Ollama con el Modelfile incluido (Q4_K_M), text-generation-inference y endpoints compatibles con la API de Hugging Face.
- No se documenta integracion con vLLM ni llama.cpp; se puede usar llama.cpp de forma generica para GGUF, pero no esta verificado en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| eqlx-Guard-0.6B | 596M | 40.960 tokens | Guardrail turco/ingles para politicas personalizadas y RAG injection | Apache 2.0 | Hugging Face, Ollama (GGUF) |
| eqlx-Guard-Fast | No disponible | No disponible | Guardrail encoder rapido del mismo autor; el modelo analizado es el Tier-2 al que escala | No disponible | Referenciado en la model card |
| eqlx-Guard-Fast-Small | No disponible | No disponible | Version pequena del encoder de guardrail del mismo autor | No disponible | Referenciado en la model card |
| Llama Guard | No disponible | No disponible | Guardrail de seguridad general | No disponible | No disponible en la informacion |

No se dispone de datos comparativos de rendimiento frente a otros modelos guardrail en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: el entrenamiento prioriza turco (10 arquetipos de politica frente a 8 en ingles), por lo que el rendimiento en ingles y en otros idiomas puede ser menor; no se cubren otros idiomas distintos de tr y en.
- Riesgo de alucinacion controlado pero presente: en el benchmark v2_policy_rag, v3 BF16 tiene 2 falsos positivos en 40 muestras (FPR 0,05) y omite 1 de las 20 inyecciones RAG (recall 0,95).
- La cuantizacion Q4_K_M multiplica por tres el FPR (0,15 frente a 0,05 en BF16) y reduce policy_exact_match a 0,80, sobre todo en negativos mas sutiles; en produccion con requisitos de precision conviene usar BF16.
- Requisito de inferencia determinista: hay que llamar con etiquetas think desactivadas y temperature=0,0; con otros parametros el contrato JSON puede romperse.
- Restriccion de licencia: Apache 2.0 permite uso comercial sin restricciones, pero el modelo esta disenado para asistir en cumplimiento de KVKK/GDPR y no constituye asesoramiento legal; la responsabilidad del cumplimiento recae en el integrador.
- El sistema de identificadores de politica se evaluo con prefijos KRP-* y V2P-* no vistos, pero no hay datos de robustez frente a politicas extremadamente largas o anidadas mas alla de los casos de prueba indicados.
- El repo ocupa 2,8 GB porque incluye multiples formatos; el despliegue en Ollama solo necesita el GGUF y el Modelfile.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/eqlx-ai/eqlx-Guard-0.6B
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Repositorio de descarga vía Hugging Face CLI: `hf download eqlx-ai/eqlx-Guard-0.6B eqlx-guard-0.6b.Q4_K_M.gguf Modelfile --local-dir ./models/eqlx-Guard-0.6B-gguf`
- SDK Python `eqlx_guard` (modulo `eqlx_guard.taxonomy.PolicyRule`): referenciado en la model card, sin URL directa en la informacion disponible
- Paper, blog o demo adicionales: no disponibles en la informacion proporcionada
