# cyttic/exp45-vit-pinkas-pre-unlab-f1k3p-p3

## Resumen

`exp45-vit-pinkas-pre-unlab-f1k3p-p3` es un modelo de reconocimiento óptico de caracteres manuscritos (HTR) basado en Vision Transformer con cabeza CTC, publicado por el usuario cyttic en Hugging Face. Está entrenado específicamente sobre el dataset Pinkas (manuscritos hebreos históricos del siglo XVIII procedentes de transcripciones de la colección Pinkas, Zenodo 2019) y se presenta como un experimento de la serie exp45 del autor, concreto en la run `pre_unlab-f1k3p_P3` (entrenamiento desde cero, semilla 42, sobre un conjunto sintético de generación por LLM de 50 000 muestras y con aumentación activada en tiempo de entrenamiento).

El modelo contiene 88,5 millones de parámetros en un único archivo `model.safetensors` de aproximadamente 0,4 GB, lo que lo sitúa en la categoría de modelos pequeños de visión, aptos para GPU de consumo. Su propósito es transcribir líneas de texto manuscrito en hebreo antiguo, tarea de gran interés para proyectos de digitalización patrimonial y humanidades digitales.

Su relevancia es investigadora más que productiva: los propios datos del autor muestran un rendimiento muy modesto (CER 0,4541 y WER 0,9303 en 108 líneas de desarrollo), lo que refleja la dificultad extrema del dominio (escritura manuscrita hebrea cursiva histórica sobre conjuntos reducidos). Es de utilidad como línea base reproducible de experimentación y como punto de partida para investigación en HTR de bajo recurso, no como solución lista para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT) con cabeza CTC para reconocimiento de texto en imágenes |
| Parametros totales | 88.496.664 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, no de lenguaje; la "ventana" corresponde a la secuencia de caracteres emitida por CTC, sin dato publicado) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | hebreo manuscrito (dominio Pinkas); no se indican otros idiomas |
| Licencia | MIT |
| Formato de pesos | safetensors (`model.safetensors`, ~0,4 GB) |

## Arquitectura y entrenamiento

El modelo sigue un esquema ViT + CTC: un backbone Vision Transformer procesa la imagen de una línea de texto manuscrito y una cabeza CTC produce la secuencia de caracteres. Según la model card, fue entrenado `from scratch` sobre el conjunto sintético `cyttic/heb-pinkasglyph-unlab-f1k3p-llmgen-50k` (50 000 muestras generadas por LLM). El entrenamiento usó la semilla 42 y un pliegue de rotación A1 (`A1 rotation fold 1`), con aumentación de datos activada (script `exp42_pinkas/pinkas_augment.py`). Las páginas reservadas para validación y test son: `pinkas:Page 130_2`, `pinkas:Page 115_1`, `pinkas:Page 121_2`, `pinkas:Page 130_1`, `pinkas:Page 107_1` y `pinkas:Page 122_1`.

Los datos de referencia provienen del Pinkas Dataset (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019, licencia CC-BY-4.0). No consta en la información disponible el número de tokens, la composición detallada del dataset real, ni si hubo fases de alineación o refinamiento adicionales; tampoco se detallan innovaciones técnicas como decodificación especulativa o atención lineal.

## Capacidades

- Reconocimiento óptico de escritura manuscrita hebrea (HTR) a nivel de línea, con salida de caracteres mediante CTC.
- Transcripción de documentos patrimoniales digitalizados (páginas de libros de la colección Pinkas).
- Evaluación reproducible: el repositorio incluye `results.json`, `dev_predictions.tsv` y el log de entrenamiento.
- No dispone (según la información disponible) de capacidades de generación de texto, razonamiento, código, matemáticas, visión general, tool calling, agentes, thinking mode, audio ni multilingüismo más allá del hebreo gestado en el dataset de entrenamiento.

## Casos de uso

