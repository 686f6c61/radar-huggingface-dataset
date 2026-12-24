# cyttic/exp42-ctc-real-aug-k3p-seed43

## Resumen

`exp42-ctc-real-aug-k3p-seed43` es un modelo de reconocimiento óptico de caracteres (OCR) para escritura hebrea histórica, concretamente para el corpus Pinkas (manuscritos comunitarios judíos). Lo desarrolla el usuario `cyttic` como parte de una serie de experimentos (exp42, run `vit_real_aug_k3p_s43`) centrados en un lector ViT con cabecera CTC. El modelo no se ha entrenado desde cero en el sentido estricto: según la model card se trata de un finetune "from scratch" sobre 83 líneas reales del corpus Pinkas distribuidas en 3 páginas del conjunto de adaptación, con aumento de datos activado en tiempo de entrenamiento.

El problema que aborda es el reconocimiento de líneas de texto manuscrito hebreo histórico en condiciones de datos muy escasos (83 líneas), un escenario típico en humanidades digitales donde etiquetar manuscritos es costoso. La relevancia actual es metodológica: documenta un punto de partida de baja supervisión con métricas degradadas (CER 0,3863, WER 0,9410 sobre 108 líneas de dev en modo greedy) y sirve como referencia para comparar estrategias de aumento de datos y adaptación.

Con 87.279.756 parámetros (unos 87,3 millones) y un repositorio de 0,3 GB en formato `safetensors`, el modelo ocupa un rango de tamaño apto para GPU de consumo, pero para la tarea específica de OCR en líneas históricas en hebreo, con calidad todavía baja.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ViT (Vision Transformer) con cabecera CTC para OCR de líneas de texto |
| Parámetros totales | 87.279.756 (~87,3 M) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión/OCR, sin ventana de texto declarada) |
| Tipos de cuantización | no disponibles en la información proporcionada |
| Idiomas soportados | no disponibles declarados en la ficha; por el corpus de entrenamiento (Pinkas), hebreo histórico |
| Licencia | CC BY-NC-SA 4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea un backbone ViT (Vision Transformer) con decodificación CTC (Connectionist Temporal Classification) para transcribir líneas de manuscrito, es decir, reconoce secuencias de caracteres sin necesidad de segmentación explícita a nivel de carácter. El run se identifica como `vit_real_aug_k3p_s43`: entrenamiento desde cero (finetune from scratch), semilla 43, y uso de aumento de datos en tiempo de entrenamiento mediante el módulo `exp42_pinkas/pinkas_augment.py`.

Los datos de entrenamiento son 83 líneas reales del corpus Pinkas, extraídas de 3 páginas del conjunto de adaptación ("3 adapt pages"). El corpus Pinkas proviene de Rabaev, Kurar Barakat y El-Sana, publicado en Zenodo en 2019 con licencia CC BY 4.0. El conjunto de evaluación (dev) consta de 3 páginas, 108 líneas, con contraste estirado (contrast-stretched), decodificación greedy. No se informa del número total de tokens de entrenamiento ni de si hubo RLHF/DPO (no aplicable en un modelo OCR). La innovación observable es el emparejamiento de un ViT con CTC y aumentos de datos en un régimen de datos extremadamente reducido.

## Capacidades

- Reconocimiento de líneas de texto manuscrito hebreo histórico (corpus Pinkas).
- Decodificación CTC a nivel de secuencia de caracteres, con salida de transcripción.
- Tolerancia a variabilidad por aumento de datos (aplicado en entrenamiento).
- Procesamiento de imágenes de página estiradas en contraste (evaluación en modo contrast-stretched).
- No hay evidencia de soporte de tool calling, function calling ni de razonamiento multimodal genérico.
- No hay evidencia de capacidades multilingües más allá del hebreo histórico.
- No dispone de modo "thinking" ni capacidades de audio.

## Casos de uso

