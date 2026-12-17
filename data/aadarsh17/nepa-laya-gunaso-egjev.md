# Aadarsh17/nepa-laya-gunaso-egjev

## Resumen

Nepa-Laya Gunaso Decision Model (EGJev) es un modelo de clasificación zero-shot afinado por el usuario Aadarsh17 a partir de `sulabhkatiyar/embedding-gemma-multimodal-jev-indic` (basado en `google/embeddinggemma-2`). Su propósito es el triaje y enrutado de quejas ciudadanas nepalíes ("gunaso") hacia 19 categorías (18 departamentos municipales y regulatorios más un filtro de contenido irrelevante o no cívico), con detección simultánea de 4 niveles de urgencia (`Low`, `Medium`, `High`, `Critical`) y de peligros para la vida (`noul`).

El modelo adopta un enfoque de "System-1 Typed Decision Model": una pasada forward no autorregresiva que produce decisiones tipadas, en lugar de generar texto libre. Acepta entradas en nepalí en escritura devanagari, nepalí romanizado y código mezclado devanagari-inglés. Con 746 millones de parámetros y un repositorio de 3,0 GB, es un modelo de tamaño medio orientado a despliegue en producción para administraciones locales.

Su relevancia radica en cubrir un nicho poco atendido: la clasificación estructurada de quejas ciudadanas multilingües en un contexto administrativo concreto (municipios de Nepal), con métricas de evaluación perfectas en el conjunto de desarrollo reportado por el autor.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder (embedding model, no autorregresivo) basado en `google/embeddinggemma-2` |
| Parámetros totales | 746.148.667 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (pesos en safetensors; el autor no documenta cuantizaciones) |
| Idiomas soportados | Nepalí (devanagari y romanizado) e inglés; admite código mezclado devanagari + inglés |
| Licencia | Other (licencia personalizada; consultar términos en el repositorio) |
| Formato de pesos | Safetensors (tamaño del repo: 3,0 GB) |

## Arquitectura y entrenamiento

El modelo parte de `sulabhkatiyar/embedding-gemma-multimodal-jev-indic`, un fine-tune de `google/embeddinggemma-2`, y se ajusta como "System-1 Typed Decision Model": un cabezal de decisión tipada sobre representaciones de embedding que emite de forma simultánea la categoría departamental (19 clases), el nivel de urgencia (4 clases) y la detección de peligro para la vida (`noul`). Al ser no autorregresivo, la inferencia se resuelve en una única pasada forward, lo que reduce latencia frente a enfoques generativos.

El autor reporta evaluación sobre `gunaso_dev.jsonl` en la época 4 con pérdida de 0,2298 y precisión de 1,000 en las tres tareas (departamento/categoría con 19 clases, urgencia con 4 niveles y detección de peligro). No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF o DPO. El repositorio incluye código propio (`egjev.model_eg2`, `egjev.infer`, `egjev.tokenizer`) para cargar el modelo y ejecutar predicciones.

## Capacidades

- Clasificación zero-shot de quejas ciudadanas en 19 categorías (18 departamentos municipales y regulatorios más filtro `Irrelevant & Non-Civic`).
- Predicción simultánea de nivel de urgencia en 4 clases (`Low`, `Medium`, `High`, `Critical`).
- Detección de peligros para la vida (`noul`).
- Procesamiento de nepalí en devanagari, nepalí romanizado y código mezclado devanagari-inglés.
- Decisión tipada en una sola pasada forward no autorregresiva.
- No se documentan capacidades de generación de texto, tool calling, agentes, visión ni audio en la información disponible.

## Casos de uso

