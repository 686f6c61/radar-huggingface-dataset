# ggufvault/Qwen3-TTS-12Hz-1.7B-CustomVoice-GGUF

## Resumen

Repositorio de cuantizaciones GGUF del modelo Qwen3-TTS-12Hz-1.7B-CustomVoice, publicado por el usuario ggufvault a partir del modelo original de Qwen (Qwen/Qwen3-TTS-12Hz-1.7B-CustomVoice). Se trata de un modelo de la familia Qwen3-TTS, orientado a síntesis de voz (text-to-speech) con control de voz personalizada y una frecuencia de operación de 12 Hz según indica el identificador del modelo.

La relevancia de este repositorio radica en que ofrece los pesos originales convertidos a formato GGUF mediante llama.cpp en cuatro niveles de cuantización K-Quant (Q8_0, Q6_K, Q5_K_M y Q4_K_M), lo que permite ejecutar el modelo en local con Ollama, llama.cpp, LM Studio, Jan o Open WebUI sin necesidad de GPU de gama alta. El archivo recomendado, Q4_K_M, ocupa 1,20 GB y requiere aproximadamente 1,8 GB de RAM o VRAM.

El modelo cuenta con 1.733.157.888 parámetros según los metadatos del Hub (la model card indica 1,92B), arquitectura Qwen3TTSForConditionalGeneration y licencia Apache 2.0. El repositorio tiene 5,9 GB de tamaño total y 1.762 descargas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3TTSForConditionalGeneration (qwen3_tts) |
| Parametros totales | 1.733.157.888 (metadatos del Hub); 1,92B segun la model card |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el ejemplo de llama.cpp usa -c 8192) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quant estatico via llama.cpp) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La arquitectura declarada es Qwen3TTSForConditionalGeneration, correspondiente al tipo de modelo qwen3_tts. El pipeline del Hub aparece etiquetado como text-generation, aunque las etiquetas del repositorio incluyen text-to-speech y el nombre del modelo indica que se trata de un sistema TTS con control de voz personalizada a 12 Hz. La model card no detalla el numero de capas, dimensiones ocultas, mecanismo de atencion ni el codemificador de audio empleado.

No se dispone de informacion sobre el corpus de entrenamiento del modelo original (numero de tokens, composicion del dataset, uso de RLHF o DPO). La model card de esta cuantizacion unicamente documenta el proceso de calibracion de los K-Quants: corpus "audio_speech_probes" (Audio-LLM & Neural TTS Prosody Corpus), con composicion "Speech Prosody + Codec Dialogue + Anchor", y parametros --chunks 40 --chunk 512 (aproximadamente 20.480 tokens de calibracion). La configuracion de generacion por defecto es temperature=0.9, top_p=1.0, top_k=50 y repetition_penalty=1.05.

## Capacidades

- Sintesis de voz (text-to-speech) con soporte de voz personalizada, segun el nombre y las etiquetas del modelo.
- Generacion de texto con plantilla ChatML (etiquetas im_start e im_end como tokens de parada).
- Soporte de tool calling / function calling segun la plantilla documentada en la model card.
- Control de prosodia, pausas, etiquetas de emocion y cadencias de dialogo mediante prompts, segun el corpus de calibracion empleado.
- Ejecucion local en llama.cpp, Ollama, LM Studio, Jan y Open WebUI.
- Compatibilidad con endpoints (etiqueta endpoints_compatible).
- Capacidades multilingues: no disponible.
- Modo thinking, vision o audio de entrada: no disponible.

## Casos de uso

