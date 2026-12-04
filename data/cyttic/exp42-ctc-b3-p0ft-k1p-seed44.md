# cyttic/exp42-ctc-b3-p0ft-k1p-seed44

## Resumen

exp42-ctc-b3-p0ft-k1p-seed44 es un modelo de reconocimiento óptico de escritura manuscrita (handwritten text recognition, HTR) desarrollado por el usuario cyttic dentro de un proyecto de investigación denominado "Pinkas pilot (exp42)". Se trata de un ajuste fino (fine-tuning) del modelo previo `cyttic/exp39-ctc-human10bi-hhdgeom-llmgen-50k`, entrenado con la semilla 44 sobre un conjunto muy reducido de 12 líneas reales del dataset Pinkas. El modelo emplea una arquitectura de tipo ViT (Vision Transformer) con cabecera CTC para la transcripción de líneas de texto manuscrito.

El modelo resuelve la tarea de lectura automática de manuscritos históricos, concretamente documentos del dataset Pinkas (Rabaev, Kurar Barakat y El-Sana, Zenodo 2019, licencia CC-BY-4.0). Con 87,3 millones de parámetros y un tamaño de repositorio de 0,3 GB, es un modelo compacto orientado a experimentación académica más que a producción comercial. Su relevancia es limitada: se trata de un checkpoint de investigación con resultados de validación modestos (CER 0,5901 y WER 1,0258 en el conjunto de desarrollo), publicado bajo licencia MIT.

No se dispone de información sobre la longitud de contexto, los idiomas soportados ni el pipeline de Hugging Face. La model card es extremadamente escueta y se limita a documentar el origen del ajuste fino y las métricas de evaluación en desarrollo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT) con cabecera CTC |
| Parametros totales | 87.279.756 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de Vision Transformer (ViT) acoplada a una cabecera de Connectionist Temporal Classification (CTC) para la transcripción de secuencias de texto manuscrito a partir de imágenes de líneas. Esta combinación es habitual en HTR: el ViT extrae representaciones visuales de la línea de texto y la capa CTC alinea las predicciones con la secuencia de caracteres sin necesidad de segmentación explícita a nivel de carácter.

El entrenamiento consiste en un ajuste fino desde el checkpoint `cyttic/exp39-ctc-human10bi-hhdgeom-llmgen-50k`, utilizando la semilla 44 y 12 líneas reales del dataset Pinkas correspondientes a 1 página de adaptación. El conjunto de desarrollo consta de 3 páginas y 108 líneas, con preprocesado de estiramiento de contraste y decodificación voraz (greedy). No se especifican en la información disponible el número de tokens de entrenamiento, la composición completa del dataset, ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Reconocimiento de texto manuscrito (HTR) a nivel de línea sobre imágenes de documentos históricos.
- Transcripción mediante decodificación CTC greedy de secuencias de caracteres.
- Ajuste específico al dominio del dataset Pinkas (manuscritos históricos).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingües: no disponibles.
- No se documentan capacidades especiales como modo thinking, visión general, audio u otras.

## Casos de uso

- Digitalización de manuscritos históricos del corpus Pinkas: el modelo transcribe líneas de texto manuscrito de documentos históricos, adecuado para proyectos de investigación que trabajen específicamente con este dataset.
- Experimentación académica en HTR: sirve como punto de partida para ajustes finos posteriores sobre otros corpus manuscritos, dado su tamaño compacto y licencia permisiva.
- Reproducción de experimentos: al incluir results.json, dev_predictions.tsv y el log de entrenamiento, permite replicar y comparar resultados en el contexto del proyecto exp42.
- Evaluación comparativa de arquitecturas ViT+CTC: útil como baseline en estudios que comparen enfoques de reconocimiento de escritura manuscrita.
- Prototipado de pipelines de transcripción: integrable en flujos de preprocesado de imágenes (estiramiento de contraste) y decodificación CTC para pruebas de concepto.
- Investigación sobre ajuste fino con datos escasos: el modelo ilustra el comportamiento de un fine-tuning con solo 12 líneas reales, útil para estudiar regímenes de pocos datos.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible son las métricas de desarrollo del propio modelo:

| Metrica | Valor |
|---|---|
| CER (dev, 3 paginas, 108 lineas, greedy) | 0,5901 |
| WER (dev, 3 paginas, 108 lineas, greedy) | 1,0258 |

No se han publicado resultados comparativos con otros modelos (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que se trata de una tarea de HTR y no de lenguaje general.

## Requisitos de hardware

- VRAM estimada para inferencia: con 87,3 millones de parámetros, el modelo en precisión completa (fp32) ocupa aproximadamente 350 MB; en fp16 unos 175 MB. Cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM es suficiente; tarjetas como RTX 3060, RTX 4090, A100 o H100 son más que suficientes.
- Cabe en GPU consumer: sí, en prácticamente cualquier modelo actual (GTX 1650 en adelante).
- Opciones de despliegue: al ser un modelo ViT+CTC con pesos safetensors, requiere un pipeline de inferencia personalizado (por ejemplo, con PyTorch y Transformers o código propio). No se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI, que están orientados a modelos de lenguaje.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparaciones con otros modelos de HTR ni datos de rendimiento de alternativas.

## Limitaciones y advertencias

- Métricas de validación modestas: CER de 0,5901 y WER de 1,0258 indican una tasa de error elevada; el modelo no es apto para transcripción de producción sin revisión humana.
- Entrenamiento con datos muy escasos: solo 12 líneas reales de adaptación, lo que limita la generalización fuera del dominio Pinkas.
- Sesgos conocidos: no documentados, pero al entrenarse sobre un corpus histórico específico puede heredar sesgos de ese dataset.
- Riesgo de alucinación: en HTR se traduce en sustituciones, omisiones e inserciones de caracteres; las métricas publicadas confirman este riesgo.
- Limitaciones de contexto o idioma: no se especifican idiomas soportados ni longitud de contexto; el modelo está especializado en el dominio Pinkas.
- Restricciones de licencia: licencia MIT, que permite uso comercial, pero el dataset Pinkas subyacente es CC-BY-4.0 y requiere atribución.
- Caveat para producción: es un checkpoint de investigación con 0 descargas y 0 likes; no hay evidencia de uso en producción ni validación externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-ctc-b3-p0ft-k1p-seed44
- Modelo base del ajuste fino: https://huggingface.co/cyttic/exp39-ctc-human10bi-hhdgeom-llmgen-50k
- Dataset Pinkas (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019, CC-BY-4.0): no se proporciona URL directa en la información disponible.
