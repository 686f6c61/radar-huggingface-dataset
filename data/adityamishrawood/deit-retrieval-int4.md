# adityamishrawood/deit-retrieval-int4

## Resumen

DeiT-retrieval-int4 es un prototipo de investigación publicado en Hugging Face por el usuario adityamishrawood bajo el identificador `adityamishrawood/deit-retrieval-int4`. Se trata de una implementación de la arquitectura DeiT (Data-efficient Image Transformer) orientada a tareas de retrieval (recuperación de información multimodal), configurada a escala "giant" según la model card. El repositorio incluye un checkpoint de inicialización (`model.safetensors`) que, tal como advierte el propio autor, no ha sido entrenado ni evaluado, sino que sirve únicamente para pruebas de humo (smoke tests) del código.

El modelo se presenta como un punto de partida experimental, no como un modelo listo para producción. La model card es explícita al señalar que no se reclama ninguna puntuación de benchmark y que el checkpoint no ha sido auditado en robustez, equidad ni transferencia de dominio. El número de parámetros reportado en el repositorio de safetensors es de 16.576, un valor que resulta anómalo para una configuración "giant" y que probablemente refleja un recuento incompleto o un fallo en la serialización del checkpoint, no un modelo real de ese tamaño.

A pesar de su estado embrionario, la ficha resulta relevante para desarrolladores e investigadores que quieran entender qué se publica cuando se sube un prototipo de DeiT para retrieval: la arquitectura declarada (atención grouped query, fusión bilinear, activación swish, normalización rmsnorm) y la receta de entrenamiento por defecto (optimizador adafactor con schedule exponencial) son los únicos datos técnicos verificables. Cualquier uso en producción requeriría entrenar el modelo desde cero con datos propios y validarlo en un benchmark como Flickr30k.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DeiT (Data-efficient Image Transformer) |
| Parametros totales | 16.576 (según safetensors; inconsistente con escala "giant") |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el nombre del repo sugiere int4, pero no se documenta) |
| Idiomas soportados | no disponible |
| Licencia | BSD-3-Clause |
| Formato de pesos | safetensors |
| Escala declarada | giant |
| Atención | grouped query |
| Fusión | bilinear |
| Activación | swish |
| Normalización | rmsnorm |
| Optimizador por defecto | adafactor |
| Schedule por defecto | exponencial |
| Tarea | retrieval |
| Framework | PyTorch |

## Arquitectura y entrenamiento

La arquitectura declarada es DeiT, un transformer de visión (ViT) con destilación, adaptado aquí a una tarea de retrieval mediante una fusión bilinear entre representaciones. La model card especifica atención grouped query (GQA), activación swish y normalización rmsnorm, lo que se aparta del DeiT original y sugiere una implementación personalizada. La escala indicada es "giant", aunque el recuento de parámetros del checkpoint (16.576) no es coherente con esa escala; lo más probable es que el checkpoint sea una inicialización parcial o un artefacto de prueba.

No se documenta el volumen de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO. La receta por defecto usa el optimizador adafactor con un schedule exponencial, pero el autor aclara que son valores de partida del script y no evidencia de un entrenamiento completado. No se mencionan innovaciones técnicas como decodificación especulativa o atención lineal. La evaluación recomendada por el autor es Flickr30k, reportando la métrica de la tarea en al menos tres semillas y con una línea base de capacidad comparable.

## Capacidades

- Recuperación de información (retrieval) multimodal: el modelo está diseñado para emparejar consultas y elementos de un corpus, aunque el checkpoint publicado no ha sido entrenado para ello.
- Extracción de representaciones visuales: al ser un DeiT, puede generar embeddings de imágenes, pero sin entrenamiento específico no son útiles para retrieval real.
- Fusión bilinear de modalidades: la arquitectura incluye un mecanismo de fusión bilinear, orientado a combinar representaciones de imagen y texto.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta capacidad multilingüe.
- No se documenta modo thinking, visión, audio ni otras capacidades especiales más allá de la propia arquitectura de visión.
- Carga estándar: al ser una implementación personalizada, las APIs automáticas de carga (por ejemplo, `AutoModel`) requieren un adaptador explícito.

## Casos de uso

