# danyalmalik/Whisper-Tiny-ONNX-WebGPU

## Resumen

Whisper-Tiny-ONNX-WebGPU es una exportación del modelo de reconocimiento automático del habla Whisper Tiny de OpenAI, convertido a grafos ONNX para su ejecución en navegador mediante el backend WebGPU de ONNX Runtime Web. Lo desarrolla el usuario danyalmalik como parte del proyecto Quick Inference, una herramienta de inferencia ligera orientada a cliente web. El modelo resuelve el problema de ejecutar ASR multilingüe sin depender de servidores ni de APIs externas, moviendo toda la inferencia al dispositivo del usuario.

La relevancia de esta ficha es acotada: no se trata de un modelo nuevo entrenado desde cero, sino de una reingeniería de inferencia sobre openai/whisper-tiny, que conserva la arquitectura transformer encoder-decoder original (unos 39 millones de parámetros) y una ventana de audio de 30 segundos por pasada. El interés técnico está en la separación del grafo en un encoder que precalcula las claves y valores de atención cruzada de todas las capas del decoder, y un decoder con caché de clave-valor, además de una cuantización sin calibración.

El modelo se publica bajo licencia Apache 2.0, con un tamaño de repositorio de 0,1 GB y sin descargas ni valoraciones registradas en el momento de redactar esta ficha. Su público objetivo son desarrolladores que necesitan transcripción en el navegador con latencia baja y sin coste de servidor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper Tiny), exportado a ONNX en dos grafos: encoder y decoder con caché KV |
| Parametros totales | Aproximadamente 39 millones (heredados de openai/whisper-tiny) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 30 segundos de audio por ventana (1500 posiciones en el encoder); decoder autoregresivo por token |
| Tipos de cuantizacion | Capas lineales en 8 bits; embedding de tokens en 4 bits; las dos convoluciones de entrada del encoder en 4 bits; cuantización simétrica por bloques de 32 sin calibración |
| Idiomas soportados | 99 idiomas (según la model card, heredado de Whisper) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (encoder.onnx, decoder.onnx) junto con tokenizer.json y ficheros de configuración |

## Arquitectura y entrenamiento

El modelo es una exportación de openai/whisper-tiny, un transformer encoder-decoder con atención multi-cabeza estándar. La modificación principal respecto al original es la división del grafo: el encoder procesa el log-mel de 30 segundos y calcula, además de sus activaciones, las claves y valores de atención cruzada de cada capa del decoder (`cross_key.{i}`, `cross_value.{i}` con forma `[1, heads, 1500, 64]`). El decoder opera paso a paso con caché de clave-valor propio (`past_key.{i}`, `past_value.{i}`) y devuelve los logits junto con las claves y valores actualizados. Esta separación evita recalcular la atención cruzada en cada token generado.

La cuantización se aplica sin calibración, con redondeo al más cercano, simétrica y en bloques de 32. Según la model card, en float32 las transcripciones coinciden exactamente con las de transformers, mientras que los ficheros cuantizados producen salidas cercanas pero no idénticas. No se documenta ningún entrenamiento adicional, ajuste fino ni RLHF: el modelo hereda los pesos y el conocimiento de Whisper Tiny. La decodificación es greedy, replicando el comportamiento de `generate` de transformers con los tokens especiales de inicio de transcripción, idioma, tarea y supresión de tokens definidos en `generation_config.json`.

## Capacidades

- Reconocimiento automático del habla (ASR) sobre audio de 16 kHz, con salida de texto.
- Soporte de 99 idiomas, con detección de idioma a partir de los logits del token de inicio de transcripción.
- Detección de ausencia de habla mediante la probabilidad asociada al token de no-speech.
- Transcripción sin marcas de tiempo (decodificación con el token `notimestamps`).
- Ejecución en navegador con ONNX Runtime Web y backend WebGPU, o en CPU con ONNX Runtime.
- Inferencia en cliente sin llamadas a servidor.
- No incluye tool calling, function calling, agentes, visión, audio generativo ni modo de razonamiento extendido.

## Casos de uso

