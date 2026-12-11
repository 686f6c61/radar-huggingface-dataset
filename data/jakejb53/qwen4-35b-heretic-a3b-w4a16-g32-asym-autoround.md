# jakejb53/Qwen4-35B-heretic-A3B-W4A16-G32-asym-AutoRound

## Resumen

Qwen4-35B-heretic-A3B-W4A16-G32-asym-AutoRound es una cuantización de 4 bits del modelo jakejb53/Qwen4-35B-A3B-heretic, que a su vez es una versión "decensored" (abliterated) del Qwen/Qwen4-35B-A3B del equipo Qwen. El autor, jakejb53, aplica una ablación de rangos arbitrarios (ARA) mediante la herramienta Heretic v2.2.0.dev0 para eliminar el comportamiento de rechazo del modelo original, y después cuantiza los expertos enrutados del MoE con AutoRound (SignRoundV2 con inicialización NeUQI) en formato W4A16 asimétrico con grupos de 32 pesos.

El modelo es un MoE multimodal de tipo image-text-to-text con 28.911.376.275 parámetros totales según los safetensors, arquitectura identificada como qwen4_moe, que combina capas de atención lineal (Gated DeltaNet) con capas de atención dispersa, además de una torre de visión y una cabeza MTP. El objetivo declarado de la cuantización es mantener la máxima precisión y soportar contextos de más de 500K tokens con 4 peticiones concurrentes sobre 2x RTX 3090 usando vLLM.

Es relevante porque demuestra un flujo reproducible de ablación de rechazos combinado con cuantización de precisión mixta muy agresiva (4,6 bits por peso cuantizado, 9,6 bits efectivos por parámetro), reduciendo el peso en disco de 106 GiB en BF16 a 63 GiB, lo que permite desplegar un MoE de casi 29B parámetros en hardware de consumo dual-GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen4_moe (MoE híbrido: atención lineal Gated DeltaNet + atención dispersa con indexador) |
| Parametros totales | 28.911.376.275 |
| Parametros activos | no disponible (A3B sugiere ~3B activos, no confirmado en la información) |
| Longitud de contexto | 524.288 tokens (configurado en vLLM; el autor indica soporte de 500K+) |
| Tipos de cuantizacion | W4A16 asimétrico, grupo 32, escalas FP16; ~4,6 bits por peso cuantizado; 9,6 bits efectivos por parámetro |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (packing_format auto_round:auto_awq, quant_method auto-round) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con arquitectura híbrida: 30 capas de atención lineal basada en Gated DeltaNet y 10 capas de atención dispersa con su propio indexador, más componentes de hyper-connection mixers, proyecciones PLE y normas. Incluye un experto compartido, router (mlp.gate) y shared_expert_gate, una tabla n-gram de 128 shards (38 GiB), torre de visión, embeddings, lm_head y una cabeza MTP (797 tensores, 1,6 GB) para decodificación especulativa multi-token. Los expertos enrutados suman 30.720 módulos de proyección (40 × 256 × 3: gate_proj, up_proj, down_proj).

La cuantización se aplica únicamente a los expertos enrutados; el resto de componentes (atención lineal, atención dispersa, router, experto compartido, tabla n-gram, embeddings, lm_head, torre de visión y cabeza MTP) permanece en BF16. Se usaron 512 muestras de calibración de 2.048 tokens (256 de ultrachat_200k, 192 de OpenCodeInstruct y 64 de pile-10k), renderizadas con el tokenizador nativo de Qwen4 a reasoning effort high, con 600 iteraciones de ajuste por bloque, batch size 8 y learning rate 1/600 con decaimiento lineal. La ablación ARA se aplicó entre las capas 19 y 36 con neighbor_count 9 y pesos de preservación/steering especificados en la model card.

## Capacidades

- Generación de texto y razonamiento multimodal (pipeline image-text-to-text): acepta imágenes y texto como entrada.
- Razonamiento multi-paso con modo thinking, configurable mediante reasoning_effort (high en la configuración recomendada) y preserve_thinking.
- Tool calling / function calling nativo, con parser dedicado (tool-call-parser qwen4) en vLLM.
- Capacidades de agente: enable-auto-tool-choice y reasoning-parser qwen4 en el despliegue recomendado.
- Generación de código (el calibrado incluye OpenCodeInstruct, lo que sugiere entrenamiento/ajuste en código).
- Contexto largo: hasta 524.288 tokens configurados, con prefix caching habilitado.
- Decodificación especulativa mediante cabeza MTP (multi-token prediction).
- Comportamiento sin rechazos: 0/100 rechazos reportados frente a 50/100 del modelo original.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Procesamiento de documentos largos con imágenes: el modelo puede ingerir hasta 524.288 tokens de contexto, lo que permite analizar informes, contratos o expedientes completos junto con sus figuras y tablas en una sola pasada.
- Agentes autónomos con tool calling: el soporte nativo de function calling y el parser qwen4 en vLLM permiten construir agentes que encadenan llamadas a APIs, búsqueda web y ejecución de código dentro de un bucle de razonamiento multi-paso.
- Asistencia de código en producción: su calibración con OpenCodeInstruct y su capacidad de tool calling lo hacen adecuado para integrarse en pipelines de CI/CD como revisor de parches o generador de tests, con contexto suficiente para incluir el repositorio relevante.
- Investigación sobre alineación y seguridad: al ser una versión abliterated con métricas de rechazo y divergencia KL documentadas, sirve como caso de estudio reproducible para analizar cómo la ablación afecta al comportamiento de rechazo y a la fidelidad respecto al modelo original.
- Despliegue en hardware de consumo: con 63 GiB en disco y cuantización W4A16, es viable en configuraciones de 2x RTX 3090 con 4 peticiones concurrentes, útil para prototipado y demos locales sin clúster.
- Generación de contenido creativo sin restricciones: el modelo está pensado para escenarios donde el filtrado de rechazo del modelo original resulta limitante (ficción, guiones, role-play), aunque con las advertencias de seguridad correspondientes.
- Análisis de imágenes en flujos de atención al cliente: la torre de visión en BF16 permite describir capturas, tickets con imágenes o diagramas dentro de conversaciones multi-turno con contexto largo.

