# cyttic/exp42-crnn-p3ft-k3p

## Resumen

exp42-crnn-p3ft-k3p es un modelo de reconocimiento óptico de escritura manuscrita (HTR, *handwritten text recognition*) desarrollado por cyttic dentro de una serie experimental denominada "exp42" y orientada al corpus Pinkas. Se trata de una red neuronal convolucional recurrente (CRNN) con cabecera CTC, afinada a partir del checkpoint `cyttic/exp42-crnn-p3pre-pinkasglyph-k3p-llmgen-50k` con semilla 42 sobre 83 líneas reales del Pinkas correspondientes a 3 páginas de adaptación.

El modelo no es un modelo de lenguaje generativo ni un transformer: es un lector CTC especializado en transcribir líneas de manuscrito histórico hebreo del dataset Pinkas. Con 5.329.926 parámetros totales, su huella es muy reducida y está pensado para integrarse en pipelines de digitalización documental más que para conversación o razonamiento general.

Su relevancia es acotada y experimental: el propio autor reporta métricas de validación modestas (CER 0.2662, WER 0.7274 sobre 108 líneas de 3 páginas de desarrollo), lo que lo sitúa como un artefacto de investigación reproducible más que como una herramienta lista para producción. La licencia MIT y el formato safetensors facilitan su reutilización y auditoría.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CRNN (convolucional + recurrente) con cabecera CTC |
| Parámetros totales | 5.329.926 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de líneas de imagen, no de texto) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (entrenado sobre manuscrito hebreo del corpus Pinkas) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es una CRNN clásica para HTR: un extractor convolucional que procesa la imagen de la línea manuscrita, seguido de capas recurrentes que modelan la secuencia temporal de características y una capa de salida con función de pérdida CTC para alinear caracteres sin segmentación explícita. El checkpoint es un *fine-tune* del modelo `cyttic/exp42-crnn-p3pre-pinkasglyph-k3p-llmgen-50k`, que a su vez parece derivar de una etapa previa de preentrenamiento sobre glifos Pinkas generados o aumentados ("llmgen").

El ajuste se realizó con semilla 42 sobre 83 líneas reales del Pinkas extraídas de 3 páginas de adaptación. No se especifican en la información disponible el número de tokens, la composición exacta del dataset de entrenamiento, ni si se aplicaron técnicas de aumento de datos más allá del contraste estirado mencionado en la evaluación. Tampoco se documenta el uso de RLHF, DPO ni innovaciones de decodificación más allá de la decodificación greedy empleada en la evaluación.

## Capacidades

- Transcripción de líneas de manuscrito histórico del corpus Pinkas mediante decodificación CTC.
- Reconocimiento de escritura manuscrita hebrea (implícito por el corpus de entrenamiento; no confirmado explícitamente en la model card).
- Salida de secuencias de caracteres alineadas con la imagen de entrada de una línea.
- Evaluación reproducible: el repositorio incluye `results.json`, `dev_predictions.tsv` y el log de entrenamiento.
- No soporta *tool calling*, *function calling*, agentes, razonamiento multi-paso ni modo *thinking*.
- No tiene capacidades multilingües documentadas ni visión general más allá de la transcripción de líneas.

## Casos de uso

- Digitalización de archivos Pinkas: el modelo puede transcribir líneas manuscritas de registros históricos del corpus Pinkas para alimentar bases de datos indexables, aprovechando su especialización en ese dominio concreto.
- Investigación en HTR histórica: sirve como *baseline* reproducible (semilla 42, métricas CER/WER publicadas) para comparar nuevas arquitecturas o técnicas de aumento de datos sobre el mismo conjunto de validación.
- Prototipado de pipelines de transcripción: al ser un modelo de 5,3 M de parámetros, puede desplegarse en entornos con recursos muy limitados para probar etapas de preprocesado (contraste, binarización, recorte de líneas) antes de escalar a modelos mayores.
- Anotación asistida: las predicciones en `dev_predictions.tsv` pueden usarse como sugerencias iniciales que un paleógrafo corrige, reduciendo el coste de transcripción manual.
- Estudio de adaptación de dominio: el *fine-tune* desde un checkpoint preentrenado con datos sintéticos ("llmgen") permite analizar cuánto mejora la adaptación con solo 83 líneas reales.
- Docencia y experimentación: por su tamaño reducido y licencia MIT, es adecuado para prácticas de HTR, CTC y evaluación con CER/WER en cursos de visión por computador o procesamiento de documentos.

## Benchmarks y rendimiento

| Conjunto | Métrica | Valor |
|---|---|---|
| Dev (3 páginas, 108 líneas, contraste estirado, greedy) | CER | 0.2662 |
| Dev (3 páginas, 108 líneas, contraste estirado, greedy) | WER | 0.7274 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible, ya que el modelo no es un modelo de lenguaje general.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 100 MB en fp32 (5,3 M de parámetros); cabe holgadamente en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: no requiere GPU dedicada; una GTX 1650, RTX 3060 o incluso CPU son suficientes para inferencia por lotes de líneas.
- Cabe en cualquier GPU consumer y en dispositivos de borde.
- Opciones de despliegue: PyTorch nativo (carga de `model.safetensors`); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de arquitectura.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cyttic/exp42-crnn-p3ft-k3p | 5,3 M | no aplica | CER 0.2662 / WER 0.7274 (dev propio) | MIT | Hugging Face |
| cyttic/exp42-crnn-p3pre-pinkasglyph-k3p-llmgen-50k | no disponible | no aplica | no disponible | no disponible | Hugging Face |
| TrOCR (Microsoft) | ~334 M (base) | no aplica | no comparable directamente | MIT | Hugging Face |
| Kraken / modelos HTR históricos | variable | no aplica | no comparable directamente | variable | GitHub / Zenodo |

La comparación con TrOCR o Kraken no es directa porque los conjuntos de evaluación difieren; se incluyen como referencia de categoría (HTR de líneas manuscritas).

## Limitaciones y advertencias

- Rendimiento limitado: CER de 0.2662 y WER de 0.7274 sobre el conjunto de desarrollo indican una calidad de transcripción baja para uso autónomo en producción.
- Sesgo de dominio: entrenado exclusivamente sobre el corpus Pinkas (manuscrito hebreo histórico); su comportamiento fuera de ese dominio es desconocido y probablemente deficiente.
- Dataset de adaptación muy pequeño (83 líneas reales de 3 páginas), lo que aumenta el riesgo de sobreajuste y de varianza alta en las métricas.
- No hay información sobre sesgos demográficos, lingüísticos o culturales más allá del corpus de origen.
- Riesgo de alucinación a nivel de carácter: como todo modelo CTC, puede producir secuencias plausibles pero incorrectas, especialmente en zonas degradadas de la imagen.
- No es un modelo de lenguaje: no admite prompts, instrucciones, tool calling ni conversación.
- Licencia MIT permite uso comercial, pero el dataset Pinkas subyacente es CC-BY-4.0 (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019), por lo que conviene revisar los términos de atribución al redistribuir derivados.
- Repositorio con 0 descargas y 0 likes: sin validación comunitaria ni evidencia de uso en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p3ft-k3p
- Checkpoint base: https://huggingface.co/cyttic/exp42-crnn-p3pre-pinkasglyph-k3p-llmgen-50k
- Dataset Pinkas: Rabaev, Kurar Barakat, El-Sana, *The Pinkas Dataset*, Zenodo 2019 (CC-BY-4.0), https://zenodo.org (referencia citada en la model card; enlace directo no disponible)
