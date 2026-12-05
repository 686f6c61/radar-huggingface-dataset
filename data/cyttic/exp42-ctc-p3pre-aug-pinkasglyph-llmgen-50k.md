# cyttic/exp42-ctc-p3pre-aug-pinkasglyph-llmgen-50k

## Resumen

El modelo `cyttic/exp42-ctc-p3pre-aug-pinkasglyph-llmgen-50k` es un lector CTC (Connectionist Temporal Classification) de reconocimiento de texto manuscrito, desarrollado por el autor cyttic dentro de una línea de experimentos denominada "Pinkas pilot" (experimento 42). No es un modelo de lenguaje generativo pese a la etiqueta "llmgen" en su nombre: se trata de una red neuronal de visión tipo ViT (Vision Transformer) entrenada para transcribir líneas de texto manuscrito hebreo, concretamente del corpus histórico Pinkas.

El modelo se ha entrenado desde cero (pretrain from scratch) con semilla 42 sobre un conjunto sintético denominado `cyttic/heb-pinkasglyph-llmgen-50k`, aplicando aumentación de datos en tiempo de entrenamiento mediante el script `exp42_pinkas/pinkas_augment.py`. Con 87.279.756 parámetros y un tamaño de repositorio de 0,3 GB, es un modelo compacto orientado a una tarea muy específica de reconocimiento óptico de escritura manuscrita (HTR) en hebreo histórico.

Su relevancia es acotada y experimental: los resultados publicados en la model card sobre el conjunto de desarrollo (3 páginas, 108 líneas) muestran un CER de 0,3332 y un WER de 0,8587 con decodificación greedy, lo que indica un rendimiento aún lejos de ser apto para producción. Se publica bajo licencia MIT, lo que facilita su reutilización y reproducción en investigación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT) con cabecera CTC para reconocimiento de texto manuscrito |
| Parametros totales | 87.279.756 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible en la model card; por el corpus de entrenamiento (Pinkas), orientado a hebreo manuscrito histórico |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es un ViT con decodificación CTC, es decir, un encoder visual tipo transformer que procesa imágenes de líneas de texto y emite una secuencia de caracteres mediante una cabecera CTC sin necesidad de alineación explícita carácter a carácter. El entrenamiento parte de cero (pretrain from scratch), con semilla 42, sobre el conjunto sintético `cyttic/heb-pinkasglyph-llmgen-50k` (50.000 muestras según el nombre del dataset).

Se aplicó aumentación de datos en tiempo de entrenamiento mediante el módulo `exp42_pinkas/pinkas_augment.py`. Los datos reales de referencia provienen del Pinkas Dataset (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019, licencia CC-BY-4.0), un corpus de manuscritos hebreos históricos. No se dispone de información sobre número de tokens de entrenamiento, composición detallada del dataset sintético ni sobre si se aplicaron técnicas de RLHF o DPO (no aplicables habitualmente a tareas CTC de HTR).

## Capacidades

- Reconocimiento de texto manuscrito (HTR) en imágenes de líneas de texto, orientado a manuscritos hebreos históricos del corpus Pinkas.
- Decodificación CTC greedy sobre secuencias visuales, sin modelo de lenguaje externo en la configuración publicada.
- Entrenamiento con aumentación de datos, lo que aporta cierta robustez frente a variaciones de contraste (la model card menciona páginas con contraste estirado, "contrast-stretched").
- No dispone de tool calling ni function calling.
- No dispone de capacidades de agente ni razonamiento multi-paso.
- No dispone de capacidades multilingües documentadas.
- No dispone de modo de razonamiento (thinking), visión general, audio ni otras capacidades más allá del reconocimiento de escritura.

## Casos de uso

