# arklight-cc/nimbi-voice-mix4

## Resumen

nimbi-voice-mix4 es un paquete de voz sintetica en japones publicado por arklight-cc para el motor de TTS del proyecto [nimbi-kernel](https://github.com/arklight-cc/nimbi-kernel). No es un modelo unico, sino una coleccion de artefactos destinados a cuatro motores de sintesis distintos: un modelo Style-Bert-VITS2 JP-Extra mezclado (estilo "Mix"), una muestra de audio de referencia de 30 segundos (`mix4.wav`) para Irodori-TTS, un modelo `chibi-tts` en formato GGUF entrenado durante 3.000 pasos sobre voz generada con el modelo mezclado (`chibi.gguf`) y un fichero de configuracion `voice.json` que describe como construye cada motor la voz.

El modelo base de la voz es una mezcla equitativa de cuatro modelos Style-Bert-VITS2 (variante JP-Extra) procedentes de AivisHub: まい, 花音, るな y 中2, todos bajo la Aivis Common Model License (ACML) 1.0. La mezcla produce una voz no atribuible a una persona concreta y sin vinculo oficial con los creadores de los modelos originales.

Su relevancia es acotada pero tecnica: muestra un flujo integrado donde un modelo de sintesis de voz se distribuye ya empaquetado para multiples runtimes (un checkpoint Style-Bert-VITS2, un GGUF de chibi-tts y una referencia de audio para clonacion de voz), de modo que el propio motor `nimbi` descarga los ficheros que necesita sin intervencion manual. El repositorio ocupa 0,3 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Style-Bert-VITS2 (variante JP-Extra) para `stylebert/`; chibi-tts para `chibi.gguf` |
| Parametros totales | no disponible (el recuento de parametros del repositorio no esta verificado) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelo text-to-speech) |
| Tipos de cuantizacion | no disponible en detalle; se distribuyen safetensors y un fichero GGUF (`chibi.gguf`) |
| Idiomas soportados | japones (ja) |
| Licencia | Aivis Common Model License (ACML) 1.0 (`license: other`); `chibi.gguf` sobre chibi-tts, Apache-2.0 |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

El componente principal es una mezcla equitativa de cuatro modelos Style-Bert-VITS2 JP-Extra de AivisHub (まい, 花音, るな y 中2), combinadas bajo el estilo "Mix". Style-Bert-VITS2 es una familia de TTS neuronales en la linea de VITS con condicionamiento de estilo/emocion; la variante JP-Extra esta orientada especificamente al japones. El autor no documenta el metodo exacto de mezcla (promediado de pesos, interpolacion de checkpoints u otra tecnica), ni el numero de tokens ni la composicion del dataset de entrenamiento de los modelos originales.

El segundo componente, `chibi.gguf`, es un modelo chibi-tts (licencia Apache-2.0, de simulacra-inc) afinado durante 3.000 pasos sobre discurso generado por el modelo Style-Bert-VITS2 mezclado. Se incluye tambien `mix4.wav`, una locucion de 30 segundos producida por el modelo mezclado, usada como referencia de voz para Irodori-TTS, y `voice.json`, que define como cada motor materializa la voz. No se documenta el uso de RLHF/DPO u otras optimizaciones por preferencias humanas.

## Capacidades

- Sintesis de voz (text-to-speech) en japones a partir de texto.
- Checkpoint compatible con Style-Bert-VITS2 (estilo "Mix") para inferencia local.
- Modelo GGUF (`chibi.gguf`) para motores que consumen formato GGUF.
- Referencia de audio de 30 segundos (`mix4.wav`) para clonacion/condicionamiento en Irodori-TTS.
- Integracion con el motor `nimbi`, que descarga automaticamente los ficheros necesarios.
- No soporta generacion de texto, razonamiento, codigo, vision ni tool calling: su unica modalidad de salida es audio de voz.

## Casos de uso

