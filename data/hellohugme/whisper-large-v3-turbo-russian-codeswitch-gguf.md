# hellohugme/whisper-large-v3-turbo-russian-codeswitch-gguf

## Resumen

`hellohugme/whisper-large-v3-turbo-russian-codeswitch-gguf` es una conversión cuantizada en formato GGUF del modelo `coriollon/whisper-large-v3-turbo-russian-codeswitch`, un ajuste fino de Whisper large-v3-turbo orientado al reconocimiento automático del habla en ruso con presencia frecuente de términos técnicos en inglés (code-switching). Lo publica el usuario de Hugging Face `hellohugme` y no implica entrenamiento adicional: únicamente se han convertido y cuantizado los pesos originales.

El modelo resuelve un problema concreto y habitual en contextos técnicos rusoparlantes: las transcripciones donde el hablante alterna ruso e inglés (nombres de librerías, comandos, siglas, terminología de desarrollo) suelen degradarse en Whisper estándar. Este fine-tune está especializado en ese escenario y se distribuye en un único archivo GGUF de 886 MB en cuantización Q8_0, pensado para el runtime `transcribe.cpp` y aplicaciones construidas sobre él.

Su relevancia radica en que permite desplegar un modelo ASR especializado en code-switching ruso-inglés en entornos donde no se dispone de GPU de gran capacidad, con un formato ligero y portable. El modelo base tiene 808.904.208 parámetros según los metadatos del Hub, y la licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (transformer encoder-decoder para reconocimiento automático del habla), variante large-v3-turbo |
| Parametros totales | 808.904.208 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s propia de Whisper; no se detalla en la información proporcionada) |
| Tipos de cuantizacion | Q8_0 (único archivo publicado) |
| Idiomas soportados | ru, en |
| Licencia | Apache 2.0 (el campo de licencia interno del GGUF indica MIT, escrito por el conversor; prevalece la licencia del modelo fuente) |
| Formato de pesos | GGUF (`whisper-turbo-ru-codeswitch-Q8_0.gguf`, 886 MB, SHA-256 `2d30d614e1dafa7710e9b2d9067fcf67757d7da4f6be7c98bc2b9e510abcbac5`) |

## Arquitectura y entrenamiento

La arquitectura subyacente es Whisper large-v3-turbo, un modelo encoder-decoder basado en transformer diseñado para transcripción y traducción automática del habla. El modelo fuente (`coriollon/whisper-large-v3-turbo-russian-codeswitch`) es un ajuste fino de Whisper large-v3-turbo especializado en habla rusa con inserción de términos técnicos en inglés. No se dispone en la información proporcionada de detalles sobre el dataset de ajuste, el número de tokens de audio utilizados, ni si se aplicaron técnicas de RLHF o DPO.

La conversión a GGUF se realizó con las herramientas del proyecto `transcribe.cpp` (`convert-whisper.py` y `transcribe-quantize`). El autor advierte explícitamente de que el archivo no está en el formato `.bin` antiguo de `ggml` que usa `whisper.cpp`, sino en el formato GGUF propio de `transcribe.cpp`. Los pesos únicamente se han convertido y cuantizado a Q8_0; no se ha realizado ningún entrenamiento adicional durante este proceso.

## Capacidades

- Reconocimiento automático del habla (ASR) en ruso con alternancia de código (code-switching) hacia inglés.
- Transcripción de términos técnicos en inglés dentro de discursos en ruso (nombres de librerías, comandos, siglas, terminología de desarrollo).
- Soporte de los idiomas ruso (ru) e inglés (en), según los metadatos del modelo.
- Ejecución mediante el runtime `transcribe.cpp` y aplicaciones construidas sobre él.
- No se documentan capacidades de tool calling, agentes, visión, audio generativo ni modo de razonamiento explícito.
- No se documenta soporte multilingüe más allá de ru y en.

## Casos de uso

