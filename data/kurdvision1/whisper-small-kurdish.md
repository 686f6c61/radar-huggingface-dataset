# kurdvision1/whisper-small-kurdish

## Resumen

whisper-small-kurdish es un ajuste fino (fine-tuning) del modelo openai/whisper-small para reconocimiento automatico del habla (ASR) en kurdo. Lo publica el usuario kurdvision1 en Hugging Face y esta disenado para transcribir audio en las dos variantes principales del kurdo: sorani (ckb) y kurmanji (kmr). El modelo parte de la arquitectura Whisper Small de OpenAI, un transformer encoder-decoder con unos 244 millones de parametros, y hereda su enfoque multitarea de transcripcion y traduccion.

El modelo resuelve un nicho concreto: la ausencia de sistemas ASR de calidad para lenguas kurdas, que estan poco representadas en los corpus de entrenamiento de los modelos multilingues generalistas. Al estar basado en Whisper Small, ofrece un equilibrio entre precision y requisitos de computo moderados, lo que permite desplegarlo en GPU de consumo.

Es relevante porque amplia la cobertura linguistica del ecosistema Whisper hacia una lengua de mas de 20 millones de hablantes y porque su licencia MIT facilita su integracion en productos comerciales. No obstante, el repositorio tiene un acceso restringido (gated) y no presenta descargas ni likes en el momento de la consulta, lo que sugiere un proyecto incipiente o de uso interno.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper Small) |
| Parametros totales | Aproximadamente 244 millones (heredados de openai/whisper-small) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 30 segundos de audio por ventana (caracteristica estandar de Whisper) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Kurdo sorani (ckb) y kurdo kurmanji (kmr) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de openai/whisper-small, que emplea una arquitectura transformer encoder-decoder disenada especificamente para tareas de speech-to-text. El encoder procesa espectrogramas de audio de 30 segundos y el decoder genera tokens de texto de forma autorregresiva. Whisper incorpora ademas tokens especiales para tareas como transcripcion, traduccion e identificacion de idioma.

No se dispone de informacion detallada sobre el proceso de entrenamiento: no se indica el numero de horas de audio utilizadas, la composicion del dataset, ni si se aplicaron tecnicas de aumento de datos, regularizacion o ajuste de hiperparametros especificos. Tampoco se documenta si hubo evaluacion intermedia o validacion por variante dialectal. La unica informacion disponible es que se trata de un fine-tuning del checkpoint base de Whisper Small y que el repositorio incluye logs de TensorBoard, lo que sugiere que se registro el proceso de entrenamiento aunque no se publican los resultados.

## Capacidades

- Transcripcion automatica de audio en kurdo sorani (ckb) y kurmanji (kmr).
- Deteccion de idioma entre las variantes kurdas entrenadas (limitada a las dos lenguas del modelo).
- Generacion de transcripciones con marcas de tiempo a nivel de segmento (capacidad heredada de Whisper).
- Procesamiento de audio de hasta 30 segundos por ventana, con posibilidad de encadenar ventanas para audios mas largos.
- No se documenta soporte de tool calling, function calling ni capacidades de agente.
- No se documenta modo de razonamiento extendido ni etiquetas think.
- No se documenta soporte multimodal mas alla del audio de entrada.

## Casos de uso

- Transcripcion de reuniones y entrevistas en kurdo: el modelo puede convertir grabaciones de audio en texto para actas o subtitulos, aprovechando la ventana de 30 segundos por segmento y el encadenamiento de ventanas para audios largos.
- Subtitulado de contenido audiovisual kurdo: util para plataformas de video que necesitan generar subtitulos automaticos en sorani o kurmanji, con marcas de tiempo por segmento.
- Atencion al ciudadano en administraciones con poblacion kurda: permite transcribir llamadas o mensajes de voz para su posterior clasificacion o derivacion, siempre que se combine con un sistema de traduccion o comprension posterior.
- Investigacion linguistica y creacion de corpus: facilita la generacion de transcripciones para estudios sociolinguisticos o para ampliar corpus de texto kurdo a partir de fuentes orales.
- Accesibilidad para personas con discapacidad auditiva: conversion de audio kurdo a texto en tiempo casi real en aplicaciones de asistencia.
- Archivado de patrimonio oral: digitalizacion y transcripcion de grabaciones historicas o culturales en kurdo para su catalogacion y busqueda.
- Integracion en pipelines de ASR multilingues: como componente especializado para el tramo kurdo dentro de un sistema que detecte idioma y derive a modelos especificos por lengua.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): aproximadamente 1 GB para los pesos, mas overhead de activaciones y buffers de audio; en la practica, entre 1,5 y 2 GB.
- VRAM estimada en fp16/bf16: alrededor de 0,5 GB para pesos, con un total tipico de 1 a 1,5 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona en RTX 3060, RTX 4060, RTX 4090, A100, H100, entre otras.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna con 4 GB o mas de VRAM.
- Opciones de despliegue: transformers (pipeline automatic-speech-recognition), faster-whisper, whisper.cpp, vLLM (con soporte de audio), TGI (segun version), Ollama (si se convierte a GGUF compatible).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kurdvision1/whisper-small-kurdish | ~244 M | 30 s por ventana | ckb, kmr | MIT | Gated en Hugging Face |
| openai/whisper-small | ~244 M | 30 s por ventana | Multilingue (99 idiomas, kurdo no incluido de forma especifica) | MIT | Publico |
| openai/whisper-medium | ~769 M | 30 s por ventana | Multilingue | MIT | Publico |
| whisper-large-v3 | ~1.550 M | 30 s por ventana | Multilingue ampliado | MIT | Publico |

La principal ventaja de whisper-small-kurdish frente a los Whisper originales es la especializacion en kurdo, lengua que no esta cubierta de forma fiable por los checkpoints multilingues de OpenAI. Frente a whisper-medium o whisper-large-v3, ofrece menores requisitos de computo a costa de una capacidad general menor, pero con ajuste especifico al dominio linguistico objetivo.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan, pero al estar entrenado con un dataset no especificado, puede heredar sesgos de las fuentes de audio utilizadas (dialectos, genero, edad, acentos regionales).
- Riesgo de alucinacion: Whisper es conocido por generar texto plausible en segmentos de silencio o ruido; este riesgo persiste en el fine-tuning y no se documenta mitigacion.
- Limitaciones de contexto: la ventana de 30 segundos por segmento obliga a encadenar ventanas para audios largos, lo que puede introducir errores en las fronteras entre segmentos.
- Limitaciones de idioma: solo cubre ckb y kmr; no se garantiza soporte para otras variantes del kurdo (p. ej., kurdo del sur, laki, zazaki) ni para mezclas de codigo con arabe, turco o persa.
- Restricciones de licencia: licencia MIT, permite uso comercial con atribucion; sin embargo, el acceso al repositorio esta restringido (gated) y requiere aceptar condiciones en Hugging Face, lo que anade una dependencia de la plataforma para la distribucion.
- Caveat de produccion: no hay benchmarks publicados ni informes de evaluacion, por lo que no se recomienda su despliegue en produccion sin una validacion propia con datos representativos del dominio objetivo.
- El repositorio no presenta descargas ni likes, lo que indica ausencia de validacion por parte de la comunidad; conviene tratar el modelo como experimental.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kurdvision1/whisper-small-kurdish
- Modelo base: https://huggingface.co/openai/whisper-small
- Repositorio oficial de Whisper (OpenAI): https://github.com/openai/whisper
- Paper de Whisper: https://arxiv.org/abs/2212.04356
