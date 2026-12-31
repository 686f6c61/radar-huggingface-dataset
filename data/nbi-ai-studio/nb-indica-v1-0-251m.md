# nbi-ai-studio/nb-indica-v1.0-251m

## Resumen

NB-Indica v1.0 (251M) es un modelo de lenguaje bilingüe compacto desarrollado por NBI AI Studio, orientado a inglés, hindi en devanagari y hinglish romanizado. Se construye mediante poda estructural de Qwen3-0.6B (de 28 a 16 capas) y destilación desde Qwen3-4B en precisión 4-bit NF4 con KL forward Top-64 y temperatura 2.0, lo que reduce el tamaño a 251,7 millones de parámetros manteniendo capacidades de chat, RAG extractivo y function calling en JSON estricto.

El modelo está pensado para ejecución local en CPU o hardware de borde, con un vocabulario bilingüe de 49.166 tokens y una ventana de contexto máxima de 40.960 posiciones. Su principal valor diferencial es la fiabilidad en generación de JSON crudo para function calling en hindi (93,3% de validez en BFCL-Hi con solo 167 MiB en Q4_K_M), un caso de uso poco cubierto por modelos de este tamaño. Se distribuye bajo licencia Apache 2.0 en formato GGUF con cuatro cuantizaciones y plantilla lista para Ollama.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3ForCausalLM podado de 28 a 16 capas) |
| Parametros totales | 251.710.464 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 40.960 tokens (max_position_embeddings) |
| Tipos de cuantizacion | F16, Q8_0, Q4_K_M con imatrix bilingüe, Q4_K_M con imatrix + token_embd q8_0 |
| Idiomas soportados | Inglés (en), hindi devanagari (hi), hinglish romanizado |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors no disponible en el repo) |

Detalles arquitectónicos adicionales: hidden_size=1024, intermediate_size=2048, 16 cabezas de query y 8 de KV, head_dim=128, QK-Norm, MLP SwiGLU. Desglose de parámetros: atención 100.667.392 (40,0%), MLP 100.663.296 (40,0%), embeddings atados 50.345.984 (20,0%), RMSNorm 33.792 (0,01%). Tokens especiales: eos_token_id=49152 (`<|im_end|>`), pad_token_id=49153 (`<|endoftext|>`).

## Arquitectura y entrenamiento

El backbone es Qwen3ForCausalLM con 16 capas tras podar el Qwen3-0.6B original (28 capas). La destilación se realizó desde Qwen3-4B cuantizado a 4-bit NF4, usando KL forward Top-64 con temperatura 2.0. El vocabulario bilingüe de 49.166 tokens (49.152 tokens + 14 de control) está atado a la matriz de embeddings, que representa el 20% de los pesos totales.

Las exportaciones GGUF se generaron desde el checkpoint final (paso 277, geo_mean_ppl=18,34; 18,19 en el paso 100) aplicando una imatrix bilingüe de 640 chunks retenidos (225 EN / 115 HI / 188 HL / 112 JSON) para proteger la tabla de embeddings atada. La variante recomendada añade token_embd=q8_0 para mejorar la fidelidad en cuantización Q4_K_M. No se reporta uso de RLHF ni DPO en la información disponible.

## Capacidades

- Generación de texto bilingüe en inglés, hindi devanagari y hinglish romanizado.
- Function calling con salida JSON cruda estricta (66,7% de validez JSON en NBI-LangBench-Pro v1; 93,3% en BFCL-Hi).
- RAG extractivo en hindi (ChatRAG-Hi con script match del 100%).
- Traducción EN→HI y HI→EN (chrF 19,54 y 24,73 respectivamente en IITB).
- Respuestas a preguntas extractivas (squad_v2 F1 0,3842 / EM 0,2800).
- Seguimiento de instrucciones (IFEval 40,4% inst / 33,8% prompt).
- Control de deriva de script: 96% de coincidencia de script en IFEval-Hi y 0/197 fugas de caracteres `\u0971` en NBI-LangBench-Pro v1.
- Baja tasa de bucles repetitivos (0,5% en NBI-LangBench-Pro v1; 6,3% en MT-Bench-Hi).
- No dispone de visión, audio, modo thinking ni capacidades multimodales según la información disponible.

## Casos de uso

