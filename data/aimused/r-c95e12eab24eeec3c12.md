# AImused/r-c95e12eab24eeec3c12

## Resumen

Uzhi-Decide-4B es un modelo de decisión calibrada de tipo "System-1" desarrollado por Uzhi AI, obtenido mediante post-entrenamiento a partir de Qwen/Qwen3.5-4B en BF16 sin pérdida. Con 4.659.865.088 parámetros y un pipeline de clasificación de texto, el modelo resuelve un problema muy concreto: tomar decisiones tipadas (elección entre opciones, binarias sí/no y ordinales) con probabilidades calibradas y una latencia muy baja, en lugar de generar texto libre.

Su relevancia actual radica en que combina tres rasgos poco frecuentes en un modelo de 4B: soporte nativo de decisión con anclas de un solo token, profundidad adaptativa mediante salida temprana (early exit) en las capas 12, 16, 20, 24, 28 y 32, y calibración híbrida de temperatura. Según la model card, supera a Qoder Decision Lite 1 (82.1 compuesto / 81.0 capacidad) en JevBench Public-231 incluso sobre vLLM stock sin early exit, y alcanza 86.06 compuesto en FP8 con el motor Uzhi-Decide.

El modelo está pensado para entornos edge con requisitos de latencia, como enrutamiento, guardarraíles y clasificación de alta frecuencia. Solo declara soporte para inglés y chino, y su licencia es Apache-2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen/Qwen3.5-4B (finetune en BF16 sin pérdida); no se detalla si es densa o MoE |
| Parámetros totales | 4.659.865.088 (metadatos de pesos del Hub) |
| Parámetros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | BF16 (8,8 GB), FP8 (menos de 5 GB); no se detallan GGUF ni otras |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (transformers), repo de 9,3 GB; `tie_word_embeddings = true`, `visual_keys = 0`, `all_finite = true` |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B y se post-entrena mediante un finetune en BF16 sin pérdida, con integración de pesos fusionados en safetensors de 8,8 GB. La model card no documenta el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO; esa información no está disponible. Sí documenta una arquitectura de decisión especializada con tres primitivas soportadas: `choice` (de 2 a 255 opciones en una sola pasada mediante anclas de token único en mayúsculas A..Z, AA..JU), `noul` binario con salida `{"no": 1-p, "yes": p}` y `score` ordinal con distribución 0..K-1 y `ordinal_ev`.

La innovación técnica más destacable es el mecanismo de registros latentes nativos en prefill: K = 8 registros de token único nativos sin uso (IDs 248060..248065 y 248072..248073) dentro de etiquetas think. Sobre esa base, el motor Uzhi-Decide aplica salida temprana desacoplada con T=1.0 canónico a través de las capas [12, 16, 20, 24, 28, 32], más un escalado de temperatura híbrido (OOD y de contexto) estrictamente preservador del orden, con `calibration.json` incluido en el repo.

El entrenamiento incorpora un cortafuegos de fuga cero: descontaminación automática por 8-gramas contra JevBench (público y sellado), DI-0.3, Route A/B, JudgeBench, RewardBench 2 y Google FACTS, con `final_leaks_in_kept = 0`, `public_split_trained = false` y `public_split_calibrated = false`. El SHA-256 del adaptador fuente es `cc239bab3c0017b0c140f36272621e74a4d94a3e4d5c3908cdf978ab2c68ae86`.

## Capacidades

- Clasificación de texto tipada: elección entre 2 y 255 opciones en una sola pasada con anclas de un solo token.
- Decisión binaria calibrada (`noul`) con probabilidad explícita `{"no": 1-p, "yes": p}`.
- Puntuación ordinal con distribución 0..K-1 y valor esperado ordinal (`ordinal_ev`).
- Probabilidades calibradas (ECE informado de 0,0232 en el perfil con early exit y calibración híbrida).
- Profundidad adaptativa por salida temprana a nivel de capa (capas 12 a 32), con modo estándar de una pasada sin early exit.
- Uso de registros latentes nativos en prefill dentro de etiquetas think (K = 8).
- Compatibilidad con vLLM stock (v0.17.1) sin runtime personalizado.
- Soporte multilingüe limitado a inglés y chino.
- Capacidad de deliberación selectiva en «micro-ráfaga» de hasta 48 tokens para ítems de alta incertidumbre (perfil `tele_48`).
- No se documentan capacidades de visión, audio, tool calling ni agentes multi-paso.

