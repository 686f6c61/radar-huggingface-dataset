# cyttic/exp42-ctc-b2-p3ft-k1p-seed43

## Resumen

`cyttic/exp42-ctc-b2-p3ft-k1p-seed43` es un checkpoint de reconocimiento de texto manuscrito basado en Vision Transformer (ViT) con cabecera CTC, desarrollado por el usuario `cyttic` como parte de la serie experimental "exp42". Está afinado (finetune) a partir de `cyttic/exp42-ctc-p3-pinkasglyph-k1p-llmgen-50k` con la semilla 43 y un pequeño conjunto de 12 líneas reales procedentes de 1 página adaptada del corpus Pinkas.

El modelo resuelve una tarea concreta de investigación: la lectura automática de manuscritos históricos del corpus Pinkas —transcripciones de registros comunitarios judíos en hebreo— mediante decodificación greedy sobre ViT + CTC. Con 87.279.756 parámetros (aproximadamente 87,3 M) y un tamaño de repositorio de 0,3 GB,Con un tamaño reducido para la arquitectura ViT, está pensado para prototipado, ablataciones y experimentos de adaptación con pocos ejemplos.

Su relevancia para desarrolladores e investigadores es acotada pero legítima: ofrece un artefacto reproducible (semilla fija, log de entrenamiento, predicciones de dev y `results.json`) para estudiar la degradación o el ajuste de modelos OCR sobre escritura histórica y para reproducir la línea de investigación de la serie exp42. Debido a su licencia no comercial y a su rendimiento muy bajo en dev (CER 0,5755), no es un modelo apto para producción generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT) con cabecera de decodificacion CTC (OCR/HWR de linea de texto) |
| Parametros totales | 87.279.756 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (modelo de vision para adelgazar lineas de texto; sin ventana de contexto textual) |
| Tipos de cuantizacion | no disponible (solo pesos safetensors en el repositorio) |
| Idiomas soportados | no disponible (el corpus Pinkas corresponde a texto manuscrito en hebreo, segun la fuente citada) |
| Licencia | CC-BY-NC-SA-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue un esquema ViT + CTC: un encoder de vision transforma la imagen de la linea manuscrita en una secuencia de representaciones y una cabeza de clasificación con pérdida Connectionist Temporal Classification produce la transcripción sin necesidad de segmentación a nivel de carácter. El checkpoint deriva de un finetune de `cyttic/exp42-ctc-p3-pinkasglyph-k1p-llmgen-50k`, que a su vez parece estar entrenado sobre glifos de Pinkas generados o sintéticos ("pinkasglyph-k1p-llmgen-50k").

El ajuste de este run `b2_k1_s43` se realizó con la semilla 43 sobre únicamente 12 líneas reales del corpus Pinkas, correspondientes a 1 página adaptada. La decodificación utilizada para la evaluación en dev es greedy (argmax). El corpus Pinkas proviene de Rabaev, Kurar Barakat y El-Sana, *The Pinkas Dataset* (Zenodo, 2019), publicado bajo CC-BY-4.0. El autor incluye en el repositorio `model.safetensors`, `results.json`, `dev_predictions.tsv` y un log de entrenamiento, lo que permite auditar la reproducibilidad del experimento. No se dispone de datos sobre número de tokens, composición del dataset de entrenamiento, uso de RLHF, DPO o innovaciones técnicas adicionales (decodificación especulativa, atención lineal, etc.).

## Capacidades

- Reconocimiento de texto manuscrito (HWR/OCR) a nivel de linea mediante ViT + CTC.
- Decodificación greedy de transcripciones (sin modelo de lenguaje externo en la evaluación reportada).
- Especialización en texto manuscrito del dominio Pinkas (registros históricos en hebreo, segun el corpus citado).
- Soporte de impresión o confianza por token: no disponible en la documentación.
- Tool calling / function calling: no disponible.
- Razonamiento multietapa o agentes: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (thinking mode, visión general, audio): no disponible; el modelo está orientado específicamente a OCR de manuscritos.

## Casos de uso

- Investigación en OCR histórico: sirve como punto de partida reproducible (semilla 43, log de entrenamiento) para experimentos de adaptación con pocos ejemplos sobre manuscritos tipo Pinkas; su pequeño tamaño (87,3 M parámetros) facilita ablataciones repetidas en una sola GPU.
- Evaluación de estrategias de adaptación con pocos datos (few-shot): el run se ajustó con 12 líneas reales y 1 página, por lo que es útil para comparar protocolos de finetune (learning rate, número de pasos, selección de páginas) frente a checkpoints equivalentes.
- Estudio de degradación de modelos sintéticos a reales: al derivar de un modelo entrenado con glifos generados y ajustarse con solo 12 líneas reales, permite medir la brecha sintético→real (CER 0,5755 en dev) como línea base.
- Generación de predicciones para revisión humana: el repositorio incluye `dev_predictions.tsv`, lo que permite auditar errores de transcripción en dev y diseñar herramientas de corrección interactiva.
- Componente en pipelines de digitalización de archivos: puede integrarse como primer filtro o candidato de decodificación en un sistema mayor, siempre que se documente su baja precisión actual (CER 0,5755, WER 0,9981) y se combine con modelos de lenguaje o corrección ortográfica.
- Benchmark experimental de arquitecturas ViT+CTC: dado su tamaño moderado, es adecuado para comparar variantes de encoder ViT, resolución de entrada o pérdida CTC sin requerir infraestructura de gran escala.

