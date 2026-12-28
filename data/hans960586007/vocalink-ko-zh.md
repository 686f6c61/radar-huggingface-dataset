# Hans960586007/vocalink-ko-zh

## Resumen

vocalink-ko-zh es un modelo de traducción automática neuronal para el par de idiomas coreano → chino, desarrollado por el usuario Hans960586007 como componente del proyecto VocaLink, una aplicación de traducción de voz offline para dispositivos móviles. Se trata de una conversión a ONNX con cuantización dinámica int8 per-channel de los pesos PyTorch originales del modelo `shun89/opus-mt-ko-zh`, a su vez derivado de la familia OPUS-MT de Helsinki-NLP.

El modelo emplea la arquitectura Marian (6 capas de encoder y 6 capas de decoder, con d_model=512), orientada a inferencia en el dispositivo (端侧, edge), con ficheros de modelo cuantizados para reducir el tamaño del repositorio a 0,2 GB. Su relevancia radica en que permite traducción directa coreano-chino completamente offline en iOS y Android mediante onnxruntime, sin dependencias de servidor, empleando SentencePiece como tokenizador tanto en el idioma fuente como en el destino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Marian (transformer encoder-decoder) |
| Parametros totales | no disponible (modelo de 6 capas encoder y 6 capas decoder, d_model=512) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 dinámica per-channel (QUInt8) |
| Idiomas soportados | coreano (ko) y chino (zh), según la model card |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (encoder/decoder cuantizados int8) + SentencePiece (.spm) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Marian de OPUS-MT, un transformer encoder-decoder con 6 capas en cada componente y dimensión de modelo d_model=512. El modelo original PyTorch proviene de `shun89/opus-mt-ko-zh`, que a su vez es un ajuste fino de la serie OPUS-MT de Helsinki-NLP. La inferencia se realiza en formato ONNX con un layout separado del decoder: `decoder_model_quantized.onnx` para el primer paso (sin past) y `decoder_with_past_model_quantized.onnx` para los pasos posteriores con KV cache. El KV cache tiene 6 capas, 8 cabezas y dimensión 64 por cabeza, con las claves y valores organizados como `past_key_values.{i}.{decoder,encoder}.{key,value}`.

El proceso de conversión consistió en la exportación PyTorch → ONNX mediante `optimum` y la cuantización dinámica int8 per-channel (QUInt8) con `onnxruntime.quantization`. Se acompaña de dos modelos SentencePiece: `source.spm` para coreano y `target.spm` para chino, con numeración de vocabulario independiente. Los identificadores de token de la configuración Marian son `decoder_start_token_id=65000`, `eos_token_id=0` y `pad_token_id=65000`. No se dispone de información sobre el dataset de entrenamiento ni sobre el uso de RLHF o DPO.

## Capacidades

- Traducción directa coreano → chino con decodificación greedy en el ejemplo de uso.
- Ejecución completamente offline en dispositivos móviles mediante onnxruntime (CPUExecutionProvider).
- Soporte de inferencia paso a paso con cache KV (layout separate) para эффективного autoregresing.
- Integración en iOS (Objective-C++) y Android (Kotlin) a través del módulo `modules/opus-mt` del proyecto VocaLink.
- Tokenización dedicada para coreano y chino con modelos SentencePiece separados.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento.

## Casos de uso

- Traducción de voz offline en aplicaciones móviles: integrado en VocaLink, el modelo traduce transcripciones de voz coreanas a chino sin conexión de red, aprovechando el formato ONNX int8 para reducir huella de memoria.
- Traducción instantánea sin conexión en zonas con cobertura limitada: al ser un modelo de tamaño reducido (repositorio de 0,2 GB) y ejecutarse en CPU, permite su uso en dispositivos sin conectividad, útil en viajes o entornos aislados.
- Reconocimiento del habla más traducción en pipelines híbridos: combinado con un ASR local de coreano en el mismo dispositivo, el modelo actúa como última etapa de un pipeline de traducción 100 % local.
- Traducción de documentos breves en primer plano: frases y mensajes cortos coreanos pueden traducirse directamente en el dispositivo sin enviar datos a servidores, lo que reduce la exposición de contenido sensible.
- Componente de bajo ancho de banda en aplicaciones empresariales: para despliegues con miles de dispositivos móviles, la cuantización int8 reduce el consumo de memoria frente a los pesos float32 originales.
- Prototipado rápido de traducción coreano-chino: el formato ONNX permite integrar el modelo en entornos Python mediante onnxruntime sin necesidad de GPU ni framework completo de PyTorch.
- Evaluación de sistemas de subtí­tulos o chat: traducción de conversaciones coreanas a chino en entornos controlados donde el algoritmo está muy acotado (frases cortas, vocabulario cotidiano).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks cuantitativos en la información disponible. La model card incluye dos ejemplos cualitativos de traducción con decodificación greedy:

| Coreano | Chino |
|---|---|
| 지하철 역은 어디에 있습니까? | 地铁站在哪里? |
| 안녕하세요, 만나서 반가워요. | 你好,很高兴见到你。 |

## Requisitos de hardware

- VRAM estimada: no disponible explícitamente; al tratarse de un modelo int8 con ~0,2 GB de repositorio y arquitectura de 6 capas × d_model=512, cabe en memoria de dispositivos móviles y en CPU de escritorio.
- GPU recomendadas: no aplica para GPU; el caso principal es inferencia en CPU mediante onnxruntime.
- GPU de consumo: no es necesario; se ejecuta en CPU y en dispositivos iOS/Android.
- Opciones de despliegue: onnxruntime (CPUExecutionProvider), integración móvil con Objective-C++/Kotlin. No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| vocalink-ko-zh | no disponible (6+6 capas, d_model 512) | no disponible | Apache-2.0 | ONNX int8 en HF |
| shun89/opus-mt-ko-zh (upstream) | no disponible | no disponible | Apache-2.0 | PyTorch en HF |
| Helsinki-NLP/opus-mt-ko-zh | no disponible | no disponible | Apache-2.0 | PyTorch en HF |

No se dispone de más datos comparativos sobre tamaño, rendimiento ni desviación numérica de los modelos alternativos.

## Limitaciones y advertencias

- Sesgos: no hay información sobre evaluaciones de sesgo del modelo.
- Riesgo de alucinación: no documentado, pero tratándose de un modelo Marian de tamaño moderado, la calidad en frases largas o ambiguas puede degradarse.
- El modelo está diseñado para pares coreano → chino; no soporta otros pares de idiomas.
- La model card no documenta la longitud máxima de contexto; se debe asumir la capacidtad estándar de OPUS-MT para frases cortas o párrafos breves.
- La información del autor solo incluye dos ejemplos de prueba; no se dispone de evaluación cuantitativa (BLEU, COMET, etc.).
- La cuantización int8 puede introducir una degradación adicional en la calidad de traducción respecto al modelo original PyTorch.
- Cumplimiento de licencia: Apache-2.0 permite uso comercial, siempre que se mantegan los avisos de licencia y atribución correspondientes.

## Enlaces

- Hugging Face: https://huggingface.co/Hans960586007/vocalink-ko-zh
- Modelo upstream (PyTorch): https://huggingface.co/shun89/opus-mt-ko-zh
- Familia OPUS-MT de Helsinki-NLP: https://huggingface.co/Helsinki-NLP