- Integracion en el motor nimbi: el propio paquete esta disenado para que `nimbi-kernel` descargue y cargue los ficheros de voz de forma automatica, sin configuracion manual del usuario.
- Aplicaciones de TTS en japones en local: el checkpoint Style-Bert-VITS2 permitede sintetizar voz japonesa en un runtime compatible con Style-Bert-VITS2 sin depender de servicios en la nube.
- Despliegue con motores basados en GGUF: `chibi.gguf` cubre los pipelines que prefieren formato GGUF, util cuando se busca evitar dependencias de PyTorch pesadas.
- Clonacion de voz con Irodori-TTS: `mix4.wav` actua como referencia de voz para generar sintesis con una timbrica consistente con el modelo mezclado.
- Prototipos de sistemas conversacionales en japones: al derivar de cuatro voces mezcladas, el resultado no se asocia a una persona concreta, lo que reduce riesgos de suplantacion en demos y pruebas internas.
- Evaluacion comparativa de motores TTS: al disponer de cuatro artefactos para motores distintos, permite comparar calidad y latencia entre Style-Bert-VITS2, chibi-tts/Irodori y sus variantes GGUF bajo una misma voz de referencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. El recuento de parametros del repositorio no esta verificado y el autor no ofrece cifras de VRAM.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: Style-Bert-VITS2 para `stylebert/`, chibi-tts para `chibi.gguf` (GGUF), Irodori-TTS para la clonacion a partir de `mix4.wav` y el motor `nimbi-kernel` como orquestador de descarga y carga.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nimbi-voice-mix4 | Mezcla de TTS (Style-Bert-VITS2 + chibi-tts GGUF) | no disponible | no aplica | ACML 1.0 | Hugging Face (0 descargas, 0 likes) |
| Style-Bert-VITS2 JP-Extra (original) | TTS neuronal | no disponible | no aplica | segun autor | ampliamente disponible |
| chibi-tts | TTS | no disponible | no aplica | Apache-2.0 | Hugging Face |
| AivisHub (まい, 花音, るな, 中2) | Voces TTS individuales | no disponible | no aplica | ACML 1.0 | AivisHub |

Los modelos comparables directos son los cuatro Style-Bert-VITS2 originales y chibi-tts, de los que este paquete deriva; no hay datos de rendimiento objetivo para comparar.

## Limitaciones y advertencias

- Solo soporta japones; no se ha documentado su rendimiento en otros idiomas.
- La voz es una mezcla artificial de cuatro modelos y no representa a ninguna persona real; aun asi, el uso indebido de clonacion (a partir de `mix4.wav`) puede plantear riesgos legales o eticos.
- La licencia ACML 1.0 es obligatoria y debe acompanar a los ficheros (`LICENSE.txt`, en japones); revisar sus condiciones antes de uso comercial.
- `chibi.gguf` se entrena sobre voz sintetica generada por el modelo mezclado, por lo que hereda posibles artefacts de esa sintesis.
- El repositorio tiene 0 descargas y 0 likes y se publico el 2026-12-30: es un lanzamiento muy reciente sin validacion comunitaria.
- Sin benchmarks ni cifras de hardware documentadas; no hay garantias de calidad o latencia en produccion.
- El recuento de parametros no esta verificado; no debe inferirse el tamano del modelo ni la VRAM necesaria a partir de los 0,3 GB del repositorio.

## Enlaces

- [Hugging Face: arklight-cc/nimbi-voice-mix4](https://huggingface.co/arklight-cc/nimbi-voice-mix4)
- [Licencia (LICENSE.txt)](https://huggingface.co/arklight-cc/nimbi-voice-mix4/blob/main/LICENSE.txt)
- [Repositorio nimbi-kernel](https://github.com/arklight-cc/nimbi-kernel)
- [chibi-tts (modelo base)](https://huggingface.co/simulacra-inc/chibi-tts)
