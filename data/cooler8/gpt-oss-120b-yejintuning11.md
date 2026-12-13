# cooler8/gpt-oss-120b-yejintuning11

## Resumen

`cooler8/gpt-oss-120b-yejintuning11` es un ajuste fino por destilación del modelo `openai/gpt-oss-120b` de OpenAI, desarrollado por el usuario cooler8 para la pista de modelos grandes (más de 30B parámetros) del K-AI Leaderboard, un benchmark de modelos en coreano. El objetivo es mejorar el rendimiento en razonamiento, conocimiento y seguimiento de instrucciones en coreano manteniendo intacta la arquitectura y el enrutamiento del modelo base.

El modelo conserva la arquitectura Mixture-of-Experts de `gpt-oss-120b`: aproximadamente 116,8B parámetros totales con unos 5,1B activos, 36 capas y 128 expertos por capa. La innovación principal del ajuste es la congelación total de los routers MoE (`lr_router = 0.0`), de modo que la distribución de enrutamiento nativa del modelo base no se altera, mientras se adaptan las proyecciones de atención en BF16, los sesgos de los expertos y los 4.608 expertos MXFP4 nativos en una única pasada de reempaquetado L2-óptimo, evitando doble cuantización.

El ajuste combina destilación multi-profesor (profesores con licencia Apache-2.0 o MIT), curación de la longitud del razonamiento y varias técnicas de RL (CISPO, GSPO, GRPO, RECAP, OPSD) sobre el modelo base. El resultado reportado por el autor es una puntuación `eval8 kai7_strict = 0.6077`, con mejoras de entre 0,12 y 2,20 puntos porcentuales frente a versiones anteriores y al modelo base. Es relevante para quienes necesitan un modelo de razonamiento en coreano con licencia permisiva y despliegue sobre infraestructura basada en la arquitectura gpt-oss.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (gpt_oss), 36 capas, 128 expertos MoE |
| Parámetros totales | ~116,829B (según model card) |
| Parámetros activos | ~5,1B |
| Longitud de contexto | no disponible |
| Tipos de cuantización | MXFP4 nativo (checkpoint de ~60,77 GiB en 15 shards); pesos en 8-bit |
| Idiomas soportados | Coreano (ko), inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MXFP4) |

## Arquitectura y entrenamiento

El modelo parte del checkpoint nativo de `openai/gpt-oss-120b`, un transformer MoE con 36 capas y 128 expertos por capa, con pesos en MXFP4. El ajuste congela todos los routers MoE en su distribución nativa (`lr_router = 0.0`) y adapta las proyecciones de atención (BF16), los sesgos de los expertos y los 4.608 expertos MXFP4 en una sola pasada de reempaquetado L2-óptimo desde el modelo base prístino, lo que según el autor evita el error de doble cuantización.

El entrenamiento se organiza en dos etapas. La primera es un SFT de destilación multi-profesor con pesos de anclaje: `ActionPower/ActionPower-ELLI-v3` (11.777 filas verificadas), `Qwen/Qwen3.5-397B-A17B-FP8` (2.107 filas) y anclas nativas Harmony del propio `gpt-oss-120b` (7.095 filas, 33,8% del total). La segunda etapa es un "model soup" convexo en FP32 (`0.55 * G20AS2 + 0.45 * G19E1`) que fusiona varios campeones entrenados con RL: CISPO (arXiv:2506.13585), GSPO (arXiv:2507.18071), Dr.GRPO, RECAP con bloqueo Ref-KL en espacio nulo, POPO, forking-token RLVR (arXiv:2506.01939) y técnicas de 2026 como OPSD, OPSDC y EOPD, todas compartiendo los mismos routers congelados. El autor declara filtrado de contaminación estricto (0 de 1.170.030 aciertos de 13-gramas contra los 8 benchmarks de evaluación) y ausencia de fugas de chino/CJK.

## Capacidades

- Generación de texto y razonamiento multi-paso en coreano e inglés.
- Razonamiento matemático y de tipo STEM (el autor reporta `Hard-STEM-500 = 0.8040`).
- Conocimiento de dominio coreano: lingüística, licencias profesionales, cultura y exámenes tipo KMMLU.
- Seguimiento de instrucciones en coreano (`IFEval-Ko` como ancla de entrenamiento).
- Formato Harmony nativo de gpt-oss para conversación y estructura de mensajes.
- Modo de razonamiento con longitud controlada (curación "concise-thinking" y compresión vía OPSDC).
- Capacidades multilingües limitadas a coreano e inglés según la model card.
- Soporte de tool calling / function calling: no disponible explícitamente en la información proporcionada (el formato Harmony del modelo base lo contempla, pero no se detalla en esta ficha).

## Casos de uso