- Narracion local de articulos y documentos: el modelo puede convertir texto en audio en equipos sin GPU dedicada gracias a los archivos Q4_K_M (1,20 GB) y Q5_K_M (1,35 GB), integrandose en scripts con llama-cli o la API OpenAI compatible de llama.cpp.
- Asistentes de voz en aplicaciones de escritorio: al ejecutarse en Ollama o LM Studio, permite generar respuestas habladas en local con control de prosodia mediante etiquetas de emocion y pausas incluidas en el prompt.
- Generacion de audiolibros y contenido formativo: la cuantizacion Q8_0 (1,85 GB) ofrece calidad casi identica a BF16, adecuada para producir audio de larga duracion por lotes.
- Prototipado de agentes conversacionales con voz: la plantilla ChatML con soporte de tool calling permite encadenar el TTS con herramientas externas en un mismo flujo de generacion.
- Doobles y dialogos sinteticos: el corpus de calibracion orientado a cadencias de dialogo y prosodia sugiere un uso adecuado para generar conversaciones multi-turno con marcas de pausa y emocion.
- Evaluacion de modelos TTS en investigacion: los cuatro niveles de cuantizacion permiten medir el impacto de la compresion en la calidad de la voz sin salir del ecosistema GGUF.
- Integracion en pipelines de CI/CD para pruebas de regresion de audio: el archivo Q4_K_M arranca con menos de 2 GB de memoria, lo que facilita su inclusion en runners de integracion continua.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Q8_0: archivo de 1,85 GB, minimo aproximado de 2,5 GB de RAM o VRAM.
- Q6_K: archivo de 1,51 GB, minimo aproximado de 2,1 GB de RAM o VRAM.
- Q5_K_M: archivo de 1,35 GB, minimo aproximado de 2,0 GB de RAM o VRAM.
- Q4_K_M: archivo de 1,20 GB, minimo aproximado de 1,8 GB de RAM o VRAM; recomendado como opcion por defecto.
- Cabe en cualquier GPU de consumo moderna (RTX 3060, RTX 4060, RTX 4090) e incluso en equipos solo con CPU y 4 GB de RAM.
- Opciones de despliegue: llama.cpp (llama serve, llama-cli), Ollama, LM Studio, Jan y Open WebUI; en el ejemplo de llama.cpp se usa -ngl 99 y -fa auto, es decir, todas las capas en GPU con atencion flash automatica.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ggufvault/Qwen3-TTS-12Hz-1.7B-CustomVoice-GGUF | 1,73B (1,92B segun model card) | no disponible | GGUF | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-TTS-12Hz-1.7B-CustomVoice | mismo modelo base | no disponible | safetensors (presumible) | Apache 2.0 | Hugging Face |
| Otros modelos TTS de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se ha proporcionado informacion sobre modelos comparables de otros fabricantes, por lo que la comparativa se limita al modelo base original y a la version cuantizada.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos del modelo base; al tratarse de un modelo TTS, puede heredar sesgos de voz y prosodia del corpus de entrenamiento original, no disponible en esta ficha.
- Riesgo de alucinacion: propio de los modelos generativos; en TTS puede manifestarse como artefactos de audio o prosodia incorrecta, especialmente en cuantizaciones agresivas como Q4_K_M.
- El pipeline del Hub figura como text-generation aunque el modelo es TTS; algunas herramientas puede que no detecten correctamente la tarea.
- Idiomas soportados no documentados; no se recomienda asumir cobertura multilingue.
- Longitud de contexto no publicada; el ejemplo de llama.cpp emplea 8192 tokens, pero no se confirma como maximo oficial.
- Licencia Apache 2.0: permite uso comercial, pero el modelo se distribuye sin garantias del autor original.
- El repositorio es una cuantizacion de terceros (ggufvault) y no una publicacion oficial de Qwen; la fidelidad de los pesos depende del proceso de conversion a llama.cpp.
- La model card emplea etiquetas think en la plantilla de chat; no se debe asumir compatibilidad con razonamiento extendido sin verificar el modelo base.
- En caso de archivos GGUF divididos en shards (00001-of-0000N), solo se debe pasar el primer shard al runtime.

## Enlaces

- Hugging Face: https://huggingface.co/ggufvault/Qwen3-TTS-12Hz-1.7B-CustomVoice-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-1.7B-CustomVoice
- Perfil del cuantizador: https://huggingface.co/ggufvault
- Archivo Q8_0: https://huggingface.co/ggufvault/Qwen3-TTS-12Hz-1.7B-CustomVoice-GGUF/resolve/main/Qwen3-TTS-12Hz-1.7B-CustomVoice-Q8_0.gguf
- Archivo Q6_K: https://huggingface.co/ggufvault/Qwen3-TTS-12Hz-1.7B-CustomVoice-GGUF/resolve/main/Qwen3-TTS-12Hz-1.7B-CustomVoice-Q6_K.gguf
- Archivo Q5_K_M: https://huggingface.co/ggufvault/Qwen3-TTS-12Hz-1.7B-CustomVoice-GGUF/resolve/main/Qwen3-TTS-12Hz-1.7B-CustomVoice-Q5_K_M.gguf
- Archivo Q4_K_M: https://huggingface.co/ggufvault/Qwen3-TTS-12Hz-1.7B-CustomVoice-GGUF/resolve/main/Qwen3-TTS-12Hz-1.7B-CustomVoice-Q4_K_M.gguf
- llama.cpp: https://github.com/ggml-org/llama.cpp
