# edwixx/realtime1-nano-0.9b-omni

## Resumen

Realtime1-Nano-0.9b-omni es un modelo multimodal de audio y texto desarrollado por el usuario edwixx, publicado en Hugging Face bajo el identificador `edwixx/realtime1-nano-0.9b-omni`. Se presenta como un modelo unificado de audio full-duplex con deteccion de turno (turn detection) integrada, disenado para despliegue en dispositivos de borde (edge) como iPhone 17 o Apple Silicon con 8 GB de RAM. El modelo combina un backbone de lenguaje derivado de Qwen3.5-0.8B con una torre de audio y deteccion de turno basada en CohereLabs/cohere-transcribe-2.0-nano.

La propuesta tecnica destaca por integrar en un unico modelo tres funciones que habitualmente requieren componentes separados: codificacion de audio, generacion de lenguaje y deteccion de actividad de voz / deteccion de turno (VAD/ATD). Segun la model card, el backbone de lenguaje tiene 752,4 millones de parametros y la torre de audio 362,3 millones, lo que da un total aproximado de 1,11 mil millones de parametros. La cuantizacion a 4 bits reduce la huella a unos 605 MB, lo que lo hace viable en hardware de consumo.

El modelo es relevante para el desarrollo de agentes de voz en tiempo real, ya que elimina la necesidad de encadenar modelos separados de VAD, ASR y LLM, simplificando la arquitectura y reduciendo la latencia en pipelines de conversacion full-duplex.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido (Qwen3_5ForCausalLM: 24 capas, 18 Gated DeltaNet + 6 atencion completa) + torre de audio FastConformer |
| Parametros totales | ~1,11 mil millones (752,4 M backbone de lenguaje + 362,3 M torre de audio) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens (segun model card) |
| Tipos de cuantizacion | 4-bit (mencionada en model card); no se detallan otros formatos |
| Idiomas soportados | 14 idiomas (segun model card; no se enumeran) |
| Licencia | fish-audio-community-license-1.1 |
| Formato de pesos | safetensors (`model.safetensors`, `cohere_audio_encoder.safetensors`) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura hibrida. El backbone de lenguaje es un `Qwen3_5ForCausalLM` sin componente de vision, con 24 capas hibridas: 18 capas de Gated DeltaNet (una variante de atencion lineal/SSM) y 6 capas de atencion completa. Esta combinacion busca equilibrar eficiencia computacional y capacidad de modelado de dependencias largas, con una ventana de contexto declarada de 262.144 tokens.

La torre de audio es un codificador FastConformer de 357,8 millones de parametros que procesa mel-espectrogramas de 128 bins de longitud variable, produciendo aproximadamente 12,5 a 13 tokens por segundo de forma nativa en 14 idiomas. Un proyector de audio de 3,67 millones de parametros mapea las tramas de audio directamente al espacio del backbone de lenguaje. Ademas, se integra una cabeza de VAD/ATD (deteccion de actividad de voz y deteccion de turno) de 0,82 millones de parametros que opera sobre el codificador de audio compartido y predice 8 estados de turno en tiempo real cada 320 ms.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. El modelo se presenta como un fine-tune sobre Qwen/Qwen3.5-0.8B y CohereLabs/cohere-transcribe-2.0-nano.

## Capacidades

- Generacion de texto y razonamiento a partir de entrada de audio (audio-text-to-text) y de texto.
- Reconocimiento automatico de voz (speech-to-text) en 14 idiomas con el codificador FastConformer.
- Deteccion de actividad de voz (VAD) y deteccion de turno (ATD) integradas, con 8 estados de turno en tiempo real cada 320 ms.
- Operacion full-duplex: el modelo puede procesar audio entrante y generar respuestas de forma simultanea.
- Senales vocales expresivas inline en la salida: `[laugh]`, `[chuckle]`, `[sigh]`, `[hmm]`, `[gasp]`, `[whisper]`.
- Soporte de tool calling / function calling (mencionado en la model card).
- Razonamiento rapido en rafagas (fast burst reasoning).
- Capacidades multilingues limitadas a los 14 idiomas del codificador de audio (no enumerados).

## Casos de uso