- Asistencia y atención al cliente en coreano: el modelo puede mantener conversaciones multi-turno con formato Harmony y buen seguimiento de instrucciones (`IFEval` reportado en 0,9064 en una de las componentes), adecuado para agentes de soporte en empresas que operan en Corea.
- Generación de contenido y resúmenes en coreano: útil para redacción corporativa, resúmenes de documentos y adaptación de tono, gracias a su conocimiento cultural y lingüístico coreano.
- Preparación de exámenes y tutoría: el rendimiento reportado en KMMLU-Pro (0,6173) y KoBALT (0,986 final) lo hace apto para plataformas de estudio de oposiciones y certificaciones coreanas.
- Razonamiento STEM educativo: con `Hard-STEM-500 = 0,8040`, puede emplearse en explicaciones paso a paso de problemas de matemáticas y ciencias para estudiantes coreanos.
- Investigación en destilación y RL para LLM: el modelo documenta exhaustivamente sus técnicas (CISPO, GSPO, RECAP, OPSD), por lo que sirve como referencia reproducible para experimentos de ajuste sobre arquitecturas MoE con routers congelados.
- Evaluación comparativa de modelos coreanos: al estar orientado al K-AI Leaderboard, es útil como baseline en pruebas internas de calidad en coreano frente a otros modelos de la misma categoría.
- Despliegue de un modelo de razonamiento con licencia Apache-2.0 en producción: permite uso comercial sin restricciones adicionales, con pesos en MXFP4 y compatibilidad con el ecosistema gpt-oss.

## Benchmarks y rendimiento

Resultados reportados por el autor en la model card (no verificados de forma independiente):

| Benchmark | Resultado |
|---|---|
| eval8 kai7_strict | 0,6077 |
| kai7_mean4 | 0,6109 |
| target4_mean | 0,7366 |
| KoBALT-700 | 0,4886 |
| KoBALT final | 0,980 |
| CLIcK | 0,7484 |
| Ko-MuSR | 0,7480 |
| Com2-Ko | 0,7200 |
| Multi-Marker-600 | 0,7150 |
| Hard-STEM-500 | 0,8040 (final 100,0%) |
| HLE-Ko Proxy | 0,0625 |
| KMMLU-Pro (componente G19E1) | 0,6173 |
| IFEval (componente G19E1) | 0,9064 |

No se han publicado resultados de benchmarks independientes en la información disponible.

## Requisitos de hardware

- VRAM estimada: el checkpoint MXFP4 ocupa ~60,77 GiB en 15 shards; la inferencia requiere al menos ~65 GB de VRAM para cargar los pesos completos, más overhead de activaciones y KV cache.
- GPU recomendadas: H100 (80 GB), A100 80 GB, o múltiples GPU de 48 GB (A6000, L40S) en tensor parallel.
- No cabe en GPU de consumo (RTX 4090 con 24 GB) en su forma completa; requeriría cuantizaciones adicionales más agresivas no documentadas en la información proporcionada.
- Opciones de despliegue: no disponible explícitamente; el formato safetensors MXFP4 es compatible con el ecosistema gpt-oss, y cabría esperar soporte en vLLM, TGI o llama.cpp, pero no se confirma en la model card.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| cooler8/gpt-oss-120b-yejintuning11 | ~116,8B totales / ~5,1B activos | no disponible | Apache-2.0 | Ajuste coreano del gpt-oss-120b |
| openai/gpt-oss-120b | ~116,8B totales / ~5,1B activos | no disponible | Apache-2.0 | Modelo base sin ajuste coreano |
| Qwen/Qwen3.5-397B-A17B-FP8 | ~397B totales / ~17B activos | no disponible | Apache-2.0 | Profesor de destilación, mayor escala |

No se dispone de datos de benchmarks comparativos independientes entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- El modelo está especializado en coreano e inglés; su rendimiento en castellano u otros idiomas no está documentado y probablemente sea inferior.
- Los benchmarks reportados son autoinformados por el autor y no han sido verificados de forma independiente; deben tomarse con cautela.
- Riesgo de alucinación inherente a los modelos de razonamiento; el `HLE-Ko Proxy = 0,0625` sugiere dificultades en preguntas de alta dificultad.
- El ajuste congela los routers MoE, lo que limita la adaptación de la distribución de expertos; puede haber un techo de mejora en dominios muy alejados del entrenamiento.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica poca validación comunitaria.
- La licencia Apache-2.0 permite uso comercial, pero se recomienda revisar los términos de los profesores de destilación (todos Apache-2.0 o MIT según el autor) y del modelo base.
- El tamaño del repositorio (65,3 GB) implica requisitos de almacenamiento y ancho de banda considerables para su despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cooler8/gpt-oss-120b-yejintuning11
- Modelo base: https://huggingface.co/openai/gpt-oss-120b
- Profesor ActionPower-ELLI-v3: https://huggingface.co/ActionPower/ActionPower-ELLI-v3
- Profesor Qwen3.5-397B-A17B-FP8: https://huggingface.co/Qwen/Qwen3.5-397B-A17B-FP8
- Profesor AWAXIS-KR-31B: https://huggingface.co/Anserwise/AWAXIS-KR-31B
- Profesor GLM-4.5-Air-FP8: https://huggingface.co/zai-org/GLM-4.5-Air-FP8
- Paper CISPO: arXiv:2506.13585
- Paper GSPO: arXiv:2507.18071
- Paper forking-token RLVR: arXiv:2506.01939
