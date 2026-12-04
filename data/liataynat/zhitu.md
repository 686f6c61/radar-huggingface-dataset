# liataynat/ZhiTu

## Resumen

ZhiTu (知图) es un modelo multimodal de tipo image-text-to-text desarrollado por el usuario liataynat, obtenido mediante fine-tuning supervisado (SFT) del modelo base Qwen/Qwen3.5-4B-Base. Su objetivo es reforzar el razonamiento visual en chino mediante chain-of-thought: se entrena sobre una localización al chino de 527.809 muestras del dataset MMVistaReason-SFT-528K, manteniendo el objetivo completo de CoT en chino. El resultado es un modelo de aproximadamente 4.000 millones de parámetros con ventana de contexto de 32K durante el entrenamiento y licencia Apache-2.0.

La propuesta del modelo es concreta: mejorar el rendimiento en tareas analíticas y de razonamiento visual (matemáticas visuales, lógica, gráficos, MMMU) sin degradar demasiado las capacidades perceptivas base. Según la model card, el modelo mejora la media de 15 benchmarks en +3,86 puntos porcentuales en inglés y +3,89 en chino respecto al base, con ganancias especialmente marcadas en MathVerse mini (+9,44 pp en inglés), VisuLogic (+13,10 pp) y OSWorld-G (+20,92 pp), a costa de pequeñas pérdidas en tareas perceptivas como CV-Bench o MMBench.

Es relevante ahora porque combina un tamaño contenido (4B) apto para hardware de consumo, una licencia permisiva y un enfoque explícito en CoT multimodal en chino, un nicho con menos oferta que el equivalente en inglés. No obstante, el repositorio se encuentra en estado de publicación parcial y el propio autor advierte que la presencia del repo no garantiza que todos los ficheros grandes estén subidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) basada en Qwen3.5-4B; torre visual y projector congelados durante el SFT |
| Parametros totales | no disponible (modelo base de 4B; el total exacto del checkpoint no se detalla) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 32K (contexto de entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16; no se listan cuantizaciones oficiales) |
| Idiomas soportados | chino (zh) e inglés (en) |
| Licencia | Apache-2.0 (los datos e imágenes de origen conservan sus propias licencias) |
| Formato de pesos | safetensors (carga vía transformers; no se indica GGUF) |

## Arquitectura y entrenamiento

ZhiTu parte de Qwen/Qwen3.5-4B-Base, un transformer multimodal con torre visual y projector. El fine-tuning congela tanto la torre visual como el projector y aplica SFT sobre todos los parámetros del modelo de lenguaje. El entrenamiento se realizó durante 2 épocas, con learning rate 1e-5, batch global de 32 y contexto de 32K, usando el objetivo completo de chain-of-thought en chino. No se aplicó RL (ni RLHF ni DPO); es exclusivamente SFT.

Los datos provienen de una versión localizada al chino de OpenDataArena/MMVistaReason-SFT-528K, con 527.809 muestras que conservan los identificadores de origen, el teacher tier, el hash de imagen y la localización en Parquet. El autor advierte explícitamente que no se realizó una revisión semántica completa de cada traducción y razonamiento, por lo que las comprobaciones de estructura e integridad no garantizan la corrección de cada CoT. No se documentan innovaciones de decodificación especulativa ni atención lineal.

## Capacidades

- Generación de texto y razonamiento multimodal a partir de imagen y texto (pipeline image-text-to-text).
- Razonamiento visual con chain-of-thought en chino e inglés, incluyendo etiquetas think para el modo de razonamiento.
- Matemáticas visuales: resolución de problemas matemáticos sobre imágenes (MathVista, MathVerse).
- Razonamiento sobre gráficos y documentos (ChartQA, CharXiv reasoning).
- Razonamiento lógico y espacial (LogicVista, VisuLogic, CV-Bench-3D).
- Conocimiento científico y de dominio (ScienceQA, MMMU).
- Capacidades de agente e interacción con entornos (OSWorld-G), orientadas a tareas de razonamiento de acciones.
- Soporte bilingüe chino-inglés; no se documenta soporte de tool calling ni function calling.
- No se documentan capacidades de audio.

## Casos de uso

