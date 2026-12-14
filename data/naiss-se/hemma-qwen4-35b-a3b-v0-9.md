# naiss-se/hemma-qwen4-35b-a3b-v0.9

## Resumen

Hemma Qwen4 35B A3B v0.9 es un modelo de lenguaje multimodal (texto e imagen) especializado en sueco, desarrollado por NAISS (National Academic Infrastructure for Supercomputing in Sweden). Se construye componiendo el checkpoint v0.8 —entrenado con RLVR (reinforcement learning con recompensa verificable) sobre datos de derecho administrativo sueco, estadísticas de Kolada/SCB y uso de herramientas— con una fusión LoRA multilingüe europea de RheinIndustries, aplicada únicamente sobre las proyecciones de atención y de experto compartido, manteniendo congelados los routers MoE, los expertos enrutados, los embeddings y la cabeza de salida.

El objetivo es un modelo soberano para el sector público sueco: razonamiento en sueco, resumen de documentos parlamentarios CC0, consulta de datos abiertos y uso de herramientas con salida JSON. La versión v0.9 corrige fugas de tokens CJK (de 3 a 0), mejora la aceptabilidad gramatical sueca y el resumen parlamentario, a costa de una ligera regresión en la tarea de datos abiertos.

La arquitectura es un transformer MoE multimodal derivado de Qwen/Qwen4-35B-A3B, con 35B parámetros totales y aproximadamente 3B activos por token, e incluye 31 tensores de predicción multi-token (MTP) para decodificación especulativa. La licencia es Apache-2.0 y los idiomas declarados son sueco e inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (derivado de Qwen4-35B-A3B), con MTP y torre de visión |
| Parametros totales | 35B (según nomenclatura del modelo base; recuento no verificado) |
| Parametros activos | ~3B (según nomenclatura A3B; no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors BF16; repo de 113,7 GB) |
| Idiomas soportados | sueco (sv), inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B, un transformer con mezcla de expertos (MoE) y capacidad multimodal (image-text-to-text). La receta de v0.9 es una composición de pesos: se toma el checkpoint v0.8 como ancla (1,0×) y se le suma un delta LoRA de EuroPolyglot con factor 0,35×, según la fórmula W_v0.9 = W_v0.8 + 0,35 · (α/r) · B·A. El LoRA tiene r=16 y alpha=32, y se fusiona estrictamente sobre 320 proyecciones de atención y de experto compartido. Permanecen intactos los 1.466 tensores originales del modelo base: routers MoE, expertos enrutados, embed_tokens, lm_head, pesos de visión y los 31 tensores mtp.*.

El entrenamiento de la base v0.8 se realizó con GRPO on-policy (RLVR) con control tight-KL sobre derecho administrativo sueco (förvaltningsrätt), estadísticas de Kolada y SCB, y abstención en uso de herramientas con JSON en inglés, con un filtro multiplicativo de pureza léxica sueca. La evaluación se hizo internamente en Berzelius con BF16 y vLLM usando el parser de razonamiento qwen4; no consta verificación externa ni evaluación humana ciega. El modelo conserva los tensores MTP para decodificación especulativa.

## Capacidades

- Generación de texto en sueco e inglés, con modo de razonamiento (parser qwen4).
- Razonamiento reflexivo y prosa abierta en sueco con naturalidad mejorada (78,1 % de victorias en juicio por pares).
- Comprensión de imágenes (image-text-to-text) mediante la torre de visión heredada.
- Uso de herramientas y function calling con salida JSON en inglés y abstención ante incertidumbre.
- Resumen de documentos parlamentarios y administrativos (dominio Riksdagen, CC0).
- Consulta de datos abiertos estructurados (Kolada v3, SCB PxWebAPI 2.0).
- Reescritura en klarspråk (lenguaje claro administrativo sueco).
- NER en sueco y aceptabilidad gramatical (tareas EuroEval-Quick-SV).
- Decodificación especulativa mediante los 31 tensores MTP.
- Multilingüe limitado: solo sv y en declarados.

## Casos de uso

- Atención al ciudadano en administraciones suecas: conversaciones multi-turno en sueco con reescritura en klarspråk y abstención cuando falta información, adecuado por su entrenamiento en förvaltningsrätt y su filtro de pureza léxica.
- Resumen de actas y documentos parlamentarios: genera resúmenes de documentos CC0 del Riksdagen con chrF3++ de 40,60, útil para boletines y servicios de transparencia.
- Consulta de estadísticas públicas: responde preguntas sobre indicadores de Kolada y SCB mediante tool calling y salida JSON, con una tasa de acierto del 83,33 % en el conjunto sv-open-data(60).
- Asistente de redacción administrativa: reescribe textos burocráticos a lenguaje claro, con control de longitud y sin fugas de caracteres CJK.
- Extracción de entidades en textos suecos: NER con Micro-F1 de 78,21 en suc3, aplicable a pipelines de indexación documental.
- Descripción y análisis de imágenes con texto en sueco: al conservar la torre de visión, puede procesar capturas, formularios escaneados o gráficos y responder en sueco.
- Agente de back-office con herramientas: pipelines que encadenan consultas a APIs y requieren JSON estructurado, con abstención ante casos fuera de dominio.
- Evaluación interna de calidad lingüística: servir como generador de referencia en pruebas de naturalidad y gramática sueca.

