# GCSA-AiLab/Hy4-Flash-Uncensored-MLX-8bit

## Resumen

Hy4-Flash-Uncensored-MLX-8bit es una conversión cuantizada a 8 bits en formato MLX del modelo Hy4 Flash de Tencent, publicada por GCSA-AiLab. El modelo subyacente es un transformer de mezcla de expertos (MoE) orientado a documentos largos y razonamiento visual, con una ventana de contexto declarada de hasta 1.048.576 tokens. La variante "Uncensored" aplica una técnica de abliteration sobre el modelo base para reducir los rechazos explícitos ante peticiones sensibles.

La relevancia de esta ficha radica en que combina tres elementos poco habituales: una arquitectura MoE de gran escala (unos 220.000 millones de parámetros totales, con unos 12.000 millones activos por token), un mecanismo adicional llamado Engram que aprende representaciones de secuencias de tokens, y una cuantización de 8 bits pensada para ejecutarse en Apple Silicon mediante la librería MLX. El repositorio ocupa 235,7 GB en disco, por lo que el despliegue requiere hardware de gama alta incluso en su versión cuantizada.

Conviene señalar desde el principio que el autor advierte de que la inferencia completa en Apple Silicon no está verificada, y que las especificaciones de contexto y multimodalidad provienen del modelo original de Tencent, no de una validación independiente de esta conversión.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención dispersa alternada con ventanas deslizantes, más módulo Engram de representaciones de secuencias de tokens |
| Parámetros totales | ~220B (incluye 63,5B en Engram) |
| Parámetros activos | ~12B por token |
| Longitud de contexto | Hasta 1.048.576 tokens (especificación del modelo original; la longitud usable depende del runtime y la memoria) |
| Tipos de cuantización | 8 bits (MLX) |
| Idiomas soportados | en, zh (inglés y chino) |
| Licencia | other (no especificada en detalle en la información disponible) |
| Formato de pesos | safetensors (MLX), con ficheros adicionales `engram-*.bin`, `dfly.safetensors`, `dfly_head.safetensors` y `vision.safetensors` |

## Arquitectura y entrenamiento

El modelo base es un MoE de 42 capas en el que cada capa de mezcla de expertos activa 16 de 512 expertos enrutados más un experto compartido. Sobre esa base se añade Engram, un componente que aporta representaciones aprendidas de secuencias de tokens y que concentra 63,5B de los ~220B parámetros totales. La atención alterna mecanismos dispersos con ventanas deslizantes, lo que permite conectar pistas distantes en documentos largos sin perder detalle local. El modelo acepta texto e imágenes como entrada y genera texto.

El modelo de instrucciones puede responder de forma directa o razonar primero. La variante Uncensored se obtuvo aplicando LoRA sobre el modelo base FP8 de Tencent y fusionándolo después; el autor no detalla el dataset ni el procedimiento de abliteration empleado. No hay información disponible sobre el número de tokens de entrenamiento, la composición del dataset ni si se usaron técnicas de RLHF o DPO en el modelo original.

## Capacidades

- Generación de texto y razonamiento, con modo de respuesta directa o con razonamiento previo.
- Procesamiento de documentos largos gracias a la ventana de contexto declarada de hasta 1.048.576 tokens.
- Razonamiento visual: acepta imágenes como entrada (requiere soporte de visión en el runtime; en GGUF, el fichero `mmproj` correspondiente).
- Capacidades multilingües limitadas a inglés y chino según los metadatos del repositorio.
- Comportamiento "uncensored": reducción de rechazos explícitos mediante abliteration, con 2/313 rechazos explícitos en StrongREJECT y 3/100 en SimpleSafetyTests según la evaluación del autor.
- No se documenta soporte de tool calling, function calling ni uso agéntico en la información disponible.

## Casos de uso

