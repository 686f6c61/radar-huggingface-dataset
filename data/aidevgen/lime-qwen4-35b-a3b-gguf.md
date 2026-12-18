# aidevgen/Lime-Qwen4-35B-A3B-GGUF

## Resumen

Lime-Qwen4-35B-A3B-GGUF es una variante de investigación intermedia, publicada por aidevgen, que cuantiza el modelo base Qwen/Qwen4-35B-A3B a formato GGUF. Se trata de una mezcla de expertos (MoE) de aproximadamente 56.400 millones de parámetros totales, con unos 35.000 millones activos según la nomenclatura del modelo (35B-A3B), orientada a inferencia local en CPU y GPU mediante llama.cpp y el motor propio de aidevgen.

El interés de esta variante es metodológico: combina la receta de tensores densos de Mango (413 tensores siempre leídos en Q4_K, salvo el grupo de hiperconexión en Q5_K) con expertos enrutados bajados a Q3_K en todas las capas MoE. El propio autor declara que el archivo falló su puerta de calidad (KLD media de 0,1516 frente a un umbral de 0,024) y no lo recomienda para producción; se mantiene público como sonda de investigación para documentar por qué sus variantes publicadas se detienen en un nivel k-quant menos agresivo para expertos.

La relevancia ahora es doble: por un lado, muestra los límites prácticos de la cuantización k-quant agresiva en modelos MoE; por otro, sirve de referencia para quien quiera reproducir la evaluación de calidad (KLD, same-top-token, ratio de perplejidad) antes de desplegar un GGUF cuantizado en local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (arquitectura GGUF `qwen4exp`) |
| Parametros totales | 56.376.690.560 (metadatos del Hub); nomenclatura del modelo: 35B-A3B |
| Parametros activos | 35B (según nomenclatura 35B-A3B; no se detalla el desglose exacto) |
| Longitud de contexto | No disponible en la información proporcionada (el ejemplo de ejecución usa `-c 8192`) |
| Tipos de cuantizacion | GGUF k-quant: tensores densos en Q4_K, grupo de hiperconexión en Q5_K, expertos enrutados en Q3_K; etiqueta `imatrix` |
| Idiomas soportados | Inglés (`en`) |
| Licencia | aidevgen-community-license-1.0 (`license: other`) |
| Formato de pesos | GGUF en dos partes (16,27 GB + 11,52 GB; repo de 27,8 GB) |

## Arquitectura y entrenamiento

El modelo es una cuantización GGUF del base Qwen/Qwen4-35B-A3B, un transformer de mezcla de expertos. La receta de cuantización de Lime parte de la de Mango: 413 tensores densos siempre leídos en Q4_K, con el grupo de hiperconexión mantenido en Q5_K, y añade un descenso adicional de dos niveles k-quant en los expertos enrutados de todas las capas MoE hasta Q3_K (un nivel por debajo de la variante publicada Cherry). La cuantización emplea una matriz de importancia (`imatrix`) y está pensada para cargarse en llama.cpp b12969 o superior, ik_llama.cpp o el motor aidevgen.

No se proporcionan datos de entrenamiento del modelo base (número de tokens, composición del dataset, RLHF/DPO) en la información disponible. Como innovación técnica destacable del ecosistema de ejecución, la model card menciona decodificación especulativa MTP (`--spec-type draft-mtp` con vocabulario de borrador de 65.536 tokens) y un conjunto de optimizaciones del motor aidevgen (`AIDEV_RANGEKERN`, `AIDEV_HC_FAST`, `AIDEV_FUSED_GATE`, `AIDEV_GDN_STATE_DIRECT`, entre otras). No se midió velocidad para este archivo concreto: se evaluó como sonda de puerta de calidad.

## Capacidades

