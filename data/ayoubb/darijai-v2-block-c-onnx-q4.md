# ayoubb/darijai-v2-block-c-onnx-q4

## Resumen

DarijAI v2 block C es una adaptación del modelo de reconocimiento automático del habla CohereLabs/cohere-transcribe-2.0-nano (450 millones de parámetros, licencia Apache 2.0) especializada en dariya, el árabe dialectal marroquí. El autor, ayoubb, ha realizado un ajuste fino adicional sobre el modelo base en tres bloques sucesivos de audio marroquí (A, B y C), y publica aquí el bloque C en el paso 496, convertido a ONNX de 4 bits para su ejecución íntegra en el navegador mediante ONNX Runtime Web, con aceleración WebGPU cuando está disponible y WebAssembly como alternativa. El audio nunca abandona el dispositivo del usuario.

El modelo se distribuye como un conjunto de ficheros ONNX separados (encoder y decoder con caché de clave/valor), con pesos cuantizados a 4 bits y una variante del encoder con activaciones de 16 bits para GPUs WebGPU que exponen la extensión `shader-f16`. El repositorio ocupa 0,5 GB en total, aunque el conjunto de pesos principales ronda los 294 MB. Está pensado como sucesor candidato de ayoubb/cohere-transcribe-nano-darija-onnx-q4 y mantiene el mismo runtime y estructura de ficheros.

