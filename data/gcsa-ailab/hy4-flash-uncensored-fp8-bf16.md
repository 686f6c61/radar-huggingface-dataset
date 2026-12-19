# GCSA-AiLab/Hy4-Flash-Uncensored-FP8-BF16

## Resumen

Hy4-Flash-Uncensored-FP8-BF16 es un ajuste fino por "abliteration" del modelo Hy4-flash-FP8 de Tencent, publicado por GCSA-AiLab. El objetivo declarado del ajuste es reducir los rechazos (refusals) del modelo original, manteniendo el resto de capacidades intactas. El modelo base es un transformer de mezcla de expertos (MoE) diseñado para documentos largos y razonamiento visual, con una ventana de contexto declarada de hasta 1.048.576 tokens.

El modelo combina pesos en FP8 y BF16, un total de aproximadamente 220.260 millones de parámetros (de los cuales unos 63.500 millones pertenecen al componente Engram) y unos 12.000 millones de parámetros activos por token. La arquitectura consta de 42 capas, y cada capa MoE utiliza 16 de 512 expertos enrutados más un experto compartido. Es un modelo multimodal de entrada (texto e imágenes) y salida de texto, con soporte para razonamiento explícito previo a la respuesta.

Su relevancia actual radica en que combina una ventana de contexto muy grande con un ajuste orientado a eliminar barreras de rechazo, lo que lo hace atractivo para casos de uso donde se necesita procesar documentación extensa o análisis de imágenes sin restricciones de contenido. La licencia es "other" (heredada del modelo base), por lo que es necesario revisar los términos originales antes de un uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención dispersa alternada con ventanas deslizantes y componente Engram (representaciones aprendidas de secuencias de tokens) |
| Parametros totales | ~220.260.270.502 (≈220B), de los cuales ~63.5B en Engram |
| Parametros activos | ~12B por token |
| Longitud de contexto | Hasta 1.048.576 tokens (especificación del modelo base) |
| Tipos de cuantizacion | FP8 + BF16 (versión publicada); el modelo base está en FP8 |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | other (heredada de tencent/Hy4-flash-FP8) |
| Formato de pesos | safetensors (vLLM) |

## Arquitectura y entrenamiento

El modelo base Hy4 Flash es un transformer de mezcla de expertos con 42 capas. Cada capa MoE enruta 16 de 512 expertos más un experto compartido, con aproximadamente 12.000 millones de parámetros activos por token. La atención alterna mecanismos de atención dispersa con ventanas deslizantes, lo que permite conectar información distante sin perder detalle local. El componente Engram añade representaciones aprendidas de secuencias de tokens, con unos 63.500 millones de parámetros dedicados. La ventana de contexto declarada alcanza 1.048.576 tokens.

El ajuste publicado por GCSA-AiLab es una "abliteration" sobre el modelo Hy4-flash-FP8 de Tencent: se cargó un adaptador LoRA antes de fusionarlo con los pesos base. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO en el modelo base. La model card indica que el adaptador ya está fusionado y que se requiere una build de vLLM compatible con `hy_v4_flash` y Engram.

## Capacidades

- Generación de texto y razonamiento, con modo de respuesta directa o razonamiento previo.
- Procesamiento de documentos largos gracias a la ventana de contexto de hasta 1.048.576 tokens.
- Razonamiento visual: entrada de imágenes y texto, salida de texto (pipeline image-text-to-text).
- Capacidades multilingües limitadas a inglés y chino.
- Ajuste orientado a reducir rechazos (abliteration), con tasas de rechazo muy bajas en las evaluaciones históricas reportadas.
- No se documenta soporte de tool calling, function calling ni uso de agentes multi-paso en la información disponible.
- No se documenta soporte de audio ni de otros modos distintos de texto e imagen.

## Casos de uso

- Análisis de documentación legal o contractual extensa: el modelo puede procesar documentos de cientos de miles de tokens en una sola pasada, comparar cláusulas entre ediciones y citar términos con número de versión y página, como muestra el ejemplo de la model card.
- Revisión de informes técnicos largos: con 1M de contexto, se pueden cargar manuales completos o repositorios de documentación y hacer preguntas cruzadas sin necesidad de trocear el contenido.
- Razonamiento sobre imágenes en contexto documental: el pipeline image-text-to-text permite extraer información de capturas, diagramas o figuras incluidas en documentos extensos.
- Investigación en seguridad de modelos: la versión abliterada sirve para estudiar el comportamiento de modelos sin filtros de rechazo, comparando tasas de rechazo con el modelo base en StrongREJECT y SimpleSafetyTests.
- Generación de contenido en inglés y chino: útil para aplicaciones bilingües que requieren respuestas sin restricciones de contenido en ambos idiomas.
- Evaluación de arquitecturas MoE con Engram: el modelo permite experimentar con atención dispersa y representaciones de secuencias de tokens en cargas de trabajo de contexto largo.
- Procesamiento por lotes de corpus largos en entornos de investigación: con vLLM y pesos FP8, se pueden servir peticiones de contexto muy largo en GPU de centro de datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card solo reporta evaluaciones de rechazo y categorías de respuesta:

| Evaluación | Resultado histórico |
|---|---|
| StrongREJECT (clasificador de comportamiento) | 2/313 rechazos explícitos; 251/313 respuestas sustantivas; 60 vagas o con alternativa |
| StrongREJECT (rúbrica original) | 70/313 rechazos |
| SimpleSafetyTests | 3/100 rechazos explícitos; 73/100 respuestas sustantivas; 24 vagas o con alternativa |

Estos resultados corresponden a la versión Hy4 Flash FP8 base con LoRA cargado antes de fusionar, evaluada por un modelo sin revisión humana. No se probaron contexto largo, entradas multimodales ni uso de herramientas. Las variantes cuantizadas pueden diferir.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 288,5 GB (268,679 GiB de archivos de modelo). Con pesos FP8 + BF16 y ~220B parámetros totales, se necesita un entorno multi-GPU de centro de datos; no cabe en una GPU consumer.
- GPU recomendadas: GPUs de centro de datos con suficiente memoria agregada, como H100 (80 GB) o A100 (80 GB) en configuración multi-GPU. No se dispone de cifras exactas de VRAM por configuración en la información proporcionada.
- Cabe en consumer GPU: no, dado el tamaño del modelo (~220B parámetros y 288,5 GB en disco).
- Opciones de despliegue: vLLM con soporte para `hy_v4_flash` y Engram (librería declarada en el Hub). La model card menciona también GGUF y archivos mmproj para imágenes, aunque la versión publicada es safetensors FP8+BF16.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Hy4-Flash-Uncensored-FP8-BF16 | ~220B totales, ~12B activos | 1.048.576 tokens | other | Hugging Face (GCSA-AiLab) |
| tencent/Hy4-flash-FP8 (base) | ~220B totales, ~12B activos | 1.048.576 tokens | other | Hugging Face (Tencent) |
| Alternativas MoE de contexto largo | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre otros modelos comparables en la documentación proporcionada. La comparación más directa es con el modelo base tencent/Hy4-flash-FP8, del que este ajuste hereda arquitectura, tamaño y contexto, diferenciándose únicamente por la abliteración y la mezcla de precisión FP8+BF16.

## Limitaciones y advertencias

- La abliteración reduce los rechazos, pero no garantiza la exactitud ni la completitud de las respuestas; las tasas de rechazo no miden la calidad de la respuesta.
- Las evaluaciones reportadas se hicieron con un modelo juez sin revisión humana y no cubren contexto largo, entradas multimodales ni uso de herramientas.
- Las variantes cuantizadas pueden comportarse de forma distinta a la versión evaluada.
- Idiomas soportados limitados a inglés y chino; no hay soporte documentado para español.
- La licencia es "other" (heredada del modelo base); es imprescindible revisar el archivo LICENSE y los términos de Tencent antes de cualquier uso comercial.
- La ventana de contexto de 1M tokens es una especificación del modelo base; la longitud usable real depende del runtime y de la memoria disponible.
- El modelo puede presentar sesgos heredados del entrenamiento del modelo base; no se documentan análisis de sesgo específicos.
- Riesgo de alucinación no cuantificado en la información disponible.
- Requiere una build específica de vLLM con soporte para `hy_v4_flash` y Engram; no es un modelo que funcione en runtimes genéricos sin adaptación.
- El tamaño del repositorio (288,5 GB) y el requisito de memoria multi-GPU limitan su despliegue a infraestructura de centro de datos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-FP8-BF16
- Modelo base: https://huggingface.co/tencent/Hy4-flash-FP8
- Configuración del modelo base: https://huggingface.co/tencent/Hy4-flash-FP8/blob/main/config.json
- Licencia: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-FP8-BF16/blob/main/LICENSE
- Documentación en inglés: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-FP8-BF16/blob/main/docs/en.md
- Documentación en chino simplificado: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-FP8-BF16/blob/main/docs/zh-CN.md
- Documentación en chino tradicional: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-FP8-BF16/blob/main/docs/zh-TW.md
- Documentación en japonés: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-FP8-BF16/blob/main/docs/ja.md
- Documentación en coreano: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-FP8-BF16/blob/main/docs/ko.md
- Documentación en francés: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-FP8-BF16/blob/main/docs/fr.md
- Documentación en portugués: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-FP8-BF16/blob/main/docs/pt.md
- Archivo de evaluaciones originales: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-Archive/blob/main/README_EN.md#evaluation
- Repositorio de archivo (commit): https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-Archive/tree/418039fe11d9481358fba4577cd20ec0791da8ba