- Pruebas de humo de pipelines de retrieval: el checkpoint de inicialización permite verificar que el código de carga, preprocesado y forward pass funciona antes de entrenar, sin depender de pesos reales.
- Investigación académica sobre DeiT para retrieval: sirve como base reproducible para experimentar con atención grouped query, fusión bilinear y normalización rmsnorm en tareas de recuperación imagen-texto.
- Benchmarking de recetas de entrenamiento: la configuración por defecto (adafactor, schedule exponencial) puede usarse como punto de partida para comparar recetas alternativas bajo el mismo presupuesto de datos y semillas.
- Evaluación en Flickr30k: el propio autor recomienda este dataset como primera validación, reportando la métrica de la tarea en al menos tres semillas y con una línea base de capacidad comparable.
- Docencia y formación: el repositorio incluye `main.py`, `config.json` y `training_args.json`, lo que facilita explicar la estructura de un proyecto de investigación en visión por computador.
- Prototipado de sistemas de búsqueda visual: una vez entrenado con datos propios, el modelo podría integrarse en un motor de búsqueda de imágenes, aunque el checkpoint actual no es válido para ello.
- Base para fine-tuning: el checkpoint de inicialización puede servir como punto de partida para un fine-tuning supervisado en un dominio concreto, siempre que se documente el entrenamiento por separado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se reclama ninguna puntuación de benchmark y que el checkpoint es una inicialización sin entrenar. La única guía de evaluación es la recomendación de usar Flickr30k con al menos tres semillas y una línea base de capacidad comparable.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; depende del tamaño real del modelo, que no se puede determinar a partir del recuento de parámetros reportado (16.576).
- GPU recomendadas: no disponible; al ser un prototipo sin entrenar, no hay cifras de referencia.
- Cabe en GPU consumer: no disponible; si la escala "giant" fuera real, no cabría en GPUs consumer sin cuantización.
- Opciones de despliegue: al ser una implementación personalizada, requiere un adaptador explícito; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Estado |
|---|---|---|---|---|---|
| adityamishrawood/deit-retrieval-int4 | 16.576 (reportado) | no disponible | retrieval | BSD-3-Clause | prototipo sin entrenar |
| DeiT original (Facebook) | ~86M (base), ~632M (large) | no disponible | clasificación de imágenes | Apache-2.0 | entrenado y publicado |
| CLIP (OpenAI) | ~150M (ViT-B/32) | 77 tokens de texto | retrieval imagen-texto | MIT | entrenado y publicado |
| BLIP-2 (Salesforce) | ~1.1B (ViT-g + Q-Former) | no disponible | retrieval y generación | BSD-3-Clause | entrenado y publicado |

La comparativa es orientativa: el prototipo de adityamishrawood no es directamente comparable con DeiT, CLIP o BLIP-2 porque carece de entrenamiento y de métricas publicadas.

## Limitaciones y advertencias

- El checkpoint `model.safetensors` es una inicialización, no un modelo entrenado; no produce resultados útiles en retrieval sin entrenamiento previo.
- El recuento de parámetros (16.576) es incoherente con la escala "giant" declarada; el tamaño real del modelo no está verificado.
- No hay auditoría de robustez, equidad ni transferencia de dominio.
- Riesgo alto de alucinación y de resultados sin sentido si se usa sin entrenar.
- No se documentan sesgos conocidos, pero al no haber datos de entrenamiento publicados, no se pueden evaluar.
- No se documenta la longitud de contexto ni los idiomas soportados.
- La licencia BSD-3-Clause permite uso comercial, pero el autor advierte de revisar por separado los términos de los datos fuente si se usan datasets externos.
- La implementación es personalizada; las APIs automáticas de carga requieren un adaptador explícito, lo que añade fricción en producción.
- No se documenta compatibilidad con frameworks de despliegue estándar (vLLM, TGI, llama.cpp, Ollama).
- El nombre del repositorio sugiere cuantización int4, pero no se documenta ningún proceso de cuantización ni sus efectos.

## Enlaces

- Hugging Face: https://huggingface.co/adityamishrawood/deit-retrieval-int4
- DeiT original (paper): https://arxiv.org/abs/2012.12877
- CLIP (paper): https://arxiv.org/abs/2103.00020
- BLIP-2 (paper): https://arxiv.org/abs/2301.12597
- Dataset Flickr30k: https://shannon.cs.illinois.edu/DenotationGraph/
