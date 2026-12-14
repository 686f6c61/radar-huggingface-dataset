# alphaedge-ai/whisper-small-dan-32768

## Resumen

`whisper-small-dan-32768` es una version recortada (trimmed) de `openai/whisper-small` desarrollada por el usuario `alphaedge-ai`, especializada en reconocimiento automatico del habla (ASR) en danes. El modelo aplica la tecnica de trimming de vocabulario para reducir el tamano del tokenizador de 51.865 a 32.768 tokens, lo que se traduce en una reduccion del 36,82% en el vocabulario y del 6,07% en el numero total de parametros (de 241.734.912 a 227.068.416), manteniendo la arquitectura original de Whisper.

El modelo resuelve el problema del sobredimensionamiento del vocabulario multilingue de Whisper cuando solo se necesita un idioma concreto: al eliminar los tokens poco frecuentes en danes, se reduce la huella de memoria y el tamano del checkpoint (0,5 GB en el repositorio) sin reentrenar los pesos del encoder ni del decoder. Es relevante para despliegues en produccion con restricciones de memoria o latencia donde el idioma de entrada esta acotado a danes.

La arquitectura subyacente es la de Whisper small (transformer encoder-decoder con encoder de audio y decoder autoregresivo), con 227 millones de parametros y licencia Apache 2.0. El modelo esta pensado exclusivamente para danes y no se recomienda su uso en otros idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper small) |
| Parametros totales | 227.068.416 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (Whisper procesa ventanas de audio de 30 segundos) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | danes (da) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de `openai/whisper-small`: un encoder que procesa espectrogramas Mel de audio de 16 kHz en ventanas de 30 segundos y un decoder autoregresivo que genera tokens de texto. No se ha reentrenado el modelo desde cero; se ha aplicado trimming sobre el vocabulario del tokenizador, eliminando los tokens no relevantes para danes y conservando 32.768 tokens.

El proceso de seleccion de tokens se realizo mediante mineria sobre 200.000 textos del dataset `lbourdois/fineweb-2-trimming`, que determina que tokens del vocabulario original son prescindibles para el idioma objetivo. No se dispone de informacion sobre datos de entrenamiento adicionales, ajuste fino, RLHF ni tecnicas de optimizacion como decodificacion especulativa.

## Capacidades

- Reconocimiento automatico del habla en danes (transcripcion de audio a texto).
- Procesamiento de audio a 16 kHz en ventanas de 30 segundos, segun el formato estandar de Whisper.
- Integracion con la libreria `transformers` mediante `AutoModelForSpeechSeq2Seq`, `AutoProcessor` y el pipeline `automatic-speech-recognition`.
- Compatible con endpoints de Hugging Face (tag `endpoints_compatible`).
- No dispone de soporte multilingue: el recorte del vocabulario elimina tokens de otros idiomas y degrada su rendimiento fuera del danes.
- No se documentan capacidades de tool calling, agentes, vision, audio generativo ni modo de razonamiento.

## Casos de uso

- Transcripcion de reuniones y llamadas en danes: el modelo puede procesar audio de 16 kHz y generar transcripciones en tiempo casi real, con una huella de memoria reducida respecto al Whisper small original, lo que facilita su despliegue en servidores modestos.
- Subtitulado automatico de contenido audiovisual danes: integrado en un pipeline de `transformers`, permite generar subtitulos para videos en danes sin cargar el vocabulario multilingue completo.
- Atencion al cliente por voz en danes: el modelo puede transcribir llamadas o mensajes de voz de usuarios daneses para alimentar un sistema de analisis o enrutamiento posterior, aprovechando el menor consumo de memoria.
- Archivado y busqueda de audio historico en danes: permite transcribir grabaciones para indexarlas y hacerlas consultables por texto, con un checkpoint de 0,5 GB facil de almacenar y distribuir.
- Investigacion en ASR para lenguas minoritarias: sirve como base para experimentos de trimming y evaluacion de tecnicas de reduccion de vocabulario en danes, replicables a otros idiomas.
- Despliegue en dispositivos con recursos limitados: al reducir el vocabulario y el numero de parametros, el modelo es adecuado para entornos con restricciones de RAM o VRAM donde el Whisper small completo no cabe con holgura.
- Generacion de datos etiquetados en danes: puede usarse para transcribir corpus de audio y construir datasets de entrenamiento o evaluacion para otros modelos de habla en danes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 227 millones de parametros en precision completa (fp32) el modelo ocupa aproximadamente 0,9 GB, y en fp16 aproximadamente 0,45 GB, a lo que hay que sumar el overhead de activaciones y del feature extractor.
- GPU recomendadas: no disponible en la informacion proporcionada; por tamano, el modelo es compatible con GPUs consumer de gama media y alta (por ejemplo, RTX 3060, RTX 4090) y con GPUs de datacenter (A100, H100) sin necesidad de estas ultimas.
- Cabe en GPU consumer: si, por su tamano reducido (227 millones de parametros) es apto para GPUs consumer con al menos 2-4 GB de VRAM disponible.
- Opciones de despliegue: `transformers` (pipeline `automatic-speech-recognition`), endpoints de Hugging Face; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| alphaedge-ai/whisper-small-dan-32768 | 227.068.416 | 32.768 tokens | no disponible (ventanas de 30 s) | danes | apache-2.0 | Hugging Face |
| openai/whisper-small | 241.734.912 | 51.865 tokens | no disponible (ventanas de 30 s) | multilingue | apache-2.0 | Hugging Face |
| whisper-small recortado a otros idiomas (misma tecnica) | ~227 M | 32.768 tokens | no disponible (ventanas de 30 s) | idioma objetivo | apache-2.0 | Hugging Face |

El modelo comparado mas directo es `openai/whisper-small`, del que deriva: comparte arquitectura y licencia, pero reduce el vocabulario un 36,82% y los parametros un 6,07%, a cambio de perder soporte multilingue. No se dispone de datos de benchmarks que permitan comparar el rendimiento en danes frente al modelo original.

## Limitaciones y advertencias

- El recorte del vocabulario elimina tokens de otros idiomas, por lo que el rendimiento fuera del danes puede degradarse significativamente; no debe usarse como modelo multilingue.
- No se han publicado benchmarks que confirmen que el rendimiento en danes sea equivalente al de `openai/whisper-small`; la model card indica que "deberia" comportarse de forma similar, pero no lo garantiza.
- Riesgo de alucinacion y errores de transcripcion inherente a los modelos Whisper, especialmente en audio con ruido, acentos marcados o vocabulario tecnico.
- La longitud de contexto efectiva no esta documentada en la informacion disponible; Whisper trabaja con ventanas de 30 segundos y no se especifica el comportamiento en audios mas largos.
- Licencia Apache 2.0: permite uso comercial y modificacion, pero no se documentan restricciones adicionales del autor.
- El modelo tiene 19 descargas y 0 likes en el momento de la consulta, lo que indica una validacion comunitaria muy limitada; conviene evaluarlo en el caso de uso concreto antes de llevarlo a produccion.
- No se documentan tipos de cuantizacion ni formatos alternativos (GGUF, ONNX), lo que limita las opciones de despliegue en entornos sin `transformers`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/whisper-small-dan-32768
- Modelo base: https://huggingface.co/openai/whisper-small
- Dataset de mineria: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper de Whisper: https://arxiv.org/abs/2212.04356