- Transcripción asistida de manuscritos históricos judíos: el modelo puede generar transcripciones preliminares de líneas de Pinkas para que un humanista digital las revise, acelerando el etiquetado.
- Generación de borradores para anotadores: usar las salidas CTC como pre-anotación en una herramienta de etiquetado, aun con CER de 0,3863, para reducir el tiempo de transcripción manual.
- Investigación sobre aumento de datos en OCR de bajo recurso: servir como línea base reproducible (semilla 43) para comparar técnicas de augmentación como `pinkas_augment.py`.
- Base para fine-tuning incremental: el checkpoint puede inicializar experimentos con más líneas del corpus Pinkas o de otros manuscritos hebreos con arquitectura ViT+CTC.
- Benchmark interno de pipelines OCR históricos: comparar CER/WER en el conjunto dev (108 líneas) frente a alternativas como TrOCR o modelos especializados en hebreo.
- Prototipado de sistemas de búsqueda sobre manuscritos: indexar las transcripciones aproximadas para búsqueda por palabra clave, aceptando el ruido del WER de 0,9410 en modo greedy.
- Validación metodológica en publicaciones: documentar cómo se comporta un ViT CTC desde cero con 83 líneas de entrenamiento frente a modelos preentrenados.

## Benchmarks y rendimiento

| Conjunto | Métrica | Valor |
|---|---|---|
| Dev (3 páginas, 108 líneas, contrast-stretched, greedy) | CER | 0,3863 |
| Dev (3 páginas, 108 líneas, contrast-stretched, greedy) | WER | 0,9410 |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que se trata de un modelo OCR y no de un modelo de lenguaje general.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 0,35 GB en fp32 para 87,3 M de parámetros; ~0,18 GB en fp16; ~0,09-0,12 GB en int8. Cabe holgadamente en cualquier GPU de consumo.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM (GTX 1650, RTX 3060, RTX 4090); también CPU es viable para inferencia por lotes de líneas, aunque más lenta.
- Cabe en consumer GPU: sí, sin restricciones prácticas.
- Opciones de despliegue: al ser un ViT + CTC en safetensors, requiere cargarlo con PyTorch/transformers (o implementación propia) y ejecutar el preprocesado de imagen; llama.cpp, Ollama o TGI no ofrecen soporte estándar para este tipo de modelo OCR.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Rendimiento OCR | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| exp42-ctc-real-aug-k3p-seed43 | 87,3 M | imagen de línea | CER 0,3863 / WER 0,9410 en dev (108 líneas) | CC BY-NC-SA 4.0 | Hugging Face (cyttic) |
| TrOCR (variantes base/large) | ~62 M / ~558 M | imagen de línea | no evaluado aquí; modelos preentrenados en impresos/escritos en inglés | MIT en variantes publicadas | Hugging Face (microsoft) |
| Modelos OCR de hebreo histórico preentrenados (p. ej. basados en Kraken o Calamari) | variable | imagen de línea | no disponible | variable (GPL/Apache en algunas herramientas) | Zenodo/GitHub |

No se dispone de resultados numéricos comparables en la información proporcionada para otros modelos sobre este mismo conjunto dev; la comparación arriba es orientativa en parámetros y licencia.

## Limitaciones y advertencias

- Calidad limitada: CER 0,3863 y WER 0,9410 en dev indican que la salida no es fiable para transcripción automática sin revisión humana.
- Entrenamiento con solo 83 líneas reales: riesgo alto de sobreajuste al dominio Pinkas y baja generalización a otras manos, épocas o fuentes.
- Sesgos: dependientes del corpus Pinkas (hebreo histórico comunitario); no hay datos sobre sesgos lingüísticos o de escritura más allá de este corpus.
- Riesgo de alucinación: en OCR, el riesgo se traduce en inserciones y sustituciones de caracteres; el WER cercano a 0,94 sugiere transcripciones muy discrepantes.
- Limitaciones de idioma: solo hebreo histórico (según el corpus); no se han declarado otros idiomas.
- Restricciones de licencia: CC BY-NC-SA 4.0 prohíbe usos comerciales; además exige atribución y compartición bajo la misma licencia, lo que condiciona su uso en productos.
- Caveats para producción: no usar como transcripción final sin verificación; documentar el modo de decodificación (greedy) y el preprocesado (contraste estirado) porque afectan a las métricas.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-ctc-real-aug-k3p-seed43
- Corpus Pinkas (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019, CC BY 4.0): citado en la model card; el enlace directo al dataset no aparece en la información proporcionada.
- Archivos asociados en el repo: `model.safetensors`, `results.json`, `dev_predictions.tsv`, registro de entrenamiento (train log).
- No se han encontrado otros enlaces (papers, blogs, demos) en la información disponible.
