# chengli-thu/laya-multilingual-zh-ai-detector-023

## Resumen

Laya multilingual AI text detector 023 es un modelo de clasificación de tokens (token-classification) especializado en la detección de texto generado por inteligencia artificial en chino y en inglés. Lo publica el usuario chengli-thu y deriva por fine-tuning del modelo base convaiinnovations/laya-multilingual. No es un modelo generativo: su función es analizar un documento de entrada y devolver, a nivel de documento y de token, la probabilidad de que el texto haya sido producido por una IA.

La relevancia del modelo reside en su enfoque multilingüe y en la incorporación de cabeceras específicas por tipo de texto: chino con puntuación ordinaria, chino en estilo subtítulo (sin puntuación y con espacios entre frases) e inglés ordinario. Esta separación por `text_type` permite afinar la detección según el dominio del texto, algo poco habitual en detectores monolingües. El checkpoint publicado es una selección FP16 de tres cabeceras (three-head) correspondiente a la tarea 023-06, época 3.

Con 309.154.948 parámetros (unos 309 millones) y un tamaño de repositorio de 0,7 GB, es un modelo compacto que puede ejecutarse en GPU de consumo. La información disponible no detalla la longitud de contexto ni la composición exacta del dataset de entrenamiento más allá de las referencias a datos de Zhihu y subtítulos simulados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder de tres cabeceras (three-head), derivado de convaiinnovations/laya-multilingual |
| Parametros totales | 309.154.948 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP16 (checkpoint publicado); FP32 en CPU por defecto; FP16 en GPU por defecto |
| Idiomas soportados | chino (zh, zh_subtitle) e inglés (en) |
| Licencia | no disponible (el repositorio no declara licencia global; se preserva la licencia Apache-2.0 y el NOTICE del modelo upstream Laya) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un detector de texto IA construido sobre el modelo base multilingüe Laya (convaiinnovations/laya-multilingual), del que hereda la arquitectura de encoder transformer. Sobre esa base se añaden tres cabeceras de clasificación a nivel de token, una por tipo de entrada (`zh`, `zh_subtitle`, `en`), que producen probabilidades por token además de una probabilidad a nivel de documento. El checkpoint publicado es una selección FP16 de la época 3 de la tarea 023-06.

El entrenamiento retuvo todos los datos de la iteración 011 y añadió negativos difíciles (hard negatives) extraídos de Zhihu y de dominios novel, además de 15.000 registros simulados de subtítulos. Los negativos difíciles se minaron con respuestas del modelo Laya antiguo. La selección del checkpoint se hizo maximizando una puntuación compuesta: 0,5 × Macro-F1 en el split 0 antiguo de Zhihu + 0,5 × Macro-F1 en el benchmark de negativos difíciles de Zhihu. No se especifica el número total de tokens de entrenamiento ni la composición completa del dataset. No se menciona RLHF ni DPO, dado que no es un modelo generativo.

## Capacidades

- Detección de texto generado por IA a nivel de documento: devuelve `probability_ai` y una decisión umbralizada (`prediction`).
- Detección a nivel de token: devuelve probabilidades por token, offsets (en puntos de código Unicode y en UTF-16) y una máscara `ai_mask` alineada con los tokens (1 por encima del umbral, 0 por debajo, null si no se analiza).
- Estimación de la proporción de texto generado por IA (`ai_proportion`) y metadatos de cobertura.
- Soporte de tres tipos de entrada diferenciados: chino ordinario con puntuación (`zh`, por defecto), chino estilo subtítulo sin puntuación con espacios entre frases (`zh_subtitle`) e inglés ordinario (`en`).
- Capacidad multilingüe limitada a chino e inglés.
- Inferencia en GPU con cómputo FP16 por defecto y en CPU con FP32 por defecto.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un clasificador, no un modelo generativo.

## Casos de uso

- Moderación de contenido en foros y plataformas chinas: el modelo puede analizar publicaciones de Zhihu y otros foros y marcar automáticamente las que presentan alta probabilidad de ser generadas por IA, usando la cabecera `zh` y el umbral de documento configurado.
- Verificación de originalidad en entornos académicos o editoriales: dado un artículo en inglés o chino, el detector devuelve la proporción estimada de texto IA y los tramos concretos (mediante offsets y `ai_mask`), lo que permite señalar párrafos sospechosos en lugar de descartar el documento completo.
- Análisis de subtítulos y transcripciones: la cabecera `zh_subtitle` está entrenada específicamente con subtítulos simulados sin puntuación, útil para auditar guiones o transcripciones de vídeo generadas automáticamente en plataformas de vídeo chinas.
- Filtrado de datasets para entrenamiento: al procesar grandes corpus mixtos, el detector puede etiquetar y descartar muestras generadas por IA antes de usarlas en el entrenamiento de otros modelos, reduciendo la contaminación del dataset.
- Detección de spam y contenido sintético en pipelines de ingesta: integrado como paso previo a la publicación, clasifica cada documento entrante y aplica reglas de negocio según `probability_ai` y la cobertura analizada.
- Auditoría de contenido generado en inglés: para blogs, artículos o respuestas en inglés, la cabecera `en` permite revisar lotes de textos y priorizar la revisión humana de los que superan el umbral de IA.
- Investigación sobre detección de texto IA: el modelo sirve como línea base reproducible (revisiones inmutables fijadas en Hugging Face y ModelScope) para comparar técnicas de detección en chino e inglés.