- Function calling en asistentes de voz para hindi: el modelo genera JSON válido en el 93,3% de los casos de BFCL-Hi con solo 167 MiB, lo que permite integrarlo en dispositivos de borde o móviles para parsear intenciones del usuario sin depender de la nube.
- Chat bilingüe en CPU para atención al cliente: con 251M parámetros y ventana de 40.960 tokens, puede gestionar conversaciones multi-turno en inglés e hindi en servidores sin GPU, manteniendo coherencia de script (96% en IFEval-Hi).
- RAG extractivo en hindi: su F1 de 0,150 en ChatRAG-Hi y 100% de script match lo hacen adecuado para responder preguntas sobre documentos en hindi recuperados por un retriever externo, con la salvedad de que el F1 es bajo.
- Traducción automática EN→HI en pipelines de contenido: chrF de 19,54 supera a Gemma-3 270M (2,77) y Qwen2.5 0.5B (14,85) en la dirección inglés a hindi, útil para localización de textos cortos.
- Extracción de respuestas en QA sobre SQuAD v2: F1 de 0,3842 y EM de 0,2800 con 0% de sobre-abstención en 20 respuestas, adecuado para extracción de spans en contextos en inglés.
- Clasificación y enrutado de intenciones en aplicaciones de borde: el modelo puede emitir etiquetas JSON estrictas para dirigir peticiones a microservicios, aprovechando su baja latencia en CPU y su tamaño reducido (155-167 MiB en Q4_K_M).
- Prototipado de agentes multi-paso en entornos con recursos limitados: aunque no se reportan benchmarks de agentes multi-paso, el soporte de function calling en JSON y la ventana de 40.960 tokens permiten encadenar llamadas a herramientas en flujos simples.

## Benchmarks y rendimiento

Todos los benchmarks se ejecutaron con la misma configuración de Ollama: temp=0.0, repeat_penalty=1.15, num_ctx=2048, think=false para Qwen3 0.6B. Los resultados de NB-Indica se midieron sobre los pesos finales v0.9b en Q4_K_M; v0.9c exporta esos mismos pesos con imatrix bilingüe y token_embd=q8_0.

| Benchmark | NB-Indica v1.0 (167 MiB) | Gemma-3 270M (291 MB) | Qwen2.5 0.5B (397 MB) | Qwen3 0.6B (522 MB) |
|---|---:|---:|---:|---:|
| nvidia/BFCL-Hi (60) | 56/60 (93,3%) (tool 48/56) | 0/60 (0,0%) | 33/60 (55,0%) | 0/60 (0,0%) |
| google/IFEval (100, inst / prompt) | 40,4% / 33,8% (loop 13%) | 42,1% / 35,0% (loop 13%) | 30,7% / 23,8% (loop 20%) | 60,5% / 57,5% (loop 16%) |
| nvidia/IFEval-Hi (100, acc / script / loop) | 27,0% / 96% / 6% | 33,3% / 93% / 35% | 22,2% / 89% / 31% | 34,9% / 88% / 27% |
| nvidia/ChatRAG-Hi (50, F1 / script) | 0,150 / 100% | 0,153 / 98% | 0,148 / 100% | 0,190 / 100% |
| nvidia/MT-Bench-Hi (80t, script / loop) | 96,3% / 6,3% | 98,8% / 8,8% | 87,5% / 20,0% | 90,0% / 8,8% |
| IITB EN→HI (100, chrF / script) | 19,54 / 100% | 2,77 / 4% | 14,85 / 94% | 15,71 / 100% |
| IITB HI→EN (100, chrF / script) | 24,73 / 98% | 37,53 / 95% | 22,35 / 99% | 30,54 / 100% |
| google/xquad hi (80, F1 / EM) | 0,1273 / 0,0625 | 0,0414 / 0,0000 | 0,0453 / 0,0000 | 0,0900 / 0,0000 |
| rajpurkar/squad_v2 ans (50, F1 / EM) | 0,3842 / 0,2800 | 0,2022 / 0,0000 | 0,1630 / 0,0000 | 0,0613 / 0,0000 |
| squad_v2 over-abstain (20 ans) | 0/20 (0,0%) | 1/20 (5,0%) | 1/20 (5,0%) | 10/20 (50,0%) |
| squad_v2 unans abstain (50) | 0,0% | 2,0% | 8,0% | 60,0% |
| BhabhaAI/cross-rag-enhi tail (60, F1) | 0,0105 | 0,3625 | 0,2293 | 0,1659 |
| openai/gsm8k test (100) | 3/100 (3,0%) | 8/100 (8,0%) | 13/100 (13,0%) | 38/100 (38,0%) |

