# cyttic/exp42-ctc-b2-p3ft-k1p-seed43

## Resumen

exp42-ctc-b2-p3ft-k1p-seed43 es un modelo de visión por computador especializado en reconocimiento de texto manuscrito histórico (handwritten text recognition, HTR), concretamente en la lectura de páginas del *Pinkas* —registros comunitarios manuscritos en hebreo de la diáspora—. Lo desarrolla el grupo cyttic y se distribuye bajo licencia MIT. No es un modelo de lenguaje: es un lector CTC (Connectionist Temporal Classification) basado en un backbone tipo Vision Transformer, afinado a partir del checkpoint `cyttic/exp42-ctc-p3-pinkasglyph-k1p-llmgen-50k`.

El modelo forma parte de una campaña de experimentos (exp42) orientada a la transcripción automática de manuscritos históricos. Esta variante concreta (`b2_k1_s43`) corresponde a un fine-tuning con semilla 43 sobre 12 líneas reales del Pinkas extraídas de una única página de adaptación, lo que lo convierte en un modelo de adaptación ligera más que en un lector de propósito general.

Su relevancia es acotada y experimental: con 87,3 millones de parámetros y un repositorio de 0,3 GB, es un modelo pequeño pensado para investigación en HTR y para reproducir la línea de experimentos del autor. Los resultados publicados en la model card (CER 0,5755 y WER 0,9981 sobre 3 páginas de desarrollo) indican un rendimiento todavía muy limitado, útil como punto de partida o baseline más que como solución de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT) con cabecera CTC para reconocimiento de texto manuscrito |
| Parametros totales | 87.279.756 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos en safetensors sin variantes cuantizadas publicadas) |
| Idiomas soportados | no disponible (diseñado para manuscrito hebreo del corpus Pinkas) |
| Licencia | MIT |
| Formato de pesos | safetensors (model.safetensors) |

## Arquitectura y entrenamiento

El modelo sigue un esquema de lectura de línea de texto con backbone ViT y decodificación CTC. La entrada son imágenes de líneas manuscritas y la salida es una secuencia de caracteres/glyphs alineada mediante CTC, lo que evita la necesidad de segmentación explícita a nivel de carácter. El checkpoint parte de `cyttic/exp42-ctc-p3-pinkasglyph-k1p-llmgen-50k`, un modelo previo de la misma familia entrenado con datos generados (llmgen) y glyphs del Pinkas, y se afina con 12 líneas reales de una página de adaptación.

El entrenamiento de este run (`b2_k1_s43`, semilla 43) es un fine-tuning ligero sobre datos reales del *Pinkas Dataset* (Rabaev, Kurar Barakat y El-Sana, Zenodo 2019, licencia CC-BY-4.0). No se documentan en la información disponible el número total de tokens/píxeles de entrenamiento, la composición completa del dataset, ni si hubo etapas de RLHF/DPO (no aplicables en un modelo CTC de OCR). Tampoco se detallan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Reconocimiento de texto manuscrito (HTR) sobre imágenes de líneas del corpus Pinkas.
- Decodificación CTC greedy (la model card indica evaluaciones con decodificación greedy).
- Adaptación a dominio mediante fine-tuning con pocas líneas reales (12 líneas en este run).
- Procesamiento de páginas con contraste estirado (contrast-stretched) según la configuración de evaluación.
- No soporta tool calling, function calling ni razonamiento multi-paso: no es un modelo de lenguaje.
- No dispone de capacidades multimodales generales (visión natural, audio) más allá del OCR de manuscrito.
- Soporte multilingüe: no disponible; orientado al manuscrito hebreo del Pinkas.

## Casos de uso