- Digitalización de archivos históricos: aplicar el modelo a páginas escaneadas de libros de la colección Pinkas para obtener transcripciones preliminares de sus líneas, que luego un paleógrafo humano revisaría.
- Investigación en HTR de bajo recurso: usar el checkpoint como línea base (CER 0,4541 / WER 0,9303) para comparar nuevas técnicas de aumento de datos o modelos sintéticos en manuscritos hebreos.
- Generación de datos sintéticos para entrenamiento: el pipeline `heb-pinkasglyph-unlab-f1k3p-llmgen-50k` (50k muestras) sirve como referencia para experimentos de destilación desde LLM a imágenes, aplicables a otros alfabetos históricos.
- Estudio de robustez con aumentación: el script `exp42_pinkas/pinkas_augment.py` permite reproducir el régimen de aumentación y evaluar su impacto en CER sobre páginas reservadas.
- Prototipado en GPU de consumo: con 88,5 M parámetros y 0,4 GB de pesos, el modelo puede ejecutarse en una RTX 3060 o superior para experimentos rápidos de investigación.
- Análisis diacrónico y lingüístico: extraer transcripciones, aun ruidosas, para búsqueda por palabras clave y estudio de vocabulario en manuscritos hebreos de época moderna.

## Benchmarks y rendimiento

Resultados reportados por el autor en la model card (3 páginas de desarrollo, 108 líneas, con estirado de contraste y decodificación greedy):

| Metrica | Valor |
|---|---|
| CER | 0,4541 |
| WER | 0,9303 |

No se han publicado resultados de benchmarks comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; por tamaño (88,5 M de parámetros, ~0,35 GB en fp16/bf16 y ~0,4 GB de repo), el modelo cabe con holgura en GPU de consumo.
- GPU recomendadas: no disponibles en la información; por tamaño, cualquier GPU con 4 GB o más de VRAM (p. ej. RTX 3050, RTX 3060, RTX 4060) debería hospedarlo en precisión de 16 bits.
- GPU de consumo: cabe en práctica totalidad de GPU de consumo modernas; en CPU también sería viable, aunque sin datos de latencia del autor.
- Opciones de despliegue: no disponible; al ser safetensors con ViT + CTC, es compatible con `transformers` si se publica la clase de modelo, o con un `AutoModel` custom; no se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han encontrado en la información disponible modelos comparables publicados en Hugging Face con el mismo dominio (HTR hebreo Pinkas). Se indica "no disponible" como referencia de comparación cuantitativa.

## Limitaciones y advertencias

- Rendimiento bajo en evaluación de desarrollo: CER 0,4541 y WER 0,9303 sobre 108 líneas, lo que implica que más de un tercio de caracteres se transcribe mal; no es apto para uso directo en producción sin revisión humana.
- Entrenamiento predominantemente sobre datos sintéticos: el "pretrain from scratch" usa 50 000 muestras generadas por LLM, con riesgo de sesgos y artefactos propios del generador que pueden no transferir a manuscritos reales fuera de las páginas reservadas.
- Sin cobertura documentada de otros idiomas ni tipografías: se limita a hebreo manuscrito estilo Pinkas; su uso en otros fondos puede degradar severamente.
- Riesgo de alucinación en la transcripción: CTC puede producir secuencias plausibles pero incorrectas en imágenes ruidosas o de baja calidad.
- Licencia MIT para los pesos, pero los datos fuente (Pinkas Dataset, Zenodo 2019) están bajo CC-BY-4.0; cualquier redistribución de derivados basados en esos datos deberá respetar la atribución indicada por Rabaev, Kurar Barakat y El-Sana.
- No se especifican cuantizaciones ni scripts de despliegue listos para producción.
- Recursos limitados de la comunidad: el modelo no tiene descargas ni likes declarados en el momento de la ficha; no hay evidencia de mantenimiento o soporte.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp45-vit-pinkas-pre-unlab-f1k3p-p3
- Dataset sintético asociado: https://huggingface.co/datasets/cyttic/heb-pinkasglyph-unlab-f1k3p-llmgen-50k
- Pinkas Dataset (Zenodo, 2019, CC-BY-4.0): https://zenodo.org/ (referencia citada en la model card; no se dispone del enlace directo en la información proporcionada)
- Paper de referencia: Rabaev, Kurar Barakat, El-Sana, *The Pinkas Dataset* (sin DOI/enlace directo en la información disponible)
