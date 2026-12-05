# nbKPS/Inkling-Small-REAP128-GGUF

## Resumen

Inkling-Small-REAP128-GGUF es una colección de cuantizaciones GGUF del modelo multimodal Inkling-Small de ThinkingMachines, publicadas por nbKPS (Kith Precision Services). El modelo base es un transformer de mezcla de expertos (MoE) de 276.000 millones de parámetros totales con 12.000 millones activos por token, que procesa texto, imagen y audio. La variante REAP128 aplica poda de expertos enrutados, reduciendo de 256 a 128 expertos por capa sin reentrenamiento posterior (corte "unhealed"), lo que reduce el coste de inferencia a cambio de cierta pérdida de calidad.

El interés de esta publicación es práctico: ofrece tres builds GGUF optimizados para llama.cpp con soporte de Inkling, con cuantizaciones mixtas que combinan precisión muy baja en los expertos enrutados (IQ1_M, IQ2_XXS, MXFP4) con Q8_0 en el resto de tensores y F32 en las proyecciones de atención relativa y convoluciones cortas. Esto permite ejecutar un modelo de 276B en hardware que de otro modo no podría albergarlo, manteniendo las torres de visión y audio en F16 mediante un archivo mmproj separado.

La relevancia actual reside en la técnica REAP (Router-weighted Expert Activation Pruning), descrita por Lasby et al. en 2025, que se ha consolidado como método de compresión de MoE. El modelo está pensado para desarrolladores que necesitan un modelo multimodal de gran contexto (131.072 tokens) con capacidad de tool calling, y que priorizan el despliegue local o en servidores modestos frente a la fidelidad absoluta al modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (texto + vision + audio) |
| Parametros totales | 134.785.203.754 (segun safetensors del repo); el modelo base declara 276B totales / 12B activos |
| Parametros activos | 12B (modelo base) |
| Longitud de contexto | 131.072 tokens (configuracion de ejemplo en llama-server) |
| Tipos de cuantizacion | IQ1_M/IQ2_XXS, IQ3_S/IQ3_XXS, MXFP4/MXFP4; tensores no-expertos en Q8_0; atencion relativa y convoluciones en F32; torres vision/audio en F16 |
| Idiomas soportados | no disponible |
| Licencia | other (se aplica la licencia del modelo base ThinkingMachines/Inkling-Small) |
| Formato de pesos | GGUF (safetensors para el modelo base; BF16 en nbKPS/inkling-reap128-bf16) |

## Arquitectura y entrenamiento

El modelo base Inkling-Small es un transformer de mezcla de expertos con 256 expertos enrutados por capa, de los cuales se activan un subconjunto por token (12B activos de 276B totales). Incorpora atención con proyección relativa (`attn_rel_proj`), convoluciones cortas y torres separadas de visión y audio, lo que lo convierte en un modelo multimodal nativo. Esta variante REAP128 reduce los expertos enrutados de 256 a 128 por capa mediante poda guiada por la activación ponderada por router (REAP, Lasby et al., 2025), sin fase de recuperación o reentrenamiento posterior.

Las cuantizaciones fueron generadas con una imatrix calculada sobre el propio modelo podado, lo que mejora la asignación de bits en los expertos supervivientes. Los tensores no-expertos (atención, expertos compartidos, embeddings, salida) se mantienen en Q8_0, mientras que `attn_rel_proj` y las convoluciones cortas se conservan en F32 por sensibilidad numérica. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base usó RLHF o DPO.

## Capacidades

- Generación de texto conversacional multi-turno con contexto de hasta 131.072 tokens.
- Procesamiento de imagen mediante torre de visión (archivo `mmproj-inkling-f16.gguf`).
- Procesamiento de audio mediante torre dedicada incluida en el mmproj.
- Tool calling y function calling (requiere la plantilla `Inkling.patched.jinja` para funcionar en llama.cpp).
- Razonamiento multi-paso con formato de razonamiento configurable (`--reasoning-format auto`).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Integración con llama.cpp mediante `llama-server` y endpoints compatibles.

## Casos de uso

