# edwixx/halo-1.1b-mlx-4bit

## Resumen

Halo Voice 1.1B MLX 4-bit es una cuantizacion en 4 bits del modelo Halo Voice 1.1B, un modelo de audio-lenguaje (speech in → text out) desarrollado por Anurag Kanade y publicado bajo el identificador `edwixx/halo-1.1b-mlx-4bit`. El modelo integra un backbone de lenguaje cuantizado en 4 bits (404,4 MB, group size 64), un encoder de audio FastConformer tambien cuantizado en 4 bits, un proyector y un detector de turno de 8 vias de 0,82M de parametros, sumando un total de 659,3 MB en safetensors.

La relevancia de esta release radica en su orientacion a inferencia en dispositivo (on-device) sobre Apple Silicon (Mac, iPad, iPhone) mediante MLX, con metricas medidas en un Apple M2 de 8 GB: 82,2 tok/s de decodificacion y 1,48 s de carga en frio. El modelo esta etiquetado con capacidades de asistente de voz en tiempo real, deteccion de fin de turno (end-of-turn detection), barge-in y reconocimiento de voz, lo que lo posiciona para aplicaciones conversacionales locales sin dependencia de la nube.

El modelo base es `edwixx/halo-1.1b`, con arquitectura de tipo Qwen 3.5 segun las etiquetas del repo, y se distribuye bajo licencia Apache 2.0 con soporte exclusivo para ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Audio-language model (backbone tipo Qwen 3.5 + encoder de audio FastConformer + proyector + detector de turno de 8 vias) |
| Parametros totales | 1,1B (segun nombre del modelo; el recuento no esta verificado) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | MLX 4-bit affine, group size 64 (4,51 bits/weight en el backbone) |
| Idiomas soportados | Ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |
| Tamano total | 659,3 MB (backbone 404,4 MB + encoder de audio, proyector y ATD 254,9 MB) |
| Libreria | mlx / mlx-lm |
| Pipeline | audio-text-to-text |

## Arquitectura y entrenamiento

El modelo combina un backbone de lenguaje cuantizado en 4 bits (404,4 MB, 4,51 bits/weight) con un encoder de audio FastConformer cuantizado en 4 bits, un proyector multimodal y un detector de turno de 8 vias de 0,82M de parametros (ATD). El conjunto de pesos de audio, proyector y detector ocupa 254,9 MB. La arquitectura del backbone se corresponde con la familia Qwen 3.5, segun las etiquetas del repositorio.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre si se aplicaron tecnicas de RLHF o DPO. La model card tampoco detalla innovaciones tecnicas adicionales mas alla de la integracion del detector de turno y las capacidades de barge-in para conversacion en tiempo real. El prompt de ejemplo de la model card utiliza etiquetas think para el modo de razonamiento del asistente.

## Capacidades

- Reconocimiento de voz (speech-to-text) en ingles mediante encoder de audio FastConformer.
- Generacion de texto y razonamiento conversacional a partir de entrada de audio.
- Deteccion de fin de turno (end-of-turn detection) integrada mediante un detector de 8 vias.
- Soporte de barge-in para interrupciones en conversaciones en tiempo real.
- Modo de razonamiento con etiquetas think, segun el prompt de ejemplo de la model card.
- Capacidades de asistente de voz en tiempo real orientadas a aplicaciones conversacionales.
- Inferencia on-device en Apple Silicon mediante MLX.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision ni audio de salida (TTS).

## Casos de uso

- Asistente de voz local en macOS: el modelo puede gestionar conversaciones habladas en el dispositivo gracias a su encoder de audio integrado y su detector de turno, sin enviar audio a la nube, lo que resulta adecuado para aplicaciones de privacidad en Mac con Apple Silicon.
- Aplicaciones de voz en iOS/iPad: con 659,3 MB de huella en safetensors y 4 bits de cuantizacion, el modelo cabe en dispositivos Apple moviles para asistentes conversacionales embebidos.
- Deteccion de fin de turno en sistemas de dialogo: el detector de 8 vias integrado permite decidir cuando el usuario ha terminado de hablar, lo que es util en pipelines de voz en tiempo real que necesitan baja latencia.
- Interrupciones (barge-in) en interfaces conversacionales: el modelo soporta la deteccion de interrupciones del usuario, adecuado para asistentes que deben ceder el turno cuando el usuario habla encima.
- Prototipado rapido de asistentes de voz con mlx-lm: la quickstart con `mlx_lm.load` y `generate` permite integrar el modelo en scripts Python en pocas lineas para pruebas de concepto.
- Transcripcion y respuesta conversacional en entornos sin conectividad: al ejecutarse en local con MLX, es adecuado para escenarios offline en Apple Silicon donde no se puede depender de APIs en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente reporta metricas de inferencia medidas en un Apple M2 de 8 GB:

