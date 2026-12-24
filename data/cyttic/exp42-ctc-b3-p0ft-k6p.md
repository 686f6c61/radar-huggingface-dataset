# cyttic/exp42-ctc-b3-p0ft-k6p

## Resumen

exp42-ctc-b3-p0ft-k6p es un modelo de reconocimiento óptico de caracteres (OCR) para texto manuscrito histórico en hebreo, desarrollado por el usuario cyttic en el marco de su proyecto de lectores CTC (Connectionist Temporal Classification). Se trata de un ajuste fino (finetune) de `cyttic/exp39-ctc-human10bi-hhdgeom-llmgen-50k`, entrenado sobre 136 líneas reales procedentes de 6 páginas del dataset Pinkas, un corpus de libros de actas manuscritos judíos publicado en Zenodo en 2019.

El modelo forma parte de la serie experimental "exp42" del autor (run `b3_k6_s42`, semilla 42) y su nombre indica las claves del experimento: variante CTC, bloque 3, 6 páginas de adaptación y semilla 42. No es un modelo de lenguaje generalista, sino un lector de líneas de escritura manuscrita que mapea imágenes de texto a secuencias de caracteres.

Su relevancia radica en el nicho concreto al que apunta: la digitalización automática de manuscritos hebreos históricos (Pinkas), un dominio con escasez de datos etiquetados y con alta variabilidad caligráfica. El repositorio ocupa 0,3 GB y los pesos suman 87.279.756 parámetros, lo que sitúa al modelo en una categoría de tamaño medio apta para GPU de gama media.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Lector CTC (decodificación greedy, salida a nivel de línea); backbone no detallado en la model card |
| Parametros totales | 87.279.756 (~87,3 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (procesamiento por líneas individuales) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (corpus y modelo orientados a hebreo manuscrito histórico) |
| Licencia | CC BY-NC-SA 4.0 |
| Formato de pesos | safetensors (también se incluyen `results.json`, `dev_predictions.tsv` y el log de entrenamiento) |

## Arquitectura y entrenamiento

La model card describe el modelo como un "vit CTC reader", lo que indica un backbone de tipo Vision Transformer seguido de una cabeza de clasificación CTC para decodificación secuencial a nivel de línea. El entrenamiento parte del checkpoint `cyttic/exp39-ctc-human10bi-hhdgeom-llmgen-50k` y aplica un ajuste fino sobre 136 líneas reales extraídas de 6 páginas del dataset Pinkas, con semilla 42 (run `b3_k6_s42`).

El preprocesado de las páginas de desarrollo incluye "contrast-stretched" (estiramiento de contraste), según se detalla en el bloque de resultados. La model card no especifica el número de tokens o pasos de entrenamiento, la composición completa del dataset, ni si se empleó RLHF, DPO u otras técnicas de optimización; únicamente se indica el origen de los datos: Rabaev, Kurar Barakat y El-Sana, *The Pinkas Dataset*, Zenodo 2019 (CC-BY-4.0).

## Capacidades

- Reconocimiento de texto manuscrito hebreo histórico por líneas (OCR de línea completa).
- Decodificación CTC con estrategia greedy, tal y como se reporta en la evaluación de desarrollo.
- Adaptación de dominio al corpus Pinkas mediante finetune sobre 6 páginas reales.
- Procesamiento de imágenes con preprocesado de estiramiento de contraste.
- Salida de predicciones por línea en formato TSV (`dev_predictions.tsv`).
- No se documenta soporte de tool calling, function calling, razonamiento multi-paso, agentes, visión general, audio ni modo "thinking".

## Casos de uso

- Digitalización de libros de actas comunitarios (Pinkas): el modelo convierte imágenes de líneas manuscritas hebreas en transcripciones, lo que acelera la catalogación de archivos históricos.
- Indexación y búsqueda de archivos históricos: al transcribir líneas a texto plano, se pueden construir índices de búsqueda sobre corpus de manuscritos que antes eran inaccesibles.
- Investigación histórica y genealógica: permite localizar nombres y eventos en registros manuscritos sin requerir transcripción manual íntegra.
- Corpus para entrenamiento de modelos ASR/OCR hebreos: las transcripciones generadas pueden servir como datos pseudo-etiquetados para experimentos posteriores.
- Evaluación académica en el dominio Pinkas: el repo incluye `results.json` y `dev_predictions.tsv`, lo que facilita la comparación reproducible contra otros modelos de la línea exp.
- Prototipado de pipelines OCR para fondos archivísticos con recursos computacionales limitados: con ~87 M de parámetros y 0,3 GB de repo, el modelo es viable en GPU de gama media para experimentos de línea.

## Benchmarks y rendimiento

Los únicos resultados reportados en la model card son sobre páginas de desarrollo (3 páginas, 108 líneas, con estiramiento de contraste y decodificación greedy):

| Metrica | Valor | Conjunto |
|---|---|---|
| CER | 0,4119 | Dev (3 páginas, 108 líneas) |
| WER | 0,9095 | Dev (3 páginas, 108 líneas) |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible. No se dispone de comparaciones numéricas frente a modelos similares en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: ~350 MB de pesos (87,3 M × 4 bytes), con margen para el backbone ViT y buffers de activación; no se especifica el consumo total.
- VRAM estimada en FP16/BF16: ~175 MB de pesos; no se dispone de datos de cuantización.
- GPU recomendadas: no disponibles en la información proporcionada; por tamaño, cualquier GPU con ≥1 GB de VRAM podría ejecutar el modelo en principio.
- Cabe en GPU de consumo: sí, por tamaño de pesos; la model card no reporta VRAM medida ni latencia.
- Opciones de despliegue: no se documentan (no hay ficheros GGUF ni instrucciones de vLLM, llama.cpp, Ollama o TGI).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se han encontrado modelos comparables documentados en la información proporcionada. El modelo pertenece a una línea experimental privada del autor (`cyttic/exp42-*`) derivada de `cyttic/exp39-ctc-human10bi-hhdgeom-llmgen-50k`, pero la model card no incluye métricas de ese checkpoint ni de alternativas públicas, por lo que no es posible construir una comparativa numérica fiable.

| Modelo | Parametros | Contexto | CER/WER | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| exp42-ctc-b3-p0ft-k6p | 87,3 M | no disponible | CER 0,4119 / WER 0,9095 (dev) | CC BY-NC-SA 4.0 | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia CC BY-NC-SA 4.0: no permite uso comercial; obliga a compartir bajo la misma licencia y exige atribución. Revisar implicaciones para proyectos institucionales o comerciales.
- CER de 0,4119 y WER de 0,9095 en dev: los errores de reconocimiento son elevados; el modelo no es apto para transcripción sin revisión humana.
- El ajuste fino se hizo sobre solo 136 líneas de 6 páginas, lo que limita la generalización a otros manuscritos, épocas o caligrafías.
- El preprocesado de evaluación emplea "contrast-stretched"; no está documentado cómo se comporta con imágenes sin ese preprocesado.
- No hay documentación sobre sesgos, riesgos de alucinación en CTC (el CTC no "alucina" texto como un LLM, pero sí puede producir sustituciones, omisiones e inserciones), idiomas soportados ni longitud máxima de línea.
- No se especifican tipos de cuantización ni scripts de inferencia; la ausencia de pipeline declarado en el Hub dificulta el uso directo con `transformers`.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de validación por terceros.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-ctc-b3-p0ft-k6p
- Dataset citado: Rabaev, Kurar Barakat y El-Sana, *The Pinkas Dataset*, Zenodo 2019 (CC-BY-4.0)
- Repositorio de pesos: `model.safetensors`, `results.json`, `dev_predictions.tsv` y log de entrenamiento incluidos en el propio repo del Hub
