# akborimranfortest/voicetwin-engine

## Resumen

VoiceTwin engine es un paquete de pesos ONNX derivado de Chatterbox-Turbo ONNX de Resemble AI, publicado por el usuario akborimranfortest para alimentar la aplicación web VoiceTwin. Su propósito es la síntesis de voz con clonación de voz a partir de aproximadamente 10 segundos de audio de referencia, ejecutándose íntegramente en el navegador del visitante mediante ONNX Runtime Web: WebGPU para el modelo de lenguaje y WebAssembly para el resto de componentes.

No se trata de un modelo entrenado desde cero ni de un ajuste fino: todos los pesos provienen del modelo base de Resemble AI (licencia MIT, revisión `d21799bd0354adb85e348b8a0442a8405110a2cf`) y no se han reentrenado ni modificado en valor. Los cambios son exclusivamente de compatibilidad de operadores para WebAssembly, sustituyendo `GatherBlockQuantized` por una tabla fp16 con `Gather` y `Cast`, y fijando `MatMulNBits` con `accuracy_level=4`.

El repositorio ocupa 1,0 GB e incluye el modelo de lenguaje en dos variantes cuantizadas (q4f16 para GPU y q4 para WebAssembly), el codificador de voz, el decodificador condicional, el embedding de tokens en fp16 y el tokenizador. Es relevante para desarrolladores que necesiten inferencia TTS con clonación de voz en cliente, sin servidor ni GPU dedicada, y con soporte de WebGPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (derivada de Chatterbox-Turbo; componentes: language model, speech encoder, conditional decoder, embed_tokens) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | q4f16 (WebGPU) y q4 (WebAssembly, con `MatMulNBits` `accuracy_level=4`); embeddings en fp16 |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | ONNX (onnxruntime, onnxruntime-web, WebGPU y WebAssembly) |

## Arquitectura y entrenamiento

El paquete no documenta la arquitectura interna del modelo base más allá de la descomposición en componentes que se observa en los ficheros: un modelo de lenguaje (`language_model_q4f16` y `language_model_q4`), un codificador de voz (`speech_encoder_q4`), un decodificador condicional (`conditional_decoder_q4`), una tabla de embeddings de tokens en fp16 (`embed_tokens_fp16`) y un `tokenizer.json`. El pipeline declarado es text-to-speech con clonación de voz, y el modelo base es `ResembleAI/chatterbox-turbo-ONNX`.

No se proporciona información sobre datos de entrenamiento, número de tokens, composición del dataset ni si hubo RLHF o DPO. Las únicas modificaciones respecto al modelo base son de compatibilidad con ONNX Runtime Web: en los ficheros q4 se sustituye el operador `GatherBlockQuantized` (no disponible en WebAssembly) por una tabla fp16 con `Gather` y `Cast`, y se configura `MatMulNBits` con `accuracy_level=4`. El autor indica que las tablas sustituidas se verificaron contra las originales, obteniendo los mismos tokens de voz y la misma transcripción (Whisper) para la misma entrada.

## Capacidades

- Síntesis de voz (text-to-speech) en inglés.
- Clonación de voz a partir de aproximadamente 10 segundos de audio de referencia.
- Ejecución íntegra en navegador mediante ONNX Runtime Web: WebGPU para el modelo de lenguaje y WebAssembly para el resto de componentes.
- Dos variantes de cuantización para adaptarse a distintos backends de ejecución (GPU vía WebGPU y CPU vía WebAssembly).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión ni audio de entrada más allá de la referencia de voz para clonación.
- No se documenta modo de razonamiento ni etiquetas think.

## Casos de uso

- Clonación de voz en aplicaciones web sin backend: el modelo se carga en el navegador y genera voz a partir de unos 10 segundos de audio del usuario, evitando enviar datos biométricos a un servidor y reduciendo costes de infraestructura.
- Generación de narraciones personalizadas en el cliente: integrable en herramientas de accesibilidad o lectura de contenidos donde el usuario aporta su propia voz de referencia y el texto se sintetiza localmente.
- Prototipado de interfaces de voz en el navegador: útil para demos y validaciones de UX de asistentes o avatares parlantes sin desplegar servicios TTS.
- Aplicaciones educativas o de idiomas: práctica de pronunciación o generación de material audio con una voz de referencia autorizada, ejecutándose en el dispositivo del estudiante.
- Contenido para creadores con consentimiento: generación de locuciones con la propia voz del creador desde el navegador, con la ventaja de que el audio de referencia no sale del equipo.
- Integración en extensiones o aplicaciones Electron/PWA: al ser ONNX y funcionar con WebGPU/WebAssembly, puede empaquetarse en clientes de escritorio basados en web sin dependencias nativas adicionales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Tamaño del repositorio: 1,0 GB, lo que implica una descarga inicial considerable para una aplicación web; conviene cachear los ficheros en el navegador.
- VRAM estimada para inferencia: no disponible de forma explícita; el uso de q4f16 en el modelo de lenguaje sugiere que la variante WebGPU está pensada para GPUs de consumo, pero no se aportan cifras.
- GPU recomendadas: no disponible; el backend WebGPU es compatible con GPUs de navegador (integradas y dedicadas), sin lista de modelos validados.
- Cabe en GPU de consumo: previsiblemente sí en el caso de WebGPU, pero no se documenta compatibilidad ni rendimiento por modelo concreto.
- Opciones de despliegue: ONNX Runtime Web (WebGPU y WebAssembly) en navegador; también puede ejecutarse con onnxruntime en otros entornos, aunque el paquete está optimizado para el navegador.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| VoiceTwin engine (este repo) | No disponible | No disponible | en | MIT | ONNX (WebGPU/WebAssembly) | Hugging Face, 0 descargas, 0 likes |
| ResembleAI/chatterbox-turbo-ONNX (modelo base) | No disponible | No disponible | No disponible en la informacion | MIT | ONNX | Hugging Face (modelo base de referencia) |
| Otras alternativas TTS con clonacion | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

La única comparación documentada es con su modelo base, del que hereda pesos y licencia; las diferencias se limitan a la compatibilidad de operadores para WebAssembly y a la organización de ficheros para la aplicación web.

## Limitaciones y advertencias

- Solo soporta inglés; no hay evidencia de capacidades multilingües.
- El modelo está pensado para clonación de voz: existe riesgo de uso indebido (suplantación, deepfakes). El autor advierte explícitamente de clonar únicamente la propia voz o voces con permiso.
- No se han publicado métricas de calidad, latencia ni evaluaciones objetivas; no hay benchmarks que permitan comparar su rendimiento con otros sistemas TTS.
- Riesgo de alucinación o artefactos en la síntesis de voz: no se documenta evaluación de inteligibilidad, naturalidad ni robustez ante textos largos o atípicos.
- Licencia MIT: permite uso comercial, pero los derechos de autoría original son de Resemble AI y conviene conservar la atribución.
- El repositorio tiene 0 descargas y 0 likes y fue creado en diciembre de 2026; es un artefacto reciente y de autor individual, sin garantías de mantenimiento.
- La ejecución en navegador depende de soporte de WebGPU y WebAssembly en el cliente; en dispositivos sin WebGPU se usará la variante WebAssembly, con rendimiento no documentado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/akborimranfortest/voicetwin-engine
- Modelo base: https://huggingface.co/ResembleAI/chatterbox-turbo-ONNX
- Aplicación web VoiceTwin: https://huggingface.co/spaces/voicetwin/app
