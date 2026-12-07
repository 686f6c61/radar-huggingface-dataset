# danyalmalik/Cohere-Transcribe-2-Nano-ONNX-WebGPU

## Resumen

Cohere-Transcribe-2-Nano-ONNX-WebGPU es una exportación a ONNX del modelo de reconocimiento automático del habla Cohere Transcribe 2 Nano de CohereLabs, preparada por el desarrollador independiente danyalmalik para su ejecución en navegador mediante el backend WebGPU de ONNX Runtime Web. El modelo original combina un encoder FastConformer con un decoder Transformer y transcribe audio de 16 kHz a texto en 14 idiomas, con modo literal (verbatim) o limpio (clean) y detección automática de idioma opcional.

La relevancia de esta ficha no está en el modelo base, sino en el artefacto de despliegue: el autor ha dividido la red en dos grafos ONNX (encoder y paso de decoder con caché de clave-valor), ha cuantizado sin calibración (8 bits en encoder, 4 bits en decoder) y ha empaquetado el tokenizador y la configuración del modelo original. El resultado es un paquete de 0,5 GB que corre en un navegador con WebGPU, algo poco habitual en ASR de calidad producción.

Las cifras de degradación publicadas por el autor son modestas: en 28 clips FLEURS de 14 idiomas el CER pasa de 7,08 % (transformers, float32) a 7,16 % (ONNX cuantizado), y en 73 clips de validación de LibriSpeech el WER pasa de 2,7 % a 2,8 %. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Encoder FastConformer + decoder Transformer (seq2seq ASR) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | ventanas de audio de hasta 35 s; decoder limitado a 512 posiciones |
| Tipos de cuantización | ONNX: encoder lineales y convoluciones a 8 bits; decoder lineales y embedding de tokens a 4 bits; cuantización simétrica por bloques de 32 sin calibración |
| Idiomas soportados | 14 idiomas (lista no detallada en la información disponible); idioma dado o detectado con el token de detección |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`encoder.onnx`, `decoder.onnx`) + tokenizer.json, config.json, generation_config.json, processor_config.json, chat_template.jinja, cohere.json |
| Tamaño del repo | 0,5 GB |
| Entrada de audio | 16 kHz, log-mel estilo NeMo, 128 bandas, normalización por banda |
| Vocabulario | 16 384 tokens |

## Arquitectura y entrenamiento

El modelo base es un sistema ASR encoder-decoder: un encoder FastConformer procesa las características log-mel (128 bandas, normalizadas por banda, frames válidos, máximo 35 s) y un decoder Transformer autorregresivo genera tokens con atención cruzada sobre la salida del encoder. La exportación separa el encoder, que además calcula por ventana las claves y valores de atención cruzada de todas las capas del decoder (tras su RMSNorm), y un paso de decoder con caché de clave-valor propia y posiciones rotatorias que arrancan en la longitud del prefijo.

La decodificación es greedy, equivalente a `generate` de transformers: el prompt `▁<|startofcontext|><|startoftranscript|><|pnc|>`, seguido de `<|verbatim|>` o `<|clean|>`, y después el token de idioma (uno de los 14) o `<|unklang|>` para detección automática, todo en una pasada; a partir de ahí un token por paso hasta `<|endoftext|>`, con un máximo de 512 posiciones. El audio más largo se corta en ventanas de hasta 35 s en puntos de silencio y los textos se concatenan. No se exportaron las cabeceras de timestamps por palabra.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base usó RLHF o DPO; la model card de esta exportación no los detalla. La cuantización se hizo sin calibración (redondeo al más cercano, simétrica, bloques de 32), lo que explica la mínima degradación observada en las pruebas del autor.

## Capacidades

- Reconocimiento automático del habla en 14 idiomas, con el idioma indicado explícitamente o detectado por el propio modelo mediante el token de detección.
- Dos modos de transcripción: literal (verbatim, incluye muletillas y repeticiones) y limpio (clean, texto normalizado).
- Puntuación y capitalización controladas por el token `<|pnc|>` del prompt.
- Procesamiento de audio de hasta 35 s por ventana, con concatenación automática de ventanas en puntos de silencio para audio más largo.
- Inferencia en navegador con ONNX Runtime Web y backend WebGPU, sin servidor.
- Ejecución también en CPU mediante ONNX Runtime (el autor reporta resultados idénticos en Chrome con WebGPU y en CPU).
- No soporta tool calling, function calling ni razonamiento multi-paso: es un modelo ASR puro.
- No incluye timestamps por palabra (cabeceras no exportadas).
- No soporta visión, audio de entrada más allá de la transcripción ni salida de audio.

## Casos de uso

