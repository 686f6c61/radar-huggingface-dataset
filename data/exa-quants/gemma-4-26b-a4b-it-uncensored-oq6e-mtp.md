# exa-quants/Gemma-4-26B-A4B-IT-Uncensored-oQ6e-mtp

## Resumen

Gemma-4-26B-A4B-IT-Uncensored-oQ6e-mtp es una cuantización de 6 bits en formato MLX del modelo Gemma 4 26B-A4B IT, un transformer de mezcla de expertos (MoE) con 26,23B parámetros totales y 4B activos por token, ventana de contexto de 256K y torre de visión. El modelo base ha sido modificado mediante Arbitrary-Rank Ablation (Heretic) para eliminar los rechazos, y esta versión añade la cabeza MTP (multi-token prediction) del asistente de Google fusionada como decodificación especulativa integrada.

El autor es exa-quants, que publica cuantizaciones oQ (oMLX) calibradas con imatrix sobre el conjunto `oqe_code_multilingual`. La relevancia de esta ficha radica en que permite ejecutar un MoE multimodal de 26B en hardware Apple Silicon con un peso en disco de 20,87 GiB (22,4 GB), manteniendo atención y MLP denso en 8 bits y los expertos enrutados en 6 bits, con decodificación especulativa activada por defecto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (128 expertos por capa, 8 activos por token, 30 capas) con torre de visión y cabeza MTP integrada |
| Parametros totales | 26,23B |
| Parametros activos | 4B (aproximado, según nomenclatura A4B) |
| Longitud de contexto | 256K tokens |
| Tipos de cuantizacion | oQ6e (mixed precision: 6 bits expertos/embeddings/MTP, 8 bits atención y MLP denso, BF16 torre de visión y routers) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), shards + `model-mtp.safetensors` |

## Arquitectura y entrenamiento

El modelo es una cuantización del Gemma 4 26B-A4B IT de Google, un transformer MoE con 30 capas, 128 expertos enrutados por capa y 8 activos por token. La cuantización oQ6e (oMLX v0.8.7) aplica precisión mixta calibrada con imatrix sobre `oqe_code_multilingual` (256 muestras × 512 tokens): los expertos enrutados (22,84B parámetros), embeddings (0,74B) y la cabeza MTP (0,42B) se almacenan en 6 bits afines con grupo 64; la atención (1,11B) y el MLP denso (0,54B) se mantienen en 8 bits; la torre de visión y el proyector (0,57B) permanecen en BF16. El total almacenado es de 20,87 GiB con 6,84 bits por peso de media.

Sobre el modelo base se aplicó una modificación de rechazos mediante Arbitrary-Rank Ablation de Heretic v1.2.0+custom en las capas 11 a 30, que según la model card reduce los rechazos de 99/100 a 0/100 en un conjunto de 100 prompts dañinos, con una divergencia KL de 0,0799 respecto al original. La cabeza MTP del asistente de Google (`google/gemma-4-26B-A4B-it-assistant`) se fusiona en `model-mtp.safetensors` como decodificación especulativa verificada por el modelo objetivo, de modo que la especulación afecta a la velocidad pero no a la distribución de salida.

## Capacidades

- Generación de texto conversacional multi-turno con ventana de 256K tokens.
- Razonamiento y matemáticas (capacidad heredada del modelo base; sin benchmarks publicados en esta ficha).
- Generación de código, con calibración imatrix específica sobre un conjunto código-multilingüe.
- Visión-lenguaje: entrada de imagen y texto (`image-text-to-text`), con torre de visión y proyector conservados en BF16.
- Modo de pensamiento (thinking) opcional: desactivado por defecto, se activa prefijando el system prompt con la etiqueta think.
- Decodificación especulativa mediante cabeza MTP integrada, activada por defecto en la configuración oMLX suministrada.
- Alternativa de especulación con DFlash (mutuamente excluyente con MTP).
- Tool calling y uso en agentes: no disponible de forma explícita en la información proporcionada.
- Capacidades multilingües: no disponible.

## Casos de uso

- Asistente multimodal local en Apple Silicon: el modelo cabe en 20,87 GiB y se carga desde la app oMLX, permitiendo conversaciones con imagen y texto sin conexión a servicios externos.
- Análisis de documentos largos: la ventana de 256K tokens permite procesar informes extensos, contratos o transcripciones completas en una sola pasada.
- Generación de código asistida en local: la calibración imatrix sobre un conjunto código-multilingüe y los 8 bits en atención/MLP denso favorecen la fidelidad en tareas de programación.
- Investigación sobre alineación y seguridad: la variante sin rechazos permite estudiar el comportamiento del modelo ante prompts dañinos en entornos controlados, con la divergencia KL documentada (0,0799).
- Prototipado de pipelines VLM: la torre de visión en BF16 y la plantilla de chat conservada permiten integrar el modelo en flujos de descripción de imágenes o extracción de información visual.
- Evaluación de decodificación especulativa: la cabeza MTP integrada permite medir el impacto en throughput de la especulación verificada por el objetivo en hardware Apple.
- Despliegue en estaciones de trabajo con memoria unificada: al no requerir descarga separada del asistente, simplifica el empaquetado y la distribución de entornos reproducibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica únicamente que se realizó una prueba de humo (smoke test) en oMLX 0.8.7 para carga VLM, generación de texto con MTP activado y desactivado, y entrada de imagen, sin medición de velocidad.

