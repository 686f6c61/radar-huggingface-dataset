# ggufvault/Gemma-4-12B-StyleTune-GGUF

## Resumen
Gemma-4-12B-StyleTune-GGUF es una cuantización en formato GGUF (Q8_0) de la versión ajustada por estilo Gryphe/Gemma-4-12B-StyleTune, que a su vez deriva de google/gemma-4-12B-it. La publica ggufvault con el objetivo de facilitar el despliegue local en llama.cpp, Ollama, LM Studio y otros entornos compatibles con GGUF. Conviene distinguir que no es un modelo nuevo: es un artefacto de cuantización pensado para inferencia local.

La arquitectura declarada es Gemma4UnifiedForConditionalGeneration (gemma4_unified), con 12.913.983.536 parámetros según los metadatos del Hub (la model card indica 12,97B). La model card lo marca como multimodal, pipeline image-text-to-text, incluyendo archivos mmproj para la torre de visión, y lo asocia con capacidades de conversación, tool calling, razonamiento matemático y documentos visuales. El modelo original incluye chat template de estilo Gemma 4 y valores por defecto de generación (temperature 1.0, top_p 0.95, top_k 64).

Es relevante para desarrolladores que ya trabajan con el ecosistema Gemma 4 y buscan un peso cuantizado listo para ejecutar localmente sin depender de fórmulas propietarias. La licencia Apache 2.0, heredada del modelo base según los metadatos, facilita su uso comercial, aunque conviene revisar los términos reales de Google para Gemma por separado.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Gemma4UnifiedForConditionalGeneration (gemma4_unified) |
| Parametros totales | 12.913.983.536 (12,97 B) |
| Parametros activos | No disponible (la informacion no indica que sea MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q8_0 (Static K-Quants; llama.cpp + mmproj) |
| Idiomas soportados | Ingles (en) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizado); safetensors en el modelo base |

## Arquitectura y entrenamiento
El artefacto es una cuantización GGUF producida con llama.cpp a partir de Gryphe/Gemma-4-12B-StyleTune, un fine-tuning de estilo de google/gemma-4-12B-it. El pipeline es image-text-to-text y la model card incluye archivos mmproj, lo que permite procesar imagen y texto. La model card cita una plantilla de chat embebida con formato Gemma 4 Turn Format y tokens de parada `<turn|>` y `<eos>`.

El proceso de cuantización usa como corpus de calibración una mezcla declarada como bartowski_v6 / GGUFVault v6 Hybrid (chat, tool calling, código y cadena de pensamiento), compuesta por Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca. Se mencionan los parámetros `--chunks 40` y `--chunk 512`, aproximadamente 20.480 tokens de calibración, usando imatrix. No se han detallado en la información disponible los datos de preentrenamiento, el número de tokens, ni si el ajuste de estilo empleó DPO o RLHF. Las métricas del modelo base se copian de google/gemma-4-12B-it y se presentan como referencia previa a la cuantización, no como resultados medidos sobre este GGUF.

## Capacidades
- Generación de texto conversacional y seguimiento de instrucciones.
- Razonamiento, matemáticas y cadena de pensamiento (la model card cita datos de AIME 2026 y LiveCodeBench para el modelo base).
- Generación de código y soporte declarado de tool calling o function calling en la plantilla de chat embebida.
- Procesamiento multimodal de imagen y texto mediante mmproj, incluyendo documentos, vision matemática y preguntas de imagen.
- Escritura creativa y roleplay, por el ajuste de estilo (style-tune) del modelo base.
- Idiomas: la tarjeta declara únicamente inglés, aunque la model card del modelo fuente muestra MMMLU multilingüe; no se garantiza cobertura multilingüe en este artefacto.
- Capacidad de audio mencionada en la tabla del modelo base (CoVoST, FLEURS), pero el pipeline de este GGUF es image-text-to-text y no se confirma soporte de audio en la cuantización.
- Compatibilidad con entornos de inferencia local llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

## Casos de uso
- Asistente conversacional local: integración en Ollama o llama.cpp para conversaciones multi-turno con plantilla Gemma 4 embebida, útil en entornos sin conexión donde no se puede enviar contenido a la nube.
- Generación de código en local: el modelo base obtiene 72,0% en LiveCodeBench v6 y 1659 ELO en Codeforces, por lo que puede emplearse en asistentes de programación con tool calling dentro de editores y pipelines de desarrollo.
- Análisis de documentos con imágenes: usando el archivo mmproj, puede procesar capturas, formularios o diagramas técnicos para extraer texto y responder preguntas, según los resultados del modelo base en OmniDocBench y MMMU Pro.
- Escritura creativa y roleplay controlado: el ajuste StyleTune está orientado a tono narrativo y estilo, adecuado para prototipos de chat con personalidad definida.
- Extracción estructurada y agentes de varios pasos: la plantilla de chat incluye formato de herramientas; puede integrarse en agentes locales que llamen a APIs y ejecuten operaciones secuenciales, con resultados del modelo base de 69,0% en Tau2.
- Evaluación académica de cuantización: sirve para medir la degradación de calidad que introduce Q8_0 frente al modelo en safetensors en tareas de chat, código y visión.
- Desarrollo de prototipos sin GPU dedicada: al ser un GGUF Q8_0 de 12,97B, puede ejecutarse en estaciones de trabajo o portátiles con GPU consumer de gama alta y RAM suficiente.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks propios para esta cuantización GGUF. La model card reproduce las cifras del modelo base google/gemma-4-12B-it antes de cuantizar, sin evaluar la pérdida de precisión.