## Benchmarks y rendimiento

| Metrica | Este modelo | Qwen/Qwen4-35B-A3B (original) |
|---|---|---|
| Rechazos | 0/100 | 50/100 |
| Divergencia KL | 0,0440 | 0 (por definición) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- Peso en disco: 63 GiB (68 GB) frente a 106 GiB (113,7 GB) en BF16.
- VRAM estimada para inferencia: no disponible de forma explícita; el objetivo declarado del autor es funcionar con 4 peticiones concurrentes sobre 2x RTX 3090 (48 GB de VRAM total), lo que sugiere un consumo en torno a esa cifra con caché KV en nvfp4 o fp8.
- GPU recomendadas: 2x RTX 3090 como configuración objetivo; GPUs profesionales (A100, H100) no mencionadas en la información.
- Cabe en GPU de consumo: sí, según el objetivo del autor (2x RTX 3090).
- Opciones de despliegue: vLLM (imagen vllm/vllm-openai:qwen4) con --trust-remote-code, --max-model-len 524288, --enable-prefix-caching, --kv-cache-dtype nvfp4 (o fp8 en sistemas sin soporte nvfp4) y --attention-config.indexer_kv_dtype fp8. Otros motores (llama.cpp, Ollama, TGI) no se mencionan en la información.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rechazos | Licencia | Formato |
|---|---|---|---|---|---|
| Este modelo (W4A16 AutoRound) | 28,9B | 524.288 | 0/100 | apache-2.0 | safetensors 4-bit |
| jakejb53/Qwen4-35B-A3B-heretic (BF16) | no disponible | no disponible | no disponible | apache-2.0 | safetensors BF16 |
| Qwen/Qwen4-35B-A3B (original) | no disponible | no disponible | 50/100 | no disponible en la información | no disponible |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Modelo "decensored"/abliterated: la eliminación del comportamiento de rechazo implica que puede generar contenido NSFW o potencialmente dañino; el repositorio está marcado como not-for-all-audiences.
- Divergencia KL de 0,0440 respecto al modelo base: existe una degradación medible de la distribución original, con posible pérdida de capacidades o aumento de alucinaciones en dominios sensibles.
- La cuantización solo afecta a los expertos enrutados; el resto en BF16 eleva el peso total y puede limitar el ahorro de VRAM frente a cuantizaciones completas.
- Idiomas soportados no documentados; no se garantiza cobertura multilingüe más allá del modelo base.
- Riesgo de alucinación inherente a modelos de lenguaje, agravado por la ablación y por la cuantización de 4 bits.
- La licencia apache-2.0 se hereda del modelo base, pero el uso comercial de una versión abliterated puede conllevar riesgos reputacionales y de cumplimiento según la jurisdicción.
- Dependencia de vLLM con --trust-remote-code y de la imagen específica vllm/vllm-openai:qwen4; otros motores no están validados.
- El contexto de 524.288 tokens requiere caché KV en nvfp4 o fp8 y hardware compatible; en sistemas sin nvfp4 el rendimiento puede degradarse.
- El modelo tiene pocas descargas (105) y likes (2), por lo que la validación comunitaria es escasa.

## Enlaces

- Hugging Face: https://huggingface.co/jakejb53/Qwen4-35B-heretic-A3B-W4A16-G32-asym-AutoRound
- Modelo base (heretic): https://huggingface.co/jakejb53/Qwen4-35B-A3B-heretic
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Heretic: https://heretic-project.org
- Blog Qwen3.8 (citado en la model card): https://qwen.ai/blog?id=qwen3.8
- Dataset de calibración: https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k
- Dataset de calibración: https://huggingface.co/datasets/nvidia/OpenCodeInstruct
- Dataset de calibración: https://huggingface.co/datasets/NeelNanda/pile-10k
