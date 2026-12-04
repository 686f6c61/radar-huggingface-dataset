# cormort/sherpa-zipformer-ctc-small-zh

## Resumen

sherpa-zipformer-ctc-small-zh es un paquete de reconocimiento automatico del habla (ASR) en chino para navegador, empaquetado por el usuario cormort para el modo lite de su motor SenseVoice dentro del proyecto voice_to_text. No es un modelo entrenado por el autor del repositorio: los pesos proceden del modelo Zipformer CTC small en int8 publicado por el proyecto k2-fsa (csukuangfj/sherpa-onnx-zipformer-ctc-small-zh-int8-2025-07-16), y el repositorio solo anade el empaquetado WebAssembly y el loader correspondiente.

El modelo usa una arquitectura Zipformer con cabeza CTC, cuantizada a int8, y se distribuye como un paquete Emscripten (.data) que contiene tokens.txt y zipformer-ctc.onnx, junto con el loader sherpa-onnx-wasm-main-vad-asr.js compartido con cormort/sherpa-sensevoice. El pipeline VAD + ASR offline permite segmentar audio en el navegador y transcribirlo sin enviar datos a un servidor.

Su relevancia es acotada pero concreta: ofrece una alternativa ligera (repo de 0,1 GB) a SenseVoiceSmall int8 para transcripcion de chino en el cliente, con un CER de 29,8 % frente a 29,1 % de SenseVoiceSmall int8 en el conjunto de referencia de 6,3 h de audiencias del Yuan Legislativo, a cambio de una salida mas simple (solo chino, sin puntuacion).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zipformer con cabeza CTC (sherpa-onnx), variante small |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ASR por segmentos con VAD) |
| Tipos de cuantizacion | int8 (model.int8.onnx) |
| Idiomas soportados | chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (zipformer-ctc.onnx) empaquetado en .data de Emscripten; loader .js |

## Arquitectura y entrenamiento

La arquitectura es Zipformer, un encoder basado en transformer con atencion multi-escala y downsampling por etapas, desarrollado en el ecosistema icefall de k2-fsa, con una cabeza CTC para decodificacion sin necesidad de modelo de lenguaje externo. La variante distribuida aqui es la "small" en int8, pensada para inferencia de baja latencia en entornos con recursos limitados, en este caso WebAssembly en el navegador.

El entrenamiento corresponde al proyecto k2-fsa (icefall / sherpa-onnx); el repositorio cormort no aporta informacion sobre el numero de tokens, la composicion del dataset ni si hubo etapas de RLHF o DPO (no aplicables en un modelo ASR). El autor indica que los pesos se incluyen sin modificar y que solo se ajusto la lista de ficheros del paquete Emscripten. La innovacion practica del paquete es la integracion de VAD y ASR offline en un unico binario WebAssembly.

## Capacidades

- Reconocimiento automatico del habla en chino (transcripcion de audio a texto).
- Segmentacion de audio mediante VAD integrado en el mismo paquete WebAssembly.
- Ejecucion totalmente en el cliente (navegador) con sherpa-onnx compilado a WebAssembly.
- Decodificacion CTC sin puntuacion y con numeros escritos en caracteres chinos.
- No soporta tool calling ni function calling.
- No dispone de modo de razonamiento ni capacidades de agente.
- No es multilingue: solo chino.
- No incluye vision ni audio generativo; unicamente ASR.

## Casos de uso

- Transcripcion en el navegador con privacidad por diseno: el audio se procesa localmente mediante WebAssembly, sin enviar grabaciones a un servidor, adecuado para aplicaciones web de dictado o notas de voz.
- Modo lite de un motor ASR con fallback: en voice_to_text se usa como motor ligero cuando no se quiere cargar SenseVoiceSmall int8, aceptando una perdida minima de precision (29,8 % CER frente a 29,1 %).
- Subtitulado de reuniones o audiencias en chino: el VAD segmenta intervenciones y el CTC transcribe cada segmento, util para actas preliminares que luego se revisan.
- Prototipado rapido de interfaces de voz: al ser un paquete de 0,1 GB con loader incluido, permite integrar ASR chino en una demo web sin infraestructura de GPU.
- Indexacion de audio de archivo: transcripcion por lotes en el cliente de grabaciones para busqueda textual, asumiendo la ausencia de puntuacion en la salida.
- Aplicaciones educativas o de accesibilidad offline: dictado en chino en entornos con conectividad limitada o con requisitos de residencia de datos.

## Benchmarks y rendimiento

| Conjunto de evaluacion | Metrica | sherpa-zipformer-ctc-small-zh int8 | SenseVoiceSmall int8 |
|---|---|---|---|
| Audiencias del Yuan Legislativo (6 reuniones, 6,3 h) | CER | 29,8 % | 29,1 % |

No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Inferencia en navegador via WebAssembly; no requiere GPU en el cliente.
- VRAM estimada: no aplica en el caso WebAssembly; en despliegue nativo con ONNX Runtime, el modelo int8 es de baja huella (repo de 0,1 GB), aunque no se especifica el consumo exacto.
- GPU recomendadas: no disponibles; el caso de uso previsto es CPU en el navegador.
- Cabe en cualquier equipo capaz de ejecutar WebAssembly con memoria suficiente para el paquete .data; no se detallan minimos.
- Opciones de despliegue: sherpa-onnx WebAssembly (loader Emscripten incluido), sherpa-onnx nativo con ONNX Runtime.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | CER (audiencias, 6,3 h) | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| sherpa-zipformer-ctc-small-zh (este) | no disponible | no disponible | 29,8 % | zh | Apache-2.0 | Hugging Face (paquete WebAssembly) |
| SenseVoiceSmall int8 (cormort/sherpa-sensevoice) | no disponible | no disponible | 29,1 % | multilingue (segun model card del autor) | Apache-2.0 (segun repo) | Hugging Face |
| Zipformer CTC small zh int8 original (csukuangfj) | no disponible | no disponible | no disponible | zh | Apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- Solo transcribe chino; no admite otros idiomas.
- La salida carece de puntuacion y escribe los numeros en caracteres chinos, lo que exige postprocesado para muchos usos.
- Precision inferior a SenseVoiceSmall int8 en el conjunto de referencia (29,8 % frente a 29,1 % CER), con un CER absoluto alto en audio de dominio especifico.
- No se dispone de datos sobre sesgos, robustez ante acentos o ruido, ni evaluacion en dominios distintos al citado.
- Riesgo de errores de transcripcion en nombres propios, terminologia tecnica y cifras; no hay modelo de lenguaje externo que corrija la decodificacion CTC.
- Licencia Apache-2.0 permite uso comercial, pero conviene conservar los avisos de licencia de sherpa-onnx y de los pesos originales de k2-fsa.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es un empaquetado de terceros, no la fuente canonica del modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cormort/sherpa-zipformer-ctc-small-zh
- Proyecto voice_to_text: https://github.com/cormort/voice_to_text
- Demo web: https://cormort.github.io/voice_to_text/
- Repositorio hermano con los assets compartidos: https://huggingface.co/cormort/sherpa-sensevoice
- Pesos originales: https://huggingface.co/csukuangfj/sherpa-onnx-zipformer-ctc-small-zh-int8-2025-07-16
- Space de referencia del paquete WebAssembly: https://huggingface.co/spaces/k2-fsa/web-assembly-vad-asr-sherpa-onnx-zh-zipformer-ctc
- Proyecto k2-fsa: https://github.com/k2-fsa
