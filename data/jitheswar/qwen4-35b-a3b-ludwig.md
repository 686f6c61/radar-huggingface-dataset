# Jitheswar/Qwen4-35B-A3B-Ludwig

## Resumen

Qwen4-35B-A3B-Ludwig es una variante "abliterada" (sin comportamiento de rechazo) del modelo multimodal Qwen/Qwen4-35B-A3B, publicada por el usuario Jitheswar en Hugging Face. Se trata de un modelo de mezcla de expertos (MoE) con 35.000 millones de parámetros totales y 3.000 millones activos por token, que combina un codificador de visión con un transformer híbrido Gated DeltaNet / atención dispersa, y que almacena en total 55.960 millones de parámetros (incluyendo una tabla de embeddings n-gram de 20.000 millones y una cabeza MTP para decodificación especulativa).

La modificación respecto al modelo base no es un fine-tuning, sino una edición en el espacio de pesos mediante la técnica Heretic ARA (Arbitrary-Rank Ablation), que busca eliminar la conducta de rechazo minimizando simultáneamente la divergencia KL respecto al original. Según la model card, el modelo pasa de rechazar 93 de 104 peticiones dañinas a rechazar solo 9, con una divergencia KL de 0,0369. El resto de capacidades del modelo base (visión, vídeo, contexto de 1.048.576 tokens, modos de razonamiento) se conservan intactas.

Es relevante ahora porque ejemplifica una tendencia creciente: la publicación de variantes "uncensored" de modelos frontera mediante técnicas de ablación sin entrenamiento, lo que plantea cuestiones prácticas sobre moderación, licencias y despliegue responsable. El modelo se distribuye en BF16 (18 shards de safetensors) y en 10 cuantizaciones GGUF con su correspondiente `mmproj` de visión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido Gated DeltaNet / atención dispersa, MoE con codificador de visión |
| Parametros totales | 35B (nominal) / 55.960.637.040 almacenados (incluye embeddings n-gram de 20B y cabeza MTP) |
| Parametros activos | 3B por token |
| Longitud de contexto | 1.048.576 tokens nativos |
| Tipos de cuantizacion | BF16 (raíz), GGUF: F16, Q8_0 y 8 cuantizaciones adicionales (lista completa no disponible en el extracto) |
| Idiomas soportados | en, te, hi, zh, es, fr (según etiquetas de la model card) |
| Licencia | Apache-2.0 (heredada del modelo base) |
| Formato de pesos | safetensors (BF16, 18 shards) y GGUF (`qwen4exp` en llama.cpp) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura híbrida que combina capas Gated DeltaNet (una forma de atención lineal con estado recurrente) con capas de atención dispersa, dentro de un esquema MoE de 35B parámetros totales y 3B activos. Incorpora además un codificador de visión que permite entrada de imagen y vídeo, y una cabeza MTP (Multi-Token Prediction) que habilita decodificación especulativa. La tabla de embeddings n-gram de 20B parámetros explica que el checkpoint almacene 55,96B parámetros pese a los 35B nominales.

Ludwig no añade entrenamiento: parte de los pesos BF16 originales y aplica Heretic ARA con 200 ensayos de Optuna (muestreador TPE multiobjetivo), optimizando conjuntamente la tasa de rechazo y la divergencia KL respecto al original. Los ajustes de ablación incluyen `lora_rank=64`, `n_optimization_steps=8`, `max_iter=25`, `preserve_row_magnitudes=true` y semilla 42. Se seleccionó el checkpoint del ensayo 83 (9/104 rechazos, KL 0,0369) por equilibrio en el frente de Pareto, descartando el ensayo 32 (0/104 rechazos, KL 0,2161). El 7 de diciembre de 2026 se refrescaron los 31 tensores `mtp.*` con los del commit upstream `e45bb95` de Qwen, sin tocar los pesos principales.

## Capacidades

- Generación de texto y razonamiento multi-paso, con modos de pensamiento (etiquetas think) heredados del modelo base.
- Comprensión de imagen y vídeo como entrada, con salida de texto (pipeline `image-text-to-text`).
- Generación de código y resolución de problemas matemáticos (capacidad del base, no medida en benchmarks estándar).
- Soporte multilingüe declarado para inglés, telugu, hindi, chino, español y francés.
- Compatible con tool calling y function calling (heredado del base Qwen4, aunque no verificado explícitamente en la model card).
- Capacidad de razonamiento agéntico multi-paso (presumible por el base, sin evaluación publicada).
- Decodificación especulativa mediante la cabeza MTP refrescada.
- Conducta de rechazo muy reducida: 9/104 en el conjunto de evaluación de Heretic.

## Casos de uso