En NBI-LangBench-Pro v1 (197 turnos): 0/197 fugas de `\u0971`, 2/197 (1,0%) meta-fugas, 99,0% de coincidencia de script (100% en EN/HI), 1/197 (0,5%) bucles de repetición y 10/15 (66,7%) de validez de JSON crudo.

## Requisitos de hardware

- VRAM estimada para inferencia: desde 155 MiB (Q4_K_M imatrix) hasta 482 MiB (F16); la variante recomendada Q4_K_M con token_embd q8_0 ocupa 167 MiB.
- GPU recomendadas: no requiere GPU; funciona en CPU. En caso de usar GPU, cualquier tarjeta consumer moderna (RTX 3060, RTX 4090, etc.) es sobrada.
- Cabe en cualquier GPU consumer, incluso en iGPU y dispositivos de borde; también en Raspberry Pi y móviles con llama.cpp.
- Opciones de despliegue: Ollama (plantilla Modelfile incluida), llama.cpp (formato GGUF nativo), y cualquier runtime compatible con GGUF. vLLM y TGI no están reportados como soportados en la información disponible.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | BFCL-Hi | IFEval-Hi acc | Licencia | Disponibilidad |
|---|---:|---:|---:|---:|---|---|
| NB-Indica v1.0 (251M) | 251,7M | 40.960 | 93,3% | 27,0% | Apache 2.0 | GGUF en HF |
| Gemma-3 270M | 270M | no disponible | 0,0% | 33,3% | Gemma Terms | Disponible en HF |
| Qwen2.5 0.5B | 500M | no disponible | 55,0% | 22,2% | Apache 2.0 | Disponible en HF |
| Qwen3 0.6B | 600M | no disponible | 0,0% | 34,9% | Apache 2.0 | Disponible en HF |

NB-Indica destaca en BFCL-Hi (function calling en hindi) y en traducción EN→HI, pero queda por detrás en IFEval genérico, GSM8K y HI→EN frente a Qwen3 0.6B y Gemma-3 270M. Su ventaja principal es el tamaño reducido (167 MiB en Q4_K_M) frente a los 291-522 MB de los competidores.

## Limitaciones y advertencias

- El rendimiento en matemáticas es muy bajo: 3% en GSM8K, inferior a Gemma-3 270M (8%) y Qwen2.5 0.5B (13%). No apto para tareas aritméticas o razonamiento numérico.
- El F1 en RAG cross-lingual EN-HI es de 0,0105, muy por debajo de Gemma-3 270M (0,3625) y Qwen2.5 0.5B (0,2293). No usar para recuperación cross-lingual.
- El F1 en ChatRAG-Hi (0,150) es bajo en términos absolutos; el 100% de script match no implica calidad de respuesta.
- En IFEval-Hi la precisión es de 27,0%, inferior a Gemma-3 270M (33,3%) y Qwen3 0.6B (34,9%).
- Tasa de bucles de repetición del 13% en IFEval inglés y 6,3% en MT-Bench-Hi; requiere repeat_penalty=1.15 y temperatura 0.5 en producción.
- La plantilla de chat es sensible al salto de línea tras `<|im_start|>assistant`; no usar dashes de whitespace-trimming en plantillas Go/Ollama, ya que desplaza límites de token y provoca errores de formato.
- Solo soporta inglés, hindi devanagari y hinglish romanizado; no hay soporte multilingüe fuera de ese par.
- Licencia Apache 2.0 permite uso comercial sin restricciones adicionales, pero el modelo se distribuye sin garantías y con benchmarks limitados a 50-100 ejemplos por tarea.
- El contexto máximo de 40.960 tokens está declarado en la arquitectura, pero los benchmarks se ejecutaron con num_ctx=2048; el rendimiento a contextos largos no está verificado.
- No se reportan datos de sesgos, toxicidad ni evaluación de seguridad.

## Enlaces

- Hugging Face: https://huggingface.co/nbi-ai-studio/nb-indica-v1.0-251m
- Model card PDF (en el repo): NB_Indica_v1.0_Model_Card_HF.pdf
- Architecture Card (en el repo): NB_Indica_v1.0_Architecture_Card.png
- Release Banner (en el repo): NB_Indica_v1.0_Release_Banner_4K.png
- Modelo base de poda: https://huggingface.co/Qwen/Qwen3-0.6B
- Modelo profesor de destilación: https://huggingface.co/Qwen/Qwen3-4B
