# jekunz/Gemma3-4B-is-Base-CPT

## Resumen

Gemma3-4B-is-Base-CPT es un modelo derivado de google/gemma-3-4b-pt obtenido mediante preentrenamiento continuado (continued pre-training, CPT) sobre texto en islandés. Lo publica el usuario jekunz como parte de un estudio comparativo sobre cómo recuperar la capacidad de seguir instrucciones después de un CPT: mediante residuos de instrucción, ajuste fino con datos de instrucciones traducidos automáticamente y CPT del modelo ya ajustado para instrucciones. Esta variante corresponde a la configuración "Base+CPT", es decir, se parte del modelo base preentrenado y se le aplica CPT adicional.

El modelo tiene 4.300.079.472 parámetros (aproximadamente 4,3 mil millones), se distribuye en formato safetensors con la librería transformers y está especializado en islandés (código de idioma `is`). El CPT se realizó sobre 3 millones de contextos de texto islandés extraídos de FineWeb2. Su relevancia radica en que documenta una metodología reproducible para adaptar un modelo multilingüe grande a un idioma de bajos recursos sin perder (o recuperando) la capacidad de instrucción, un problema abierto en la práctica del ajuste de modelos.

Se trata de un modelo de investigación con 0 descargas y 0 likes en el momento de la consulta, publicado en diciembre de 2026, por lo que debe considerarse experimental y no validado en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (familia Gemma 3), texto e imagen; detalles internos no disponibles en la información proporcionada |
| Parametros totales | 4.300.079.472 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan variantes GGUF o cuantizadas) |
| Idiomas soportados | Islandés (`is`) como idioma objetivo del CPT; el modelo base Gemma 3 es multilingüe, pero no se detallan los idiomas efectivamente soportados tras el CPT |
| Licencia | Gemma (términos de licencia de Google Gemma) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de google/gemma-3-4b-pt, un transformer multimodal de la familia Gemma 3 capaz de procesar texto e imágenes (pipeline declarado como text-generation, con tag image-text-to-text en el Hub). No se proporcionan en la información disponible detalles sobre el número de capas, dimensiones, mecanismo de atención o innovaciones concretas de la arquitectura.

El entrenamiento consistió en un preentrenamiento continuado sobre 3 millones de contextos de texto en islandés procedentes del dataset FineWeb2 (HuggingFaceFW/fineweb-2). El modelo forma parte de un estudio comparativo que evalúa tres estrategias para recuperar la capacidad de seguir instrucciones tras el CPT: (1) residuos de instrucción, (2) ajuste fino sobre datos de instrucciones traducidos automáticamente y (3) CPT del modelo ya ajustado para instrucciones. Esta ficha corresponde a la configuración Base+CPT, es decir, CPT aplicado directamente sobre el modelo base preentrenado. No se documentan en la información disponible el número total de tokens de entrenamiento, la composición exacta del dataset, ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Generación de texto en islandés, idioma objetivo del preentrenamiento continuado.
- Capacidad multimodal heredada del modelo base Gemma 3 (procesamiento de imagen y texto), aunque el pipeline declarado es text-generation y no se detalla el rendimiento tras el CPT.
- Razonamiento y generación de código: capacidades heredadas del modelo base, no evaluadas específicamente en esta variante.
- Soporte de tool calling / function calling: no documentado en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado en la información disponible.
- Capacidades multilingües: el modelo base es multilingüe, pero el CPT se centró en islandés y no se reporta el impacto sobre otros idiomas.
- Modo de razonamiento extendido (etiquetas think): no documentado en la información disponible.

## Casos de uso

