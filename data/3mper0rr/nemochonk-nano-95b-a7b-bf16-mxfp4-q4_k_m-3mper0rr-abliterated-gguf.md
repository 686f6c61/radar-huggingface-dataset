# 3MPER0RR/NemoChonk-Nano-95B-A7B-BF16-MXFP4-Q4_K_M-3MPER0RR-Abliterated-GGUF

## Resumen

NemoChonk Nano 95B A7B Abliterated (GGUF) es una conversión al formato GGUF del checkpoint homónimo publicado por KitaniAI, a su vez derivado del modelo Mistral NemoChonk Nano 95B A7B Preview de Mistral AI. Se trata de un modelo de mezcla de expertos (MoE) con 95.200 millones de parámetros totales y aproximadamente 6.700 millones activos por token, lo que permite ejecutar un modelo de escala 95B con el coste computacional de uno de ~7B. La conversión, realizada por el usuario 3MPER0RR, conserva los pesos MXFP4 originales de los expertos y exporta el resto de tensores en BF16 y F32.

La relevancia de esta ficha radica en que es una variante "abliterated" (sin mecanismos de rechazo) orientada a usos sin restricciones de contenido, distribuida en dos shards GGUF de 41,455 GiB y 14,328 GiB (55,784 GiB en total) para su uso con `llama.cpp`. El modelo hereda una ventana de contexto declarada de hasta 1M tokens y capacidades multimodales de imagen y texto, aunque el propio autor advierte de que ni la inferencia extremo a extremo ni la entrada de imágenes han sido validadas de forma independiente para esta release GGUF concreta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NemoChonk (transformer Mixture-of-Experts) |
| Parametros totales | 95,2B (98.492.739.727 segun metadatos del Hub) |
| Parametros activos | 6,7B |
| Longitud de contexto | Hasta 1M tokens (especificacion upstream; dependiente del runtime) |
| Tipos de cuantizacion | Hibrida: MXFP4 (expertos, 58 tensores), BF16 (405 tensores), F32 (612 tensores) |
| Idiomas soportados | No disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (etiquetada como "other") |
| Formato de pesos | GGUF (2 shards, 55,784 GiB) |

## Arquitectura y entrenamiento

La arquitectura es un transformer de mezcla de expertos denominada `nemochonk` por el lector de GGUF de `llama.cpp`. El modelo cuenta con 512 expertos enrutados, 95,2B parámetros totales y 6,7B activos por token, lo que lo sitúa en la categoría de MoE de gran escala con activación dispersa. El checkpoint original se distribuye en safetensors y esta release es una conversión híbrida: los pesos MXFP4 de los expertos se preservan tal cual (46,219 GiB, ~82,88 % del almacenamiento de tensores), mientras que el resto de tensores compatibles se exportan en BF16 (9,367 GiB) y F32 (0,180 GiB, ~0,32 %). El total auditado es de 1.075 tensores.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO. La variante "Abliterated" implica que el checkpoint base de KitaniAI ha sido modificado para eliminar mecanismos de rechazo, pero no se documenta el método concreto ni el alcance de la modificación. Tampoco se detallan innovaciones técnicas adicionales como decodificación especulativa o atención lineal; la única innovación documentada es la propia conversión híbrida MXFP4/BF16/F32, que busca mantener la precisión de los expertos originales sin inflar el tamaño del fichero.

## Capacidades

- Generación de texto conversacional en pipeline `image-text-to-text`, con soporte declarado de entrada de imagen y texto (no validado en esta release GGUF).
- Razonamiento y generación de código: capacidades heredadas del modelo base, sin benchmarks publicados que las cuantifiquen en esta conversión.
- Ventana de contexto declarada de hasta 1M tokens, sujeta al soporte del runtime de inferencia.
- Arquitectura MoE con 512 expertos enrutados, lo que permite un throughput alto con 6,7B parámetros activos.
- Variante "abliterated": el modelo no aplica los filtros de rechazo del checkpoint original, lo que amplía el rango de respuestas generadas.
- No se documenta soporte explícito de tool calling, function calling, agentes o modo de razonamiento extendido en la información disponible.
- Multilingüismo: no disponible (los idiomas no están declarados en los metadatos).

## Casos de uso

- Despliegue local de un modelo de escala 95B en hardware de gama alta: gracias a la cuantización híbrida MXFP4/BF16, el modelo ocupa 55,784 GiB en disco y puede cargarse con `llama.cpp` en una GPU con 64-80 GB de VRAM o en configuraciones multi-GPU, ofreciendo capacidad de un 95B con coste de inferencia de ~7B activos.
- Investigación sobre alineación y seguridad: la variante "abliterated" permite estudiar el comportamiento de un MoE de gran escala sin mecanismos de rechazo, útil para analizar sesgos, robustez y fronteras de seguridad en modelos abiertos.
- Procesamiento de documentos largos: la ventana declarada de hasta 1M tokens (si el runtime la soporta) habilita tareas de resumen, extracción de entidades y QA sobre corpus extensos en una sola pasada.
- Evaluación comparativa de cuantizaciones: al ser una conversión híbrida documentada tensor a tensor, sirve como caso de estudio para medir el impacto de preservar MXFP4 en expertos frente a cuantizaciones uniformes Q4_K_M.
- Generación de código en pipelines internos: el modelo puede integrarse en flujos de autocompletado o revisión de código con `llama.cpp` como backend, siempre que se valide la calidad de la conversión en la tarea concreta.
- Prototipado multimodal experimental: el pipeline `image-text-to-text` permite explorar tareas de descripción de imágenes o VQA, aunque el autor advierte de que el soporte de imagen no está validado en esta release.
- Base para fine-tuning posterior: al estar en GGUF no es directamente entrenable, pero el checkpoint original en safetensors (`kitaniai/NemoChonk-Nano-95B-A7B-Abliterated`) puede servir de punto de partida para ajuste fino y posterior re-cuantización.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente que la validación realizada es estructural (cabeceras GGUF, enumeración de 1.075 tensores, identificación de la arquitectura `nemochonk` y auditoría de la distribución de almacenamiento) y que no constituye una evaluación de inferencia, perplejidad o benchmarks. Tampoco se han validado de forma independiente la inferencia extremo a extremo ni el soporte de entrada de imágenes para esta release GGUF.

