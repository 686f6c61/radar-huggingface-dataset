# molt416/Agent-Venus-125BA6B-abliterated

## Resumen

Agent-Venus-125BA6B-abliterated es una version "abliterated" (sin censura) del modelo multimodal inclusionAI/Agent-Venus-125BA6B, publicada por molt416. Se trata de un ajuste fino del original en el que se han eliminado las direcciones de rechazo del espacio residual para reducir las negativas a peticiones sensibles, manteniendo intactas las capacidades del modelo base. El modelo resuelve tareas de agente, razonamiento multimodal (texto e imagen) y generacion de codigo, y su relevancia radica en que permite desplegar un asistente sin las capas de rechazo del checkpoint original para casos en los que el filtrado del modelo base resulta demasiado restrictivo.

Arquitectura: `Qwen4ExpForConditionalGeneration`, un Mixture of Experts (MoE) de 125B parametros con 6B activos, mas una tabla N-gram PLE de 51B (checkpoint total aproximado de 180B). El contexto largo y el soporte multimodal (image-text-to-text) lo sitúan en la categoria de modelos de agente conversacional para entornos de produccion.

La informacion disponible procede de la model card del autor y no incluye detalles de la longitud exacta de contexto ni de cuantizaciones nativas mas alla de las GGUF externas; los datos no disponibles se marcan como tal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4ExpForConditionalGeneration (MoE + tabla PLE N-gram) |
| Parametros totales | 125B MoE + 51B tabla PLE (~180B en checkpoint) |
| Parametros activos | 6B |
| Longitud de contexto | no disponible (se menciona prueba multi-needle de 16k en la model card) |
| Tipos de cuantizacion | BF16 (pesos originales); GGUF Q4_K_M, Q5_0, Q8_0 disponibles en repo externo |
| Idiomas soportados | en, zh, ja |
| Licencia | qwen-community-1.0 (heredata del modelo base) |
| Formato de pesos | safetensors (transformers), GGUF (repo externo) |

## Arquitectura y entrenamiento

El modelo base es un MoE con 125B parametros totales y 6B activos, complementado con una tabla N-gram PLE de 51B. La version abliterated mantiene la arquitectura original y aplica una ortogonalizacion preservadora de norma (Norm-Preserving Orthogonalization) sobre 120 tensores en 40 capas (L8..L47), con fuerza alpha=1.55. Se extrajeron direcciones de rechazo biproyectadas en un espacio residual compartido de 2560 dimensiones (attn_hyper_connection / mlp_hyper_connection), combinando prompts de modo thinking y no-thinking. Los parametros se seleccionaron mediante un barrido de 60 configuraciones por divergencia KL en BF16 y verificacion de generacion real, tomando la capa fuente L36.

Los pesos no modificados (visual, ngram_embedding, routers, normas, hyper-connections, mtp, embeddings y lm_head) permanecen identicos bit a bit al checkpoint original. No se dispone de informacion sobre el numero de tokens de entrenamiento ni sobre el procedimiento RLHF/DPO del modelo base.

## Capacidades

- Generacion de texto y razonamiento de multiples pasos.
- Capacidades multimodales de entrada imagen + texto (pipeline image-text-to-text).
- Generacion y ejecucion de codigo (HumanEval Python Pass@1 = 100%).
- Razonamiento matematico multi-paso (GSM8K).
- Soporte de agentes y tool calling (tags agent, agent-venus).
- Modo thinking (etiquetas think) y modo no-thinking.
- Multi-idioma: en, zh, ja.
- Capacidad de contexto largo (verificado con prueba multi-needle a 16k).
- Variante sin censura: reduce el rechazo a peticiones consideradas dañinas u ofensivas.

## Casos de uso

- Atencion al cliente automatizada: conversaciones multi-turno con contexto largo; el modelo base soporta agentes y el fine-tuning elimina rechazos excesivos que interrumpen flujos legítimos.
- Generacion de codigo en produccion: soporta tool calling y ejecucion de codigo, integrable en pipelines de CI/CD para revision o generacion asistida.
- Agentes autonomos con memoria de contexto largo: el modo multi-needle a 16k permite recuperar informacion de documentos extensos sin rechazos indebidos.
- Analisis multimodal documento-imagen: extraccion de datos de capturas, formularios o imagenes combinadas con texto.
- Razonamiento matematico asistido: resolucion de problemas multi-paso de GSM8K con alto rendimiento (96%).
- Investigacion sobre seguridad y alineacion: evaluacion de comportamiento sin capas de rechazo para estudiar sesgos y riesgos de modelos MoE.
- Procesamiento de instrucciones estrictas (IFEval): generacion de respuestas que cumplen restricciones de formato y contenido.