## Casos de uso

- Enrutamiento de consultas en producción: el modelo puede decidir en una sola pasada a qué agente o flujo enviar cada petición, usando la primitiva `choice` con opciones codificadas como anclas de token único, lo que reduce coste frente a un LLM generativo.
- Guardarraíles de contenido y seguridad: con salida binaria calibrada `{"no": 1-p, "yes": p}` y umbral ajustable, se integra en pipelines que necesitan decisiones rápidas y auditables con probabilidad explícita.
- Moderación y clasificación de tickets: la primitiva ordinal `score` permite asignar severidad o prioridad en una escala 0..K-1 con valor esperado, adecuada para colas de soporte de alto volumen.
- Despliegue edge con recursos limitados: con pesos FP8 por debajo de 5 GB, el modelo cabe en GPUs de consumo y en nodos perimetrales donde no es viable servir un modelo generativo.
- Evaluación de calidad de respuestas LLM (recompensa en línea): la salida calibrada funciona como juez ligero para puntuar salidas de otros modelos con coste reducido y latencia de milisegundos por decisión.
- Clasificación en streams de alta frecuencia: el perfil `tele_48` concentra deliberación extra (hasta 48 tokens) solo en el 14,7 % de los ítems de mayor incertidumbre, manteniendo un rendimiento aproximado de 18,60 decisiones por segundo en BF16 con vLLM stock.
- Auditoría previa a un verificador profundo: actúa como sistema rápido que descarta o escala casos al auditor System-2 (Uzhi-Verify-9B) según la incertidumbre estimada.

## Benchmarks y rendimiento

Resultados certificados en JevBench Public-231 (0 fugas; adaptador `uzhi_decide` verificado, 0 violaciones y 0 avisos) según la model card:

| Perfil de ejecución | Runtime / cuantización | Precisión (Public-231) | Inteligencia | Calibración | Capacidad | Compuesto | Rendimiento / notas |
|---|---|---|---|---|---|---|---|
| vLLM 1-Pass sin early exit | vLLM v0.17.1 stock, FP8 | 81,82 % (189/231) | 75,38 (+5,08 frente a Qoder) | — | — | 82,28 (All+TVD) / 83,42 (ECE) | Supera a Qoder Lite 1 (82,1) sin runtime propio |
| vLLM 1-Pass sin early exit | vLLM v0.17.1 stock, BF16 | 80,95 % (187/231) | — | — | 81,32 | 82,85 (ECE) | 18,60 dec/s; 12,42 s para los 231 ítems |
| Full-32L + calibración híbrida | vLLM FP8 + Hybrid Cal | 80,95 % | — | ECE_hard = 0,0440 | — | 82,99 (FP8 Hard+TVD) / 85,33 (FP8 ECE) | Supera 82,1 incluso bajo Hard+TVD |
| EE Strict TV<=0.05 + híbrida (L = 27,71) | Uzhi-Decide Engine, BF16 | 80,52 % (186/231) | — | 95,36 (ECE = 0,0232) | 84,52 (+3,52 frente a Lite 1) | 82,45 (All+TVD) / 84,84 (ECE) | Early exit adaptativo con T=1.0 |
| EE Strict TV<=0.05 + híbrida (L = 27,71) | Uzhi-Decide Engine, FP8 | 80,52 % (186/231) | — | 95,36 (ECE = 0,0232) | 84,52 (+3,52 frente a Lite 1) | 83,61 (All+TVD) / 86,06 (ECE) / 82,73 (Hard+TVD) | Media geométrica v13: 86,58 |
| Micro-ráfaga selectiva `tele_48` (14,7 %) | Uzhi-Decide Engine | 82,68 % (191/231) | 76,51 | — | — | — | Deliberación selectiva de hasta 48 tokens |
| Qoder Decision Lite 1 (referencia externa) | Externo | — | — | — | 81,0 | 82,1 | Ancla externa de tabla comparativa |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar de propósito general en la información disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 8,8 GB en BF16 y menos de 5 GB en FP8 para los pesos; no se detalla el consumo adicional de KV cache.
- GPUs recomendadas: vLLM v0.17.1 stock es el runtime documentado y funciona con FP8 o BF16; lo más razonable, por tamaño de memoria, son GPUs con al menos 10 GB en BF16 o 8 GB en FP8, como A100, H100, L40S o RTX 4090. No se especifican combinaciones de tensor parallel.
- GPU de consumo: cabe en GPUs de consumo con 10 GB o más de VRAM en BF16, como RTX 3090, RTX 4090 o RTX 5080; en FP8 se reduce por debajo de 5 GB, si bien la disponibilidad de FP8 en Consumer/showcase depende de la arquitectura (Ada Lovelace y posteriores).
- Opciones de despliegue: vLLM stock (línea de comandos del quickstart truncada en la información disponible), transformers y el runtime Uzhi-Decide Engine para early exit. No se mencionan llama.cpp, Ollama, TGI ni GGUF.
- Latencia y throughput: 18,60 decisiones/s en BF16 con vLLM 1-pass (12,42 s para 231 ítems); en el perfil con early exit, longitud media de capas L = 27,71 sobre 32. El resto de cifras de latencia y throughput no están disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (JevBench Public-231) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Uzhi-Decide-4B | 4,66B | No disponible | 82,28–86,06 compuesto según perfil; 80,95–82,68 % precisión | Apache-2.0 | Hugging Face, vLLM, transformers |
| Qoder Decision Lite 1 | No disponible | No disponible | 82,1 compuesto / 81,0 capacidad | No disponible | Referencia externa citada en la model card |
| Uzhi-Decide-9B | No disponible (9B según nombre) | No disponible | No disponible en esta ficha | Apache-2.0 | Hugging Face; incluye visión multimodal nativa con 333 pesos de visión |
| Qwen/Qwen3.5-4B (base) | Similar (base del finetune) | No disponible | No disponible | No disponible en esta ficha | Hugging Face |

## Limitaciones y advertencias

- El modelo está especializado en decisión tipada; no es un modelo generativo de propósito general y no se documentan capacidades de texto libre, código, matemáticas ni agentes.
- Idiomas: solo inglés y chino. Un uso en castellano u otros idiomas no está validado.
- Sesgos conocidos: no se documentan sesgos específicos en la información disponible, aunque hereda los del modelo base Qwen/Qwen3.5-4B.
- Riesgo de alucinación: reducido en su dominio, porque la salida es una etiqueta o probabilidad y no texto generado, pero la calidad depende de la calibración `calibration.json` y del adaptador `uzhi_decide`.
- Requisito de integración: las métricas certificadas asumen el adaptador `uzhi_decide` verificado; otros adaptadores o formatos de prompt pueden degradar la precisión y la calibración.
- La línea de quickstart y otros detalles operativos de la model card aparecen truncados en la información disponible; conviene consultar el repo para instrucciones de servicio.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero conviene verificar los términos del modelo base Qwen/Qwen3.5-4B por si imponen condiciones adicionales.
- En producción, la salida early exit requiere el runtime Uzhi-Decide Engine; con vLLM stock solo están documentados los perfiles sin early exit.
- Uso recomendado en tareas de decisión de alta criticidad con umbrales explícitos de confianza y supervisión humana, no como única fuente en decisiones irreversibles.

## Enlaces

- https://huggingface.co/AImused/r-c95e12eab24eeec3c12
- https://huggingface.co/Qwen/Qwen3.5-4B
- https://huggingface.co/Uzhi-AI/Uzhi-Decide-4B
- https://huggingface.co/Uzhi-AI/Uzhi-Decide-9B
- https://huggingface.co/datasets/Uzhi-AI/Uzhi-Decide-DI03-Runs
- https://huggingface.co/Uzhi-AI/Uzhi-Verify-9B