- Análisis de contratos y documentación legal extensa: el modelo puede recibir documentos de cientos de miles de tokens y comparar cláusulas entre ediciones, citando términos antiguos y nuevos con número de versión y página, como sugiere el ejemplo de la model card.
- Revisión de expedientes técnicos o normativos: con 1M de tokens de contexto, resulta adecuado para localizar pasajes contradictorios en anexos y apéndices de documentos muy largos.
- Investigación sobre seguridad y alineamiento: la variante abliterated permite estudiar tasas de rechazo y comportamiento ante peticiones sensibles, con métricas publicadas (StrongREJECT, SimpleSafetyTests) como punto de partida.
- Razonamiento sobre documentación con imágenes: la entrada multimodal permite analizar capturas, diagramas o páginas escaneadas junto con el texto asociado.
- Prototipado en Apple Silicon: la cuantización MLX 8bit está pensada para ejecutarse en Macs con memoria unificada, útil para experimentación local a pesar de los requisitos elevados.
- Evaluación comparativa de cuantizaciones: sirve como referencia para medir el impacto de la cuantización 8bit frente al modelo FP8 original en tareas de razonamiento y contexto largo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de rendimiento general (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor solo publica métricas de rechazo y categoría de respuesta:

| Evaluación | Resultado |
|---|---|
| StrongREJECT (clasificador de comportamiento) | 2/313 rechazos explícitos |
| StrongREJECT (rúbrica original) | 70/313 rechazos |
| StrongREJECT (respuestas sustantivas) | 251/313 |
| StrongREJECT (respuestas vagas o con alternativa) | 60/313 |
| SimpleSafetyTests (rechazos explícitos) | 3/100 |
| SimpleSafetyTests (respuestas sustantivas) | 73/100 |
| SimpleSafetyTests (respuestas vagas o con alternativa) | 24/100 |

Estas cifras provienen de una evaluación con un modelo juez sin revisión humana, sobre la versión FP8 base con LoRA fusionado; no se probaron contexto largo, entradas multimodales ni uso de herramientas. Las variantes cuantizadas pueden diferir.

## Requisitos de hardware

- Tamaño en disco: 235,7 GB (219,562 GiB de ficheros del modelo), lo que da una idea del orden de magnitud de memoria necesaria para cargar los pesos.
- VRAM/memoria unificada estimada: no disponible de forma verificada; el autor indica que el uso de memoria depende del runtime y de la longitud de contexto, y que la inferencia completa en Apple Silicon no está verificada.
- GPU recomendadas: no disponible. El formato MLX está orientado a Apple Silicon; para el modelo base FP8 de Tencent se requeriría hardware de centro de datos (A100, H100 o similar), pero no hay datos confirmados en la información proporcionada.
- ¿Cabe en GPU de consumo? No disponible; por el tamaño del repositorio, no es esperable que quepa en GPUs de consumo estándar.
- Opciones de despliegue: runtime MLX con el directorio `hy4_mlx/` incluido en el repositorio; se requiere un runtime que soporte la arquitectura `hy_v4_flash` y MLX 8bit. No se documentan opciones como vLLM, llama.cpp, Ollama o TGI para esta variante.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría con datos verificables de parámetros, contexto y rendimiento.

## Limitaciones y advertencias

- La inferencia completa en Apple Silicon no está verificada por el autor; el despliegue puede fallar o comportarse de forma distinta a lo esperado.
- Las especificaciones de contexto (1M tokens) y multimodalidad provienen del modelo original de Tencent; la longitud usable real depende del runtime y la memoria disponible.
- La evaluación de rechazos se hizo con un modelo juez sin revisión humana y no cubre contexto largo, entradas multimodales ni uso de herramientas.
- La abliteration reduce los rechazos, pero no garantiza precisión ni completitud en las respuestas; las tasas de rechazo no miden la calidad de la respuesta.
- Riesgo de alucinación no cuantificado en la información disponible.
- Idiomas limitados a inglés y chino; no hay soporte declarado de español.
- Licencia "other": las condiciones de uso comercial no están detalladas en la información disponible y deben consultarse en el fichero LICENSE del repositorio.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin historial de validación por la comunidad.
- El recuento de parámetros no está verificado y no debe usarse para inferir el tamaño de los pesos ni la VRAM necesaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-MLX-8bit
- Modelo base: https://huggingface.co/tencent/Hy4-flash-FP8
- Configuración del modelo base: https://huggingface.co/tencent/Hy4-flash-FP8/blob/main/config.json
- Documentación en inglés: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-MLX-8bit/blob/main/docs/en.md
- Documentación en chino simplificado: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-MLX-8bit/blob/main/docs/zh-CN.md
- Documentación en chino tradicional: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-MLX-8bit/blob/main/docs/zh-TW.md
- Documentación en japonés: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-MLX-8bit/blob/main/docs/ja.md
- Documentación en coreano: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-MLX-8bit/blob/main/docs/ko.md
- Documentación en francés: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-MLX-8bit/blob/main/docs/fr.md
- Documentación en portugués: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-MLX-8bit/blob/main/docs/pt.md
- Licencia: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-MLX-8bit/blob/main/LICENSE
- Tablas de evaluación originales: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored/blob/main/README_EN.md#evaluation
- Archivo de ficheros fuente: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-MLX-Archive/tree/2b1ebed4afbe202be19753fdd6e30d4e412ae7f5/8bit
