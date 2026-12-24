# cyttic/hmt-trocrctc-geom2-s42

## Resumen

`cyttic/hmt-trocrctc-geom2-s42` es un modelo de reconocimiento de texto manuscrito (HTR, *handwritten text recognition*) entrenado por el usuario cyttic como parte de un estudio de aumentación de datos denominado *htr-metrics-transfer*, en su primera oleada (*wave 1*). El modelo combina el backbone `trocrctc` con la estrategia de augmentación `geom2` y la semilla 42, y está destinado a transcribir líneas de escritura manuscrita en hebreo (`he`).

Con 87.279.756 parámetros totales (unos 87,3 millones) y un tamaño de repositorio de 0,3 GB, se sitúa en la gama de modelos ligeros de visión-lenguaje para OCR/HTR, aptos para despliegue en una única GPU consumer. El autor reporta, sobre el conjunto de test HHD Option-B y con decodificación greedy sin modelo de lenguaje, un CER de 0,0747 y un WER de 0,3316.

Su relevancia es acotada pero clara: se publica como evidencia reproducible de un experimento controlado de aumentación de datos, con licencia CC BY-NC-SA 4.0, lo que lo hace útil para investigación en HTR de hebreo y para comparar configuraciones de aumentación geométrica, no para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | trocrctc (encoder visual + cabeza CTC) |
| Parametros totales | 87.279.756 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | hebreo (`he`) |
| Licencia | cc-by-nc-sa-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura indicada en la model card es `trocrctc`, es decir, una variante de TrOCR que sustituye la decodificación autoregresiva por una cabeza de *Connectionist Temporal Classification* (CTC). Este diseño permite decodificar secuencias de caracteres de forma no autoregresiva (greedy decoding en la evaluación reportada), lo que reduce la latencia de inferencia frente a un decoder Transformer completo. El modelo tiene 87,3 millones de parámetros, coherente con un encoder visual de tamaño moderado más una cabeza CTC.

El entrenamiento se realizó sobre el split de entrenamiento de `cyttic/hhd-optionb-split`, excluyendo los escritores que forman el conjunto de desarrollo (dev writers), con la augmentación `geom2` y la semilla 42. No se detalla en la información disponible el número de tokens, la composición del dataset, ni si hubo etapas de RLHF o DPO (en un modelo CTC de transcripción, cabe esperar que no). El resultado reportado es CER 0,0747 y WER 0,3316 sobre el test HHD Option-B. Los detalles completos se remiten a `results.json`, no incluido en la información proporcionada.

## Capacidades

- Reconocimiento de texto manuscrito (HTR) en hebreo a nivel de línea.
- Decodificación CTC greedy, sin modelo de lenguaje externo en la configuración evaluada.
- Salida de secuencias de caracteres (transcripción) a partir de imágenes de texto manuscrito.
- No se documentan capacidades de generación libre, razonamiento, código, matemáticas, visión general ni audio.
- No se documenta soporte de tool calling, function calling ni uso como agente.
- Multilingüismo limitado al hebreo (`he`) según los metadatos.

## Casos de uso

- Digitalización de archivos históricos en hebreo: transcripción automática de líneas manuscritas para proyectos de preservación documental, aprovechando el modelo específico en ese alfabeto e idioma.
- Investigación en HTR: servir como punto de comparación reproducible (augmentación `geom2`, semilla 42) frente a otras configuraciones del estudio *htr-metrics-transfer*.
- Experimentos de aumentación de datos: base para analizar cómo la augmentación geométrica afecta al CER y al WER en modelos CTC.
- Evaluación académica: referencia para medir el impacto de excluir escritores de dev del conjunto de entrenamiento (evaluación por escritor no visto).
- Prototipado de pipelines de OCR manuscrito: integrable como componente de transcripción en flujos de procesamiento de documentos con licencia no comercial.
- Generación de transcripciones preliminares revisables por humanos: con CER de 0,0747, la salida puede usarse como borrador que un revisor corrige en lugar de transcribir desde cero.

## Benchmarks y rendimiento

Datos reportados por el autor en la model card (test HHD Option-B, greedy decoding, sin LM):

| Metrica | Valor |
|---|---|
| CER | 0,0747 |
| WER | 0,3316 |

No se han publicado resultados de benchmarks adicionales (por ejemplo, comparativas con MMLU, HumanEval o GSM8K, que no aplican a esta tarea) en la información disponible.

## Requisitos de hardware

- VRAM estimada: con 87,3 millones de parámetros, en fp32 serían unos 0,35 GB solo de pesos; en fp16/bf16 unos 0,17 GB, más memoria de activaciones y del encoder visual. No se dispone de mediciones exactas en la información proporcionada.
- GPU recomendadas: cualquier GPU consumer reciente (RTX 3060, RTX 4070, RTX 4090) es sobrada; también cabe en A100 o H100 si se usa en lotes grandes.
- Cabe en GPU consumer: sí, con margen amplio, incluso en tarjetas de 8 GB.
- Opciones de despliegue: pesos en safetensors; despliegue habitual con Transformers y PyTorch. Opciones concretas como vLLM, llama.cpp, Ollama o TGI no están documentadas en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han encontrado modelos comparables documentados en la información proporcionada. Como referencia categórica, se trata de un TrOCR-CT y de ~87M, pero no hay cifras de otros modelos en el material disponible para elaborar una comparativa cuantitativa.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cyttic/hmt-trocrctc-geom2-s42 | 87.279.756 | no disponible | CER 0,0747 / WER 0,3316 (HHD Option-B) | cc-by-nc-sa-4.0 | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia CC BY-NC-SA 4.0: no permite uso comercial y exige compartir bajo la misma licencia las obras derivadas.
- Idiomas: entrenado y etiquetado únicamente para hebreo; no se garantiza funcionamiento en otros idiomas.
- Evaluación de una sola configuración (una semilla, una augmentación) con 0 descargas y 0 likes; no hay evidencia de validación externa.
- El WER (0,3316) es notablemente alto frente al CER (0,0747), lo que indica errores frecuentes a nivel de palabra completa pese a que el número de caracteres erróneos sea bajo.
- Decodificación evaluada sin modelo de lenguaje: los resultados pueden variar si se añade un LM en producción.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: en HTR la salida está acotada al conjunto de caracteres del vocabulario CTC, pero no se documentan análisis de errores ni modos de fallo.
- No se proporcionan datos sobre composición del dataset, longitud de las líneas de entrada ni resolución de imagen recomendada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/hmt-trocrctc-geom2-s42
- Dataset de entrenamiento referenciado: `cyttic/hhd-optionb-split` (no se ha encontrado URL directa en la información proporcionada)
- `results.json` del estudio: referenciado en la model card, no incluido en la información proporcionada
- Paper, blog, repositorio o demo adicionales: no disponibles