- Transcripción en el navegador sin subir audio a un servidor: aplicaciones de dictado, notas de voz o subtitulado en tiempo casi real donde la privacidad del audio es requisito; el paquete ONNX de 0,5 GB se carga una vez y se ejecuta con WebGPU.
- Subtitulado de vídeo en herramientas web: ventanas de hasta 35 s con corte en silencios permiten segmentar pistas de audio y generar subtítulos en 14 idiomas sin backend.
- Actas y resúmenes de reuniones en local: el modo clean produce texto punteado y capitalizado listo para alimentar un pipeline de resumen; el modo verbatim sirve para transcripción legal o de investigación.
- Accesibilidad en aplicaciones web: dictado por voz en formularios y editores, con detección automática de idioma para usuarios multilingües.
- Procesamiento por lotes en el cliente: transcripción de archivos de audio en una herramienta de escritorio basada en web (Electron, Tauri) usando ONNX Runtime sin GPU dedicada, ya que el autor reporta resultados equivalentes en CPU.
- Evaluación y prototipado de ASR: al ser un artefacto ONNX con tokenizador y configuración incluidos, sirve para comparar decodificación greedy frente a transformers con los mismos prompts y verificar la paridad de salidas en float32 (el autor reporta coincidencia exacta en los 28 clips FLEURS de prueba).
- Investigación en eficiencia de despliegue: la separación encoder/decoder con claves y valores de atención cruzada precalculadas es un patrón reutilizable para otros seq2seq en navegador.

## Benchmarks y rendimiento

Datos publicados por el autor de la exportación (no son benchmarks oficiales del modelo base):

| Conjunto | Métrica | Modelo original (transformers, float32) | Esta exportación (ONNX cuantizado) |
|---|---|---|---|
| 28 clips FLEURS, 14 idiomas, idioma dado y detectado | CER | 7,08 % | 7,16 % |
| 73 clips de validación LibriSpeech, greedy, normalizador inglés de Whisper | WER | 2,7 % | 2,8 % |

El autor indica además que en float32 las transcripciones coincidieron exactamente con las de transformers en los 28 clips FLEURS, y que los resultados en CPU y en Chrome con WebGPU son idénticos. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) porque no aplican a un modelo ASR, ni cifras de latencia o throughput.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repo pesa 0,5 GB y la inferencia usa ventanas de 35 s, por lo que el consumo es moderado, pero no se publican cifras.
- GPU recomendadas: cualquier GPU con soporte WebGPU en navegador (Chrome y derivados); el autor confirma funcionamiento en Chrome con WebGPU.
- CPU: funciona con ONNX Runtime en CPU con resultados equivalentes a WebGPU según el autor.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU integrada o dedicada con WebGPU, dado el tamaño del paquete; no se especifican modelos concretos.
- Opciones de despliegue: ONNX Runtime Web con backend WebGPU (navegador) y ONNX Runtime en CPU; el runtime de referencia es qi-runtime y la aplicación Quick Inference del mismo autor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idiomas | Formato | Licencia | Ejecución en navegador |
|---|---|---|---|---|---|
| Cohere-Transcribe-2-Nano-ONNX-WebGPU (esta ficha) | FastConformer + Transformer, ONNX cuantizado | 14 | ONNX | Apache 2.0 | Sí, WebGPU |
| CohereLabs/cohere-transcribe-2.0-nano | FastConformer + Transformer | 14 | PyTorch (transformers) | Apache 2.0 | No |
| Whisper (variantes pequeñas) | Transformer encoder-decoder | ~99 | PyTorch, GGUF, ONNX | MIT | Posible con exportaciones de terceros |
| Otros ASR ONNX para navegador | variable | variable | ONNX | variable | Sí |

No se dispone de datos de benchmarks comparativos entre estos modelos en la información proporcionada; la comparación se limita a arquitectura, licencia y formato de despliegue.

## Limitaciones y advertencias

- Es una exportación de terceros, no oficial de Cohere; los archivos son modificados y las salidas son cercanas pero no idénticas al modelo original.
- La cuantización se hizo sin calibración, lo que puede degradar más el rendimiento en dominios alejados de FLEURS y LibriSpeech (audio con ruido, acentos, jerga técnica).
- Ventana máxima de 35 s por segmento; el audio más largo depende de la segmentación en silencios, que puede fallar en audio continuo sin pausas.
- Límite de 512 posiciones en el decoder, lo que acota la longitud de transcripción por ventana.
- No incluye timestamps por palabra, lo que impide alineación fina para subtitulado palabra a palabra.
- No se detalla la lista de los 14 idiomas en la información disponible; conviene verificar cobertura antes de usarlo en producción multilingüe.
- Riesgo de alucinación inherente a los modelos ASR seq2seq en audio ambiguo o silencioso; no se documentan mitigaciones específicas.
- Sesgos: no se documentan sesgos conocidos en la información disponible.
- Licencia Apache 2.0 permite uso comercial, pero al ser un artefacto derivado conviene conservar el aviso de licencia y atribuir tanto al autor de la exportación como a CohereLabs.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción ni mantenimiento continuado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/danyalmalik/Cohere-Transcribe-2-Nano-ONNX-WebGPU
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Runtime de referencia (qi-runtime): https://github.com/mdanyalmalik/qi-runtime
- Aplicación Quick Inference: https://github.com/mdanyalmalik/quick-inf