- Tutoría matemática visual: el modelo puede recibir una foto de un problema y generar un razonamiento paso a paso en chino, aprovechando sus ganancias en MathVista mini (+6,10 pp en chino) y MathVerse mini (+7,92 pp en chino) para explicar la resolución.
- Análisis de gráficos y documentos financieros: con ChartQA y CharXiv reasoning como referencia, puede extraer y razonar sobre datos en gráficos e informes escaneados, útil en herramientas de análisis documental en chino.
- Asistencia científica educativa: para preguntas con diagramas de física, química o biología (ScienceQA +2,13 pp en chino, MMMU +2,00 pp), integrable en plataformas de estudio que necesitan explicaciones razonadas.
- Agentes que interpretan capturas de pantalla: sus mejoras en OSWorld-G (+18,62 pp en chino) lo hacen adecuado para prototipos de automatización de interfaz que requieren razonar sobre el estado visual de una aplicación.
- Verificación de razonamiento lógico y espacial: en tareas de tipo VisuLogic o CV-Bench-3D puede emplearse para evaluar o asistir en problemas de relaciones espaciales y patrones.
- Moderación y descripción de imágenes en chino: al ser un modelo 4B con licencia Apache-2.0, puede desplegarse en entornos con recursos limitados para generar descripciones y respuestas contextuales sobre imágenes.
- Investigación en CoT multimodal en chino: el dataset de 527.809 muestras y los scripts publicados permiten reproducir o extender el entrenamiento para estudiar el efecto del CoT localizado.

## Benchmarks y rendimiento

Resultados publicados en la model card (porcentajes; columnas inglés/chino corresponden al idioma de los ítems de evaluación, con un único modelo SFT en chino):

| Benchmark | EN Base | EN ZhiTu (Δpp) | ZH Base | ZH ZhiTu (Δpp) |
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
| Media escenarios reales (6) | 75,67 | 78,52 (+2,85) | 74,57 | 77,24 (+2,68) |
| Media analíticos (9) | 58,96 | 63,50 (+4,54) | 58,50 | 63,21 (+4,70) |
| Media 15 pruebas | 65,64 | 69,51 (+3,86) | 64,93 | 68,82 (+3,89) |

La mejora relativa global en chino es de aproximadamente el 6,00 % (3,89 pp absolutos). Las ganancias se concentran en razonamiento analítico y agentes, con ligeras regresiones en tareas perceptivas.

## Requisitos de hardware

- VRAM estimada para inferencia: en bfloat16, un modelo de 4B requiere aproximadamente 8-9 GB solo para pesos, más memoria para el codificador visual, el procesador de imágenes y la caché KV; en la práctica se recomienda al menos 16 GB de VRAM para contexto moderado.
- GPU recomendadas: A100, H100 o L40S para despliegue en producción con contexto 32K; RTX 4090 (24 GB) y RTX 3090 (24 GB) para uso individual.
- GPU de consumo: cabe en tarjetas de 16-24 GB (RTX 4080, 4090, 3090); en 12 GB requeriría cuantización no publicada oficialmente, por lo que no está garantizado.
- Opciones de despliegue: transformers con `attn_implementation="sdpa"` y `device_map="auto"` es el método documentado; no se proporcionan instrucciones para vLLM, llama.cpp, Ollama ni TGI, y no se publican pesos GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ZhiTu | ~4B | 32K (entrenamiento) | CoT multimodal zh/en | Apache-2.0 | HF (publicación parcial) |
| Qwen3.5-4B-Base | ~4B | no disponible en la información | Multimodal base | Apache-2.0 | HF |
| Alternativas 4B multimodales | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación directa con otros modelos de la misma categoría no está disponible en la información proporcionada; el único punto de referencia documentado es el propio modelo base Qwen3.5-4B-Base, frente al que ZhiTu mejora la media de 15 benchmarks en +3,86 pp (inglés) y +3,89 pp (chino).

## Limitaciones y advertencias

- El repositorio está en publicación parcial: la presencia del repo no garantiza que todos los ficheros grandes (pesos, shards de imágenes) estén subidos; debe consultarse `metadata/PUBLICATION_STATUS.json`.
- Los datos de entrenamiento proceden de una localización automática al chino sin revisión semántica completa; las traducciones y los razonamientos CoT pueden contener errores.
- Regresiones medibles en tareas perceptivas: CV-Bench-2D (-1,25 pp EN), CV-Bench-3D (-1,58 pp ZH) y MMBench V1.1 (-1,15 pp EN), por lo que no es la mejor opción para percepción pura.
- Idiomas limitados a chino e inglés; el rendimiento en otros idiomas no está documentado.
- No se documenta soporte de tool calling ni function calling, lo que limita su uso en pipelines de agentes con herramientas externas.
- Riesgo de alucinación inherente a los modelos generativos; no se han publicado evaluaciones de robustez ni de sesgos.
- La licencia Apache-2.0 cubre los pesos, pero no los datos ni las imágenes de origen, sujetos a sus propias condiciones (ver THIRD_PARTY_NOTICES.md).
- El autor advierte que renombrar el modelo no altera los pesos de entrenamiento y que no se aplicó RL, por lo que el alineamiento es únicamente el del SFT.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/liataynat/ZhiTu
- Repositorio de código y README completo: https://github.com/liataynat/ZhiTu
- Historial de versiones: https://huggingface.co/liataynat/ZhiTu-All
- Dataset de origen: https://huggingface.co/datasets/OpenDataArena/MMVistaReason-SFT-528K
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
