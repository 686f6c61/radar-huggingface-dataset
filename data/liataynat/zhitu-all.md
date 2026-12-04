# liataynat/ZhiTu-All

## Resumen

ZhiTu-All (知图) es un modelo multimodal image-text-to-text de 4 mil millones de parámetros, resultado de un ajuste fino supervisado (SFT) sobre Qwen/Qwen3.5-4B-Base. Lo desarrolla el usuario liataynat y su objetivo es reforzar el razonamiento encadenado (chain-of-thought) en tareas de visión y lenguaje, especialmente en chino, mediante el entrenamiento sobre una localización al chino del conjunto MMVistaReason-SFT-528K. El modelo conserva la torre visual y el proyector congelados y ajusta únicamente los parámetros del modelo de lenguaje.

La propuesta diferencial no es un aumento de capacidades generales, sino una mejora selectiva en tareas analíticas: según la model card, el modelo gana entre 2 y 20 puntos porcentuales en benchmarks de razonamiento visual como OSWorld-G, MathVerse, VisuLogic o CharXiv, mientras mantiene o pierde marginalmente en tareas perceptivas como CV-Bench o MMBench. El entrenamiento se realizó durante 2 épocas con LR 1e-5, batch global de 32 y contexto de 32K, sin fase de RL.

Es relevante para investigadores que trabajan en razonamiento multimodal en chino y para desarrolladores que necesitan un modelo pequeño (4B) desplegable en hardware moderado con licencia Apache-2.0. El repositorio incluye además el conjunto de datos de entrenamiento (528K muestras en chino) y metadatos de publicación, aunque el propio autor advierte de que la subida de pesos y datos puede estar incompleta y debe verificarse en `metadata/PUBLICATION_STATUS.json`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3.5) con torre visual y proyector congelados; lenguaje totalmente ajustado |
| Parametros totales | 4B (aproximado, heredado del modelo base Qwen3.5-4B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32K tokens (contexto de entrenamiento) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | chino (zh), ingles (en) |
| Licencia | Apache-2.0 (pesos); datos e imagenes sujetos a sus licencias originales |
| Formato de pesos | safetensors (formato estandar de transformers; no confirmado explicitamente) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B-Base, un transformer multimodal con torre visual y proyector hacia el modelo de lenguaje. En el ajuste se congelan la torre visual y el proyector, y se realiza SFT sobre todos los parámetros del modelo de lenguaje. El entrenamiento usó 2 épocas, learning rate 1e-5, batch global de 32 y contexto de 32K tokens. No se aplicó RL ni DPO; el objetivo es "completo CoT en chino".

Los datos provienen de una localización al chino del dataset OpenDataArena/MMVistaReason-SFT-528K, conservando identificadores de origen, teacher tier, hash de imagen y localización en Parquet. El autor advierte que no se realizó una revisión semántica completa del CoT y que las comprobaciones de integridad estructural no garantizan la corrección de cada traducción o razonamiento. El repositorio incluye el fichero de entrenamiento `data/zh528k/train.jsonl.gz` y metadatos de manifiesto de publicación.

## Capacidades

- Generación de texto y razonamiento multimodal image-text-to-text.
- Razonamiento encadenado (chain-of-thought) en chino e inglés, con etiquetas think según la model card.
- Comprensión de imágenes: descripción, VQA, conteo, gráficos y diagramas.
- Razonamiento matemático visual (MathVista, MathVerse) y lógico (LogicVista, VisuLogic).
- Razonamiento sobre gráficos y documentos (ChartQA, CharXiv reasoning).
- Comprensión de escenas del mundo real (RealWorldQA) y tareas de agente visual (OSWorld-G).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente multi-paso: parcialmente implícitas por OSWorld-G, pero sin confirmación explícita de soporte de agentes.
- Capacidades multilingües limitadas a chino e inglés.

## Casos de uso

- Razonamiento visual en chino para asistentes de accesibilidad: el modelo puede describir y razonar sobre imágenes en chino con contexto de 32K, adecuado para sesiones con múltiples imágenes o documentos largos.
- Análisis de gráficos y documentos financieros: con resultados en ChartQA (83,52 en chino) y CharXiv reasoning (64,50 en chino), puede extraer y razonar sobre series y ejes en informes escaneados.
- Tutoría educativa de matemáticas y ciencias: MathVista (79,60 en chino) y ScienceQA (94,74 en chino) lo hacen apto para resolver problemas con diagramas y explicar el razonamiento paso a paso.
- Agentes de automatización de interfaz (OSWorld-G): la mejora de +18,62 pp en chino sugiere uso en tareas de comprensión de capturas de pantalla para automatización de flujos.
- Moderación y verificación de contenido visual: el razonamiento CoT permite justificar decisiones sobre imágenes, útil en pipelines de revisión con trazabilidad.
- Investigación en razonamiento multimodal: al publicar datos de entrenamiento y pesos, sirve como base reproducible para estudiar el efecto del SFT con CoT en chino sobre un modelo Qwen3.5-4B.
- Prototipado en hardware de consumo: con 4B parámetros y licencia Apache-2.0, es viable para experimentación local en GPUs de gama alta de consumo, aunque la cuantización no está documentada.

## Benchmarks y rendimiento

Resultados de la model card (15 benchmarks, mismo modelo SFT evaluado con preguntas en inglés y en chino; columnas Base son el modelo Qwen3.5-4B-Base):

| Benchmark | Base EN | ZhiTu EN (Δpp) | Base ZH | ZhiTu ZH (Δpp) |
|---|---:|---:|---:|---:|
| OSWorld-G Original | 30,14 | 51,06 (+20,92) | 30,14 | 48,76 (+18,62) |
| CV-Bench-2D | 81,36 | 80,11 (-1,25) | 79,90 | 78,86 (-1,04) |
| CV-Bench-3D | 91,25 | 90,58 (-0,67) | 89,33 | 87,75 (-1,58) |
| MMBench V1.1 | 90,09 | 88,95 (-1,15) | 89,87 | 89,34 (-0,53) |
| RealWorldQA | 73,07 | 72,94 (-0,13) | 71,50 | 71,90 (+0,39) |
| CountBenchQA | 88,09 | 87,47 (-0,62) | 86,65 | 86,86 (+0,21) |
| SFE | 14,34 | 17,11 (+2,77) | 15,06 | 18,80 (+3,73) |
| MMMU val | 61,89 | 67,78 (+5,89) | 63,56 | 65,56 (+2,00) |
| ScienceQA | 93,46 | 94,10 (+0,64) | 92,61 | 94,74 (+2,13) |
| MathVista mini | 77,90 | 79,80 (+1,90) | 73,50 | 79,60 (+6,10) |
| MathVerse mini | 66,90 | 76,35 (+9,44) | 68,35 | 76,27 (+7,92) |
| LogicVista | 57,72 | 61,97 (+4,25) | 59,06 | 60,18 (+1,12) |
| VisuLogic | 13,70 | 26,80 (+13,10) | 14,40 | 25,70 (+11,30) |
| ChartQA | 83,44 | 83,68 (+0,24) | 82,68 | 83,52 (+0,84) |
| CharXiv reasoning | 61,30 | 63,90 (+2,60) | 57,30 | 64,50 (+7,20) |
| Media 6 tareas realistas | 75,67 | 78,52 (+2,85) | 74,57 | 77,24 (+2,68) |
| Media 9 tareas analíticas | 58,96 | 63,50 (+4,54) | 58,50 | 63,21 (+4,70) |
| Media 15 tareas | 65,64 | 69,51 (+3,86) | 64,93 | 68,82 (+3,89) |

La mejora global en chino es de +3,89 pp absolutos (≈6,00 % relativo). El autor indica que OSWorld-G usa puntuación geométrica con pensamiento abierto y prompt nativo, y que las otras 14 tareas usan el juicio de respuesta final oficial de Compass CV_PROMPT.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; para un modelo de 4B en bfloat16 se estima del orden de 8-9 GB de pesos, más overhead de activaciones y torre visual (estimación orientativa, no confirmada por el autor).
- GPU recomendadas: no disponible en la información proporcionada.
- Cabe en GPU de consumo: probablemente en GPUs con 12-16 GB o más en bfloat16, aunque no está confirmado; la cuantización no está documentada.
- Opciones de despliegue: transformers con `AutoProcessor` y `Qwen3_5ForConditionalGeneration`, `device_map="auto"` y `attn_implementation="sdpa"` según la model card. Soporte en vLLM, llama.cpp, Ollama o TGI: no disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se han publicado comparativas directas con otros modelos en la información disponible. Como referencia estructural, el modelo se compara contra su base Qwen/Qwen3.5-4B-Base en la tabla de benchmarks.

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| ZhiTu-All | 4B | 32K | Apache-2.0 | SFT multimodal con CoT en chino |
| Qwen/Qwen3.5-4B-Base | 4B | no disponible | Apache-2.0 | Modelo base; referencia de la tabla |
| Alternativas de 4B multimodal | no disponible | no disponible | no disponible | Sin datos en la información proporcionada |

## Limitaciones y advertencias

- El propio autor advierte que la subida de pesos, datos e imágenes puede estar incompleta; la existencia del repositorio no garantiza que estén todos los ficheros grandes. Verificar `metadata/PUBLICATION_STATUS.json`.
- Los datos de entrenamiento son una localización al chino de MMVistaReason-SFT-528K sin revisión semántica completa del CoT; las comprobaciones de integridad no garantizan la corrección de traducciones ni de razonamientos.
- Riesgo de alucinación inherente a modelos generativos multimodales; no se documentan evaluaciones de fidelidad factual.
- Degradación en tareas perceptivas: CV-Bench-2D (-1,25/-1,04), CV-Bench-3D (-0,67/-1,58) y MMBench (-1,15/-0,53) muestran ligeras pérdidas frente al base.
- Idiomas limitados a chino e inglés; no se documenta soporte de castellano.
- Licencia Apache-2.0 para los pesos, pero no cubre los datos ni las imágenes originales; consultar THIRD_PARTY_NOTICES.md para uso comercial.
- Sin soporte documentado de tool calling, agentes o cuantización; verificar antes de usar en producción.
- El modelo se creó y actualizó en 2026-12-04 con 0 descargas y 0 likes, por lo que no hay validación comunitaria independiente.

## Enlaces

- Hugging Face: https://huggingface.co/liataynat/ZhiTu-All
- Repositorio GitHub (código, README, comandos de entrenamiento y evaluación): https://github.com/liataynat/ZhiTu
- Dataset de origen: https://huggingface.co/datasets/OpenDataArena/MMVistaReason-SFT-528K
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- Ficheros de metadatos citados: `metadata/PUBLICATION_STATUS.json`, `metadata/release_manifest.json`, `DATASETS.md`, `THIRD_PARTY_NOTICES.md`