- Transcripción en aplicaciones web sin backend: el modelo se ejecuta en el navegador del usuario mediante WebGPU, de modo que el audio no sale del dispositivo y se elimina el coste de servidores de inferencia.
- Subtitulado de reuniones o notas de voz en herramientas internas: con ventanas de 30 segundos y decodificación greedy, encaja en flujos de transcripción por segmentos donde la latencia importa más que la precisión máxima.
- Dictado por voz en editores y formularios web: la integración con ONNX Runtime Web permite capturar micrófono, trocear en ventanas de 30 segundos y transcribir localmente sin infraestructura adicional.
- Aplicaciones de accesibilidad offline: al no requerir red una vez cargados los grafos, sirve para subtitular contenido en entornos con conectividad limitada o requisitos de privacidad estrictos.
- Preprocesado de audio para pipelines de búsqueda o análisis: transcripciones rápidas de clips cortos que alimentan índices de texto o clasificadores posteriores.
- Prototipado y demos de ASR multilingüe: el tamaño reducido del repositorio (0,1 GB) y la licencia Apache 2.0 facilitan su inclusión en ejemplos y pruebas de concepto.
- Filtrado de audio sin habla: la probabilidad de no-speech permite descartar segmentos silenciosos antes de enviarlos a un modelo mayor.

## Benchmarks y rendimiento

La model card proporciona una única métrica de calidad, medida sobre 73 clips de validación de LibriSpeech con decodificación greedy y el normalizador de texto en inglés de Whisper:

| Modelo | Entorno | WER (LibriSpeech, 73 clips) |
|---|---|---|
| openai/whisper-tiny original (float32) | transformers | 11,8 % |
| Whisper-Tiny-ONNX-WebGPU (cuantizado) | ONNX Runtime, CPU y Chrome con WebGPU | 11,6 % |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ni datos de latencia o throughput.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; por el tamaño del modelo (unos 39 millones de parámetros y 0,1 GB de repositorio), la huella de memoria es muy reducida y compatible con GPUs integradas y navegadores de gama media.
- GPU recomendadas: cualquier GPU con soporte WebGPU en navegador (Chrome y derivados); en servidor no se especifican modelos concretos como A100 o H100.
- Cabe en GPU de consumo: sí, con margen amplio, dado el tamaño del modelo y la cuantización de 8 y 4 bits.
- Opciones de despliegue: ONNX Runtime Web con backend WebGPU, ONNX Runtime en CPU, y el runtime propio qi-runtime del proyecto Quick Inference.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Whisper-Tiny-ONNX-WebGPU | ~39 M | 30 s de audio | ONNX (encoder + decoder) | Apache 2.0 | Hugging Face |
| openai/whisper-tiny | ~39 M | 30 s de audio | PyTorch (safetensors/bin) | Apache 2.0 | Hugging Face |
| Whisper Small | ~244 M | 30 s de audio | PyTorch | Apache 2.0 | Hugging Face |
| Whisper Base | ~74 M | 30 s de audio | PyTorch | Apache 2.0 | Hugging Face |

La comparativa se limita a la familia Whisper porque no se dispone de datos de benchmarks de otras alternativas en la información proporcionada. Frente a whisper-tiny original, esta versión añade el formato ONNX con separación encoder/decoder y cuantización, a costa de salidas no idénticas. Frente a whisper-base y whisper-small, ofrece menor precisión esperada pero un coste de inferencia mucho menor, adecuado para ejecución en navegador.

## Limitaciones y advertencias

- Las salidas de los ficheros cuantizados son cercanas pero no idénticas a las del modelo original; la model card solo valida la equivalencia exacta en float32.
- La cuantización se realizó sin calibración, lo que puede degradar la precisión en dominios alejados de la distribución de calibración implícita (ruido, acentos, audio telefónico).
- Ventana de audio fija de 30 segundos por pasada; los audios más largos requieren troceado y gestión manual de fronteras.
- Decodificación únicamente greedy, sin beam search ni otras estrategias, lo que limita la precisión en audio difícil.
- El WER reportado (11,6 %) se mide sobre solo 73 clips de LibriSpeech en inglés; no hay evaluación publicada en otros idiomas ni en condiciones reales.
- Riesgo de alucinación de texto en segmentos con silencio, ruido o habla ininteligible, comportamiento heredado de Whisper.
- Sesgos heredados del modelo base de OpenAI, no documentados en esta exportación.
- El rendimiento depende del soporte WebGPU del navegador y del dispositivo; no se publican cifras de latencia.
- Licencia Apache 2.0, que permite uso comercial, pero el usuario debe conservar el aviso de licencia del modelo original.
- Repositorio sin descargas ni validación comunitaria en el momento de la consulta; conviene verificar la integridad de los grafos antes de usarlo en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/danyalmalik/Whisper-Tiny-ONNX-WebGPU
- Modelo base: https://huggingface.co/openai/whisper-tiny
- Repositorio del runtime: https://github.com/mdanyalmalik/qi-runtime
- Proyecto Quick Inference: https://github.com/mdanyalmalik/quick-inf
