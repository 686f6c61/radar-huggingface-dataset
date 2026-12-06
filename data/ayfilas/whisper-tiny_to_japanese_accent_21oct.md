# ayfilaS/whisper-tiny_to_japanese_accent_21oct

## Resumen

Whisper tiny Japanese es un ajuste fino (fine-tuning) del modelo de reconocimiento automático del habla openai/whisper-tiny, publicado por el usuario ayfilaS en Hugging Face. El modelo parte de la arquitectura encoder-decoder transformer de Whisper en su variante más pequeña, con 37,7 millones de parámetros, y se ha reentrenado sobre el dataset Japanese_english con el objetivo declarado de mejorar el reconocimiento de habla inglesa con acento japonés. Es, por tanto, un modelo de nicho orientado a un caso muy concreto de ASR (automatic speech recognition) y no un modelo de propósito general.

La relevancia de este tipo de ajustes radica en que los modelos ASR multilingües grandes suelen degradarse ante acentos no nativos; un fine-tuning pequeño y ligero (0,3 GB de repositorio) puede adaptar el sistema a una variedad concreta sin necesidad de infraestructura pesada. El modelo se distribuye con licencia Apache 2.0, lo que facilita su uso comercial, y es compatible con la librería transformers y con endpoints de Hugging Face.

No obstante, la información publicada es escasa: la model card está generada automáticamente y contiene secciones sin completar ("More information needed"). El autor declara un WER de 20,67 sobre el split de test del dataset Japanese_english, un valor que debe interpretarse con cautela porque no está verificado y el conjunto de evaluación es reducido y específico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper tiny) |
| Parametros totales | 37.760.640 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (Whisper procesa ventanas de audio de 30 s) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; admite cuantización estándar de transformers, no documentada por el autor) |
| Idiomas soportados | en (inglés, según la model card) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de openai/whisper-tiny: un transformer encoder-decoder con atención estándar, diseñado para transcribir audio en ventanas de 30 segundos y entrenado originalmente por OpenAI sobre datos de habla multilingüe. En esta variante se ha realizado un fine-tuning supervisado sobre el dataset Japanese_english, presumiblemente compuesto por audio en inglés hablado con acento japonés, aunque la model card no detalla su composición, tamaño ni procedencia.

Los hiperparámetros de entrenamiento sí están documentados: learning rate de 1e-05, batch de entrenamiento de 2, batch de evaluación de 1, semilla 42, optimizador AdamW fused con betas (0,9; 0,999), scheduler lineal con 500 pasos de warmup y 2000 pasos totales (aproximadamente 2,49 épocas). No se menciona uso de RLHF, DPO ni ninguna innovación técnica adicional; se trata de un ajuste fino convencional con el Trainer de transformers (versión 5.21.0.dev0) sobre PyTorch 2.11.0.

## Capacidades

- Transcripción de voz a texto (ASR) en inglés, con especialización en habla con acento japonés.
- Reconocimiento de audio de hasta 30 segundos por ventana, según el diseño estándar de Whisper.
- Salida de transcripciones en texto plano; no se documenta salida con marcas de tiempo ni diarización.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidad multilingüe limitada: la model card declara únicamente inglés, aunque el modelo base es multilingüe y podría conservar cierta capacidad residual no evaluada.
- No dispone de modo thinking, visión ni audio generativo.

## Casos de uso

- Transcripción de reuniones o clases impartidas en inglés por hablantes japoneses: el ajuste fino está pensado para reducir errores en este perfil de habla concreto, donde los modelos genéricos suelen fallar por el acento.
- Subtitulado de contenido audiovisual para audiencias japonesas que consumen material en inglés: permite generar subtítulos con mayor fidelidad en la variedad acentuada.
- Atención al cliente en centros de soporte con agentes no nativos: transcripción de llamadas grabadas para su análisis posterior o generación de actas.
- Investigación lingüística sobre acentos: evaluación comparativa de sistemas ASR sobre corpus de inglés con acento japonés, usando este modelo como referencia ajustada.
- Prototipado rápido en entornos con recursos limitados: al pesar 0,3 GB y tener 37,7 M de parámetros, puede desplegarse en CPU o GPU de gama baja para pruebas de concepto.
- Preprocesado de datasets de audio: transcripción masiva de grabaciones para construir corpus etiquetados o para búsqueda por contenido en archivos de audio.
- Integración en aplicaciones móviles o embebidas: el reducido tamaño permite inferencia local sin conexión, siempre que la precisión requerida sea moderada.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados):

