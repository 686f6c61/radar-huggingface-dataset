# ahimran/voicetwin-engine

## Resumen

VoiceTwin engine es un paquete de pesos ONNX derivado de Chatterbox-Turbo ONNX de Resemble AI, publicado por el usuario ahimran para alimentar la aplicacion web VoiceTwin. Su proposito es permitir la clonacion de voz a partir de unos 10 segundos de audio y la sintesis de voz (text-to-speech) completamente dentro del navegador del visitante, sin enviar audio a un servidor.

Tecnicamente no es un modelo nuevo: todos los pesos provienen de ResembleAI/chatterbox-turbo-ONNX (licencia MIT, revision `d21799bd0354adb85e348b8a0442a8405110a2cf`) y no se han reentrenado ni alterado sus valores. Las unicas modificaciones son de compatibilidad con ONNX Runtime Web: en tres grafos cuantizados se sustituye el operador `GatherBlockQuantized` (no disponible en WebAssembly) por una tabla fp16 con `Gather` + `Cast`, y se ajusta `MatMulNBits` con `accuracy_level=4`.

Es relevante porque demuestra un patron de despliegue de TTS con clonacion de voz en cliente (WebGPU para el modelo de lenguaje, WebAssembly para el resto), con el repositorio ocupando 1,0 GB y una verificacion declarada de equivalencia (mismos tokens de habla y misma transcripcion Whisper para la misma entrada). El proyecto tiene 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en detalle; paquete ONNX con modulos `language_model`, `speech_encoder`, `conditional_decoder` y `embed_tokens` |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | q4f16 (language_model, para GPU/WebGPU) y q4 (language_model, speech_encoder, conditional_decoder, para WebAssembly); embed_tokens en fp16 |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT (obra original de Resemble AI) |
| Formato de pesos | ONNX (onnxruntime, onnxruntime-web); incluye `tokenizer.json` |
| Tamano del repositorio | 1,0 GB |
| Pipeline | text-to-speech |
| Modelo base | ResembleAI/chatterbox-turbo-ONNX |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base ni sobre su proceso de entrenamiento (datos, numero de tokens, uso de RLHF o DPO). La model card de este repositorio solo documenta la composicion del paquete ONNX y las modificaciones aplicadas a los grafos.

Los ficheros incluidos son `onnx/language_model_q4f16.*` (sin cambios, usado en la tarjeta grafica), `onnx/language_model_q4.*`, `onnx/speech_encoder_q4.*` y `onnx/conditional_decoder_q4.*` (con `GatherBlockQuantized` sustituido por tabla fp16 + `Gather` + `Cast` y `MatMulNBits` con `accuracy_level=4`), `onnx/embed_tokens_fp16.*` y `tokenizer.json`. El autor declara haber verificado las tablas sustituidas contra las originales, obteniendo los mismos tokens de habla y la misma transcripcion (Whisper) para la misma entrada. El reparto de ejecucion es WebGPU para el modelo de lenguaje y WebAssembly para el resto de modulos.

## Capacidades

- Sintesis de voz (text-to-speech) en ingles.
- Clonacion de voz a partir de aproximadamente 10 segundos de audio de referencia.
- Ejecucion integra en el navegador del usuario mediante ONNX Runtime Web, sin backend de inferencia.
- Aceleracion por GPU del cliente con WebGPU para el modelo de lenguaje; el resto de componentes corre en WebAssembly.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision ni audio de entrada distinto de la muestra de referencia para clonacion.

## Casos de uso

- Clonacion de voz en aplicaciones web sin backend: el visitante graba o sube unos 10 segundos de su voz y el modelo genera locuciones en el propio navegador, evitando enviar datos biometricos a un servidor.
- Demos interactivas y prototipos de TTS: util para mostrar sintesis de voz en una Hugging Face Space o pagina estatica sin coste de GPU en servidor.
- Accesibilidad en el navegador: lectura en voz alta de contenido web con una voz personalizada del usuario, ejecutada en cliente.
- Generacion de narraciones para contenido propio: audiolibros breves, avisos o clips de voz en ingles a partir de texto, con la voz del propio creador.
- Pruebas de concepto de despliegue ONNX Runtime Web: sirve como referencia de como adaptar grafos cuantizados q4 para WebAssembly (sustitucion de `GatherBlockQuantized`) y combinar WebGPU y WASM en una misma aplicacion.
- Evaluacion de calidad de clonacion con muestras cortas: permite comparar rapidamente la fidelidad de la voz clonada frente a la referencia de 10 segundos antes de integrar el modelo en un producto.
- Aplicaciones de privacidad por diseno: escenarios donde la politica de datos exige que el audio no salga del dispositivo del usuario, como herramientas internas de locucion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio completo ocupa 1,0 GB y los pesos del modelo de lenguaje se ofrecen en q4f16 y q4, por lo que la huella en memoria es del orden de unos cientos de MB por modulo, sin cifra confirmada.
- GPU recomendadas: no se especifican modelos concretos. El diseno depende de WebGPU en el navegador del cliente para el modelo de lenguaje, por lo que se necesita un navegador con soporte WebGPU y una GPU compatible con esa API.
- Cabe en GPU de consumo: si, siempre que el navegador exponga WebGPU; los modulos restantes se ejecutan en WebAssembly sobre CPU. No hay datos de rendimiento por modelo de GPU.
- Opciones de despliegue: ONNX Runtime Web (WebGPU + WebAssembly), tal como se usa en la aplicacion VoiceTwin; tambien podria ejecutarse con onnxruntime en otros entornos, aunque el autor no documenta configuraciones adicionales.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ahimran/voicetwin-engine | No disponible | No disponible | No disponible | MIT | Hugging Face, 0 descargas |
| ResembleAI/chatterbox-turbo-ONNX | No disponible | No disponible | No disponible | MIT | Hugging Face (modelo base) |
| Otros modelos TTS con clonacion de voz | No disponible | No disponible | No disponible | No disponible | No disponible |

La unica comparacion documentada es con su modelo base: los pesos son identicos en valor, con cambios de operadores para compatibilidad con WebAssembly. No se dispone de datos de benchmarks ni de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles; no se documenta multilingue.
- Es un paquete de pesos derivado, no un modelo nuevo: cualquier limitacion del modelo base Chatterbox-Turbo se hereda.
- No hay benchmarks publicados que respalden la calidad de la clonacion o de la sintesis.
- La ejecucion depende de WebGPU en el cliente para el modelo de lenguaje; navegadores o equipos sin WebGPU pueden no ofrecer el mismo rendimiento o funcionalidad.
- Riesgo de uso indebido en clonacion de voz: la model card advierte explicitamente de clonar solo la propia voz o voces con permiso.
- Riesgo de alucinacion o artefactos en la sintesis: no cuantificado en la informacion disponible.
- El repositorio tiene 0 descargas y 0 likes y fue creado y actualizado en diciembre de 2026; no hay evidencia de mantenimiento ni de uso en produccion.
- La licencia MIT permite uso comercial, pero la obra original es de Resemble AI y conviene conservar la atribucion.
- No se documentan requisitos de memoria, latencia ni limites de longitud de texto de entrada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ahimran/voicetwin-engine
- Aplicacion VoiceTwin (Space): https://huggingface.co/spaces/voicetwin/app
- Modelo base Chatterbox-Turbo ONNX: https://huggingface.co/ResembleAI/chatterbox-turbo-ONNX
- Resultado de busqueda web no relacionado con el modelo (Palo Alto Networks PA-5500 Series): https://www.paloaltonetworks.com/resources/datasheets/pa-5500-series
