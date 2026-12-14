# alphaedge-ai/whisper-small-bos-16384

## Resumen

`whisper-small-bos-16384` es una version recortada (trimmed) de `openai/whisper-small` optimizada para bosnio, desarrollada por el usuario alphaedge-ai. Se ha obtenido mediante reduccion del vocabulario del tokenizador original: pasa de 51.865 a 16.384 tokens, lo que reduce el numero de parametros del modelo en un 11,27% (de 241.734.912 a 214.485.504 parametros) y disminuye su huella de memoria.

El modelo mantiene la arquitectura encoder-decoder transformer propia de Whisper, orientada a reconocimiento automatico del habla (ASR), y conserva la licencia Apache 2.0 del modelo base. Su interes practico reside en que permite desplegar un sistema ASR para bosnio con menos memoria y un tokenizador mas compacto, a costa de perder cobertura en otros idiomas.

El recorte se realizo minando 200.000 textos del dataset `lbourdois/fineweb-2-trimming` para identificar los tokens relevantes del bosnio. El resultado es un modelo pequeno (0,4 GB en el repositorio), compatible con la libreria `transformers` y con el pipeline de `automatic-speech-recognition`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder transformer (Whisper) |
| Parametros totales | 214.485.504 (original: 241.734.912) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s propia de Whisper) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | bosnio (bs) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de `openai/whisper-small`: un transformer encoder-decoder entrenado por OpenAI para reconocimiento automatico del habla con supervision debil a gran escala (paper arXiv:2212.04356). No se ha reentrenado la red; la unica modificacion es el recorte del vocabulario del tokenizador de 51.865 a 16.384 tokens, lo que elimina las filas correspondientes de la matriz de embeddings y reduce el tamano total en un 11,27%.

La seleccion de tokens se realizo mediante la tecnica de trimming descrita en el blog de Hugging Face "Introduction to Trimming", usando 200.000 textos del dataset `lbourdois/fineweb-2-trimming` para determinar que tokens son relevantes para el bosnio. No se dispone de informacion sobre fases adicionales de ajuste fino, RLHF o DPO en la model card.

## Capacidades

- Reconocimiento automatico del habla (transcripcion) en bosnio.
- Traduccion de audio a texto (tarea `translate` de Whisper, aunque el modelo esta optimizado para transcripcion en bosnio).
- Procesamiento de audio a 16 kHz mediante el feature extractor de Whisper.
- Integracion directa con el pipeline `automatic-speech-recognition` de `transformers`.
- Compatibilidad con endpoints de Hugging Face (tag `endpoints_compatible`).
- No incluye soporte de tool calling, agentes, vision ni audio generativo; es un modelo puramente ASR.

## Casos de uso

- Transcripcion de reuniones y llamadas en bosnio: el modelo convierte audio de 16 kHz en texto con un pipeline de `transformers`, adecuado para actas automaticas o subtitulado interno.
- Subtitulado de contenido audiovisual en bosnio: al ser un modelo pequeno (0,4 GB), puede ejecutarse en servidores modestos para generar subtitulos en lotes.
- Atencion al cliente con voz en bosnio: integrado en un sistema de telefonia o VoIP, permite transcribir llamadas para analitica o para alimentar un chatbot posterior.
- Archivado y busqueda de audio: transcripcion masiva de grabaciones historicas o podcasts en bosnio para indexarlas y hacerlas buscables.
- Sistemas de accesibilidad: generacion de transcripciones en tiempo casi real para personas con discapacidad auditiva en entornos de habla bosnia.
- Pipelines de datos para entrenamiento: generacion de transcripciones de corpus de audio bosnio para construir datasets de texto o pares audio-texto.
- Despliegue en el borde (edge): su reducido tamano y su compatibilidad con `transformers` permiten ejecutarlo en CPUs o GPUs de gama baja para aplicaciones locales sin conexion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision fp32 (214 M de parametros); aproximadamente 0,5 GB en fp16.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) o incluso CPU; tambien A100/H100 si se despliega en lote junto con otros modelos.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 1 GB de VRAM, y en CPU con rendimiento aceptable para uso no intensivo.
- Opciones de despliegue: `transformers` (pipeline `automatic-speech-recognition`), Hugging Face Inference Endpoints; no se mencionan integraciones con vLLM, llama.cpp u Ollama (no aplicables a Whisper).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto audio | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| whisper-small-bos-16384 | 214.485.504 | 30 s (Whisper) | bosnio | Apache 2.0 | Hugging Face |
| openai/whisper-small | 241.734.912 | 30 s (Whisper) | multilingue | Apache 2.0 | Hugging Face |
| whisper-small (otras variantes trimmed) | no disponible | 30 s (Whisper) | segun idioma | Apache 2.0 | Hugging Face |

El modelo comparado mas directo es `openai/whisper-small`, del que deriva: comparte arquitectura y licencia, pero el recorte reduce el vocabulario en un 68,41% y los parametros en un 11,27%, a cambio de perder cobertura multilingue. No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- El recorte del vocabulario elimina tokens poco frecuentes en bosnio; el modelo puede degradarse significativamente en otros idiomas distintos del bosnio.
- No se han publicado benchmarks que confirmen que el rendimiento en bosnio sea equivalente al del modelo original; la model card indica que "deberia" comportarse de forma similar, pero no lo garantiza.
- Riesgo de alucinacion propio de los modelos Whisper en segmentos de audio con ruido, silencios o habla no bosnia.
- La longitud de contexto de audio esta limitada a la ventana estandar de Whisper (30 s por segmento); audios mas largos requieren troceado previo.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin restricciones copyleft, pero se recomienda revisar las obligaciones de la licencia del modelo base.
- El modelo tiene muy pocas descargas (25) y ningun "like", por lo que no hay evidencia comunitaria de calidad en produccion.
- No se especifican tecnicas de cuantizacion soportadas; el despliegue en `transformers` asume pesos safetensors en fp32/fp16.
- El campo `base_model_relation: quantized` en la model card puede resultar confuso: el recorte no es una cuantizacion numerica clasica, sino una reduccion estructural del vocabulario.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/whisper-small-bos-16384
- Modelo base: https://huggingface.co/openai/whisper-small
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog "Introduction to Trimming": https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper de Whisper: https://arxiv.org/abs/2212.04356
