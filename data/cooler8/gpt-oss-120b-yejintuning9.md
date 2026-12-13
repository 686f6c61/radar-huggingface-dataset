# cooler8/gpt-oss-120b-yejintuning9

## Resumen
`cooler8/gpt-oss-120b-yejintuning9` es un ajuste fino (fine-tune) del modelo `openai/gpt-oss-120b`, publicado por el usuario cooler8 sobre la base Apache-2.0 de OpenAI. Se trata de un modelo de arquitectura Mixture-of-Experts (MoE) con unos 116.829 millones de parámetros totales y aproximadamente 5.100 millones activos por token, distribuidos en 36 capas y 128 expertos por capa. El objetivo del ajuste es mejorar el razonamiento y el seguimiento de instrucciones en coreano, orientado a la pista K-AI Large Model (>30B) de un leaderboard coreano.

El modelo combina una destilación multi-profesor (con modelos como ActionPower-ELLI-v3 y Qwen3.5-397B-A17B-FP8, ambos permisivos) con técnicas de RLVR (aprendizaje por refuerzo con recompensa verificable) como CISPO y GSPO, y una etapa de fusión ortogonal por experto (Gram-Schmidt) de varios adaptadores. El resultado declarado por el autor es una mejora en métricas internas de evaluación (eval8 kai7_strict de 0,6045) y en el benchmark coreano SNU Ko-IFEval (0,9064 estricto). Es relevante para quienes necesitan un modelo de razonamiento especializado en coreano con licencia permisiva y despliegue sobre la arquitectura gpt-oss.

El checkpoint se distribuye en formato MXFP4 nativo (cuantización de 4 bits), con un tamaño de repositorio de 65,3 GB en safetensors, y mantiene los routers MoE congelados respecto al modelo base para preservar el comportamiento nativo de enrutamiento.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), 36 capas, 128 expertos por capa, formato Harmony |
| Parámetros totales | 116.829.156.672 (~116,8 B) |
| Parámetros activos | ~5,1 B por token |
| Longitud de contexto | no disponible |
| Tipos de cuantización | MXFP4 nativo (4 bits), BF16 en proyecciones de atención; pesos en 8-bit según tags |
| Idiomas soportados | coreano (ko), inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (checkpoint MXFP4, 15 shards, ~60,77 GiB) |

## Arquitectura y entrenamiento
El modelo parte de la arquitectura gpt-oss de OpenAI: un transformer MoE con 36 capas, 128 expertos por capa y enrutamiento por token. El ajuste congela completamente los 36 routers MoE (`lr_router = 0.0`) para evitar la deriva de enrutamiento, y adapta las 144 proyecciones de atención en BF16, los sesgos de los 4.608 expertos y los propios 4.608 expertos MoE en MXFP4 mediante una pasada única de repacking L2-óptimo desde el checkpoint original, sin doble cuantización.

El entrenamiento se estructura en dos etapas. La primera es un SFT (ajuste supervisado) de destilación multi-profesor con pesos ancla: ActionPower-ELLI-v3 (11.777 filas verificadas), Qwen3.5-397B-A17B-FP8 (2.107 filas) y anclas nativas de gpt-oss-120b en formato Harmony (7.095 filas, 33,8% del total). La segunda etapa fusiona cuatro adaptadores RLVR (CISPO2, CISPO-4K, G6-ReMix-RLVR v2 y G8A-RECAP+POPO-CISPO-4K) mediante ortogonalización de Gram-Schmidt por experto y por matriz de atención, en FP32, para eliminar componentes correlacionados antes del repacking final. Se aplicó también una curación de longitud de pensamiento (COPD) y un filtro estricto de fuga de chino/CJK y de contaminación de benchmarks (0 de 1.170.030 coincidencias de 13-gramas).

## Capacidades
- Generación de texto y razonamiento multi-paso, con modo de pensamiento conciso (effort=medium fijado).
- Razonamiento especializado en coreano: lingüística KoBALT, licencias profesionales, KMMLU, Com2-Ko y cultura coreana.
- Razonamiento STEM y matemáticas de varios pasos (aportado por el profesor Qwen3.5-397B).
- Cumplimiento del formato Harmony nativo de gpt-oss (etiquetas de rol y de pensamiento).
- Seguimiento de instrucciones en coreano (IFEval-Ko) y razonamiento narrativo (Ko-MuSR).
- Soporte de conversación multi-turno (pipeline text-generation, conversational).
- Capacidades de tool calling / function calling heredadas del modelo base gpt-oss (no detalladas explícitamente en la model card).
- Capacidades de agente y razonamiento multi-paso (heredadas del base; no verificadas en la ficha).

