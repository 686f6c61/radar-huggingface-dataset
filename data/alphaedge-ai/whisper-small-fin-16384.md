# alphaedge-ai/whisper-small-fin-16384

## Resumen

`whisper-small-fin-16384` es una version recortada (trimmed) del modelo de reconocimiento automatico del habla `openai/whisper-small`, publicada por `alphaedge-ai` y optimizada para el idioma fines (fi). Mediante la tecnica de trimming se ha reducido el vocabulario del tokenizador de 51.865 a 16.384 tokens, lo que elimina los tokens poco frecuentes en fines y reduce el numero total de parametros un 11,27%, pasando de 241.734.912 a 214.485.504.

El modelo conserva la arquitectura encoder-decoder transformer original de Whisper (Radford et al., 2022) y esta pensado para transcripcion de audio en fines con una huella de memoria menor que el modelo base. El repo pesa 0,4 GB en formato safetensors y se distribuye bajo licencia Apache 2.0, lo que permite uso comercial.

Es relevante ahora porque el recorte de vocabulario es una tecnica barata de especializacion por idioma que reduce el coste de despliegue en inferencia sin reentrenar el modelo desde cero, algo interesante para aplicaciones de ASR en fines en entornos con recursos limitados. El modelo fue creado el 29 de mayo de 2026 y actualizado el 14 de diciembre de 2026, con 28 descargas y 0 likes en el Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (encoder-decoder transformer) |
| Parametros totales | 214.485.504 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s, segun arquitectura Whisper) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada |
| Idiomas soportados | fines (fi) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Tamano del repo | 0,4 GB |
| Vocabulario | 16.384 tokens (reduccion del 68,41% frente a 51.865) |
| Modelo base | openai/whisper-small |

## Arquitectura y entrenamiento

El modelo parte de `openai/whisper-small`, un encoder-decoder transformer disenado para reconocimiento automatico del habla con ventanas de audio de 30 segundos y muestreo a 16 kHz. La innovacion respecto al base es el recorte del vocabulario: se seleccionaron los 16.384 tokens mas relevantes para fines a partir de 200.000 textos del dataset `lbourdois/fineweb-2-trimming`, eliminando los tokens poco usados en ese idioma. Este recorte reduce el tamano del embedding y de la capa de proyeccion de salida, lo que explica la reduccion del 11,27% en parametros totales.

No se ha realizado un reentrenamiento completo del modelo: la model card indica que el modelo recortado deberia comportarse de forma similar al original en fines, pero advierte de que puede rendir peor en otros idiomas porque se han eliminado tokens que no son frecuentes en el idioma seleccionado. No se proporcionan detalles sobre el proceso de ajuste fino, datos adicionales de entrenamiento ni tecnicas de RLHF o DPO.

## Capacidades

- Reconocimiento automatico del habla (ASR) en fines, con tarea de transcripcion configurable mediante `generate_kwargs={"language": "finnish", "task": "transcribe"}`.
- Transcripcion de audio muestreado a 16 kHz, tal como requiere la arquitectura Whisper.
- Compatible con la libreria `transformers` mediante `AutoModelForSpeechSeq2Seq`, `AutoProcessor` y el pipeline `automatic-speech-recognition`.
- Compatible con endpoints de inferencia del Hub (`endpoints_compatible`).
- No dispone de soporte de tool calling, agentes, vision ni audio mas alla de la transcripcion, al tratarse de un modelo ASR especializado.
- Capacidad multilingue limitada: solo fines; el resto de idiomas puede degradarse por la eliminacion de tokens.

## Casos de uso

- Transcripcion de reuniones y llamadas en fines: el modelo convierte audio de 16 kHz en texto con una huella de memoria reducida, adecuado para procesar grabaciones de forma local en servidores modestos.
- Subtitulado automatico de contenido audiovisual en fines: se puede integrar en un pipeline que trocea el audio en ventanas de 30 segundos y genera subtitulos con el pipeline de `transformers`.
- Atencion al cliente por voz en fines: transcripcion de llamadas entrantes para alimentar un sistema de analisis o enrutado, aprovechando que el modelo cabe en GPU de gama media.
- Archivado y busqueda de audio: transcripcion masiva de grabaciones para indexar contenido y permitir busqueda textual sobre audio historico.
- Accesibilidad: generacion de transcripciones para personas con discapacidad auditiva en contenidos en fines, con menor coste de despliegue que el modelo base.
- Investigacion en ASR de bajo recursos: como punto de partida para experimentos de trimming en otros idiomas o para comparar el impacto del recorte de vocabulario en la precision.
- Despliegue en el borde o en contenedores ligeros: el repo de 0,4 GB y los 214M de parametros permiten ejecutar el modelo en entornos con memoria limitada, siempre que se disponga de una implementacion compatible con Whisper.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo indica que el modelo recortado "deberia rendir de forma similar al original" en fines, sin cifras de WER ni comparativas numericas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 214M de parametros en fp32 el modelo ocupa aproximadamente 0,86 GB de pesos, y en fp16 aproximadamente 0,43 GB, mas el overhead de activaciones.
- GPU recomendadas: no disponible en la informacion proporcionada; por tamano, cabe en GPU consumer como RTX 3060, RTX 4060 o superiores, y en GPU de datacenter como A100 o H100 sin problemas.
- Cabe en GPU consumer: si, por el tamano reducido del modelo (0,4 GB en el repo).
- Opciones de despliegue: `transformers` (pipeline `automatic-speech-recognition`), endpoints de inferencia del Hub; no se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Contexto audio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alphaedge-ai/whisper-small-fin-16384 | 214.485.504 | 16.384 | 30 s (arquitectura Whisper) | apache-2.0 | Hugging Face |
| openai/whisper-small | 241.734.912 | 51.865 | 30 s (arquitectura Whisper) | apache-2.0 | Hugging Face |
| openai/whisper-base | no disponible en la informacion | no disponible | 30 s (arquitectura Whisper) | apache-2.0 | Hugging Face |

La comparativa se limita al modelo base y a la variante `whisper-base` de la misma familia; no se dispone de datos de benchmarks ni de otros modelos recortados para fines en la informacion proporcionada.

## Limitaciones y advertencias

- Rendimiento degradado en idiomas distintos del fines: la eliminacion de tokens no frecuentes en fines puede empeorar la transcripcion en otros idiomas.
- Riesgo de alucinacion: como todo modelo Whisper, puede generar texto plausible en segmentos de silencio o ruido; no se han publicado evaluaciones especificas para esta version recortada.
- Sin datos de benchmarks: no hay cifras de WER que confirmen la equivalencia con el modelo original en fines.
- Contexto de audio limitado a ventanas de 30 segundos por la arquitectura Whisper; para audios largos es necesario trocear y ensamblar.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda revisar las condiciones del modelo base y del dataset de mineria (`lbourdois/fineweb-2-trimming`).
- Modelo con muy poca traccion en el Hub (28 descargas, 0 likes), por lo que la validacion comunitaria es escasa.
- No se especifican tecnicas de cuantizacion ni formatos alternativos a safetensors, lo que puede limitar el despliegue en entornos que requieran GGUF u otros formatos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/whisper-small-fin-16384
- Modelo base: https://huggingface.co/openai/whisper-small
- Dataset de mineria: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog de introduccion a trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper de Whisper: https://arxiv.org/abs/2212.04356