- Generación de texto conversacional en inglés (`pipeline_tag: text-generation`, etiqueta `conversational`).
- Razonamiento y respuesta multi-turno mediante plantilla Jinja (`--jinja`).
- Ejecución local en CPU y en GPU (backends CUDA y Vulkan incluidos en el paquete del motor).
- Decodificación especulativa MTP para acelerar la generación.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`).
- Capacidades de visión, audio, tool calling o agentes: no disponibles en la información proporcionada.
- Modo de razonamiento con etiquetas think: no disponible en la información proporcionada.

## Casos de uso

- Investigación sobre cuantización k-quant en MoE: usar Lime como referencia negativa para medir el coste de calidad (KLD 0,1516, same-top 84,98 %) al bajar expertos a Q3_K y justificar umbrales de compresión en futuros despliegues.
- Auditoría de puertas de calidad: reproducir el protocolo del autor (KLD frente al archivo original, same-top-token, ratio de perplejidad y comparación de 300 preguntas) para validar que una métrica de precisión de 300 preguntas no detecta el daño que sí captura el KLD.
- Inferencia local en equipos con RAM limitada: con ~28 GB de descarga y ejecución en CPU (`-dev none`, `-ngl 0`), permite probar un MoE grande en máquinas sin GPU dedicada, aceptando la pérdida de calidad documentada.
- Experimentación con decodificación especulativa MTP: el comando de ejemplo con `--spec-type draft-mtp` y `draft_vocab_65536.txt` sirve para estudiar el equilibrio entre velocidad y aceptación de borradores en modelos MoE.
- Evaluación comparativa de recetas de cuantización: contrastar Lime (expertos Q3_K) con Mango (CPU), Cherry (GPU) y Durian (sin censura) sobre el mismo modelo base para caracterizar la frontera calidad/tamaño.
- Desarrollo de pipelines de servidor local: el ejemplo con `llama-server` en `127.0.0.1:8080`, CORS restringido a localhost y `-np 1` sirve como base para prototipos de API local en inglés, siempre que no se exija calidad de producción.

## Benchmarks y rendimiento

| Metrica | Lime (Q3_K en expertos) | Umbral exacto del autor | Umbral laxo del autor |
|---|---|---|---|
| KLD media vs. original | 0,1516 ± 0,0064 | ≤ 0,024 | ~0,10 |
| Same-top-token | 84,98 % ± 0,71 % | ≥ 93 % | no disponible |
| Ratio de perplejidad | 1,0147 ± 0,0149 | no disponible | no disponible |
| Precisión en 300 preguntas | 96,33 % (vs. 95,33 % de Mango) | no significativo | no aplica |

El autor indica que el archivo falla la puerta exacta por un factor de aproximadamente 6 y también el presupuesto laxo por alrededor de un 50 %. La comparación de 300 preguntas no es estadísticamente significativa y el propio autor advierte de que esa métrica no es lo bastante sensible para detectar el daño que captura el KLD. No se publicaron resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) ni mediciones de velocidad en la información disponible.

## Requisitos de hardware

- VRAM/RAM: descarga de ~28 GB (16,27 GB + 11,52 GB); el comando recomendado es de CPU (`-dev none`, `-ngl 0`), por lo que el modelo se ejecuta en memoria del sistema.
- RAM recomendada: el autor aconseja añadir `--cache-ram 0` en equipos con menos de ~40 GB de RAM, porque la caché de prompt por defecto de 8 GB compite con el modelo.
- GPU: el paquete del motor incluye backends CUDA y Vulkan, seleccionables con `-dev CUDA0` o `-dev Vulkan0`; no se especifican modelos de GPU concretos ni VRAM mínima para modo GPU.
- Despliegue: llama.cpp b12969 o superior, ik_llama.cpp, el motor aidevgen (lanzador para Windows y Linux) y `llama-server` con plantilla Jinja.
- Latencia y throughput: no disponibles; el autor no realizó medición de velocidad para este archivo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad (KLD) | Licencia | Uso recomendado |
|---|---|---|---|---|---|
| Lime-Qwen4-35B-A3B-GGUF | 56,4B totales (35B-A3B) | no disponible | 0,1516 (falla puerta) | aidevgen-community-license-1.0 | Investigación, no producción |
| Mango-Qwen4-35B-A3B-GGUF | mismo base | no disponible | no disponible | aidevgen-community-license-1.0 | CPU, uso diario |
| Cherry-Qwen4-35B-A3B-GPU-GGUF | mismo base | no disponible | no disponible | aidevgen-community-license-1.0 | GPU |
| Durian-Qwen4-35B-A3B-Uncensored-GGUF | mismo base | no disponible | no disponible | aidevgen-community-license-1.0 | Variante sin censura |

Los tres modelos comparables comparten el mismo base Qwen/Qwen4-35B-A3B y la misma familia de licencia; la diferencia está en la receta de cuantización y en el caso de uso previsto. No se dispone de datos de benchmarks de Mango, Cherry ni Durian en la información proporcionada.

## Limitaciones y advertencias

- El autor declara explícitamente que esta variante falló su puerta de calidad y no se recomienda para producción; el lanzador de aidevgen no la selecciona automáticamente.
- Riesgo elevado de degradación de calidad: KLD de 0,1516 frente a un umbral de 0,024 y same-top de 84,98 % frente a un mínimo de 93 %.
- La métrica de 300 preguntas (96,33 % frente a 95,33 % de Mango) no es fiable para detectar el daño de cuantización; no debe usarse como única validación.
- Solo soporta inglés (`en`); no hay evidencia de capacidades multilingües.
- La licencia aidevgen-community-license-1.0 es de tipo `other`: deben revisarse las condiciones del archivo LICENSE antes de cualquier uso comercial.
- No hay mediciones de velocidad ni de latencia; el rendimiento en producción es desconocido.
- La longitud de contexto no está documentada; el ejemplo de ejecución limita a 8192 tokens.
- Requiere llama.cpp b12969 o superior, ik_llama.cpp o el motor aidevgen; no se garantiza compatibilidad con otras herramientas GGUF.
- En equipos con menos de ~40 GB de RAM es necesario desactivar la caché de prompt (`--cache-ram 0`) para evitar contención de memoria.

## Enlaces

- Hugging Face: https://huggingface.co/aidevgen/Lime-Qwen4-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Mango (CPU): https://huggingface.co/aidevgen/Mango-Qwen4-35B-A3B-GGUF
- Cherry (GPU): https://huggingface.co/aidevgen/Cherry-Qwen4-35B-A3B-GPU-GGUF
- Durian (uncensored): https://huggingface.co/aidevgen/Durian-Qwen4-35B-A3B-Uncensored-GGUF
- Web del autor: https://aidevgen.org
- Motor aidevgen: https://github.com/aiddevgen-dev/aidevgen-engine
- Releases del motor: https://github.com/aiddevgen-dev/aidevgen-engine/releases/latest
