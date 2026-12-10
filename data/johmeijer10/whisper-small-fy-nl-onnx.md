# johmeijer10/whisper-small-fy-NL-onnx

## Resumen

whisper-small-fy-NL-onnx es la conversion a formato ONNX del modelo Rijgersberg/whisper-small-fy-NL, un ajuste fino de openai/whisper-small sobre el corpus Common Voice 11 en frisón occidental (codigo de idioma fy-NL). Lo publica el usuario johmeijer10 con el objetivo de que el modelo pueda ejecutarse en el navegador y en entornos JavaScript mediante Transformers.js, sin necesidad de infraestructura Python. El modelo resuelve el reconocimiento automatico del habla (ASR) especificamente para frisón, un idioma de bajos recursos con escasa cobertura en los sistemas ASR comerciales.

La relevancia de esta ficha es doble: por un lado, demuestra el patron habitual de publicacion de variantes ONNX cuantizadas de modelos Whisper para despliegue en el cliente (WebGPU y CPU); por otro, ilustra las limitaciones tipicas de un fine-tune sobre un unico corpus de habla leida. El repositorio ocupa 0,7 GB e incluye tres ficheros ONNX (encoder fp32, encoder q8 y decoder merged q4). La licencia es Apache-2.0, heredada del modelo original.

Se trata de un modelo pequeno (whisper-small, aproximadamente 244 millones de parametros en la arquitectura original) con una ventana de contexto de audio de 30 segundos, propio de la familia Whisper. No se han publicado datos de evaluacion especificos para esta conversion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper small) convertido a ONNX |
| Parametros totales | aproximadamente 244 M (arquitectura whisper-small; no confirmado en la model card) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 30 segundos de audio por ventana (estandar Whisper) |
| Tipos de cuantizacion | fp32 (encoder), q8 (encoder), q4 (decoder merged) |
| Idiomas soportados | frison (fy); tokenizer de openai/whisper-small |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (encoder_model.onnx, encoder_model_quantized.onnx, decoder_model_merged_q4.onnx) |

## Arquitectura y entrenamiento

La arquitectura subyacente es Whisper small de OpenAI: un transformer encoder-decoder con espectrogramas log-Mel como entrada, disenado originalmente para ASR multitarea (transcripcion, traduccion, deteccion de idioma). El modelo base Rijgersberg/whisper-small-fy-NL se obtuvo mediante ajuste fino supervisado sobre Common Voice 11 en la variante fy-NL (frison occidental), un corpus de frases leidas. No se documentan en la informacion disponible el numero de tokens de audio, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La aportacion de esta variante es exclusivamente de despliegue: la conversion a ONNX con tres ficheros cuantizados distintos permite ejecutar el encoder en fp32 sobre WebGPU (mayor fidelidad numerica) y el decoder merged en q4 sobre CPU (menor huella de memoria), o bien usar el encoder q8 en el procesador. El autor advierte que el modelo se entreno con el token de idioma ingles de Whisper, por lo que en Transformers.js debe configurarse `language: 'english'` aunque la salida sea en frison; se trata de una peculiaridad del fine-tune, no de un error de la conversion.

## Capacidades

- Reconocimiento automatico del habla en frison occidental (fy-NL) sobre audio de hasta 30 segundos por ventana.
- Transcripcion de habla leida (el corpus de entrenamiento es Common Voice, frases leidas).
- Ejecucion en navegador y en Node.js mediante Transformers.js, sin backend Python.
- Inferencia acelerada por WebGPU con el encoder fp32 y por CPU con las variantes cuantizadas.
- No soporta tool calling ni function calling (no es un modelo de lenguaje generativo de proposito general).
- No dispone de modo de razonamiento, vision, audio de entrada adicional ni capacidades de agente.
- Capacidad multilingue limitada: el autor advierte que el rendimiento en neerlandes y en habla espontanea es probablemente debil.

## Casos de uso