## Requisitos de hardware

- VRAM estimada para inferencia: ~56 GiB solo para los pesos (55,784 GiB en disco); con overhead de KV cache y buffers de runtime, se recomienda al menos 64-80 GB de VRAM para contexto moderado, y más para contextos cercanos a 1M tokens.
- GPU recomendadas: A100 80GB, H100 80GB, H200, o configuraciones multi-GPU (por ejemplo, 2x RTX 4090 de 24 GB no bastan para los pesos completos; se necesitarían al menos 3-4 GPUs de 24 GB con offload parcial).
- No cabe en una GPU de consumo individual (RTX 4090 24 GB, RTX 3090 24 GB) sin offload a RAM del sistema, lo que degradaría severamente el throughput.
- Opciones de despliegue: `llama.cpp` (requiere una build reciente con soporte de la arquitectura `nemochonk`), y previsiblemente servidores compatibles con GGUF como `llama-server`; no se documenta soporte en vLLM, TGI u Ollama para esta arquitectura concreta.
- Latencia y throughput estimados: no disponibles. Al ser MoE con 6,7B activos, el throughput esperado es notablemente superior al de un modelo denso de 95B, pero no hay mediciones publicadas para esta conversión.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| NemoChonk Nano 95B A7B Abliterated (esta release, GGUF) | 95,2B / 6,7B | Hasta 1M (declarado) | mistral-5-ecosystem-open-weight-license | GGUF híbrido MXFP4/BF16 | Conversión de 3MPER0RR; sin benchmarks ni validación de inferencia |
| kitaniai/NemoChonk-Nano-95B-A7B-Abliterated | 95,2B / 6,7B | Hasta 1M (declarado) | mistral-5-ecosystem-open-weight-license | Safetensors | Checkpoint base del que deriva esta conversión |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95,2B / 6,7B | Hasta 1M (declarado) | mistral-5-ecosystem-open-weight-license | Safetensors | Modelo original de Mistral AI, sin modificación abliterated |
| Otras alternativas MoE de escala similar | No disponible | No disponible | No disponible | No disponible | No se dispone de datos verificados de modelos comparables en la información proporcionada |

## Limitaciones y advertencias

- La validación de esta release es únicamente estructural: no hay pruebas de inferencia extremo a extremo, perplejidad ni benchmarks, por lo que el comportamiento real del modelo en producción es desconocido.
- El soporte de entrada de imágenes (pipeline `image-text-to-text`) no está validado en esta conversión GGUF; puede no funcionar según la build de `llama.cpp` utilizada.
- La ventana de contexto de hasta 1M tokens es una especificación upstream; el runtime debe soportarla y el consumo de KV cache a esa longitud es prohibitivo en la mayoría de configuraciones.
- La variante "abliterated" elimina los mecanismos de rechazo del modelo original, lo que incrementa el riesgo de generar contenido dañino, sesgado o inapropiado; no es apta para aplicaciones orientadas al público sin capas adicionales de moderación.
- Licencia `mistral-5-ecosystem-open-weight-license` (etiquetada como "other"): es necesario revisar el texto de `LICENSE.md` antes de cualquier uso comercial, ya que las condiciones de la licencia de Mistral pueden restringir el despliegue en producción.
- Riesgo de alucinación no cuantificado: al no haber benchmarks ni evaluaciones de calidad, no se puede estimar la tasa de alucinación de esta conversión concreta.
- Los idiomas soportados no están declarados; se desconoce el rendimiento multilingüe.
- El modelo requiere builds recientes de `llama.cpp` con soporte de la arquitectura `nemochonk`; versiones antiguas fallarán al cargar los shards.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que la release es muy reciente y carece de validación comunitaria.
- Los dos shards GGUF deben permanecer en el mismo directorio para cargar el modelo completo.

## Enlaces

- Repositorio Hugging Face de esta release: https://huggingface.co/3MPER0RR/NemoChonk-Nano-95B-A7B-BF16-MXFP4-Q4_K_M-3MPER0RR-Abliterated-GGUF
- Modelo base (KitaniAI): https://huggingface.co/kitaniai/NemoChonk-Nano-95B-A7B-Abliterated
- Modelo original (Mistral AI): https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Repositorio de `llama.cpp` (runtime recomendado): no se proporciona enlace en la información disponible.
