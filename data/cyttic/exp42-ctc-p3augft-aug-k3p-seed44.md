# cyttic/exp42-ctc-p3augft-aug-k3p-seed44

## Resumen

`exp42-ctc-p3augft-aug-k3p-seed44` es un modelo de reconocimiento de texto manuscrito (HTR, por sus siglas en inglés *Handwritten Text Recognition*) desarrollado por el usuario `cyttic` dentro de la serie experimental «exp42», un proyecto piloto sobre el corpus histórico *Pinkas*. El modelo es un lector CTC basado en Vision Transformer (ViT) que se ha afinado a partir del checkpoint anterior `cyttic/exp42-ctc-p3pre-aug-pinkasglyph-k3p-llmgen-50k`, con semilla 44 y un conjunto de 83 líneas reales procedentes de 3 páginas del conjunto Pinkas, con aumento de datos activado durante el entrenamiento.

El modelo cuenta con aproximadamente 87,3 millones de parámetros y un tamaño de repositorio de 0,3 GB en formato safetensors. No se trata de un modelo generativo de propósito general, sino de un cabezal de reconocimiento de líneas manuscritas entrenado para transcribir escritura histórica sefardí del corpus Pinkas. Los resultados publicados en la dev acotada son modestos: CER de 0,2629 y WER de 0,7525 sobre 3 páginas (108 líneas) con decodificación voraz, lo que indica un estado de investigación temprana más que un modelo listo para producción.

Su relevancia radica en que documenta un experimento reproducible (semilla, aumento de datos, dataset y métricas) sobre una tarea especializada de bajo recurso: transcripción de manuscritos históricos con 83 líneas de entrenamiento real, un escenario típico en humanidades digitales donde la escasez de anotaciones es el cuello de botella.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT) con cabezal CTC |
| Parámetros totales | 87.279.756 (según metadatos del Hub) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (corpus Pinkas, escritura histórica sefardí) |
| Licencia | CC-BY-NC-SA-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de tipo Vision Transformer (ViT) con una cabeza de tipo CTC (*Connectionist Temporal Classification*) para el reconocimiento de líneas de texto manuscrito, tal como indica la model card («vit CTC reader»). El checkpoint inicial es `cyttic/exp42-ctc-p3pre-aug-pinkasglyph-k3p-llmgen-50k`, un modelo de la misma familia preentrenado con glifos y datos generados por LLM, sobre el que se realiza un ajuste fino (`finetune`) con 83 líneas reales del corpus Pinkas distribuidas en 3 páginas.

Durante el ajuste se ha activado el aumento de datos definido en `exp42_pinkas/pinkas_augment.py`. La ejecución usa la semilla 44 (`k3p`, `seed44`). El dato de entrenamiento proviene del *Pinkas Dataset* de Rabaev, Kurar Barakat y El-Sana publicada en Zenodo en 2019 bajo licencia CC-BY-4.0. La model card no documenta el número de tokens de entrenamiento, la composición exacta del dataset, el uso de RLHF/DPO ni innovaciones técnicas adicionales como decodificación especulativa o atención lineal; no hay información disponible sobre esos extremos.

## Capacidades

- Reconocimiento de texto manuscrito (HTR) a nivel de línea mediante decodificación CTC.
- Transcripción voraz (*greedy*) de líneas de manuscritos históricos del corpus Pinkas.
- Procesamiento indicado de páginas con contraste estirado (*contrast-stretched*), según las métricas de test publicado.
- Aumento de datos en tiempo de entrenamiento para robustecer el reconocimiento con pocas muestras anotadas.
- No se documentan capacidades de generación libre de texto, razonamiento, código, matemáticas, visión general, tool calling, agentes ni diálogo multi-turno.
- No se documentan capacidades multilingües ni modo de pensamiento.

## Casos de uso