## Benchmarks y rendimiento

El autor reporta resultados sobre el conjunto de dev (3 páginas, 108 líneas, imágenes con contraste estirado, decodificación greedy):

| Metrica | Valor |
|---|---|
| CER (dev, 3 paginas, 108 lineas) | 0,5755 |
| WER (dev, 3 paginas, 108 lineas) | 0,9981 |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible; estos no aplican a un modelo de OCR.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: ~0,35 GB para los pesos (87,3 M × 4 bytes) más activaciones y memoria intermedia; en FP16/BF16 bajaría a ~0,18 GB de pesos.
- GPU recomendadas: cualquiera con ≥2 GB de VRAM (GTX 1650, RTX 3050, RTX 4090, A100, H100); para experimentos con lotes grandes de evaluación, una RTX 4090 o una A10 es suficiente.
- Cabe holgadamente en GPU de consumo (GTX 1060 6 GB, RTX 3060, RTX 4060, etc.).
- Opciones de despliegue: al ser un ViT con safetensors, la ruta natural es PyTorch + Transformers o un script propio de carga; no se documentan soportes para vLLM, llama.cpp, Ollama ni TGI (no disponibles).
- Latencia y throughput: no disponibles; por su tamaño, la inferencia por línea debería ser de pocos milisegundos en GPU, pero no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `cyttic/exp42-ctc-b2-p3ft-k1p-seed43` | ViT + CTC | 87,3 M | no aplica | CER 0,5755 / WER 0,9981 (dev) | CC-BY-NC-SA-4.0 | Hugging Face |
| `cyttic/exp42-ctc-p3-pinkasglyph-k1p-llmgen-50k` | ViT + CTC | no disponible | no aplica | no disponible | no disponible en la informacion proporcionada | Hugging Face |
| Modelos OCR generalistas tipo TrOCR | ViT + encoder-decoder | variable (decenas de millones a cientos de millones) | no aplica | no disponible en esta comparativa | variable | Hugging Face |

No se dispone de otros modelos comparables evaluados en el mismo protocolo (Pinkas, 108 líneas, greedy) dentro de la informacion proporcionada, por lo que no se ofrece una comparación numérica de rendimiento.

## Limitaciones y advertencias

- Licencia CC-BY-NC-SA-4.0: prohíbe el uso comercial y exige atribución y compartir igual; no es apta para productos o servicios comerciales.
- Rendimiento muy limitado: CER 0,5755 y WER 0,9981 en dev indican que más de la mitad de los caracteres y prácticamente todas las palabras se transcriben incorrectamente; el modelo no está listo para uso en producción.
- Entrenamiento con datos muy reducidos (12 líneas reales, 1 página): riesgo alta de sobreajuste y de generalización pobre a otras páginas, estilos de escritura o resoluciones.
- Dataset base (Pinkas) con licencia CC-BY-4.0: el checkpoint hereda datos de terceros; verificar condiciones de atribución al redistribuir.
- Idiomas y dominio no documentados más allá del corpus citado; no hay evidencia de soporte para otros idiomas, scripts o alfabetos.
- Riesgo de alucinación en el sentido OCR: la decodificación greedy sin modelo de lenguaje puede producir transcripciones plausibles pero incorrectas, especialmente en grafías ambiguas.
- Sesgos: no hay análisis publicado de sesgos; el dominio es manuscrito histórico comunitario, con la deriva de estilo y ortografía que ello implica.
- Metadatos incompletos en el Hub: sin pipeline declarado, sin idiomas declarados, sin descargas ni likes; la información sobre cuantización y formato de inferencia es insuficiente para despliegues estandarizados.
- Para cualquier uso real se recomienda combinarlo con un modelo de lenguaje de corrección o con revisión humana.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-ctc-b2-p3ft-k1p-seed43
- Modelo base: https://huggingface.co/cyttic/exp42-ctc-p3-pinkasglyph-k1p-llmgen-50k (referenciado en la model card)
- The Pinkas Dataset (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019, CC-BY-4.0): https://zenodo.org/ (buscar "The Pinkas Dataset", Zenodo 2019)
