# Ceshlomo/whisper-torah-eng-ggml

## Resumen

whisper-torah-eng-ggml es una conversión a formato GGML del modelo Whisper fine-tuneado por shimonkolodny sobre una base de TorahAnytime (whisper-large-v3-yeshivish), orientada al reconocimiento automático de voz (ASR) de shiurim, es decir, clases y conferencias de temática judía, en inglés. El modelo procede de la cadena de linaje openai/whisper-large-v3, pasando por torahanytimecom/whisper-large-v3-yeshivish y el adaptador shimonkolodny/whisper-torah (variante Legacy, plain).

Este repositorio no entrenó ningún modelo: únicamente cambia el formato de los pesos a GGML y redondea los valores a cuantización q5_0 para reducir el tamaño y acelerar la inferencia en whisper.cpp. El resultado es un único archivo binario de aproximadamente 1,08 GB, pensado para inferencia en CPU o GPU con whisper.cpp v1.9.2 y compatible con KolScribe. La licencia es Apache 2.0, heredada de los creadores del modelo base.

Con cero descargas y cero likes en el momento de la ficha y creado el 24 de diciembre de 2026, se trata de un artefacto de nicho muy reciente, destinado a usuarios que necesitan transcribir audio de temática toráica en inglés sin depender de modelos de ASR genéricos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (transformer encoder-decoder para ASR), heredada de whisper-large-v3 |
| Parametros totales | Aproximadamente 1,55 B (denominado "1.5B" en la model card; procede de whisper-large-v3) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (Whisper estándar usa ventanas de 30 segundos de audio) |
| Tipos de cuantizacion | q5_0 (GGML) |
| Idiomas soportados | English (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGML (`ggml-whisper-torah-eng-q5_0.bin`) |

## Arquitectura y entrenamiento

El modelo subyacente es Whisper large-v3 de OpenAI, un modelo encoder-decoder basado íntegramente en atención transformer, diseñado para traducción y transcripción de voz. Sobre esa base, TorahAnytime entrenó whisper-large-v3-yeshivish, especializado en contenido de temática judía; posteriormente, shimonkolodny aplicó un adaptador LoRA (shimonkolodny/whisper-torah, variante Legacy, plain) que fue fusionado en los pesos.

Este repositorio concreto, mantenido por Ceshlomo, no añade entrenamiento alguno: se limita a convertir los pesos fusionados a formato GGML y redondear las cifras a cuantización q5_0 para obtener un archivo único más ligero y rápido. La conversión se realizó con `tools/whisper-ggml` de KolScribe y whisper.cpp v1.9.2. No se dispone de datos sobre número de tokens de entrenamiento, composición del dataset ni uso de RLHF o DPO en esta información.

## Capacidades

- Transcripción automática de voz (ASR) en inglés, orientada específicamente a discursos y clases de temática toráica (shiurim).
- Reconocimiento de vocabulario y expresiones propias del dominio (términos hebreos transliterados, nombres de tratados, conceptos religiosos) gracias al fine-tuning de TorahAnytime y al adaptador de shimonkolodny.
- Ejecución en whisper.cpp v1.9.2 y compatibilidad con KolScribe.
- Inferencia en CPU y GPU mediante el runtime GGML.
- Procesamiento de ventanas de audio de 30 segundos, por la arquitectura Whisper estándar.
- No dispone, según la información disponible, de traducción multilingüe, tool calling, modo thinking ni capacidades multimodales más allá del audio.

## Casos de uso

- Transcripción de clases y conferencias toráicas: el modelo se ha ajustado sobre el dominio de shiurim, por lo que captura terminología, nombres y expresiones hebreas presentes en el audio en inglés.
- Archivado y búsqueda de contenido religioso: permite generar transcripciones indexables de archivos de audio históricos para búsqueda posterior.
- Accesibilidad para personas con discapacidad auditiva: transcripción de audio de estudio a texto para seguimiento de clases.
- Generación de subtítulos para vídeos educativos judíos: integración en pipelines de whisper.cpp para producir subtítulos en inglés con vocabulario de dominio.
- Aplicaciones de gestión de estudio personal (chavruta digital): transcripción de sesiones para notas y resúmenes.
- Despliegue en dispositivos con CPU sin GPU dedicada: el formato GGML q5_0 permite ejecución local en entornos con recursos limitados.
- Herramientas basadas en KolScribe: el archivo está pensado específicamente para integrarse en el ecosistema KolScribe.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica que las cifras de precisión deben consultarse en la página de los creadores (TorahAnytime y shimonkolodny), pero no incluye datos propios; además advierte que este archivo cuantizado puede ser ligeramente menos preciso que los originales.

## Requisitos de hardware

- Tamaño del archivo: 1 081 140 203 bytes (aproximadamente 1,08 GB, cerca de 1,01 GiB), según la suma SHA-256 `3f056c86455ad4879266c053c7cb5d3b7b7c1df08f10989596e53d31ce9fd898`.
- VRAM estimada para inferencia: no disponible de forma explícita en la documentación; con un archivo de ~1 GB en q5_0, cabe en GPU consumer (por ejemplo RTX 3060, RTX 4070, RTX 4090) y también puede ejecutarse enteramente en CPU con whisper.cpp.
- GPUs recomendadas: no especificadas por el autor; cualquier GPU compatible con whisper.cpp puede utilizarse. En CPU funciona sin requisitos especiales.
- Opciones de despliegue: whisper.cpp v1.9.2 y KolScribe son las vías documentadas. No se mencionan vLLM, Ollama ni TGI (Whisper no se sirve habitualmente con esos motores).
- Latencia y throughput: no disponibles en la documentación proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / ventana | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| whisper-torah-eng-ggml (este) | ~1,55 B (whisper-large-v3) | 30 s de audio (estándar Whisper) | Apache 2.0 | HF, GGML para whisper.cpp | Fine-tune de dominio toráico en inglés, cuantizado q5_0 |
| shimonkolodny/whisper-torah | ~1,55 B | 30 s de audio | No disponible | HF | Modelo con adaptador sin cuantizar ni convertir a GGML |
| torahanytimecom/whisper-large-v3-yeshivish | ~1,55 B | 30 s de audio | No disponible | HF | Base especializada en contenido yeshivish |
| openai/whisper-large-v3 | 1,55 B | 30 s de audio | Apache 2.0 | HF, múltiples runtimes | Modelo generalista multilingüe |

## Limitaciones y advertencias

- Este archivo no ha sido validado por los creadores originales (TorahAnytime y shimonkolodny), que no participaron en la conversión ni la respaldan.
- La cuantización q5_0 puede degradar ligeramente la precisión respecto al modelo original.
- El idioma soportado es únicamente inglés; no se ha verificado el comportamiento en otros idiomas.
- El dominio de entrenamiento está restringido a temática toráica; el rendimiento fuera de ese contexto no está documentado.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda revisar términos y atribuir adecuadamente a los autores originales.
- Riesgo de errores de transcripción (alucinaciones de Whisper) en audio con ruido, acentos marcados o terminología fuera del dominio; no hay evaluación cuantitativa disponible en esta ficha.
- El repositorio es de fecha muy reciente (24 de diciembre de 2026) y no cuenta con descargas ni validación de la comunidad, por lo que su fiabilidad en producción no está contrastada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Ceshlomo/whisper-torah-eng-ggml
- Modelo base: https://huggingface.co/torahanytimecom/whisper-large-v3-yeshivish
- Adaptador original: https://huggingface.co/shimonkolodny/whisper-torah
- Modelo base OpenAI: https://huggingface.co/openai/whisper-large-v3
- whisper.cpp: https://github.com/ggml-org/whisper.cpp
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