- Asistente conversacional de contexto largo: con 131.072 tokens de ventana, el modelo puede mantener conversaciones con documentos extensos o historiales completos sin truncar, adecuado para atención al cliente técnica o soporte interno.
- Análisis de documentos con imagen y audio: al incluir torres de visión y audio, permite transcribir y razonar sobre reuniones grabadas o capturas de pantalla en un solo pipeline.
- Agentes con tool calling: la plantilla parcheada habilita function calling en llama.cpp, lo que permite construir agentes que consulten APIs, bases de datos o sistemas de ficheros en flujos multi-paso.
- Despliegue en hardware de gama alta consumer: el build IQ1_M/IQ2_XXS de 34 GiB cabe en configuraciones con 48 GB de VRAM (por ejemplo, dos RTX 4090 o una RTX 6000 Ada), permitiendo ejecutar un modelo de 276B en local.
- Procesamiento por lotes en servidores con múltiples GPU: el build MXFP4 de 70 GiB se ajusta a nodos de 80 GB (A100/H100) y ofrece mayor fidelidad para tareas de generación masiva.
- Investigación sobre poda de MoE: los cortes BF16 publicados en `nbKPS/inkling-reap128-bf16` y `nbKPS/inkling-reap192-bf16` permiten estudiar el impacto de REAP comparando 128 y 192 expertos frente al modelo original.
- Transcripción y resumen de contenido audiovisual: la torre de audio F16 combinada con el contexto largo permite resumir grabaciones extensas en una sola pasada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 34 GiB (build IQ1_M/IQ2_XXS), 55 GiB (build IQ3_S/IQ3_XXS), 70 GiB (build MXFP4).
- GPU recomendadas: A100 80 GB o H100 para el build MXFP4; RTX 6000 Ada (48 GB) o dos RTX 4090 para el build IQ1_M/IQ2_XXS; el build IQ3_S requiere al menos 64 GB de VRAM agregada.
- No cabe en una única GPU consumer de 24 GB (RTX 4090, 3090) en ninguno de los builds publicados.
- Despliegue mediante llama.cpp (`llama-server`) con soporte de Inkling; se requiere `-ngl 999`, `-fa on` y caché K en q8_0 con caché V en f16.
- El repositorio ocupa 170,6 GB e incluye seis shards por build más el mmproj F16.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Formato |
|---|---|---|---|---|---|
| Inkling-Small-REAP128 (esta ficha) | 276B totales / 12B activos (128 expertos) | 131.072 | Texto, vision, audio | other | GGUF |
| Inkling-Small (base) | 276B totales / 12B activos (256 expertos) | no disponible | Texto, vision, audio | other | safetensors |
| inkling-reap192-bf16 | 276B totales / 12B activos (192 expertos) | no disponible | Texto, vision, audio | other | safetensors (BF16) |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Los cortes REAP son "unhealed": no hay reentrenamiento tras la poda, por lo que la calidad puede degradarse respecto al modelo base de 256 expertos, especialmente en tareas que dependían de los expertos eliminados.
- La licencia es "other" y remite a la del modelo base ThinkingMachines/Inkling-Small; es imprescindible revisar los términos de esa licencia antes de cualquier uso comercial.
- La plantilla de chat upstream falla en llama.cpp con peticiones que incluyen herramientas; es obligatorio usar `Inkling.patched.jinja`, que sustituye `tojson(sort_keys=true)` por `tojson`.
- La caché V debe mantenerse en f16 en esta arquitectura; usar cuantización en V puede producir salidas incorrectas.
- Riesgo de alucinación inherente a modelos de lenguaje de gran escala, agravado por la poda de expertos.
- Idiomas soportados no documentados; no se garantiza cobertura multilingüe más allá del inglés.
- El tamaño del repo (170,6 GB) y la necesidad de múltiples GPU limitan su uso a infraestructura especializada.
- No se han publicado evaluaciones de sesgo ni de seguridad para esta variante podada.

## Enlaces

- Hugging Face: https://huggingface.co/nbKPS/Inkling-Small-REAP128-GGUF
- Modelo base: https://huggingface.co/ThinkingMachines/Inkling-Small
- Corte BF16 REAP128: https://huggingface.co/nbKPS/inkling-reap128-bf16
- Corte BF16 REAP192: https://huggingface.co/nbKPS/inkling-reap192-bf16
- Paper REAP (Lasby et al., 2025): https://arxiv.org/abs/2510.13999