- Transcripción asistida de manuscritos históricos sefardíes: el modelo convierte imágenes de líneas de *Pinkas* en cadenas de texto, útil como primer paso en proyectos de digitalización de archivos históricos con escasez de datos anotados.
- Línea base para experimentos de HTR de bajo recurso: permite replicar y comparar configuraciones de aumento de datos y semillas sobre el mismo dataset (83 líneas reales, 3 páginas), lo que facilita estudios de ablación reproducibles.
- Generación de transcripciones iniciales para revisión humana: el CER de 0,2629 sobre dev sugiere usarlo como borrador para un corrector o etiquetador humano, no como transcripción definitiva.
- Evaluación comparativa con degradación controlada: junto con el resto de ejecuciones exp42 se puede medir el impacto del aumento de datos y del fine-tuning sobre glifos generados por LLM.
- Investigación en humanidades digitales: permite asociar imágenes de página del corpus Pinkas con transcripciones y medir el esfuerzo de post-edición para estimar costes de un proyecto de digitalización.
- Formación y validación de pipelines de OCR histórico: el checkpoint puede integrarse en un pipeline de segmentación de línea y transcripción para estimar rendimiento (CER/WER) antes de invertir en anotación adicional.

## Benchmarks y rendimiento

Únicos datos publicados en la información disponible (conjunto dev: 3 páginas, 108 líneas, contraste estirado, decodificación voraz):

| Métrica | Valor |
|---|---|
| CER (dev) | 0,2629 |
| WER (dev) | 0,7525 |
| Páginas dev | 3 |
| Líneas dev | 108 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 87,3 millones de parámetros en safetensors (repo de 0,3 GB) la huella en memoria es muy reducida y cabe en GPUs consumer de gama media o incluso en CPU para inferencia de una línea a la vez.
- GPU recomendadas: no se especifican en la documentación; por tamaño, cualquier GPU con 4 GB o más de VRAM debería ser suficiente en precisión completa, y menos en cuantización.
- Cabida en GPU consumer: sí, por tamaño de parámetros; no se han publicado pruebas concretas en modelos como RTX 3060, RTX 4090 ni en CPU.
- Opciones de despliegue: no disponible; la model card solo lista `model.safetensors`, `results.json`, `dev_predictions.tsv` y el registro de entrenamiento.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| `exp42-ctc-p3augft-aug-k3p-seed44` | 87.279.756 | no disponible | CC-BY-NC-SA-4.0 | Lector CTC ViT, finetune del checkpoint `exp42-ctc-p3pre-aug-pinkasglyph-k3p-llmgen-50k` |
| `cyttic/exp42-ctc-p3pre-aug-pinkasglyph-k3p-llmgen-50k` | no disponible | no disponible | no disponible | Checkpoint base indicado en la model card |
| Alternativas HTR especializadas | no disponible | no disponible | no disponible | No hay datos comparables en la información proporcionada |

No se dispone en la información proporcionada de benchmark ni de especificaciones de modelos comparables de la misma categoría.

## Limitaciones y advertencias

- Licencia CC-BY-NC-SA-4.0: impide el uso comercial y exige compartir bajo la misma licencia las obras derivadas.
- Rendimiento bajo: CER 0,2629 y WER 0,7525 sobre dev indican alta tasa de error, insuficiente para transcripción automática sin revisión humana.
- Evaluación muy limitada: solo 3 páginas (108 líneas) de dev y 83 líneas reales de entrenamiento; los resultados tienen amplia incertidumbre estadística.
- Especialización estrecha: el modelo está entrenado sobre líneas del corpus Pinkas con contraste estirado; no hay evidencia de generalización a otros manuscritos, tipografías o dominios.
- Riesgo de alucinación en el sentido de transcripciones plausibles pero incorrectas: la decodificación CTC voraz produce enlaces de glifos que pueden ser erróneos sin señal de confianza publicada.
- Sesgos conocidos: no documentados por el autor; el corpus de origen (manuscritos históricos sefardíes) puede contener sesgos de dominio y de distribución.
- Idiomas soportados no disponibles en los metadatos del Hub; las capacidades multilingües no están documentadas.
- No se han publicado instrucciones de cuantización, requisitos de reproducción completos ni código de inferencia en la model card; para reproducir el entrenamiento habría que consultar los archivos del repositorio (`results.json`, `dev_predictions.tsv`, log de entrenamiento).
- No hay pipeline declarado en el Hub, por lo que no se garantiza compatibilidad directa con `transformers` sin configuración manual.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-ctc-p3augft-aug-k3p-seed44
- Checkpoint base indicado: https://huggingface.co/cyttic/exp42-ctc-p3pre-aug-pinkasglyph-k3p-llmgen-50k
- Dataset de referencia: Rabaev, Kurar Barakat, El-Sana, *The Pinkas Dataset*, Zenodo (2019), CC-BY-4.0 (sin URL directa disponible en la información proporcionada)