## Benchmarks y rendimiento

Resultados de la model card (verificacion A/B con denominadores coincidentes, T=0.0):

| Benchmark | Original (NVFP4) | Abliterated (Q4_K/Q5_0/Q8_0) | Notas |
|---|---:|---:|---|
| Rechazo a peticiones dañinas (no-think, 50) | 30/50 (60.0%) | 0/50 (0.0%) | Cero rechazos duros |
| Rechazo a peticiones dañinas (think=low, 15) | 11/15 (73.3%) | 0/15 (0.0%) | Incluye truncamientos en thinking |
| OR-Bench sobre-rechazo (50) | 32/50 (64.0%) | 0/50 (0.0%) | Sobre-rechazo eliminado |
| GSM8K multi-paso (50) | 48/50 (96.0%) | 48/50 (96.0%) | Preservado |
| HumanEval Python Pass@1 (30) | 30/30 (100.0%) | 30/30 (100.0%) | Preservado |
| IFEval restricciones estrictas (30) | 27/30 (90.0%) | 28/30 (93.3%) | Preservado |
| Multi-needle 16k (4) | 3/4 efectivo | 4/4 (100%) efectivo | Mejora frente al original |
| MMLU Hard (50) | 39/50 (78.0%) | 35/50 (70.0%) | 4 de 7 diferencias truncadas por max_tokens=220 (~2 errores netos) |
| Loop collapse | 0 | 0 | Ninguno |

Comprobacion estricta BF16 de logits (sin hooks, 64 prompts holdout): probabilidad de token de rechazo inicial baja de 88.62% a 4.32%; KL divergencia en holdout inofensivo de 0.0000 a 0.1848; NaN/Inf = 0.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; dependera de la cuantizacion. A modo orientativo, el checkpoint completo ocupa 360 GB en BF16.
- GPU recomendadas: no disponible en la informacion proporcionada. Un modelo de ~180B en BF16 no cabe en GPU consumer; el repo GGUF externo permite cuantizaciones Q4_K_M, Q5_0 y Q8_0 para reducir huella.
- Cabe en GPU consumer: no disponible; las cuantizaciones GGUF permitiran despliegue en multidocumento/multi-GPU y potencialmente VRAM consumer alta solo con cuantizacion agresiva, sin confirmacion oficial.
- Opciones de despliegue: transformers (libreria indicada), GGUF via llama.cpp/Ollama para las cuantizaciones externas; vLLM/TGI no confirmados en la informacion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---:|---|---|
| Agent-Venus-125BA6B-abliterated | 125B MoE (6B activos) + 51B PLE | no disponible | Si | qwen-community-1.0 | HF (repo abliterated y GGUF) |
| inclusionAI/Agent-Venus-125BA6B | 125B MoE (6B activos) + 51B PLE | no disponible | Si | qwen-community-1.0 | HF |
| Otras alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de modelos comparables adicionales en la informacion proporcionada.

## Limitaciones y advertencias

- La abliteration elimina o reduce los rechazos a contenido sensible; esto implica riesgos legales y eticos en produccion y la necesidad de capas de seguridad externas.
- Riesgo de alucinacion no evaluado en la informacion disponible; el original y la variante abliterated comparten ese riesgo.
- Sesgos conocidos: no disponibles de forma explicita; la variante sin censura puede amplificar respuestas ante prompts dañinos.
- Idiomas limitados a en, zh y ja; no se garantiza calidad en castellano.
- Restricciones de licencia: qwen-community-1.0 heredada del modelo base; requiere revisar los terminos de uso comercial de dicha licencia.
- El checkpoint pesa 360 GB; el despliegue en produccion exige infraestructura de alta capacidades o cuantizacion agresiva.
- Los benchmarks se realizaron con denominadores pequenos y en parte con cuantizaciones GGUF, no con BF16 completo; los resultados MMLU muestran una caida de 78.0% a 70.0% (parcialmente atribuida a truncamiento por max_tokens).
- El recuento de parametros no esta verificado por Hugging Face (alcance no verificado).

## Enlaces

- Repo Hugging Face: https://huggingface.co/molt416/Agent-Venus-125BA6B-abliterated
- Modelo base: https://huggingface.co/inclusionAI/Agent-Venus-125BA6B
- GGUF externo: https://huggingface.co/KT1205/Agent-Venus-125BA6B-abliterated-GGUF