- Adaptación de modelos grandes a idiomas de bajos recursos: sirve como referencia metodológica para investigadores que quieran replicar el pipeline de CPT sobre FineWeb2 en otros idiomas con pocos datos, comparando las tres estrategias del estudio.
- Generación de texto en islandés: el modelo puede emplearse para tareas de continuación de texto y generación libre en islandés, aprovechando los 3 millones de contextos de CPT.
- Investigación sobre olvido catastrófico: al ser la configuración Base+CPT del estudio, permite medir cuánta capacidad de seguimiento de instrucciones se pierde tras el CPT y compararla con las variantes de residuos de instrucción y ajuste fino.
- Punto de partida para ajuste fino posterior: al estar basado en el modelo preentrenado y no en el ajustado para instrucciones, es adecuado como base para experimentos de SFT o DPO en islandés.
- Evaluación comparativa de modelos Gemma 3 adaptados: útil en pipelines de evaluación de benchmarks en islandés para contrastar el efecto del CPT frente al modelo original google/gemma-3-4b-pt.
- Prototipado de asistentes en islandés: con las cautelas propias de un modelo experimental sin validación en producción, puede usarse en demos de generación de texto y procesamiento de documentos en islandés.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 4,3 mil millones de parámetros en precisión completa (fp32) se requieren aproximadamente 17 GB de VRAM; en bf16/fp16, unos 8,6 GB; en cuantización de 8 bits, alrededor de 4,3 GB; en 4 bits, unos 2,2 GB (estimaciones teóricas a partir del número de parámetros, no publicadas por el autor).
- GPU recomendadas: no se especifican en la información disponible. Por tamaño, el modelo en bf16 cabe en GPUs con 16 GB o más (por ejemplo, RTX 4090, A100 40 GB, H100); en cuantización 4 bits podría caber en GPUs consumer de 8 GB.
- Cabe en GPU consumer: sí, en bf16 en GPUs de 16 GB o más; en cuantizaciones de 4 u 8 bits, en GPUs de 8 GB o más (estimación).
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (tag text-generation-inference) y endpoints compatibles (tag endpoints_compatible). No se documentan variantes GGUF para llama.cpp ni Ollama.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| jekunz/Gemma3-4B-is-Base-CPT | 4,3 mil millones | No disponible | Sin benchmarks publicados | Gemma | Hugging Face (0 descargas) |
| google/gemma-3-4b-pt | 4,3 mil millones (modelo base del anterior) | No disponible en la información proporcionada | No disponible en la información proporcionada | Gemma | Hugging Face |
| Otras variantes del estudio Instruction Residuals | No disponible | No disponible | No disponible | Gemma (presumiblemente) | Colección en Hugging Face |

No se dispone de datos de benchmarks ni de especificaciones detalladas de los modelos comparables en la información proporcionada, por lo que la comparación se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- Modelo experimental de investigación: 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de validación en producción.
- Riesgo de alucinación: no evaluado en la información disponible; al ser un modelo base con CPT y no un modelo ajustado para instrucciones, es esperable una adherencia limitada a instrucciones.
- Sesgos conocidos: no documentados; el CPT sobre FineWeb2 puede introducir los sesgos del corpus de origen.
- Limitaciones de idioma: el CPT se centró en islandés; el rendimiento en otros idiomas del modelo base no se ha documentado tras el CPT.
- Restricciones de licencia: licencia Gemma de Google, que impone condiciones de uso (incluida la política de uso prohibido de Gemma); debe revisarse antes de cualquier uso comercial.
- Caveat para producción: al ser la configuración Base+CPT del estudio, su objetivo es servir de comparación metodológica, no de despliegue final; se recomienda usar las variantes ajustadas para instrucciones del mismo estudio si se necesita seguir instrucciones.
- No se documentan longitudes de contexto, cuantizaciones soportadas ni requisitos de hardware oficiales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jekunz/Gemma3-4B-is-Base-CPT
- Modelo base: https://huggingface.co/google/gemma-3-4b-pt
- Dataset FineWeb2: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- Colección del estudio Instruction Residuals: https://huggingface.co/collections/jekunz/instruction-residuals-69eb2d44e03a017140b1cecf
