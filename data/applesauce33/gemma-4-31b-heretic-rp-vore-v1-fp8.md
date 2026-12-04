# applesauce33/Gemma-4-31B-Heretic-RP-Vore-v1-FP8

## Resumen

Gemma-4-31B-Heretic-RP-Vore-v1-FP8 es una cuantización de precisión reducida del modelo applesauce33/Gemma-4-31B-Heretic-RP-Vore-v1, un ajuste fino de Gemma 4 de 31B orientado a roleplay y escritura creativa de ficción adulta. Lo publica el usuario applesauce33 y deriva de una cadena de ajustes sobre la base Ilya626/gemma-4-31B-it-SDFT-Heretic-RP, que a su vez parte de Gemma 4 31B en su variante instruct. El modelo está pensado exclusivamente para generación de texto conversacional y narrativo sin restricciones de contenido, con contenido explícito NSFW (18+).

La relevancia de esta ficha concreta es la cuantización: emplea un esquema FP8 E4M3 con bloques de 128x128 y escalas dinámicas de activación, lo que reduce el peso de ~61,4 GB en BF16 a ~31,5 GB y permite servir el modelo en una sola GPU de 48 GB o en dos RTX 5090 con paralelismo de tensores. Según el autor, la decodificación es aproximadamente el doble de rápida que en BF16 con una pérdida de calidad casi nula.

El modelo cuenta con 30.697.345.340 parámetros reales según safetensors, soporta una longitud de contexto declarada de hasta 122.880 tokens en la configuración de vLLM y expone un modo de razonamiento (thinking) controlable mediante el parámetro enable_thinking. La licencia declarada es Apache-2.0. No se han publicado resultados de benchmarks en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso basado en Gemma 4 31B (attention global con num_kv_heads = 4) |
| Parametros totales | 30.697.345.340 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | Hasta 122.880 tokens en la configuración de vLLM indicada por el autor |
| Tipos de cuantizacion | FP8 E4M3 blockwise 128x128 con escalas dinámicas; también existe BF16 y GGUF Q6_K en repos separados |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (FP8 blockwise); GGUF disponible en repo aparte |

## Arquitectura y entrenamiento

El modelo es un transformer denso de 31B parámetros derivado de Gemma 4, con atención global que emplea num_kv_heads = 4, lo que restringe el paralelismo de tensores a TP=1, TP=2 o TP=4. La cuantización FP8 afecta a las 410 proyecciones lineales del modelo de lenguaje (q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj, down_proj), mientras que embed_tokens, lm_head, las normalizaciones RMSNorm/LayerNorm y los pesos layer_scalar se mantienen en BF16. Las activaciones se cuantizan de forma dinámica y los pesos usan escalas por bloque de 128x128 en FP32.

El ajuste fino original se realizó con LoRA en BF16 (r=64, alpha=64) sobre las 410 capas lineales, lo que supone 489,7 millones de parámetros entrenables (1,57% del total). El dataset partió de 54.631 historias en bruto, reducidas a 52.495 tras limpieza y deduplicación, puntuadas por un LLM y filtradas a 10.153 historias únicas, empaquetadas en 55.967.730 tokens de Gemma 4 (6.832 secuencias de 8.192 tokens más 66 secuencias de validación reservadas). El entrenamiento fue de 1,0 epoch (427 pasos, 131.072 tokens por paso, lr coseno de 3,0e-5, adamw_8bit, Liger fused CE con softcap 30,0) y el LoRA se fusionó con una fuerza de 0,70 mediante acumulación en FP32. La pérdida de validación reservada descendió de 2,495 al 20% a 2,422 al 100%, sin señales de sobreajuste.

## Capacidades

- Generación de texto narrativo y conversacional de formato largo, orientada a roleplay multi-turno y escritura creativa de ficción adulta.
- Modo de razonamiento (thinking) activable o desactivable mediante enable_thinking en el chat template; el autor menciona etiquetas think como parte del formato interno.
- Condicionamiento por etiquetas (tag steering): admite una línea Tags: con etiquetas separadas por comas para dirigir el contenido generado.
- Soporte nativo de plantilla de chat de Gemma 4 con envoltorio de turnos y enmascaramiento de prefijo -100 durante el entrenamiento.
- Capacidad de generación de imagen a texto declarada en las etiquetas del repo (image-text-to-text), aunque la model card no detalla el pipeline multimodal.
- Integración con vLLM, SGLang y Transformers sin flags de cuantización adicionales; compatible con SillyTavern.
- No se documentan capacidades de tool calling, function calling, agentes multi-paso, matemáticas avanzadas ni audio en la información disponible.

## Casos de uso