- Triaje de quejas en portales municipales: el modelo recibe el texto de la queja y devuelve la categoría departamental y la urgencia, permitiendo enrutar automáticamente cada solicitud al departamento correspondiente sin intervención humana inicial.
- Filtrado de contenido no cívico: la categoría `Irrelevant & Non-Civic` permite descartar mensajes spam, insultos o consultas ajenas al ámbito municipal antes de que lleguen a los gestores.
- Priorización de emergencias: la detección de peligro para la vida (`noul`) y el nivel `Critical` permiten marcar casos que requieren atención inmediata (por ejemplo, riesgos estructurales o sanitarios) y escalarlos a los servicios pertinentes.
- Atención ciudadana en nepalí romanizado y código mezclado: al soportar entradas no normalizadas, el modelo puede procesar mensajes reales de ciudadanos que escriben en nepalí con caracteres latinos o mezclando inglés, sin necesidad de transliteración previa.
- Analítica de quejas agregada: la clasificación automática de grandes volúmenes de quejas permite generar estadísticas por departamento y urgencia para informes de gestión municipal.
- Integración en pipelines de back-office: el modelo puede invocarse desde servicios internos (por ejemplo, una API que recibe el texto de un formulario) para preasignar tickets y reducir el tiempo de primera respuesta.
- Evaluación de calidad de campañas de recogida de quejas: clasificar muestras de quejas permite medir qué departamentos concentran más volumen y qué proporción son urgentes o críticas.

## Benchmarks y rendimiento

Datos de evaluación reportados por el autor sobre `gunaso_dev.jsonl` (época 4):

| Métrica | Resultado |
|---|---|
| Pérdida | 0,2298 |
| Precisión de departamento/categoría (19 clases) | 1,000 |
| Precisión de urgencia (4 niveles) | 1,000 |
| Precisión de peligro (`noul`) | 1,000 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible. Las métricas anteriores proceden únicamente del conjunto de desarrollo del autor y no de una evaluación independiente.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 746 millones de parámetros en safetensors (repo de 3,0 GB, probablemente en fp32), la inferencia en fp16 rondaría los 1,5 GB de pesos, más overhead de activaciones.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM debería ser suficiente en fp16; no se documentan requisitos específicos.
- Cabe en GPU de consumo: sí, previsiblemente en tarjetas como RTX 3060, RTX 4060, RTX 4070 o superiores; no confirmado por el autor.
- Opciones de despliegue: el autor proporciona código Python propio (`egjev`) con carga vía `huggingface_hub.snapshot_download` y ejecución con PyTorch; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles; al ser no autorregresivo, la latencia esperada es baja (una sola pasada forward), pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nepa-Laya Gunaso EGJev | 746 M | No disponible | Clasificación tipada de quejas (19 categorías, 4 urgencias, peligro) | Other | Hugging Face |
| `google/embeddinggemma-2` | No disponible | No disponible | Embeddings multilingües | No disponible | Hugging Face |
| `sulabhkatiyar/embedding-gemma-multimodal-jev-indic` | No disponible | No disponible | Embeddings multimodales índicos | No disponible | Hugging Face |

No se dispone de modelos comparables directamente en la misma tarea (triaje de quejas ciudadanas nepalíes con decisión tipada) en la información proporcionada. Los dos modelos de la tabla son la base y el modelo padre del que deriva EGJev, no alternativas equivalentes.

## Limitaciones y advertencias

- Las métricas de precisión 1,000 proceden de un único conjunto de desarrollo (`gunaso_dev.jsonl`) y de una época concreta; no hay validación independiente que confirme la generalización.
- El modelo está especializado en el dominio de quejas ciudadanas nepalíes; su uso fuera de ese ámbito no está documentado.
- No se documentan sesgos conocidos, pero al estar entrenado sobre datos de un contexto administrativo concreto puede heredar sesgos de ese corpus.
- Riesgo de alucinación: al ser un modelo de clasificación no autorregresivo, no genera texto libre, por lo que el riesgo de alucinación textual es bajo; sin embargo, puede asignar categorías incorrectas en entradas ambiguas o fuera de distribución.
- Limitaciones de idioma: solo se declaran nepalí e inglés; no se documenta soporte para otros idiomas.
- Restricciones de licencia: la licencia es "other" y no se detallan los términos; es necesario revisar el repositorio antes de un uso comercial.
- El repositorio incluye código Python propio que debe insertarse en `sys.path`; no hay integración estándar con librerías de inferencia habituales.
- No se documenta longitud de contexto máxima, por lo que entradas muy largas podrían truncarse sin aviso explícito.

## Enlaces

- Hugging Face: https://huggingface.co/Aadarsh17/nepa-laya-gunaso-egjev
- Modelo base: https://huggingface.co/sulabhkatiyar/embedding-gemma-multimodal-jev-indic
- Modelo original de embeddings: `google/embeddinggemma-2` (referenciado en la model card; no se proporciona URL directa en la información disponible)