## Casos de uso
- Atención al cliente en coreano: el modelo gestiona conversaciones multi-turno con formato Harmony y buen seguimiento de instrucciones (IFEval-Ko), adecuado para asistentes de soporte en empresas coreanas.
- Evaluación de licencias profesionales y exámenes coreanos: entrenado específicamente con datos de licenciatura y KMMLU, sirve para generar explicaciones y resolver preguntas de oposiciones técnicas.
- Razonamiento STEM en coreano: resolución de problemas de matemáticas y ciencia de varios pasos, útil en plataformas educativas.
- Generación de contenido cultural coreano: gracias a los datos de cultura coreana del profesor ELLI-v3, puede redactar material divulgativo o educativo adaptado al contexto local.
- Asistente de código y pipelines: hereda del base gpt-oss las capacidades de generación de código y tool calling, integrable en flujos de CI/CD (requiere validación propia, no documentada en la ficha).
- Investigación en destilación y RLVR: el checkpoint y la receta detallada (fusión ortogonal, routers congelados) sirven como referencia reproducible para estudiar MoE con enrutamiento fijo.
- Despliegue con licencia permisiva: al ser Apache-2.0, puede integrarse en productos comerciales sin restricciones de licencia del modelo base.

## Benchmarks y rendimiento
La model card reporta métricas internas del autor (eval8 kai7_strict y SNU Ko-IFEval), no benchmarks estándar públicos verificables de forma independiente. Se recogen tal cual, sin inventar cifras:

| Métrica | Valor declarado |
|---|---|
| eval8 kai7_strict | 0,6045 |
| target4_mean | 0,7278 |
| SNU Ko-IFEval (estricto) | 0,9064 |
| SNU Ko-IFEval (mean4) | 0,9289 |
| Harmony final rate | 100,0% |
| Comparación con versión previa (yejintuning3) | 0,5946 |
| Comparación con fusión lineal naive | 0,5983 (mejora de +0,62 pp) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware
- VRAM estimada: el checkpoint MXFP4 ocupa ~60,77 GiB en disco; en inferencia se requiere al menos ~65-70 GB de VRAM para cargar los pesos en 4 bits sin offload.
- GPU recomendadas: H100 80 GB, A100 80 GB o múltiples GPU de 48 GB (A6000, L40S) con tensor parallelism.
- No cabe en GPU de consumo individual (RTX 4090 24 GB) sin cuantización adicional agresiva y offload a CPU/RAM.
- Opciones de despliegue: vLLM, TGI y llama.cpp/Ollama (soporte de MXFP4 variable; verificar compatibilidad con gpt-oss).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| cooler8/gpt-oss-120b-yejintuning9 | 116,8 B (5,1 B activos) | no disponible | Apache-2.0 | Fine-tune coreano con RLVR y fusión ortogonal |
| openai/gpt-oss-120b (base) | 116,8 B (5,1 B activos) | no disponible | Apache-2.0 | Modelo original sin especialización coreana |
| Qwen3.5-397B-A17B-FP8 | 397 B (17 B activos) | no disponible | Apache-2.0 | Profesor usado en la destilación; mayor escala |
| ActionPower-ELLI-v3 | no disponible | no disponible | Apache-2.0 | Profesor coreano especializado |

## Limitaciones y advertencias
- El modelo está especializado en coreano e inglés; su rendimiento en castellano u otros idiomas no está documentado y probablemente sea inferior al del base.
- Las métricas reportadas son internas del autor (eval8, SNU Ko-IFEval) y no han sido verificadas de forma independiente; no deben compararse directamente con benchmarks públicos estándar.
- Riesgo de alucinación inherente a los modelos de razonamiento; la destilación de profesores puede introducir sesgos de esos modelos.
- Aunque la licencia es Apache-2.0, conviene revisar las condiciones de los datos de destilación y de los profesores para uso comercial en producción.
- El modo de pensamiento está fijado en `effort=medium`; no se documenta si puede modificarse.
- Los routers MoE están congelados, lo que limita la adaptación del enrutamiento a dominios muy distintos del entrenamiento.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema de validación muy limitado.
- No se dispone de información sobre longitud de contexto efectiva ni sobre latencia/throughput en producción.

## Enlaces
- Hugging Face: https://huggingface.co/cooler8/gpt-oss-120b-yejintuning9
- Modelo base: https://huggingface.co/openai/gpt-oss-120b
- Profesor ActionPower-ELLI-v3: https://huggingface.co/ActionPower/ActionPower-ELLI-v3
- Profesor Qwen3.5-397B-A17B-FP8: https://huggingface.co/Qwen/Qwen3.5-397B-A17B-FP8
- Dataset/referencia AWAXIS-KR-31B: https://huggingface.co/Anserwise/AWAXIS-KR-31B
- Profesor GLM-4.5-Air-FP8: https://huggingface.co/zai-org/GLM-4.5-Air-FP8
- Paper CISPO (MiniMax-M1): arXiv:2506.13585
- Paper GSPO (Qwen): arXiv:2507.18071
