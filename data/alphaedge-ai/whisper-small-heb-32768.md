# alphaedge-ai/whisper-small-heb-32768

## Resumen

`whisper-small-heb-32768` es una variante podada (trimmed) de `openai/whisper-small`, publicada por `alphaedge-ai`, especializada en reconocimiento automatico del habla (ASR) en hebreo. El modelo reduce el vocabulario del Whisper original de 51.865 a 32.768 tokens (un 36,82% menos), lo que se traduce en una reduccion del 6,07% en el numero total de parametros: de 241.734.912 a 227.068.416.

La poda se ha realizado con la metodologia de trimming descrita en el blog de Hugging Face, utilizando 200.000 textos del dataset `lbourdois/fineweb-2-trimming` para identificar los tokens relevantes para el hebreo. El resultado es un checkpoint de arquitectura Whisper encoder-decoder, compatible con `transformers` y con el pipeline `automatic-speech-recognition`, con una huella de memoria menor que el modelo base.

Es relevante porque demuestra una via practica de especializacion de modelos ASR multilingues para un solo idioma: se conserva el rendimiento esperado en hebreo mientras se reduce el coste de almacenamiento e inferencia. La contrapartida es que el modelo pierde cobertura para otros idiomas, ya que se han eliminado tokens poco frecuentes en la lengua objetivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (transformer encoder-decoder seq2seq para ASR) |
| Parametros totales | 227.068.416 (original: 241.734.912) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (Whisper procesa ventanas de audio de 30 s) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el tag `base_model:quantized` indica relacion de cuantizacion/poda respecto al base) |
| Idiomas soportados | hebreo (`he`) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

Datos adicionales del repositorio: tamano del repo 0,5 GB, libreria `transformers`, pipeline `automatic-speech-recognition`, 38 descargas, 0 likes, creado el 2026-05-29 y actualizado el 2026-12-14. Tamano de vocabulario: 32.768 tokens (original: 51.865).

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Whisper de `openai/whisper-small`: un encoder-decoder transformer disenado para transcripcion y traduccion de voz, que opera sobre espectrogramas Mel de 80 canales y ventanas de audio de 30 segundos a 16 kHz. No se ha reentrenado la red: la intervencion consiste en reducir el vocabulario del tokenizer y recortar las filas/columnas correspondientes de las matrices de embedding y de la capa de salida.

La seleccion de tokens se hizo mediante mineria sobre 200.000 textos del dataset `lbourdois/fineweb-2-trimming`, conservando los 32.768 tokens mas relevantes para el hebreo. El modelo base es `openai/whisper-small` y la relacion declarada en el Hub es `quantized` (poda de vocabulario). No se documentan en la informacion disponible detalles sobre RLHF, DPO ni datos de audio de entrenamiento adicionales; el entrenamiento original de Whisper se describe en el paper arXiv:2212.04356 (Radford et al., 2022).

## Capacidades

- Reconocimiento automatico del habla (transcripcion) en hebreo.
- Pipeline `automatic-speech-recognition` de `transformers`, con `language="hebrew"` y `task="transcribe"`.
- Entrada de audio a 16 kHz (requiere remuestreo, por ejemplo con `librosa.load(..., sr=16000)`).
- Compatible con endpoints de Hugging Face (`endpoints_compatible`) y con la region `eu`.
- No se documentan capacidades de traduccion, tool calling, agentes, vision ni audio mas alla de ASR en la informacion disponible.
- El modelo base Whisper soporta tareas de traduccion y deteccion de idioma, pero tras la poda de vocabulario el rendimiento fuera del hebreo no esta garantizado.

## Casos de uso

- Transcripcion de reuniones y llamadas en hebreo: el modelo convierte audio de 16 kHz en texto mediante el pipeline de ASR, con una huella de memoria un 6,07% menor que `whisper-small`, lo que facilita su despliegue en servidores modestos.
- Subtitulado automatico de contenido audiovisual en hebreo: se procesa el audio por ventanas de 30 s y se generan transcripciones que pueden sincronizarse como subtitulos.
- Atencion al cliente en hebreo: transcripcion de grabaciones o llamadas para su posterior analisis, clasificacion o indexacion, aprovechando que el vocabulario esta optimizado para la lengua objetivo.
- Archivado y busqueda de audio en hebreo: conversion de archivos de audio historicos a texto para construir indices de busqueda o bases documentales.
- Integracion en pipelines de accesibilidad: generacion de transcripciones en tiempo casi real para personas con discapacidad auditiva en entornos de habla hebrea.
- Prototipado en el borde (edge) o en contenedores ligeros: al reducir el tamano del checkpoint a 0,5 GB y los parametros a 227 M, es adecuado para entornos con VRAM o RAM limitadas donde `whisper-small` completo resultaria mas costoso.
- Evaluacion comparativa de tecnicas de trimming: util como referencia para medir el impacto de la poda de vocabulario en un idioma concreto frente al modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo indica que el modelo "deberia rendir de forma similar al original" en hebreo, sin cifras de WER ni comparaciones cuantitativas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 227 M de parametros en safetensors (repo de 0,5 GB), la inferencia en fp32 ronda los 0,9 GB de pesos, y en fp16/bf16 aproximadamente 0,45 GB, mas el overhead de activaciones y del feature extractor.
- GPU recomendadas: no disponible en la informacion proporcionada; por tamano, el modelo es apto para GPU consumer (por ejemplo, RTX 3060, RTX 4070, RTX 4090) y para GPU de datacenter (A100, H100) sin necesidad de estas ultimas.
- Cabe en GPU consumer: si, dado el tamano reducido del checkpoint (0,5 GB en el repositorio).
- Opciones de despliegue: `transformers` (pipeline `automatic-speech-recognition`), endpoints de Hugging Face (`endpoints_compatible`). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| `alphaedge-ai/whisper-small-heb-32768` | 227.068.416 | 32.768 | he | apache-2.0 | Version podada de whisper-small para hebreo |
| `openai/whisper-small` | 241.734.912 | 51.865 | multilingue | apache-2.0 | Modelo base original |
| `openai/whisper-base` | no disponible | no disponible | multilingue | apache-2.0 | Alternativa de menor tamano de la familia Whisper |

La comparativa se limita a los datos disponibles en la informacion proporcionada; no se dispone de cifras de rendimiento (WER) para comparar cualitativamente.

## Limitaciones y advertencias

- El modelo esta especializado en hebreo: al eliminar tokens poco frecuentes en esa lengua, el rendimiento en otros idiomas puede degradarse significativamente, segun advierte la propia model card.
- No se han publicado benchmarks que confirmen que el rendimiento en hebreo se mantiene respecto al modelo base; la afirmacion de la model card es cualitativa.
- Riesgo de alucinacion y errores de transcripcion inherente a los modelos ASR, especialmente con audio ruidoso o acentos no representados.
- Requiere audio remuestreado a 16 kHz; no hacerlo puede degradar la calidad de la transcripcion.
- Licencia Apache 2.0: permite uso comercial con las obligaciones de atribucion y aviso de cambios correspondientes.
- El modelo tiene un uso muy limitado en el Hub (38 descargas, 0 likes) y fue creado en 2026; no hay evidencia de validacion en produccion.
- No se documentan limitaciones de contexto mas alla de las ventanas de 30 s propias de Whisper.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/whisper-small-heb-32768
- Modelo base: https://huggingface.co/openai/whisper-small
- Dataset de mineria: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper de Whisper: https://arxiv.org/abs/2212.04356