La relevancia de esta ficha radica en que cubre un caso poco habitual: un modelo ASR de tamano pequeno, cuantizado para el navegador y afinado para un dialecto con escasos recursos como el dariya. Las etiquetas del ajuste fino son verbatim, por lo que el modelo transcribe hesitaciones y repeticiones tal cual, y la aplicación debe aplicar un filtro posterior. Los resultados publicados muestran mejoras en los conjuntos de clips de Casablanca y en un programa de radio sobre videojuegos, con un ligero empeoramiento en episodios largos de radio y narración.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder para ASR (base Cohere Transcribe 2.0 Nano) |
| Parametros totales | 450 millones (modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4 bits (pesos del encoder y decoder); variante fp16 del encoder para WebGPU con `shader-f16` |
| Idiomas soportados | ary (dariya), ar, fr, en, es |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (encoder.onnx + encoder.onnx.data, encoder-fp16.onnx + encoder-fp16.onnx.data, decoder.onnx + decoder.onnx.data) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura del base Cohere Transcribe 2.0 Nano: un encoder de audio que transforma características log-mel (128 bandas, 16 kHz) en representaciones latentes y un decoder autorregresivo con caché de clave/valor para generar la transcripción. La conversión a ONNX separa ambos componentes en ficheros independientes, e incluye el banco de filtros mel (`mel_filters.bin`), el vocabulario del tokenizador (`browser_vocab.json`) y un manifiesto (`browser_meta.json`) con tamanos, hashes SHA-256, ajustes de características, prompts por idioma y guardas de decodificación.

El ajuste fino se realizó en tres bloques sucesivos (A, B, C) de audio marroquí; esta publicación corresponde al bloque C en el paso 496. Las etiquetas de entrenamiento son verbatim, de modo que el modelo reproduce hesitaciones como "euh" o "hmm", palabras repetidas y números escritos con letras. No se detalla en la información disponible el volumen de datos de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO. La cuantización a 4 bits se aplicó sobre los pesos del encoder y del decoder, y se ofrece además una variante del encoder con activaciones de 16 bits para aprovechar la aceleración WebGPU.

## Capacidades

- Transcripción de voz a texto en dariya (árabe marroquí) y, según la model card, también en árabe estándar, francés, inglés y español.
- Ejecución local en el navegador mediante ONNX Runtime Web, con WebGPU cuando está disponible y WebAssembly en caso contrario.
- Procesamiento de audio sin salida del dispositivo: el audio nunca se envía a un servidor.
- Salida verbatim: transcribe hesitaciones, repeticiones y números en palabras, lo que requiere un filtro posterior en la aplicación.
- Soporte de prompts por idioma definidos en el manifiesto `browser_meta.json`.
- No se menciona soporte de tool calling, function calling, agentes ni razonamiento multi-paso; no es un modelo de ese tipo.
- No se mencionan capacidades de visión, audio generativo ni modo de pensamiento.

## Casos de uso

- Transcripción de audio en el navegador sin servidor: el modelo se ejecuta en el cliente con ONNX Runtime Web, de modo que el audio del usuario no abandona su dispositivo, lo que resulta adecuado para aplicaciones de dictado o notas de voz con requisitos de privacidad.
- Subtitulado de contenido en dariya: dado que el modelo cubre ary y fr, puede emplearse para generar subtítulos de videos o pódcast marroquíes, aplicando el filtro de hesitaciones antes de mostrar el texto.
- Atención al cliente en dialecto marroquí: la transcripción de llamadas o mensajes de voz en dariya permite alimentar sistemas de análisis o de respuesta, con la ventaja de que el procesamiento puede hacerse localmente.
- Investigación lingüística sobre dariya: el modelo facilita la transcripción de corpus orales para estudios fonéticos o léxicos, aunque la tasa de error en audio difícil sigue siendo elevada.
- Herramientas de accesibilidad: dictado por voz en navegador para usuarios que hablan dariya, con la ventaja de que no requiere instalar software ni enviar audio a la nube.
- Prototipado de ASR multilingüe en el navegador: al soportar ary, ar, fr, en y es, sirve para experimentar con interfaces de voz multilingües en aplicaciones web, siempre que se acepte el coste de error en audio ruidoso.
- Análisis de emisiones de radio: la model card reporta resultados sobre episodios completos de radio, por lo que puede usarse para transcribir programas y extraer texto para búsqueda o archivo, con revisión humana posterior.

## Benchmarks y rendimiento

La model card publica la tasa de error de palabra (WER, menor es mejor) de las builds de 4 bits, comparando el modelo publicado con esta versión filtrada:

| Prueba | Modelo publicado | Este modelo, filtrado |
|---|---|---|
| Episodio de radio 1 (15,8 min) | 16,3 | 17,0 |
| Episodio de radio 2 (20,7 min) | 32,6 | 34,1 |
| Radio, programa de videojuegos (2,8 min) | 30,5 | 27,7 |
| Radio, narración (5,6 min) | 42,9 | 44,5 |
| Clips de test de Casablanca (dariya, 400 clips) | 56,3 | 52,8 |
| Clips de test MF (300 clips) | 38,3 | 38,2 |

El modelo mejora en los clips de Casablanca y en el programa de videojuegos, y empeora ligeramente en los episodios largos de radio y en la narración, donde un jingle cantado se transcribe erróneamente. La model card indica que pierde menos palabras en conversaciones cruzadas rápidas. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el conjunto de pesos principales ronda los 294 MB (encoder de 4 bits de 237 MB y decoder de 4 bits de 55 MB), y la variante fp16 del encoder ocupa 213 MB.
- GPU recomendadas: no se especifican modelos concretos; el modelo está pensado para ejecutarse en el navegador con WebGPU, por lo que depende de la GPU del cliente y del soporte de WebGPU en el navegador.
- Cabe en GPU de consumo: sí, por el tamano reducido de los pesos; la variante fp16 requiere que la GPU exponga `shader-f16` en WebGPU.
- Opciones de despliegue: ONNX Runtime Web (WebGPU o WebAssembly) en el navegador; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| DarijAI v2 block C (este) | 450 M (base) | No disponible | ary, ar, fr, en, es | Apache 2.0 | ONNX 4 bits | Afinado para dariya, ejecución en navegador |
| ayoubb/cohere-transcribe-nano-darija-onnx-q4 | 450 M (base) | No disponible | No disponible | Apache 2.0 | ONNX 4 bits | Predecesor directo, mismos ficheros y runtime |
| CohereLabs/cohere-transcribe-2.0-nano | 450 M | No disponible | No disponible | Apache 2.0 | No disponible | Modelo base sin ajuste fino para dariya |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada, por lo que la comparación se limita a parametros, licencia y formato.

## Limitaciones y advertencias

- El modelo sigue fallando aproximadamente una de cada tres palabras en radio difícil y rápida, según la propia model card.
- El rendimiento empeora con hablantes solapados, música y salas muy ruidosas.
- No realiza diarización: no indica quién habla.
- La salida es verbatim e incluye hesitaciones y repeticiones; es necesario aplicar un filtro posterior en la aplicación.
- La tasa de error en los clips de Casablanca es del 52,8 %, lo que limita su uso sin revisión humana en ese dominio.
- Riesgo de alucinación: no se documenta explícitamente, pero al ser un modelo ASR puede generar texto plausible en segmentos ininteligibles; se recomienda revisar la transcripción.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero los pesos derivan de Cohere y el ajuste fino y la conversión son del repositorio; conviene conservar los avisos de licencia.
- El modelo está orientado al navegador; el rendimiento depende del soporte de WebGPU y de las capacidades del dispositivo del cliente.
- No se detallan sesgos conocidos en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ayoubb/darijai-v2-block-c-onnx-q4
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Predecesor: https://huggingface.co/ayoubb/cohere-transcribe-nano-darija-onnx-q4
