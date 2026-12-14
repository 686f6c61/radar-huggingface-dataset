# alphaedge-ai/whisper-small-guj-16384

## Resumen

`alphaedge-ai/whisper-small-guj-16384` es una version reducida de `openai/whisper-small`, el modelo de reconocimiento automatico del habla (ASR) de OpenAI publicado en 2022. El autor, alphaedge-ai, ha aplicado la tecnica de *trimming* de vocabulario para especializar el modelo en guyaratí (`gu`), recortando el vocabulario del tokenizador de 51.865 a 16.384 tokens. El resultado es un modelo un 11,27 % mas pequeno en numero de parametros (214.485.504 frente a 241.734.912) y con una huella de memoria menor, manteniendo la arquitectura encoder-decoder original de Whisper.

La relevancia de este modelo radica en que permite desplegar ASR en guyaratí con menos recursos que el modelo base, algo util en entornos con VRAM limitada o en despliegues en el borde. El coste de esta reduccion es una perdida de cobertura multilingue: al eliminar del vocabulario los tokens poco frecuentes en guyaratí, el modelo deja de ser adecuado para otros idiomas. La licencia es Apache 2.0 y los pesos se distribuyen en formato `safetensors` compatibles con la libreria `transformers`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (transformer encoder-decoder) |
| Parametros totales | 214.485.504 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s en Whisper) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion no documentada) |
| Idiomas soportados | guyaratí (`gu`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de `openai/whisper-small`: un transformer encoder-decoder disenado para transcripcion y traduccion de voz, con una ventana de audio de 30 segundos y un vocabulario de tokens BPE. Sobre esta base, alphaedge-ai ha aplicado el metodo de *trimming* descrito en el blog de Hugging Face "Introduction to Trimming", que consiste en minar los tokens realmente frecuentes en un corpus del idioma objetivo y eliminar del vocabulario los no utilizados. En este caso se usaron 200.000 textos del dataset `lbourdois/fineweb-2-trimming` para determinar que tokens conservar, reduciendo el vocabulario de 51.865 a 16.384 tokens (una reduccion del 68,41 %).

No se documenta en la informacion disponible si hubo reentrenamiento adicional tras el recorte, ni detalles sobre el proceso de ajuste fino, RLHF o datos de audio utilizados. La model card indica que el modelo recortado deberia rendir de forma similar al original en guyaratí, pero advierte que puede no funcionar bien en otros idiomas porque se eliminaron tokens poco usados en el idioma seleccionado.

## Capacidades

- Reconocimiento automatico del habla (ASR) en guyaratí, con transcripcion de audio de hasta 30 segundos por ventana.
- Tarea de transcripcion (`task: transcribe`) configurable mediante `generate_kwargs`.
- Compatible con el pipeline `automatic-speech-recognition` de `transformers`.
- Entrada de audio a 16 kHz (frecuencia de muestreo requerida por Whisper).
- No se documentan capacidades de traduccion, vision, tool calling ni agentes en la informacion disponible.
- Capacidad multilingue limitada al guyaratí tras el recorte de vocabulario.

## Casos de uso

- Transcripcion de audio en guyaratí en aplicaciones moviles o de borde: al ser un 11,27 % mas pequeno que `whisper-small`, reduce el consumo de memoria y facilita el despliegue en dispositivos con recursos limitados.
- Servicios de subtitulado para contenido en guyaratí: el modelo puede transcribir audio de hasta 30 segundos por segmento, adecuado para generar subtitulos de videos o podcasts en ese idioma.
- Integracion en pipelines de atencion al cliente en guyaratí: permite convertir grabaciones de llamadas en texto para su posterior analisis o indexacion.
- Investigacion en ASR de bajos recursos: sirve como punto de partida para experimentos de compresion de vocabulario y evaluacion del impacto del trimming en el rendimiento.
- Procesamiento por lotes de archivos de audio en guyaratí: con el pipeline de `transformers` se pueden transcribir grandes volumenes de audio en entornos con GPU modesta.
- Prototipado rapido de aplicaciones de voz en guyaratí: la licencia Apache 2.0 y el formato `safetensors` facilitan la integracion y el uso comercial sin restricciones adicionales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al tratarse de un modelo de ~214 M de parametros en safetensors (repo de 0,4 GB), la inferencia en precision completa requiere aproximadamente 1 GB de VRAM, y menos con cuantizacion.
- GPU recomendadas: no disponible en la informacion; por tamano, cabe en GPUs consumer como RTX 3060, RTX 4090 o incluso en CPU.
- Cabe en GPU consumer: si, por el tamano reducido del modelo.
- Opciones de despliegue: pipeline `automatic-speech-recognition` de `transformers`; no se documentan otras opciones como vLLM, llama.cpp u Ollama en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Idiomas | Licencia |
|---|---|---|---|---|
| `alphaedge-ai/whisper-small-guj-16384` | 214.485.504 | 16.384 | guyaratí | Apache 2.0 |
| `openai/whisper-small` | 241.734.912 | 51.865 | multilingue | Apache 2.0 |
| `openai/whisper-tiny` | no disponible | no disponible | multilingue | Apache 2.0 |

El modelo recortado es un 11,27 % mas pequeno que `whisper-small` y esta especializado en guyaratí, mientras que el original mantiene cobertura multilingue. No se dispone de datos de rendimiento comparativos en la informacion proporcionada.

## Limitaciones y advertencias

- El recorte de vocabulario elimina tokens poco frecuentes en guyaratí, por lo que el modelo puede degradarse en otros idiomas.
- No se han publicado benchmarks que confirmen el rendimiento en guyaratí frente al modelo original.
- Riesgo de alucinacion y errores de transcripcion inherente a los modelos Whisper, especialmente en audio ruidoso o con acentos.
- La ventana de audio esta limitada a 30 segundos por segmento; audios mas largos requieren segmentacion previa.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base `openai/whisper-small` tambien es Apache 2.0, por lo que no hay restricciones adicionales conocidas.
- No se documentan sesgos especificos ni datos de entrenamiento adicionales tras el trimming.

## Enlaces

- Hugging Face: https://huggingface.co/alphaedge-ai/whisper-small-guj-16384
- Modelo base: https://huggingface.co/openai/whisper-small
- Blog de trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Paper de Whisper: https://arxiv.org/abs/2212.04356