- Agentes de voz en tiempo real en dispositivos moviles: el modelo integra VAD, ASR y generacion en un unico componente de ~605 MB en 4-bit, lo que permite desplegar un asistente conversacional full-duplex en un iPhone 17 o un Apple Silicon de 8 GB de RAM sin depender de la nube.
- Deteccion de turno en sistemas de atencion al cliente: la cabeza ATD predice 8 estados de turno cada 320 ms, lo que permite gestionar interrupciones, backchannels y cambios de hablante en conversaciones multi-turno sin un modelo VAD externo.
- Transcripcion en tiempo real en aplicaciones de notas o subtitulado: el codificador FastConformer produce ~12,5-13 tokens por segundo en 14 idiomas, adecuado para transcripcion continua en el dispositivo.
- Asistentes de voz con respuestas expresivas: las senales vocales inline (`[laugh]`, `[whisper]`, etc.) permiten generar respuestas con prosodia y estilo controlados en aplicaciones de sintesis de voz expresiva.
- Pipelines de agentes con tool calling: el soporte de function calling permite integrar el modelo en flujos donde el agente de voz consulta APIs o ejecuta acciones mientras mantiene una conversacion hablada.
- Prototipado de interfaces de voz en edge AI: al ser un modelo unico y ligero, facilita la experimentacion con arquitecturas full-duplex en hardware de consumo sin infraestructura de servidor.
- Sistemas de deteccion de terceros y ruido de fondo: el estado `<|background_third_party|>` y los estados de silencio/habla permiten filtrar intervenciones de terceros en entornos compartidos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~605 MB en cuantizacion 4-bit (segun model card); el peso completo en safetensors ocupa ~2,2 GB en el repositorio.
- GPU recomendadas: no se especifican GPU de datacenter; el modelo esta disenado para Apple Silicon (8 GB de RAM) e iPhone 17.
- Cabe en GPU de consumo: si, en configuraciones con al menos 8 GB de RAM unificada o VRAM en cuantizacion 4-bit.
- Opciones de despliegue: no se detallan en la informacion disponible (no se mencionan vLLM, llama.cpp, Ollama ni TGI).
- Latencia y throughput: la cabeza ATD opera cada 320 ms; el codificador de audio produce ~12,5-13 tokens por segundo. No se proporcionan cifras de latencia extremo a extremo ni throughput de generacion.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparativas publicadas en la informacion proporcionada. Como referencia estructural, el modelo se basa en Qwen/Qwen3.5-0.8B (backbone de lenguaje) y CohereLabs/cohere-transcribe-2.0-nano (torre de audio), pero no se ofrecen metricas comparativas frente a alternativas de la misma categoria.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Realtime1-Nano-0.9b-omni | ~1,11 B | 262.144 | fish-audio-community-license-1.1 | Hugging Face |
| Qwen/Qwen3.5-0.8B (base) | ~0,8 B | no disponible | no disponible | Hugging Face |
| CohereLabs/cohere-transcribe-2.0-nano (base) | no disponible | no disponible | no disponible | Hugging Face |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la informacion disponible.
- Riesgo de alucinacion: no se documenta; al ser un modelo de ~1,1 B de parametros, la capacidad de razonamiento y fidelidad factual es limitada en comparacion con modelos de mayor tamano.
- Limitaciones de contexto o idioma: el contexto declarado es de 262.144 tokens, pero no se detalla el rendimiento real en contextos largos. Los 14 idiomas no se enumeran, por lo que no se puede verificar la cobertura concreta.
- Restricciones de licencia: la licencia fish-audio-community-license-1.1 es una licencia comunitaria con condiciones especificas; es necesario revisar sus terminos antes de cualquier uso comercial.
- Caveats para produccion: el modelo tiene 99 descargas y 0 likes en el momento de la consulta, lo que indica un uso muy limitado y poca validacion comunitaria. No se han publicado benchmarks ni evaluaciones independientes. La model card no detalla el proceso de entrenamiento ni los datos utilizados, lo que dificulta evaluar su robustez.
- La model card menciona el nombre "Realtime1-Nano-1.1B-FullDuplex" mientras que el ID del repositorio es `realtime1-nano-0.9b-omni`, lo que puede indicar inconsistencias en la nomenclatura o versionado.

## Enlaces

- Hugging Face: https://huggingface.co/edwixx/realtime1-nano-0.9b-omni
- Modelo base (lenguaje): https://huggingface.co/Qwen/Qwen3.5-0.8B
- Modelo base (audio): https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
