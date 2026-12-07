# dima1810/BotPsy-0.8B-oQ8e

## Resumen

BotPsy-0.8B-oQ8e es una versión cuantizada del modelo base qvac/BotPsy-0.8B, publicada por el usuario dima1810. Se trata de un checkpoint de aproximadamente 853 millones de parámetros totales (852.985.920 según los safetensors) que combina un componente de lenguaje y un componente de visión, lo que indica que el modelo base tiene capacidades multimodales. La cuantización se ha realizado con la herramienta oQ (oMLX v0.8.0rc1) en precisión mixta, con un promedio efectivo de 9,389 bits por peso.

El interés de esta ficha reside en que ilustra un caso de cuantización mixta sobre un modelo pequeño de la familia Qwen 3.5 (según el tag `qwen3_5`), orientado presumiblemente a inferencia en hardware Apple Silicon mediante la librería MLX. El resultado es un checkpoint de 1,0 GB que mantiene el 11,851% de los pesos en BF16 (principalmente el codificador visual) y el 88,149% en affine 8-bit con grupo de 64, lo que permite ejecutar el modelo en equipos con memoria unificada limitada.

No obstante, la información pública disponible es muy escasa: la model card solo documenta el proceso de cuantización y la distribución de bits, sin detallar la arquitectura del modelo base, los datos de entrenamiento, los idiomas soportados ni la licencia. Esta ficha refleja fielmente esa limitación y marca como "no disponible" todo aquello que no se puede verificar.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (tag `qwen3_5` sugiere familia Qwen 3.5; estructura interna no documentada) |
| Parámetros totales | 852.985.920 (0,853B) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Mixta: affine 8-bit con grupo de 64 (0,752B, 88,149%) + BF16 (0,101B, 11,851%); promedio efectivo 9,389 bits/peso |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (librería mlx) |

## Arquitectura y entrenamiento

La información proporcionada no detalla la arquitectura interna del modelo base qvac/BotPsy-0.8B. El tag `qwen3_5` apunta a que deriva de la familia Qwen 3.5, y el desglose de almacenamiento de la model card confirma una estructura multimodal con dos componentes: un modelo de lenguaje de 0,752B parámetros lógicos (0,800 GB) y un módulo de visión de 0,101B parámetros (0,201 GB). No se especifica si el componente de lenguaje emplea atención completa, atención lineal o una mezcla, ni el número de capas, cabezas o dimensión oculta.

Respecto al entrenamiento, no hay datos sobre el número de tokens, la composición del dataset, el uso de RLHF/DPO ni técnicas de alineación. La única información técnica verificable es el proceso de cuantización: oQ (oMLX v0.8.0rc1) aplica precisión mixta, manteniendo el módulo de visión en BF16 (16 bits) y cuantizando el modelo de lenguaje a affine 8-bit con tamaño de grupo 64, lo que da un promedio de 9,389 bits por peso. Esta decisión de conservar la visión en BF16 sugiere que la cuantización agresiva del codificador visual degradaba la calidad, un patrón habitual en modelos multimodales pequeños.

## Capacidades

- Generación de texto y razonamiento conversacional, heredadas del modelo base (no verificadas de forma independiente).
- Procesamiento de imágenes: el checkpoint incluye un módulo de visión de 0,101B parámetros, por lo que se espera soporte de entrada visual (VLM).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Modo thinking u otras capacidades especiales: no disponible.

## Casos de uso

- Inferencia local en Apple Silicon: al estar empaquetado para MLX y ocupar 1,0 GB, el modelo se puede cargar en Macs con memoria unificada de 8 GB o más, permitiendo prototipado rápido de asistentes conversacionales sin GPU dedicada.
- Procesamiento de documentos con imágenes en el dispositivo: el módulo de visión permite extraer información de capturas, diagramas o formularios en flujos de trabajo locales donde no se quiere enviar datos a la nube.
- Asistente personal offline: su tamaño reducido facilita ejecutarlo de forma persistente en un portátil, gestionando conversaciones multi-turno de baja latencia.
- Pruebas de concepto de pipelines multimodales: sirve como modelo de referencia para validar integraciones de visión-lenguaje antes de escalar a modelos mayores.
- Filtrado y clasificación de contenido visual: tareas de etiquetado de imágenes o moderación básica en entornos con recursos limitados.
- Educación e investigación: útil para estudiar el impacto de la cuantización mixta (8-bit + BF16) en la calidad de un VLM pequeño, comparando contra el checkpoint original qvac/BotPsy-0.8B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: aproximadamente 1,0 GB de pesos en disco; en memoria, sumar overhead de activaciones y KV cache (no cuantificado en la documentación). Para contexto corto, un presupuesto de 1,5-2,5 GB de memoria unificada es razonable.
- GPU recomendadas: al ser un checkpoint MLX, el destino principal es Apple Silicon (series M1/M2/M3/M4). No se documenta compatibilidad con CUDA.
- ¿Cabe en GPU de consumo? Sí, en cualquier Mac con memoria unificada de 8 GB o superior; en GPUs NVIDIA de consumo requeriría conversión previa a otro formato (no incluida en el repo).
- Opciones de despliegue: MLX (librería nativa), oMLX para la carga del checkpoint cuantizado. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| BotPsy-0.8B-oQ8e | 0,853B | no disponible | no disponible | safetensors (MLX) | Cuantización mixta 8-bit/BF16, multimodal |
| qvac/BotPsy-0.8B (base) | 0,853B (aprox.) | no disponible | no disponible | no disponible | Checkpoint original sin cuantizar |
| Qwen2.5-VL-3B | 3B | 32K (aprox.) | Apache 2.0 | safetensors, GGUF | Alternativa multimodal mayor, más recursos |
| SmolVLM-500M | 0,5B | 8K (aprox.) | Apache 2.0 | safetensors | Alternativa multimodal pequeña con licencia clara |

La comparativa con Qwen2.5-VL-3B y SmolVLM-500M se ofrece como referencia de categoría (VLM pequeños), pero no se dispone de datos de rendimiento del modelo evaluado para establecer una comparación cuantitativa.

## Limitaciones y advertencias

- Información pública insuficiente: no se documentan arquitectura, datos de entrenamiento, idiomas ni licencia, lo que impide evaluar su idoneidad para producción.
- Licencia no disponible: no se puede confirmar el uso comercial; hay que contactar con el autor del modelo base (qvac) antes de desplegarlo.
- Riesgo de alucinación: inherente a modelos de 0,8B, especialmente en tareas de razonamiento o matemáticas.
- Cuantización agresiva del LM (8-bit con grupo 64): puede degradar la calidad frente al checkpoint original, sobre todo en generación larga o instrucciones complejas.
- Dependencia de MLX: el checkpoint no es directamente utilizable en ecosistemas CUDA sin conversión.
- Sin datos de benchmarks ni evaluaciones independientes: no hay evidencia publicada de su rendimiento real.
- Modelo con muy pocas descargas (55) y sin likes: ecosistema y soporte comunitario prácticamente inexistentes.

## Enlaces

- Hugging Face: https://huggingface.co/dima1810/BotPsy-0.8B-oQ8e
- Modelo base: https://huggingface.co/qvac/BotPsy-0.8B
- Herramienta de cuantización oQ (oMLX): https://github.com/jundot/omlx