| Metrica | Valor |
|---|---|
| Throughput de decodificacion (Apple M2 GPU) | 82,2 tok/s |
| Tiempo de carga en frio | 1,48 s |
| Backbone de lenguaje (`model.safetensors`) | 404,4 MB (4,51 bits/weight) |
| Encoder de audio + proyector + ATD (`cohere_audio_encoder_mlx_4bit.safetensors`) | 254,9 MB |
| Huella total en safetensors | 659,3 MB |

## Requisitos de hardware

- VRAM/memoria unificada estimada: 659,3 MB de pesos en safetensors; con overhead de runtime MLX, el modelo cabe holgadamente en 8 GB de memoria unificada.
- GPU recomendadas: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra). Las metricas reportadas corresponden a un Apple M2 de 8 GB.
- Cabe en GPU consumer: si, en equipos Apple Silicon con 8 GB o mas de memoria unificada; no esta soportado en GPU NVIDIA/AMD porque la cuantizacion es especifica de MLX.
- Opciones de despliegue: `mlx-lm` (libreria Python y CLI `mlx_lm.generate`), y el motor de inferencia con CLI y UI de voz en vivo del repositorio `github.com/anurag12-webster/halo-voice`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 82,2 tok/s de decodificacion y 1,48 s de carga en frio en Apple M2 de 8 GB.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparativas publicadas en la informacion proporcionada para establecer una comparacion cuantitativa con alternativas. Como referencia estructural, el propio autor publica dos variantes del mismo modelo:

| Modelo | Cuantizacion | Tamano | Licencia | Plataforma |
|---|---|---|---|---|
| edwixx/halo-1.1b-mlx-4bit | MLX 4-bit | 659,3 MB | Apache 2.0 | Apple Silicon |
| edwixx/halo-1.1b-mlx-8bit | MLX 8-bit | No disponible | Apache 2.0 | Apple Silicon |
| edwixx/halo-1.1b | BF16 | No disponible | Apache 2.0 | General |

La comparativa frente a otros modelos de audio-lenguaje de tamano similar no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles; no hay capacidades multilingues documentadas.
- El recuento de parametros (1,1B) proviene del nombre del modelo y no esta verificado; no debe inferirse tamano de pesos ni VRAM a partir de el.
- La cuantizacion 4-bit puede degradar la precision respecto a la version BF16 y a la version MLX 8-bit; para tareas sensibles a precision conviene evaluar la variante de 8 bits.
- La cuantizacion es especifica de MLX, por lo que el modelo no es portable directamente a otros runtimes (vLLM, llama.cpp, Ollama) sin conversion.
- No se documentan datos de sesgos, tasas de alucinacion ni evaluaciones de robustez.
- No se documenta soporte de tool calling, agentes multi-paso ni salida de audio (TTS); el modelo es speech in → text out.
- La licencia Apache 2.0 permite uso comercial, pero no se detallan restricciones adicionales del modelo base Qwen 3.5 que pudieran aplicar.
- El repo registra 0 descargas y 0 likes en el momento de la consulta, lo que indica una release reciente sin validacion comunitaria extensa.

## Enlaces

- Hugging Face: https://huggingface.co/edwixx/halo-1.1b-mlx-4bit
- Modelo base BF16: https://huggingface.co/edwixx/halo-1.1b
- Variante MLX 8-bit: https://huggingface.co/edwixx/halo-1.1b-mlx-8bit
- Repositorio GitHub (motor de inferencia, CLI y UI de voz): https://github.com/anurag12-webster/halo-voice
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Banner del modelo: https://huggingface.co/edwixx/halo-1.1b-mlx-4bit/resolve/main/assets/banner.png