| Benchmark | Gemma 4 31B | Gemma 4 26B A4B | Gemma 4 12B Unified | Gemma 4 E4B | Gemma 4 E2B | Gemma 3 27B (no think) |
|---|---|---|---|---|---|---|
| MMLU Pro | 85,2% | 82,6% | 77,2% | 69,4% | 60,0% | 67,6% |
| AIME 2026 no tools | 89,2% | 88,3% | 77,5% | 42,5% | 37,5% | 20,8% |
| LiveCodeBench v6 | 80,0% | 77,1% | 72,0% | 52,0% | 44,0% | 29,1% |
| Codeforces ELO | 2150 | 1718 | 1659 | 940 | 633 | 110 |
| GPQA Diamond | 84,3% | 82,3% | 78,8% | 58,6% | 43,4% | 42,4% |
| Tau2 (media de 3) | 76,9% | 68,2% | 69,0% | 42,2% | 24,5% | 16,2% |
| HLE no tools | 19,5% | 8,7% | 5,2% | - | - | - |
| HLE with search | 26,5% | 17,2% | - | - | - | - |
| BigBench Extra Hard | 74,4% | 64,8% | 53,0% | 33,1% | 21,9% | 19,3% |
| MMMLU | 88,4% | 86,3% | 83,4% | 76,6% | 67,4% | 70,7% |
| MMMU Pro | 76,9% | 73,8% | 69,1% | 52,6% | 44,2% | 49,7% |
| OmniDocBench 1.5 (distancia de edición, menor es mejor) | 0,131 | 0,149 | 0,164 | 0,181 | 0,290 | 0,365 |
| MATH-Vision | 85,6% | 82,4% | 79,7% | 59,5% | 52,4% | 46,0% |
| MedXPertQA MM | 61,3% | 58,1% | 48,7% | 28,7% | 23,5% | - |
| CoVoST | - | - | 38,5* | 35,54 | 33,47 | - |
| FLEURS (menor es mejor) | - | - | 0,069* | 0,08 | 0,09 | - |
| MRCR v2 8 needle 128k (media) | 66,4% | 44,1% | 43,4% | 25,4% | 19,1% | 13,5% |

Los asteriscos de CoVoST y FLEURS aparecen en la tabla original sin explicación en la información proporcionada.

## Requisitos de hardware
- VRAM estimada: con cuantización Q8_0 y 12,97B parámetros, el peso ocupa aproximadamente 13 GB, más la torre de visión mmproj y la caché KV; se recomienda al menos 16 GB de VRAM si se usa GPU exclusivamente.
- GPU recomendadas: NVIDIA A100 40 GB, H100, L40S o RTX 6000 Ada para despliegue de producción. En gama consumer, RTX 4090 (24 GB) permite inferencia cómoda con Q8_0 y contexto moderado; RTX 4080 (16 GB) puede ir justa con contexto largo y visión.
- Ejecución parcial en CPU: al ser GGUF, se puede descargar capas a RAM del sistema; el tamaño del repositorio es de 13,7 GB, por lo que se recomienda al menos 16 GB de RAM libre además de GPU si se busca latencia aceptable.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI aparecen citados en la tarjeta. No se menciona soporte de vLLM ni TGI en la información disponible.
- Latencia y throughput: no disponibles. Al tratarse de un único archivo Q8_0 de 12,97B, se espera una velocidad moderada en GPU consumer y bastante más lenta en CPU pura, pero no se proporcionan cifras medidas.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Gemma-4-12B-StyleTune-GGUF (este) | 12,97B | No disponible | apache-2.0 | GGUF Q8_0, llama.cpp/Ollama/LM Studio |
| google/gemma-4-12B-it | 12,97B (arquitectura Unified) | No disponible | No disponible | Peso base oficial, safetensors |
| Gryphe/Gemma-4-12B-StyleTune | 12,97B | No disponible | apache-2.0 | Modelo base sin cuantizar |
| Gemma 4 26B A4B | 26B, activos 4B | No disponible | No disponible | Referencia de mayor tamaño con menos activos |
| Gemma 4 E4B | 4B | No disponible | No disponible | Modelo compacto multimodal |

En benchmarks del modelo base, Gemma 4 12B Unified se sitúa por debajo de Gemma 4 26B A4B y Gemma 4 31B, y muy por encima de las variantes E4B/E2B en razonamiento, código y visión. No hay datos comparativos específicos de la cuantización GGUF frente al peso original.

## Limitaciones y advertencias
- Es una cuantización, no un modelo nuevo: los resultados dependen del modelo base y de la calidad de la calibración; no hay evaluación publicada de la pérdida frente a safetensors.
- Idiomas: la tarjeta declara solo inglés; el uso en castellano u otros idiomas puede degradar la calidad aunque el modelo fuente puntúe en MMMLU.
- La licencia declarada es Apache 2.0, pero se deriva de google/gemma-4-12B-it; conviene verificar las condiciones originales de Gemma antes de uso comercial en producción.
- La información no detalla la longitud de contexto del checkpoint; no se debe asumir 128k en producción sin pruebas.
- Riesgo de alucinación inherente a modelos de 12,97B, especialmente en tareas de código, matemáticas y respuestas médicas o legales.
- El modelo está ajustado a estilo y roleplay, lo que puede favorecer respuestas creativas o poco literales frente a tono neutro.
- El soporte de audio presente en el modelo base no está confirmado en este GGUF, cuyo pipeline es image-text-to-text.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso comunitario ni problemas reportados.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/ggufvault/Gemma-4-12B-StyleTune-GGUF
- Modelo base: https://huggingface.co/Gryphe/Gemma-4-12B-StyleTune
- Modelo fuente: https://huggingface.co/google/gemma-4-12B-it
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Datos de calibración citados: bartowski, teknium/OpenHermes-2.5, openai/gsm8k, iamtarun/python_code_instructions_18k_alpaca
