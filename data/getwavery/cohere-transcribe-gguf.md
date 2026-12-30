# getwavery/cohere-transcribe-gguf

## Resumen

Cohere Transcribe 2.0 (GGUF) es una redistribución en formato GGUF de los modelos de reconocimiento automático del habla (ASR) de Cohere Labs, preparada por el usuario getwavery para su uso con el motor transcribe.cpp. El repositorio incluye dos variantes cuantizadas a 4 bits (Q4_K_M): la versión nano, de 456.018.823 parámetros según los metadatos del Hub, y la versión completa. El modelo base es CohereLabs/cohere-transcribe-2.0, con arquitectura de reconocimiento de voz y licencia Apache 2.0.

La relevancia de esta ficha radica en que permite ejecutar transcripción multilingüe (14 idiomas) en hardware modesto gracias a la cuantización Q4_K_M y a la integración con transcribe.cpp, una alternativa ligera a los motores de inferencia habituales. El repo ocupa 1,7 GB y acumula 1.083 descargas desde su creación el 22 de diciembre de 2026. No obstante, se trata de una conversión de terceros: los pesos no se reentrenaron y pueden transcribir de forma distinta al modelo original.

Esta ficha documenta únicamente lo disponible en la información del Hub y la model card; los datos no publicados se marcan como "no disponible".

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ASR basada en transformer (según model card del modelo base; detalles no disponibles) |
| Parámetros totales | 456.018.823 (metadatos Hub, variante nano) |
| Parámetros activos | No disponible (no es MoE según la información disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Q4_K_M (4 bits) |
| Idiomas soportados | en, fr, de, it, es, pt, el, nl, pl, zh, ja, ko, vi, ar (14 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (transcribe.cpp) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base CohereLabs/cohere-transcribe-2.0 más allá de su categoría (automatic-speech-recognition). El repositorio de getwavery es una conversión de pesos a GGUF realizada originalmente por el proyecto handy-computer, cuantizada a Q4_K_M (4 bits). Los pesos no fueron reentrenados: son copias sin modificar de la fuente original.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de ajuste como RLHF o DPO. Tampoco se documentan innovaciones técnicas específicas del modelo base en la información proporcionada.

## Capacidades

- Reconocimiento automático del habla (transcripción de audio a texto).
- Soporte multilingüe en 14 idiomas: inglés, francés, alemán, italiano, español, portugués, griego, neerlandés, polaco, chino, japonés, coreano, vietnamita y árabe.
- Ejecución mediante el motor transcribe.cpp, orientado a inferencia ligera.
- Cuantización a 4 bits (Q4_K_M) que reduce el tamaño de los pesos.
- Disponibilidad en dos variantes: nano (ligera) y completa.
- Tool calling, agentes, razonamiento multi-paso, visión y audio-output: no disponible.

## Casos de uso

- Transcripción de reuniones y entrevistas: el modelo convierte audio a texto en 14 idiomas, lo que permite generar actas y subtítulos en entornos multilingües.
- Subtitulado de vídeo y audio en producción: con cuantización Q4_K_M y transcribe.cpp se puede integrar en pipelines de procesamiento por lotes con requisitos de memoria reducidos.
- Atención al cliente con grabaciones: transcripción de llamadas para análisis de calidad y búsqueda posterior en el texto generado.
- Accesibilidad: generación de transcripciones para personas con discapacidad auditiva en contenido grabado.
- Investigación en ASR: comparación de la variante cuantizada frente al modelo original (CohereLabs/cohere-transcribe-2.0) bajo el mismo motor transcribe.cpp.
- Despliegue en dispositivos con recursos limitados: la variante nano Q4_K_M reduce la huella de memoria, facilitando la transcripción en portátiles o equipos sin GPU dedicada.
- Archivado y búsqueda de contenido hablado: transcripción masiva de un archivo de audio para indexación y recuperación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con cuantización Q4_K_M de 4 bits y 1,7 GB de repo, la variante nano cabe en GPUs consumer como RTX 3060/4090, aunque no se confirma en la documentación.
- GPU recomendadas: no disponible.
- Opciones de despliegue: transcribe.cpp (motor específico); no se indica soporte de vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Cohere Transcribe 2.0 (GGUF) | 456 M (nano) | No disponible | Apache 2.0 | Hugging Face (getwavery) |
| CohereLabs/cohere-transcribe-2.0 | No disponible | No disponible | Apache 2.0 | Hugging Face (original) |
| CohereLabs/cohere-transcribe-2.0-nano | No disponible | No disponible | Apache 2.0 | Hugging Face (original) |

No se dispone de información sobre modelos alternativos de la misma categoría en la búsqueda proporcionada.

## Limitaciones y advertencias

- Los pesos son una conversión de terceros con cuantización Q4_K_M: pueden transcribir de forma distinta (con posible pérdida de calidad) respecto al modelo original.
- La cuantización a 4 bits introduce degradación potencial en la precisión de la transcripción, especialmente en audio ruidoso o idiomas con menor representación.
- No se documentan sesgos conocidos ni tasas de alucinación.
- El tamaño de contexto no está publicado; no se puede asegurar el manejo de audios largos sin segmentación.
- Aunque la licencia Apache 2.0 permite uso comercial, la conversión no fue realizada por el autor original del modelo, por lo que conviene verificar las condiciones del proyecto handy-computer.
- No se documenta soporte de librerías estándar (vLLM, llama.cpp); depende de transcribe.cpp.

## Enlaces

- Hugging Face (este repo): https://huggingface.co/getwavery/cohere-transcribe-gguf
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Variante nano del modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Repositorio de conversión original (handy-computer, nano): https://huggingface.co/handy-computer/cohere-transcribe-2.0-nano-gguf
- Repositorio de conversión original (handy-computer, completo): https://huggingface.co/handy-computer/cohere-transcribe-2.0-gguf
- transcribe.cpp: https://github.com/handy-computer/transcribe.cpp
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