- Roleplay conversacional en SillyTavern: el modelo está ajustado específicamente para sesiones de rol multi-turno con personajes y lorebooks, y su ventana de contexto de hasta 122.880 tokens permite mantener historiales largos sin truncar la memoria de la conversación.
- Escritura creativa de ficción adulta: el ajuste sobre 10.153 historias curadas y el condicionamiento por etiquetas permiten generar narrativa coherente con tropos concretos indicados en la Author's Note o el Lorebook.
- Servicio de inferencia en una sola GPU de 48 GB: con el formato FP8 de ~31,5 GB, un RTX 6000 Ada, L40S o RTX PRO 6000 puede servir el modelo con vLLM y prefix caching, adecuado para despliegues de un solo inquilino o pequeños equipos.
- Despliegue en dos RTX 5090 con TP=2: el autor reporta ~90+ tokens por segundo, lo que hace viable la generación interactiva en hardware de consumo de gama alta para prototipos y demos.
- Generación local con llama.cpp u Ollama: la variante GGUF Q6_K de ~25,5 GB cabe en una RTX 5090 de 32 GB y permite inferencia offline en estaciones de trabajo sin GPU de centro de datos.
- Investigación sobre alineación y contenido sin censura: al ser un fine-tune "heretic" sin restricciones, sirve para estudiar comportamiento de modelos sin RLHF restrictivo, siempre en entornos controlados y con fines de investigación.
- Evaluación de cuantización FP8: el repo permite comparar la fidelidad de la cuantización blockwise 128x128 frente al BF16 original en tareas de generación creativa larga.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor únicamente reporta la curva de pérdida de validación reservada (2,495 al 20% hasta 2,422 al 100%) y una estimación de decodificación aproximadamente 2 veces más rápida en FP8 que en BF16, junto con ~90+ tokens por segundo en dos RTX 5090 con TP=2.

## Requisitos de hardware

- VRAM estimada: ~31,5 GB para los pesos FP8; con overhead de KV cache y activaciones, el autor recomienda GPUs de 48 GB, 80 GB o 96 GB para servicio en una sola tarjeta.
- GPUs recomendadas: RTX 6000 Ada (48 GB), RTX PRO 6000, L40S, H100, H200 para servicio en una GPU; 2x RTX 5090 (64 GB totales, TP=2) para hardware de consumo de gama alta.
- Cabe en consumer GPU: sí, en una RTX 5090 de 32 GB usando la variante GGUF Q6_K (~25,5 GB); en FP8 requiere al menos 48 GB o dos GPUs.
- Opciones de despliegue: vLLM, SGLang, Hugging Face Transformers, llama.cpp, KoboldCpp, LM Studio y Ollama (estas tres últimas con el GGUF).
- Paralelismo de tensores: solo TP=1, TP=2 o TP=4 por la restricción num_kv_heads = 4.
- Nota de compatibilidad: en GPUs Blackwell con CUDA del sistema anterior a 13.0, el autor indica prefijar VLLM_USE_DEEP_GEMM=0 para usar los kernels FP8 CUTLASS/Triton integrados en vLLM.
- Latencia y throughput: ~90+ tokens por segundo en 2x RTX 5090 con TP=2 según el autor; no se aportan cifras para otras configuraciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Gemma-4-31B-Heretic-RP-Vore-v1-FP8 (este) | 30,7B | hasta 122.880 | Apache-2.0 | safetensors FP8 | Roleplay NSFW, cuantización FP8 blockwise |
| Gemma-4-31B-Heretic-RP-Vore-v1 (BF16) | 30,7B | no disponible | Apache-2.0 | safetensors BF16 | Mismo modelo sin cuantizar, ~61,4 GB |
| Gemma-4-31B-Heretic-RP-Vore-v1-GGUF (Q6_K) | 30,7B | no disponible | Apache-2.0 | GGUF | Misma familia para llama.cpp/Ollama, ~25,5 GB |
| Ilya626/gemma-4-31B-it-SDFT-Heretic-RP | no disponible | no disponible | Apache-2.0 | no disponible | Modelo base del ajuste |

No se dispone de datos de benchmarks que permitan comparar rendimiento con alternativas de la misma categoría.

## Limitaciones y advertencias

- Contenido explícito NSFW (18+): el modelo está entrenado sobre ficción adulta y tropos de vore; no es apto para uso general ni para menores, y el repo está marcado como not-for-all-audiences.
- Riesgo de alucinación: al ser un fine-tune creativo sin datos de benchmarks, no hay garantías de fidelidad factual en tareas de conocimiento.
- Idioma: solo se declara inglés; el rendimiento en castellano u otros idiomas no está documentado.
- Licencia: Apache-2.0 permite uso comercial, pero el contenido generado y el contexto de roleplay adulto pueden incumplir políticas de plataformas o normativas locales.
- Sesgos: al entrenarse sobre un corpus curado de ficción adulta, puede reproducir sesgos de género, violencia y tropos de nicho.
- Cuantización: aunque el autor la describe como casi sin pérdida, la cuantización FP8 introduce degradación no medida frente al BF16, especialmente en generaciones largas.
- Restricciones técnicas: el paralelismo de tensores está limitado a TP=1, 2 o 4; en Blackwell con CUDA antiguo hay que desactivar DeepGEMM.
- Sin soporte documentado de tool calling, agentes ni matemáticas; no debe usarse como modelo de propósito general en producción empresarial.

## Enlaces

- Repositorio Hugging Face (FP8): https://huggingface.co/applesauce33/Gemma-4-31B-Heretic-RP-Vore-v1-FP8
- Repositorio Hugging Face (BF16): https://huggingface.co/applesauce33/Gemma-4-31B-Heretic-RP-Vore-v1
- Repositorio Hugging Face (GGUF Q6_K): https://huggingface.co/applesauce33/Gemma-4-31B-Heretic-RP-Vore-v1-GGUF
- Modelo base del ajuste: https://huggingface.co/Ilya626/gemma-4-31B-it-SDFT-Heretic-RP
