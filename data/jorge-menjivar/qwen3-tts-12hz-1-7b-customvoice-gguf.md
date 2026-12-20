# jorge-menjivar/Qwen3-TTS-12Hz-1.7B-CustomVoice-GGUF

## Resumen

Qwen3-TTS-12Hz-1.7B-CustomVoice-GGUF es la conversion a formato GGUF del modelo de sintesis de voz Qwen3-TTS-12Hz-1.7B-CustomVoice de Qwen (Alibaba Cloud), realizada por el usuario jorge-menjivar. Se trata de un modelo text-to-speech de 1.733.157.888 parametros que genera audio a una frecuencia de muestreo de 12 Hz en el dominio de tokens de codec, con soporte para nueve voces integradas (serena, vivian, uncle_fu, ryan, aiden, ono_anna, sohee, eric y dylan) seleccionables mediante tokens de hablante o instrucciones opcionales.

La relevancia de esta publicacion radica en que permite ejecutar el modelo en llama.cpp, tanto en CPU como en GPU, sin necesidad de un stack de inferencia propietario. La conversion separa el modelo en dos ficheros: un "talker" (modelo de texto cuantizado a Q4_K_M) y un fichero `mmproj` en BF16 que contiene el predictor de codigos y el decodificador de codec (code2wav). El autor verifico la calidad del resultado comparando el word error rate frente a los pesos originales con faster-whisper large-v3-turbo, obteniendo resultados equivalentes dentro del margen de ruido.

El modelo se distribuye bajo licencia Apache 2.0, la misma que el modelo base, y esta pensado para aplicaciones de sintesis de voz con voces predefinidas y control mediante instrucciones, no para clonacion de voz arbitraria (esa variante corresponde a otros checkpoints de la familia Qwen3-TTS).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de texto (talker) con predictor de codigos y decodificador de codec (code2wav); salida a 12 Hz en tokens de codec |
| Parametros totales | 1.733.157.888 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Talker en Q4_K_M (169 tensores Q4_K, 29 Q6_K, 113 F32); mmproj en BF16/F16/F32 |
| Idiomas soportados | No disponible (la model card menciona uso con `--tts-lang english` en el ejemplo de llama-tts) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (dos ficheros: talker + mmproj) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura de la familia Qwen3-TTS en su variante CustomVoice, que combina un modelo de lenguaje ("talker") que procesa texto y tokens de habla, un predictor de codigos y un decodificador de codec que convierte los tokens de codec en audio a 12 Hz. La variante CustomVoice dispone de nueve voces integradas controladas por tokens de hablante (por ejemplo `<|spk_vivian|>`) y por una instruccion opcional que modula el estilo de la locucion.

La conversion a GGUF se realizo con llama.cpp en el commit `b8d32bd`, aplicando una correccion en `conversion/qwen3tts.py` para checkpoints sin speaker encoder (CustomVoice y VoiceDesign), que escribe unicamente el lado de generacion (predictor de codigos y decodificador de codec). El talker se cuantizo con `llama-quantize` en Q4_K_M estandar, sin importance matrix: el autor probo una version con imatrix generada a partir de texto generico y la descarto porque empeoraba el word error rate y producia frases corruptas, dado que el talker procesa texto y tokens de habla conjuntamente. El fichero `mmproj` se mantiene a precision completa (171 tensores F32, 102 BF16, 29 F16), con F16 o F32 forzados en kernels de convolucion y en el `ffn_down` del predictor de codigos. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO.

## Capacidades

- Sintesis de voz (text-to-speech) a partir de texto, con salida de audio a 12 Hz en tokens de codec.
- Nueve voces integradas: serena, vivian, uncle_fu, ryan, aiden, ono_anna, sohee, eric y dylan, seleccionables mediante tokens de hablante en el vocabulario.
- Control de estilo mediante instruccion opcional junto con la eleccion de hablante.
- Ejecucion en llama.cpp mediante la herramienta `llama-tts`, con soporte de CPU y descarga del `mmproj` en GPU.
- Compatibilidad con endpoints (tag `endpoints_compatible` en el Hub).
- No soporta clonacion de voz arbitraria (esa capacidad corresponde a otras variantes de la familia, no a CustomVoice).
- No se documentan capacidades de tool calling, agentes, vision ni audio de entrada.

## Casos de uso