## Benchmarks y rendimiento

Resultados internos declarados por el autor (BF16, vLLM, no verificados externamente):

| Benchmark | v0.8 | v0.9 | Delta |
|---|---:|---:|---:|
| EuroEval-Quick-SV (media, 4 tareas) | 67,84 | 68,21 | +0,37 |
| scala-sv (MCC) | 70,59 | 73,39 | +2,80 |
| swedish-facts (MCC) | 53,13 | 53,03 | -0,10 |
| suc3 (Micro-F1) | 79,26 | 78,21 | -1,05 |
| multi-wiki-qa-sv (F1) | 68,39 | 68,22 | -0,17 |
| riksdagen-summ-sv (chrF++ / chrF3++) | 36,07 / 40,03 | 36,65 / 40,60 | +0,58 / +0,57 |
| sv-open-data(60) | 85,00 % (51/60) | 83,33 % (50/60) | -1,67 pp |
| Juicio por pares (gemma-4-31B-it, 16 prompts) | — | 78,1 % victorias (9W/0L/7T) | — |
| Fugas de tokens CJK (16 prompts) | 3 | 0 | -3 |

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada; el repo ocupa 113,7 GB en safetensors, lo que sugiere pesos BF16 y descarta su carga completa en GPU de consumo.
- GPU recomendadas: el autor cita Berzelius (clúster con A100/H100) para evaluación en BF16; no se especifican modelos concretos.
- GPU de consumo: no cabe en BF16; requeriría cuantización (no publicada) para intentar encajar en RTX 4090/5090, sin datos de viabilidad.
- Despliegue: vLLM con `--reasoning-parser qwen4` es el método documentado; llama.cpp, Ollama o TGI no están confirmados.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Hemma Qwen4 35B A3B v0.9 | 35B totales / ~3B activos | no disponible | Apache-2.0 | Especializado en sueco y sector público |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / ~3B activos | no disponible | no disponible | Modelo generalista multilingüe del que deriva |
| naiss-se/hemma-qwen4-35b-a3b-v0.8 | 35B totales / ~3B activos | no disponible | Apache-2.0 | Checkpoint RLVR previo, sin fusión EuroPolyglot |
| RheinIndustries/Qwen4-35B-A3B-EuroPolyglot-LoRA | adaptador LoRA (r=16) | no disponible | Apache-2.0 | Delta multilingüe europeo usado en la fusión |

No se dispone de comparaciones con modelos suecos equivalentes (por ejemplo, familia GPT-SW3) en la información proporcionada.

## Limitaciones y advertencias

- Los benchmarks son internos y no han sido verificados en leaderboards externos ni por evaluación humana ciega.
- Pueden aparecer erratas menores de subpalabras en prosa sueca larga; se exige revisión humana para decisiones legales o administrativas.
- Regresión de -1 ítem en sv-open-data(60) y de -1,05 en suc3 respecto a v0.8.
- Idiomas limitados a sueco e inglés; no se declara soporte de otras lenguas europeas pese a la fusión EuroPolyglot.
- Riesgo de alucinación en datos estadísticos y normativos si no se valida contra las fuentes (Kolada, SCB, Riksdagen).
- Sesgos: entrenado sobre corpus administrativo sueco, puede reflejar sesgos institucionales y de registro formal.
- Longitud de contexto no documentada; planificar truncamientos conservadores.
- Licencia Apache-2.0 permite uso comercial, pero el modelo base Qwen4-35B-A3B debe verificarse por separado.
- No hay datos publicados de cuantización ni de despliegue en GPU de consumo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/naiss-se/hemma-qwen4-35b-a3b-v0.9
- Checkpoint previo v0.8: https://huggingface.co/naiss-se/hemma-qwen4-35b-a3b-v0.8
- LoRA EuroPolyglot: https://huggingface.co/RheinIndustries/Qwen4-35B-A3B-EuroPolyglot-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Hemma Technical Paper (PDF): ./paper/hemma_swedish_post_training.pdf
- Quick Eval Paper "Kolla Snabbt" (PDF): ./paper/kolla_snabbt.pdf