## Benchmarks y rendimiento

Resultados publicados en la model card (Macro-F1 a nivel de documento puro):

| Benchmark | FP32 seleccionado (Macro-F1) | Paquete FP16 (Macro-F1) | Delta |
|---|---:|---:|---:|
| zhihu_split0 | 0,9910 | 0,9910 | +0,000000 |
| zhihu_hardnegative | 0,9959 | 0,9959 | +0,000000 |
| novel_hardnegative | 0,9978 | 0,9978 | +0,000000 |

Métricas adicionales en Zhihu mixto: Macro-F1 con segmentación por caracteres de 0,9133; MAE de proporción de 0,1020; 10.092.217 caracteres comunes evaluados.

Advertencia del autor: los negativos difíciles se minaron con respuestas del Laya antiguo y el split 0 antiguo de Zhihu tiene exposición histórica de desarrollo, por lo que son evaluaciones de robustez y desarrollo, no resultados completamente ciegos. No hay conjunto de test independiente de subtítulos de Bilibili.

## Requisitos de hardware

- VRAM estimada para inferencia: con 309 millones de parámetros, en FP16 ocupa aproximadamente 0,62 GB de pesos; en FP32, unos 1,24 GB. El repositorio completo ocupa 0,7 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM libre es suficiente; se puede usar RTX 3060, RTX 4090, A100 o H100 sin problema. El modelo es muy ligero.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna (GTX 1650 en adelante con suficiente VRAM).
- Opciones de despliegue: el paquete incluye `predict.py` con la clase `ThreeHeadDetector` y un CLI; se puede servir con librerías estándar de transformers/PyTorch. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un clasificador de este tipo).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Enfoque |
|---|---|---|---|---|---|
| laya-multilingual-zh-ai-detector-023 | 309 M | no disponible | zh, en | no disponible (upstream Apache-2.0) | Detección IA token-level, 3 cabeceras |
| convaiinnovations/laya-multilingual (base) | no disponible | no disponible | multilingüe | Apache-2.0 (según NOTICE preservado) | Modelo base multilingüe |
| Detectores comerciales de texto IA (p. ej. GPTZero, Originality.ai) | no disponible | no disponible | varios | propietaria | Detección IA a nivel de documento, sin offsets por token públicos |

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada para establecer una comparación cuantitativa directa.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados explícitamente; el entrenamiento se apoya en datos de Zhihu y subtítulos simulados, lo que puede introducir sesgo de dominio hacia esos estilos.
- Riesgo de alucinación: no aplica en el sentido generativo, pero sí existe riesgo de falsos positivos y falsos negativos en la clasificación; el autor advierte que las evaluaciones no son completamente ciegas.
- Limitaciones de contexto o idioma: solo chino e inglés; la cabecera `zh_subtitle` se entrenó con subtítulos simulados y no hay test independiente de Bilibili, por lo que su rendimiento en subtítulos reales es incierto.
- Restricciones de licencia para uso comercial: el repositorio no declara licencia global; la licencia Apache-2.0 del upstream no se aplica automáticamente al checkpoint fine-tuneado, al código del proyecto ni a los datos de entrenamiento, cuyos derechos no están resueltos. Es imprescindible contactar con el autor antes de un uso comercial.
- Caveats para producción: el split 0 antiguo de Zhihu tiene exposición histórica de desarrollo; los negativos difíciles se minaron con el propio modelo antiguo, lo que puede inflar las métricas de robustez. Los datos de entrenamiento y las predicciones por muestra no se incluyen en el repositorio.
- El modelo no es generativo: no debe usarse para tareas de generación, razonamiento ni agentes.

## Enlaces

- Hugging Face: https://huggingface.co/chengli-thu/laya-multilingual-zh-ai-detector-023
- Revisión fija en Hugging Face: https://huggingface.co/chengli-thu/laya-multilingual-zh-ai-detector-023/tree/5f61fc25954b498a694e5396c2223c20263f1dd3
- ModelScope: https://modelscope.cn/models/LuoTuo2023/laya-multilingual-zh-ai-detector-023
- Revisión fija en ModelScope: https://modelscope.cn/models/LuoTuo2023/laya-multilingual-zh-ai-detector-023/tree/f9cafdd00fe2135507ffdff9a132946c4cfd067b
- Modelo base: https://huggingface.co/convaiinnovations/laya-multilingual