- Narracion de articulos y contenido editorial: el modelo permite generar audio con una de las nueve voces integradas y ajustar el estilo mediante instruccion, lo que resulta adecuado para producir versiones en audio de posts de blog o newsletters sin infraestructura de TTS en la nube.
- Asistentes de voz en aplicaciones de escritorio: al ejecutarse en llama.cpp con el talker en Q4_K_M (aproximadamente 1 GB) y el mmproj en BF16 (aproximadamente 677 MB), puede integrarse en aplicaciones locales que necesiten respuestas habladas sin depender de APIs externas.
- Sistemas de accesibilidad: conversion de texto a voz para lectores de pantalla o interfaces para personas con discapacidad visual, aprovechando la licencia Apache 2.0 para distribuir la aplicacion.
- Generacion de audiolibros y podcast sinteticos: la disponibilidad de varias voces permite alternar narradores en un mismo contenido y controlar el tono mediante instrucciones.
- Prototipado de interfaces conversacionales: equipos que desarrollan agentes de voz pueden integrar el modelo en pipelines de prueba para evaluar latencia y calidad antes de pasar a un servicio gestionado.
- Educacion y aprendizaje de idiomas: generacion de material de escucha con voces consistentes y control de estilo, util para crear ejercicios de pronunciacion o dictados.
- Pruebas de integracion en CI: al ser un fichero GGUF pequeno y determinista en su carga, puede usarse en tests automaticos que verifiquen que el pipeline de audio produce salidas validas (por ejemplo, transcripcion con Qwen3-ASR como en las comprobaciones del autor).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible, ya que se trata de un modelo text-to-speech y no de un modelo de lenguaje general. El autor documenta dos comprobaciones cualitativas:

| Comprobacion | Resultado |
|---|---|
| `llama-tts` en CPU con una frase en ingles | Qwen3-ASR-1.7B transcribio la salida palabra por palabra |
| Runtime separado con 30 frases en ingles (talker en CPU/GPU, mmproj en GPU) | Word error rate con faster-whisper large-v3-turbo equivalente al de los pesos originales dentro del margen de ruido; voz coincidente por similitud de speaker embedding |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,7 GB en total (talker Q4_K_M de unos 1,04 GB + mmproj BF16 de unos 677 MB), mas overhead de contexto y buffers de audio.
- GPU recomendadas: cualquier GPU consumer con al menos 2-3 GB de VRAM libre (por ejemplo, RTX 3060, RTX 4060, RTX 4090); tambien funciona en CPU, como demuestra la comprobacion del autor con `llama-tts`.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna con 4 GB o mas de VRAM; el talker puede residir en CPU y el mmproj en GPU.
- Opciones de despliegue: llama.cpp (`llama-tts`), con soporte de `--mmproj`; el tag `endpoints_compatible` sugiere compatibilidad con endpoints de inferencia, aunque no se detalla el runtime concreto.
- Latencia y throughput estimados: no disponibles; el autor no publica cifras de latencia ni de tiempo real factor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3-TTS-12Hz-1.7B-CustomVoice-GGUF (este) | 1.733.157.888 | No disponible | GGUF (talker + mmproj) | Apache 2.0 | Conversion comunitaria para llama.cpp; 9 voces integradas |
| Qwen/Qwen3-TTS-12Hz-1.7B-CustomVoice | 1.733.157.888 | No disponible | Pesos originales (safetensors) | Apache 2.0 | Modelo base oficial de Qwen; requiere stack propio |
| ggml-org/Qwen3-TTS-12Hz-1.7B-Base-GGUF | No disponible | No disponible | GGUF (talker + mmproj) | Apache 2.0 | Variante Base convertida por ggml-org; misma disposicion de tensores segun el autor |
| Otras variantes Qwen3-TTS (VoiceDesign, etc.) | No disponible | No disponible | No disponible | Apache 2.0 | No se dispone de datos detallados en la informacion proporcionada |

## Limitaciones y advertencias

- Es una conversion comunitaria: no esta hecha por el equipo de Qwen ni afiliada a el; los cambios respecto al original se limitan a la conversion a GGUF y la cuantizacion descritas.
- La cuantizacion Q4_K_M introduce perdida de precision en el talker; el autor verifico que el word error rate se mantiene dentro del ruido frente a los pesos originales, pero no se garantiza equivalencia en todos los idiomas o estilos.
- En el commit de llama.cpp usado, `llama-tts` no ofrece opcion para seleccionar una de las voces integradas; sin insertar los tokens de hablante en el vocabulario, el modelo elige una voz por su cuenta.
- La variante CustomVoice no soporta clonacion de voz arbitraria; para eso existen otras variantes de la familia.
- No se dispone de informacion sobre sesgos, idiomas soportados oficialmente ni riesgos de alucinacion en la sintesis (por ejemplo, omision o repeticion de palabras en textos largos).
- La licencia Apache 2.0 permite uso comercial, pero el usuario debe conservar el aviso de copyright de Alibaba Cloud incluido en el fichero LICENSE.
- El modelo requiere dos ficheros (talker y mmproj); usar solo uno produce fallos de carga.
- No hay datos publicados de latencia, throughput ni consumo de memoria en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jorge-menjivar/Qwen3-TTS-12Hz-1.7B-CustomVoice-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-1.7B-CustomVoice
- Conversion de referencia de ggml-org: https://huggingface.co/ggml-org/Qwen3-TTS-12Hz-1.7B-Base-GGUF
- Repositorio Qwen3-TTS: https://github.com/QwenLM/Qwen3-TTS
- Licencia Apache 2.0 del proyecto: https://github.com/QwenLM/Qwen3-TTS/blob/main/LICENSE
- Commit de llama.cpp usado: https://github.com/ggml-org/llama.cpp/commit/b8d32bd4fb5af838843a6616776b9a44dc3ac0b3
