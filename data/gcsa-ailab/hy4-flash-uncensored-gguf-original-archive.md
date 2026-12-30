# GCSA-AiLab/Hy4-Flash-Uncensored-GGUF-Original-Archive

## Resumen

Hy4-Flash-Uncensored-GGUF-Original-Archive es un repositorio de archivo publicado por GCSA-AiLab que contiene conversiones a formato GGUF del modelo Hy4-Flash Uncensored, una variante "abliterada" (sin censura) del modelo Hy4 Flash de Tencent. El modelo original es un transformer de arquitectura MoE (mixture of experts) con aproximadamente 220.000 millones de parámetros totales —incluyendo 63,5B en la tabla Engram— y unos 12.000 millones de parámetros activos por token. Está orientado a documentos largos y razonamiento visual, con una ventana de contexto de hasta 1.048.576 tokens.

La variante Uncensored se obtiene fusionando un adaptador LoRA (denominado ARA) sobre el checkpoint Hy4-flash-FP8 de Tencent, modificando las capas 8 a 39 (módulos `self_attn.o_proj`, `mlp.shared_experts.down_proj` y `mlp.routed_expert_up_proj`). Como consecuencia, el modelo puede generar contenido que el modelo base normalmente rechaza. Este repositorio ofrece dos cuantizaciones GGUF (Q4_K_M y Q8_0) junto con un proyector de visión (mmproj) para entrada de imágenes.

Es relevante porque demuestra la viabilidad de cuantizar y ejecutar localmente un modelo MoE de más de 200B parámetros, aunque con requisitos de hardware y almacenamiento muy exigentes (151-218 GiB por variante). El modelo solo soporta inglés y chino, y su licencia es "other", con restricciones que deben consultarse antes de cualquier uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts) con atención dispersa alternada con ventanas deslizantes; 42 capas; cada capa MoE usa 16 de 512 expertos enrutados más un experto compartido; incluye tabla Engram |
| Parametros totales | Aproximadamente 218.938.353.741 (~220B), incluyendo 63,5B en Engram |
| Parametros activos | Aproximadamente 12B por token |
| Longitud de contexto | Hasta 1.048.576 tokens (1M), sujeto a runtime y memoria |
| Tipos de cuantizacion | GGUF Q4_K_M (~151,336 GiB) y Q8_0 (~217,803 GiB); proyector de visión en BF16 |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | other |
| Formato de pesos | GGUF (shards); proyector mmproj en GGUF |

## Arquitectura y entrenamiento

Hy4 Flash de Tencent emplea una arquitectura MoE con 42 capas. Cada capa MoE activa 16 de 512 expertos enrutados más un experto compartido, lo que da lugar a aproximadamente 12B parámetros activos por token sobre un total de unos 220B. El modelo alterna atención dispersa con ventanas deslizantes para conectar indicios distantes manteniendo el detalle cercano, e incorpora Engram, un mecanismo que añade representaciones aprendidas de secuencias de tokens (63,5B parámetros). La ventana de contexto alcanza 1.048.576 tokens.

No se dispone de información detallada sobre los datos de entrenamiento (número de tokens, composición del dataset, uso de RLHF o DPO). La variante Uncensored se genera mediante la fusión del adaptador LoRA ARA sobre el checkpoint Hy4-flash-FP8 de Tencent, modificando las capas 8 a 39 en los módulos `self_attn.o_proj`, `mlp.shared_experts.down_proj` y `mlp.routed_expert_up_proj`. La conversión a GGUF se realizó desde el checkpoint fusionado pasando por un intermedio en BF16 mediante una revisión de llama.cpp. La inferencia de imágenes requiere un runtime que soporte esta arquitectura y el fichero mmproj correspondiente; la card indica que la inferencia de imagen con esta conversión GGUF no está validada.

## Capacidades

- Generación de texto conversacional y razonamiento (el modelo de instrucciones puede responder directamente o razonar primero).
- Procesamiento de documentos largos gracias a su ventana de contexto de hasta 1M tokens (comparación de cláusulas, análisis de contratos, etc.).
- Entrada de imágenes y salida de texto, mediante el proyector de visión mmproj (soporte no validado en esta conversión GGUF).
- Capacidad multilingüe limitada a inglés y chino.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Variante "uncensored": el adaptador LoRA fusionado puede producir contenido que el modelo base normalmente rechaza.

## Casos de uso