- Transcripción de reuniones de equipos de desarrollo rusoparlantes: el modelo está ajustado para capturar correctamente nombres de tecnologías y comandos en inglés intercalados en conversaciones en ruso, un escenario donde Whisper genérico suele producir errores en los términos técnicos.
- Subtitulado de contenido técnico en vídeo: charlas, tutoriales y screencasts en ruso que mencionan APIs, frameworks o herramientas en inglés se transcriben con mayor fidelidad terminológica gracias al ajuste específico en code-switching.
- Generación de actas y notas de soporte técnico: grabaciones de incidencias donde el usuario alterna ruso e inglés pueden transcribirse para alimentar sistemas de ticketing o bases de conocimiento.
- Procesamiento de podcast y entrevistas técnicas: el modelo permite obtener transcripciones utilizables para búsqueda y archivado en entornos de contenido técnico rusoparlante.
- Integración en pipelines de accesibilidad: aplicaciones de subtitulado en directo o diferido para audiencias rusas que consumen material técnico en inglés, ejecutándose en local con el runtime `transcribe.cpp`.
- Despliegue en entornos con recursos limitados: al estar en GGUF Q8_0 (886 MB), puede ejecutarse en máquinas sin GPU dedicada o con GPU de gama media, algo relevante para herramientas de escritorio de transcripción.
- Anonimización y análisis de llamadas: transcripción local de grabaciones de atención al cliente en ruso para posterior análisis de calidad, sin depender de servicios en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo Q8_0 ocupa 886 MB en disco; la carga en memoria ronda ese orden de magnitud más el overhead del runtime, aunque no se proporcionan cifras oficiales de VRAM.
- GPU recomendadas: no disponible en la información proporcionada; por tamaño del modelo, es viable en GPU de gama media y en CPU.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con al menos ~1-2 GB de VRAM libre, aunque no se documenta una lista concreta.
- Opciones de despliegue: `transcribe.cpp` (runtime para el que está diseñado el archivo). No es compatible con el formato `.bin` de `whisper.cpp` según el autor; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| hellohugme/whisper-large-v3-turbo-russian-codeswitch-gguf | 808.904.208 | no disponible | ru, en | Apache 2.0 | GGUF (Q8_0) | Conversión cuantizada, sin entrenamiento adicional |
| coriollon/whisper-large-v3-turbo-russian-codeswitch | no disponible | no disponible | ru, en | Apache 2.0 | no disponible | Modelo fuente del ajuste fino |
| Whisper large-v3-turbo (original OpenAI) | no disponible en la información | no disponible | multilingüe | no disponible en la información | no disponible | Base genérica sin ajuste específico en code-switching ruso-inglés |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- El archivo GGUF está pensado exclusivamente para `transcribe.cpp`; no es compatible con el formato `.bin` de `whisper.cpp` ni se documenta compatibilidad con otros runtimes.
- El campo de licencia dentro del GGUF indica MIT (escrito por el conversor), pero la licencia aplicable es Apache 2.0, la del modelo fuente; conviene verificar este punto en despliegues comerciales.
- El modelo está especializado en ruso con code-switching a inglés; su rendimiento fuera de ese par de idiomas no está documentado y previsiblemente será inferior.
- No se han publicado benchmarks ni evaluaciones cuantitativas, por lo que no hay evidencia pública del rendimiento real frente a Whisper estándar.
- Riesgo de alucinación propio de los modelos Whisper en segmentos de audio ambiguos, silencios o ruido, no cuantificado en esta ficha.
- Sesgos conocidos: no disponibles en la información proporcionada.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que implica ausencia de validación comunitaria.
- La cuantización Q8_0 puede introducir pequeñas diferencias respecto al modelo fuente en precisión de transcripción, no medidas en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/hellohugme/whisper-large-v3-turbo-russian-codeswitch-gguf
- Modelo base: https://huggingface.co/coriollon/whisper-large-v3-turbo-russian-codeswitch
- Runtime transcribe.cpp: https://github.com/anomalyco/transcribe.cpp