## Requisitos de hardware

- VRAM/memoria: 20,87 GiB de pesos en disco; se recomienda al menos 24 GB de memoria unificada para cargar el modelo con margen para el contexto KV.
- GPU recomendadas: hardware Apple Silicon con memoria unificada (la librería es MLX); no se documenta soporte para GPU NVIDIA en esta ficha.
- Cabe en consumer GPU: no disponible para NVIDIA; en Apple Silicon, equipos con 24 GB o más (por ejemplo, Mac con chip M-series de gama alta).
- Opciones de despliegue: app oMLX (librería mlx); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la model card indica explícitamente que la prueba fue de corrección, no de velocidad.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Gemma-4-26B-A4B-IT-Uncensored-oQ6e-mtp (este) | 26,23B (4B activos) | 256K | MLX safetensors, 6,84 bits/peso | Apache 2.0 | Sin rechazos, MTP integrada, visión BF16 |
| Gemma-4-26B-A4B-IT-Uncensored-oQ8e-mtp | 26,23B (4B activos) | 256K | MLX safetensors, 8 bits | Apache 2.0 | Misma familia, mayor precisión y tamaño |
| Gemma-4-26B-A4B-IT-Uncensored-oQ4e-mtp | 26,23B (4B activos) | 256K | MLX safetensors, 4 bits | Apache 2.0 | Misma familia, menor tamaño y precisión |
| trohrbaugh/gemma-4-26B-A4B-it-heretic-ara-v2 | 26,23B (4B activos) | 256K | BF16 | Apache 2.0 | Modelo base sin cuantizar, sin MTP fusionada |
| google/gemma-4-26B-A4B-it-assistant | 0,42B (cabeza MTP) | no disponible | safetensors | Apache 2.0 | Asistente para decodificación especulativa |

## Limitaciones y advertencias

- El modelo ha sido ablacionado para eliminar rechazos; puede producir contenido dañino o inapropiado y no debe desplegarse en aplicaciones orientadas al público sin filtros adicionales.
- Los rechazos no se volvieron a medir sobre esta cuantización concreta; las cifras 0/100 corresponden al modelo BF16 upstream.
- La divergencia KL de 0,0799 respecto al original indica una degradación medible de la distribución, aunque moderada.
- La cuantización a 6 bits en expertos puede introducir pérdida de calidad frente al BF16 original; no hay benchmarks que la cuantifiquen.
- Requiere hardware Apple Silicon y la app oMLX; no hay soporte documentado para otros runtimes.
- El emparejamiento y la velocidad con DFlash no se han evaluado en esta release.
- La model card no documenta sesgos conocidos, cobertura de idiomas ni riesgos específicos de alucinación.
- Existen 189 claves duplicadas eliminadas de los safetensors respecto al origen; la carga estricta VLM depende de esa corrección.
- Licencia Apache 2.0 heredada de Gemma 4; revisar `LICENSE` para condiciones adicionales de uso.

## Enlaces

- Hugging Face: https://huggingface.co/exa-quants/Gemma-4-26B-A4B-IT-Uncensored-oQ6e-mtp
- Modelo base sin cuantizar: https://huggingface.co/trohrbaugh/gemma-4-26B-A4B-it-heretic-ara-v2
- Gemma 4 26B-A4B IT: https://huggingface.co/google/gemma-4-26B-A4B-it
- Asistente MTP: https://huggingface.co/google/gemma-4-26B-A4B-it-assistant
- Cuantización oQ8e: https://huggingface.co/exa-quants/Gemma-4-26B-A4B-IT-Uncensored-oQ8e-mtp
- Cuantización oQ4e: https://huggingface.co/exa-quants/Gemma-4-26B-A4B-IT-Uncensored-oQ4e-mtp
- DFlash alternativa: https://huggingface.co/exa-quants/Gemma-4-26B-A4B-IT-DFlash-MLX-6bit
- oMLX: https://github.com/jundot/omlx
- Heretic: https://github.com/p-e-w/heretic
- PR Arbitrary-Rank Ablation: https://github.com/p-e-w/heretic/pull/211
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