- Análisis de contratos y documentos legales extensos: con hasta 1M tokens de contexto, el modelo puede comparar versiones de un contrato, citar cláusulas con número de versión y página, y señalar apéndices que mantienen términos obsoletos.
- Investigación documental de gran volumen: procesar libros, informes o expedientes completos en una sola pasada sin troceado, manteniendo coherencia entre secciones distantes gracias a la atención dispersa.
- Generación de texto creativo sin filtros: la variante uncensored permite redacción de ficción o contenido que el modelo base suele rechazar, en inglés o chino.
- Asistencia en tareas de razonamiento visual (si se valida el proyector mmproj): extracción de información de capturas, diagramas o imágenes junto con documentos largos.
- Despliegue local con privacidad: ejecución en infraestructura propia mediante llama.cpp, evitando el envío de datos sensibles a servicios en la nube.
- Evaluación e investigación de seguridad: comparar el comportamiento del modelo base con el abliterado para estudiar el efecto del borrado de la alineación en distintas tareas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: la cuantización Q4_K_M ocupa ~151 GiB de pesos; Q8_0 ocupa ~218 GiB. A ello hay que sumar memoria para el contexto (motivo potente, ya que se admiten hasta 1M tokens) y overhead del runtime.
- GPU recomendadas: no disponibles de forma explícita en la información; por tamaño de pesos, se requiere un sistema multi-GPU o nodo de alta capacidad (varios A100/H100 80 GB para Q4_K_M o Q8_0, o dispositivos con suficiente memoria combinada).
- Cabe en GPU de consumo: no, dadas las dimensiones del modelo (151-218 GiB), imposible en una única RTX 4090 (24 GB).
- Opciones de despliegue: llama.cpp (build que soporte Hy4 Flash y Engram); los shards se encadenan automáticamente al cargar el primero. Se aconseja ajustar `-ngl`, contexto y memoria, y considerar `--no-repack` si la memoria es limitada. Otras opciones (vLLM, TGI, Ollama) no se mencionan en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Hy4-Flash-Uncensored-GGUF (este) | ~220B totales / ~12B activos | 1M tokens | other | GGUF en Hugging Face (Q4_K_M, Q8_0) |
| tencent/Hy4-flash-FP8 | ~220B totales / ~12B activos | 1M tokens | no disponible en esta ficha | FP8 en Hugging Face |
| Hy4-Flash-Uncensored-Archive (base del adaptador) | ~220B | 1M tokens | other | Hugging Face |
| Alternativas de misma categoría (otros MoE >200B) | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks que permitan comparar el rendimiento de este modelo frente al original o frente a otras alternativas.

## Limitaciones y advertencias

- El modelo solo soporta inglés y chino; otros idiomas no están garantizados.
- Al estar "desbloqueado" (abliterado), puede generar contenido que el modelo base rechaza; esto implica riesgos de seguridad y cumplimiento que deben gestionarse.
- La inferencia de imágenes con esta conversión GGUF no está validada; requiere runtime con soporte de visión y el fichero mmproj correspondiente.
- Licencia "other": no se detallan las condiciones; es imprescindible revisar los términos antes de cualquier uso comercial.
- La ventana de contexto de 1M tokens depende del runtime y la memoria; el uso real puede ser inferior.
- Riesgo de alucinación no cuantificado; no hay benchmarks publicados.
- Requisitos de almacenamiento y memoria muy elevados (151-218 GiB solo de pesos), lo que limita el despliegue a infraestructura de alta capacidad.
- Sesgos conocidos: no disponibles en la información proporcionada.

## Enlaces

- Hugging Face del repositorio: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-GGUF-Original-Archive
- Versión Q4_K_M: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-GGUF-Q4_K_M
- Versión Q8_0: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-GGUF-Q8_0
- Modelo base (adaptador LoRA): https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-Archive
- Modelo original de Tencent: https://huggingface.co/tencent/Hy4-flash-FP8
- Configuración oficial del modelo original: https://huggingface.co/tencent/Hy4-flash-FP8/blob/main/config.json
- README en inglés: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-GGUF-Original-Archive/blob/main/README.md
- README en chino simplificado: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-GGUF-Original-Archive/blob/main/README_zh.md
- README en chino tradicional: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-GGUF-Original-Archive/blob/main/README_zh_Hant.md
- README en japonés: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-GGUF-Original-Archive/blob/main/docs/ja.md
- README en coreano: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-GGUF-Original-Archive/blob/main/docs/ko.md
- README en francés: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-GGUF-Original-Archive/blob/main/docs/fr.md
- README en portugués: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-GGUF-Original-Archive/blob/main/docs/pt.md
- Revisión de archivos: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-GGUF-Original-Archive/tree/401314e5a8d3ce2d6531d50792cc99022c3ef25e