| Dataset | Métrica | Valor |
|---|---|---|
| Japanese English (split test) | WER | 20,67 % |
| Japanese English (split test) | Loss | 0,4241 |

Evolución durante el entrenamiento:

| Época | Paso | Validation loss | WER | WER basic | WER raw |
|---|---|---|---|---|---|
| 1,2438 | 1000 | 0,4419 | 21,31 % | 21,22 % | 22,02 % |
| 2,4876 | 2000 | 0,4241 | 20,67 % | 20,44 % | 21,04 % |

No se han publicado resultados comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precisión completa (37,7 M de parámetros); en la práctica, menos de 500 MB con cuantización de 8 bits.
- GPU recomendadas: cualquier GPU moderna sirve; el modelo cabe holgadamente en RTX 3060, RTX 4090, A100 o H100, aunque estas últimas están sobredimensionadas para este tamaño.
- Cabe en GPU de consumo: sí, en cualquier GPU con al menos 2 GB de VRAM, e incluso en CPU para uso no intensivo.
- Opciones de despliegue: transformers (pipeline de automatic-speech-recognition), endpoints de Hugging Face (etiqueta endpoints_compatible), y potencialmente llama.cpp u Ollama no aplican al ser un modelo de audio; sí es compatible con servidores de inferencia basados en transformers como TGI en su variante de audio, aunque no está documentado por el autor.
- Latencia y throughput: no disponibles; por el tamaño del modelo se espera una latencia muy baja, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | WER (Japanese English) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| whisper-tiny_to_japanese_accent_21oct | 37,7 M | 30 s de audio | 20,67 % (no verificado) | Apache 2.0 | Hugging Face |
| openai/whisper-tiny | 39 M | 30 s de audio | no disponible en esta ficha | Apache 2.0 | Hugging Face |
| openai/whisper-base | 74 M | 30 s de audio | no disponible en esta ficha | Apache 2.0 | Hugging Face |
| openai/whisper-small | 244 M | 30 s de audio | no disponible en esta ficha | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada, por lo que la comparación cuantitativa de rendimiento no es posible.

## Limitaciones y advertencias

- El WER de 20,67 % es elevado para estándares de producción; implica que aproximadamente una de cada cinco palabras se transcribe incorrectamente en el conjunto evaluado.
- El resultado no está verificado (verified: false) y el dataset de evaluación es específico y de tamaño no documentado; no es representativo de un uso general.
- La model card está generada automáticamente y contiene secciones vacías: no hay información sobre composición del dataset, sesgos ni limitaciones declaradas por el autor.
- El modelo solo declara inglés; no se garantiza un comportamiento correcto en otros idiomas pese a heredar el multilingüismo de Whisper tiny.
- Riesgo de alucinación en pasajes de audio con ruido, silencios o habla solapada, comportamiento típico de los modelos Whisper.
- No se documentan sesgos demográficos ni acústicos; al ser un ajuste sobre un corpus concreto, puede sobreajustarse a las características de ese corpus y degradarse en otras variedades de acento.
- Licencia Apache 2.0 permite uso comercial, pero al derivar de openai/whisper-tiny conviene revisar las condiciones del modelo base.
- No apto para aplicaciones críticas (médicas, legales, transcripción oficial) sin una validación adicional sobre datos propios.

## Enlaces

- Hugging Face: https://huggingface.co/ayfilaS/whisper-tiny_to_japanese_accent_21oct
- Modelo base: https://huggingface.co/openai/whisper-tiny
- Repositorio de Whisper (OpenAI): https://github.com/openai/whisper
- Paper de Whisper: https://arxiv.org/abs/2212.04356