- Digitalización de archivos históricos hebreos: el modelo puede procesar imágenes de líneas manuscritas de documentos tipo Pinkas y producir transcripciones preliminares, útiles como borrador para revisión humana dado su CER actual de 0,3332.
- Investigación en HTR histórica: sirve como punto de partida reproducible (semilla 42, licencia MIT) para experimentar con aumentación de datos y arquitecturas ViT+CTC en escritura hebrea.
- Generación de datos sintéticos supervisados: al haberse entrenado sobre un conjunto sintético, puede emplearse para estudiar la transferencia de datos sintéticos a manuscritos reales.
- Indexación y búsqueda en corpus manuscritos: las transcripciones, aunque imperfectas, permiten una primera indexación por palabras clave para localizar páginas candidatas en grandes colecciones.
- Evaluación comparativa de pipelines HTR: el modelo incluye `results.json` y `dev_predictions.tsv`, lo que facilita su uso como baseline en comparaciones de CER/WER frente a otros lectores CTC.
- Prototipado de asistentes de transcripción asistida: integrado en una interfaz de corrección humana, el modelo reduce el esfuerzo de tecleado inicial en proyectos de transcripción colaborativa.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el conjunto de desarrollo (3 páginas, 108 líneas, contraste estirado, decodificación greedy):

| Metrica | Valor |
|---|---|
| CER (Character Error Rate) | 0,3332 |
| WER (Word Error Rate) | 0,8587 |
| Conjunto de evaluacion | 3 paginas, 108 lineas (dev) |
| Decodificacion | Greedy CTC |

No se han publicado resultados comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 87,3 M de parámetros, los pesos en fp32 ocupan aproximadamente 0,35 GB; en fp16, unos 0,17 GB. La VRAM real dependerá del tamaño de las imágenes de entrada y del batch.
- GPU recomendadas: cualquier GPU moderna con al menos 2-4 GB de VRAM es suficiente; se puede ejecutar en CPU para inferencia puntual.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer reciente (RTX 3060, RTX 4060, RTX 4090, etc.) e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: al ser un ViT+CTC, requiere un runtime compatible con la arquitectura (PyTorch con safetensors); no es directamente compatible con vLLM, llama.cpp u Ollama, que están orientados a modelos de lenguaje.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Como referencia de categoría, cabría comparar con otros lectores CTC de HTR histórica (por ejemplo, modelos basados en CRNN o ViT publicados para el corpus Pinkas), pero no se han encontrado datos de rendimiento de alternativas en la información disponible.

| Modelo | Parametros | Contexto | CER dev | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| exp42-ctc-p3pre-aug-pinkasglyph-llmgen-50k | 87,3 M | no disponible | 0,3332 | MIT | Hugging Face |
| Alternativas HTR comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Rendimiento limitado: CER de 0,3332 y WER de 0,8587 sobre solo 3 páginas de desarrollo indican que el modelo no está listo para transcripción automática sin revisión humana.
- Evaluación muy reducida: el conjunto de dev (108 líneas) es demasiado pequeño para extraer conclusiones robustas sobre generalización.
- Dominio estrecho: entrenado sobre un conjunto sintético de glifos hebreos tipo Pinkas; probablemente no generaliza a otras escrituras, idiomas o estilos caligráficos.
- Riesgo de alucinación de caracteres: como todo modelo CTC, puede producir secuencias plausibles pero incorrectas, especialmente en zonas de bajo contraste o con ruido.
- Idiomas: no hay información sobre cobertura multilingüe; se asume hebreo histórico exclusivamente.
- Licencia MIT: permite uso comercial, pero el corpus de referencia Pinkas está bajo CC-BY-4.0, por lo que conviene revisar la atribución si se redistribuyen datos derivados.
- Sin pipeline declarado en Hugging Face: no se especifica una tarea de pipeline estándar, lo que puede complicar la carga automática con `transformers`.
- Modelo experimental: nombre con prefijo "exp42" y cero descargas/likes en el momento de la consulta; no hay garantía de mantenimiento ni soporte.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-ctc-p3pre-aug-pinkasglyph-llmgen-50k
- Dataset sintético referenciado: https://huggingface.co/datasets/cyttic/heb-pinkasglyph-llmgen-50k (según el nombre indicado en la model card)
- Pinkas Dataset (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019, CC-BY-4.0): https://zenodo.org/records/3235757 (referencia indicada en la model card; URL exacta no verificada en la información disponible)