- Transcripcion de audio en aplicaciones web sin servidor: el encoder fp32 y el decoder q4 permiten ejecutar ASR directamente en el navegador con Transformers.js, evitando enviar audio a un backend y reduciendo costes de infraestructura.
- Subtitulado de contenido audiovisual en frison: integrado en un pipeline de procesamiento por ventanas de 30 segundos, el modelo puede generar subtitulos para videos o podcasts en frison occidental.
- Herramientas de accesibilidad para hablantes de frison: dictado por voz en editores de texto o formularios web, ejecutado localmente en el dispositivo del usuario.
- Archivado y busqueda de grabaciones: transcripcion por lotes de entrevistas o archivos orales en frison para indexacion y busqueda textual posterior.
- Prototipado rapido de ASR de bajos recursos: sirve como punto de partida para experimentar con fine-tunes de Whisper en idiomas con poca cobertura, dado su formato ONNX ligero y su licencia permisiva.
- Aplicaciones offline en dispositivos con recursos limitados: las variantes q8 y q4 reducen la huella de memoria y permiten desplegar el modelo en equipos sin GPU dedicada.
- Demostraciones educativas de Transformers.js: ejemplo funcional de conversion y cuantizacion de un modelo Whisper para el ecosistema JavaScript.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio completo ocupa 0,7 GB; el encoder fp32 requiere aproximadamente 0,3-0,4 GB y el decoder q4 una fraccion menor. La inferencia completa cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU compatible con WebGPU (integrada o dedicada) para el encoder fp32; el decoder q4 esta pensado para CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna, incluidas las integradas, gracias al tamano reducido y a la cuantizacion.
- Opciones de despliegue: Transformers.js (navegador y Node.js), ONNX Runtime; tambien puede ejecutarse con llama.cpp u Ollama solo si se convierte a GGUF, lo cual no se proporciona en este repositorio.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| johmeijer10/whisper-small-fy-NL-onnx | aprox. 244 M | 30 s | fy | Apache-2.0 | ONNX (fp32, q8, q4) |
| Rijgersberg/whisper-small-fy-NL | aprox. 244 M | 30 s | fy | Apache-2.0 | safetensors (modelo base) |
| openai/whisper-small | aprox. 244 M | 30 s | multilingue | Apache-2.0 | safetensors, ONNX |
| openai/whisper-large-v3 | aprox. 1.550 M | 30 s | multilingue | Apache-2.0 | safetensors |

La diferencia principal frente al modelo base es el formato y la cuantizacion, orientados al despliegue en cliente. Frente a whisper-small original, esta variante pierde cobertura multilingue a cambio de especializacion en frison. No se dispone de datos de rendimiento comparativo (WER) en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado sobre habla leida de Common Voice; el rendimiento en habla espontanea es probablemente debil, segun advierte el propio autor.
- El rendimiento en neerlandes es probablemente limitado pese a que el codigo del corpus sea fy-NL.
- Requiere configurar `language: 'english'` en Transformers.js por la forma en que se entreno el token de idioma; un uso incorrecto puede degradar la transcripcion.
- Riesgo de alucinacion textual inherente a los modelos Whisper, especialmente en segmentos con ruido o silencio.
- Cobertura limitada a un unico idioma y a un unico dominio (frases leidas); no es adecuado como ASR generalista.
- Sin datos de evaluacion publicados para esta conversion; no se puede garantizar la fidelidad numerica de las variantes cuantizadas frente al modelo original.
- Licencia Apache-2.0 permisiva para uso comercial, pero conviene verificar las condiciones del corpus Common Voice y del modelo base.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; sin validacion de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/johmeijer10/whisper-small-fy-NL-onnx
- Modelo base: https://huggingface.co/Rijgersberg/whisper-small-fy-NL
- Modelo original de OpenAI: https://huggingface.co/openai/whisper-small
- Transformers.js: https://github.com/huggingface/transformers.js
- Common Voice: https://commonvoice.mozilla.org/