- Investigación en HTR histórico: servir como baseline reproducible para comparar estrategias de adaptación con pocas muestras en manuscritos hebreos, dado que el run está identificado por semilla y configuración (`b2_k1_s43`).
- Transcripción asistida de registros comunitarios (Pinkas): uso en pipelines de digitalización donde un humano revisa la salida del modelo, ya que el CER de 0,5755 exige corrección manual.
- Generación de datos sintéticos y aumento de corpus: el modelo puede emplearse para predecir sobre líneas y comparar con transcripciones gold, ayudando a identificar glyphs problemáticos.
- Evaluación de técnicas de preprocesado: comparar el efecto de contraste estirado u otras transformaciones sobre el CER en páginas de desarrollo.
- Estudio de estabilidad entre semillas: al ser un run con semilla fija (43), permite analizar la varianza de resultados en fine-tuning con datos escasos.
- Docencia y reproducción experimental: modelo pequeño (87,3 M parámetros) adecuado para prácticas de OCR/HTR y para reproducir la línea exp42 del autor.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre 3 páginas de desarrollo (108 líneas, contraste estirado, decodificación greedy):

| Metrica | Valor |
|---|---|
| CER (Character Error Rate) | 0,5755 |
| WER (Word Error Rate) | 0,9981 |

No se han publicado resultados comparativos con otros modelos (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que no son benchmarks aplicables a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 para 87,3 M parámetros; en la práctica dominada por el tamaño de las imágenes de entrada y el batch.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es suficiente; también es viable en CPU para inferencia por lotes pequeños.
- Cabe en GPU consumer: sí, con amplio margen; el repositorio completo ocupa 0,3 GB.
- Opciones de despliegue: PyTorch nativo con safetensors; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplicables a un modelo CTC de visión).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| exp42-ctc-b2-p3ft-k1p-seed43 | 87,3 M | HTR (Pinkas, hebreo) | no aplica | MIT | Hugging Face |
| cyttic/exp42-ctc-p3-pinkasglyph-k1p-llmgen-50k | no disponible | HTR (Pinkas, hebreo) | no aplica | no disponible | Hugging Face (checkpoint base) |
| TrOCR (Microsoft) | ~334 M (base) | HTR genérico (inglés) | no aplica | MIT | Hugging Face |
| Kraken / eScriptorium (modelos HTR) | variable | HTR multi-idioma | no aplica | variable | Repositorios abiertos |

La comparación con TrOCR o Kraken es orientativa: no se dispone de métricas cruzadas en la información proporcionada para establecer una comparación cuantitativa fiable.

## Limitaciones y advertencias

- Rendimiento muy limitado: CER de 0,5755 y WER de 0,9981 sobre las páginas de desarrollo indican que la salida requiere revisión humana intensiva.
- Entrenamiento de adaptación con solo 12 líneas reales: alta probabilidad de sobreajuste a la página de adaptación y escasa generalización a otras páginas o manos.
- Sesgos: el corpus Pinkas es específico (manuscrito hebreo histórico); el modelo no está validado para otras escrituras, idiomas o dominios.
- Riesgo de alucinación de caracteres: como todo modelo CTC, puede producir secuencias plausibles pero incorrectas, especialmente en glyphs ambiguos.
- Restricciones de licencia: los pesos son MIT, pero los datos de entrenamiento (Pinkas Dataset, Zenodo 2019) están bajo CC-BY-4.0; conviene citar la fuente en usos derivados.
- Caveat para producción: no es un modelo de lenguaje ni soporta tool calling; no debe integrarse en pipelines conversacionales.
- Documentación incompleta: no se especifican idiomas, cuantizaciones ni detalles completos del dataset de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-ctc-b2-p3ft-k1p-seed43
- Checkpoint base: https://huggingface.co/cyttic/exp42-ctc-p3-pinkasglyph-k1p-llmgen-50k
- Dataset Pinkas (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019): https://zenodo.org/records/3238895 (referencia citada en la model card; verificar URL exacta)
- TrOCR (modelo comparable): https://huggingface.co/microsoft/trocr-base-handwritten
- Kraken (HTR open source): https://github.com/mittagessen/kraken