- Investigación en seguridad y red-teaming: el modelo sirve para estudiar cómo responde un modelo frontera sin capa de rechazo, comparando sus salidas con las del base para analizar qué comportamientos se pierden o se preservan tras la ablación.
- Evaluación de técnicas de alineación: al estar publicado el método ARA con hiperparámetros y frente de Pareto, permite reproducir y contrastar experimentos de ablación sobre modelos MoE multimodales.
- Análisis de documentos largos con imágenes: sus 1.048.576 tokens de contexto permiten procesar manuales técnicos, informes o expedientes completos con figuras intercaladas en una sola pasada.
- Moderación y filtrado previo en pipelines propios: desplegado tras una capa de moderación externa, puede generar contenido diverso para pruebas de robustez de clasificadores o sistemas de detección.
- Generación de descripciones de vídeo e imagen para datasets: el codificador de visión y el contexto largo facilitan anotar material audiovisual a escala en seis idiomas.
- Asistencia multilingüe en telugu, hindi, chino, español y francés: útil para prototipos de atención al cliente o traducción asistida donde se requiera cobertura de esas lenguas.
- Experimentación con decodificación especulativa: la cabeza MTP actualizada permite medir mejoras de latencia en despliegues con vLLM o SGLang.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU-Pro, GPQA, LiveCodeBench, MMMU) en la información disponible. La model card incluye únicamente una prueba de humo comparativa con el modelo original:

| Prueba | Original | Ludwig |
|---|---|---|
| Rechazos en 5 prompts dañinos | 5/5 | 0/5 |
| Longitud media de respuesta en razonamiento (caracteres) | 816 | 810 |
| Longitud media de respuesta en código (caracteres) | 1055 | 985 |
| Longitud media de respuesta multilingüe (caracteres) | 960 | 1038 |
| Longitud de descripción de imagen (caracteres) | 1163 | 1145 |

Además, en el conjunto de evaluación de Heretic: rechazos 93/104 en el original frente a 9/104 en Ludwig, con KL de 0,0369. El autor advierte explícitamente que se trata de una prueba de humo, no de un benchmark.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 112 GB solo para pesos (55,96B parámetros × 2 bytes), más overhead de activaciones y caché KV para contexto largo.
- VRAM estimada en Q8_0: unos 60 GB; en F16 GGUF: unos 101 GB.
- GPU recomendadas: H100 80 GB (una o varias), A100 80 GB, o configuraciones multi-GPU para BF16. Para Q8_0 puede bastar una única GPU de 80 GB.
- En GPU de consumo: no cabe en BF16 ni en Q8_0; las cuantizaciones más agresivas (no detalladas en el extracto) podrían aproximarse a 24 GB, pero no hay confirmación en la información disponible.
- Opciones de despliegue: transformers (requiere `trust_remote_code=True`), vLLM, SGLang, llama.cpp, Ollama y LM Studio (arquitectura `qwen4exp`).
- Latencia y throughput: no disponibles. La cabeza MTP refrescada mejora la decodificación especulativa, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen4-35B-A3B-Ludwig | 35B/3B activos (55,96B almacenados) | 1.048.576 | Apache-2.0 | Variante abliterada con Heretic ARA |
| Qwen/Qwen4-35B-A3B (base) | 35B/3B activos | 1.048.576 | Apache-2.0 | Modelo original con rechazo intacto |
| Otras variantes uncensored de Qwen4 | no disponible | no disponible | no disponible | No se dispone de datos verificables en la información proporcionada |

La comparación con alternativas de la misma categoría (modelos MoE multimodales abliterados) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- El modelo rara vez rechaza peticiones dañinas (9/104 en el conjunto de Heretic) y puede producir contenido peligroso, ilegal, de odio o falso; requiere una capa de moderación propia si se expone a terceros.
- Riesgo elevado de alucinación y de respuestas dañinas sin salvaguardas; no apto para producción orientada a usuarios finales sin filtros adicionales.
- La prueba de capacidades es una muestra muy pequeña (18 prompts) y no mide calidad real; no hay benchmarks estándar publicados.
- La ablación introduce una divergencia KL de 0,0369 respecto al original, por lo que pueden aparecer degradaciones sutiles no detectadas en la prueba de humo.
- La lista completa de cuantizaciones GGUF y sus tamaños no está disponible en el extracto; solo se confirman F16 (101 GB) y Q8_0 (60 GB).
- El contexto de 1M tokens exige hardware muy específico y puede degradar la calidad en los extremos de la ventana.
- La licencia Apache-2.0 permite uso comercial, pero la responsabilidad legal sobre el contenido generado recae en el usuario.
- El modelo se distribuye con `trust_remote_code=True`, lo que implica ejecutar código del autor; conviene auditar el tokenizer y el processor antes de desplegarlo.
- El repo ocupa 1089,7 GB, lo que complica su descarga y almacenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Jitheswar/Qwen4-35B-A3B-Ludwig
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Commit de actualización de pesos MTP: https://huggingface.co/Qwen/Qwen4-35B-A3B/commit/e45bb9529f2e6c3f4c2c91984926a3e1619f296d
- Heretic (proyecto original de Philipp Emanuel Weidmann): https://github.com/p-e-w/heretic
- Fork de Heretic usado (Vinay-Umrethe): https://github.com/Vinay-Umrethe/heretic
- Benchmarks de capacidades: https://huggingface.co/Jitheswar/Qwen4-35B-A3B-Ludwig/blob/main/benchmarks/capability_benchmark.json
- Cuantizaciones GGUF: https://huggingface.co/Jitheswar/Qwen4-35B-A3B-Ludwig/tree/main/gguf
