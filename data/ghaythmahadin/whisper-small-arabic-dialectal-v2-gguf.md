# GhaythMahadin/whisper-small-arabic-dialectal-v2-gguf

## Resumen

`GhaythMahadin/whisper-small-arabic-dialectal-v2-gguf` es una conversión a formato GGUF del modelo de reconocimiento automático de voz `oddadmix/whisper-small-arabic-dialectal-v2`, una variante de Whisper small de OpenAI ajustada para árabe y dialectos árabes. La publica el usuario GhaythMahadin y está pensada para ejecutarse con `transcribe.cpp`, la librería indicada en los metadatos del Hub, y como motor de transcripción en la aplicación de escritorio Sayrika.

El modelo mantiene la arquitectura encoder-decoder de Whisper small con 241.751.392 parámetros, pero es una conversión únicamente cuantizada: los pesos no se han reentrenado. La licencia Apache 2.0 facilita el despliegue comercial, y el formato GGUF permite ejecución local en CPU o GPU con requisitos moderados de memoria.

Ahora mismo no hay descargas ni likes registrados y la model card publicada es mínima (solo cubre la procedencia y la licencia), por lo que la mayor parte de los datos técnicos detallados procede de los metadatos del Hub y del modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Whisper (transformer encoder-decoder), variante small |
| Parámetros totales | 241.751.392 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (Whisper small trabaja con ventanas de audio de 30 s) |
| Tipos de cuantización | No disponible (conversión a GGUF; no se detalla el nivel de cuantización) |
| Idiomas soportados | Árabe (`ar`), incluidos dialectos árabes según el nombre del modelo |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo base es `oddadmix/whisper-small-arabic-dialectal-v2`, un Whisper small de 241,75 millones de parámetros. Whisper emplea un encoder de audio y un decoder autorregresivo sobre ventanas de audio de 30 segundos, con entrada de espectrograma mel y salida de tokens de texto. En esta variante concreta no se han publicado detalles sobre el corpus de ajuste, el número de tokens de audio utilizados, la composición de los dialectos cubiertos ni si hubo etapas de ajuste fino supervisado o RLHF; la información disponible no lo indica.

Esta conversión concreta no modifica los pesos, salvo la cuantización a GGUF. No hay innovaciones técnicas adicionales documentadas en la model card (como decodificación especulativa o atención lineal): se trata de la variante estándar de Whisper small.

## Capacidades

- Transcripción automática de voz (ASR) en árabe y dialectos árabes.
- Salida de texto a partir de audio, con la segmentación temporal típica de Whisper.
- Manejo de audio en formato estándar (16 kHz) compatible con la librería `transcribe.cpp`.
- Velocidad razonable y bajo consumo de memoria al estar cuantizado en GGUF.
- No se documenta tool calling, agentes, visión, audio-generation ni modo thinking; son capacidades ajenas a un modelo ASR de esta familia.

## Casos de uso

- **Transcripción de reuniones en árabe**: el modelo convierte grabaciones de voice notes o reuniones en texto, ejecutándose localmente en un portátil o mini-PC gracias a su cuantización GGUF y a los 241 millones de parámetros.
- **Subtitulado de vídeo para contenido en dialectos**: programas de edición o pipelines de subtitulado pueden invocar `whisper.cpp`/`transcribe.cpp` para generar subtítulos en árabe estándar o dialectal sin depender de servicios en la nube.
- **Aplicaciones de escritorio offline**: es el caso de Sayrika (mencionado en la model card), donde el modelo actúa como motor ASR integrado sin enviar audio a servidores externos.
- **Transcripción en call centers locales**: para centros de atención en países árabes, este modelo permite construir pipelines de análisis de llamadas con privacidad de datos y sin coste por API.
- **Indexación de audio para búsqueda**: transcripciones generadas en batch permiten construir índices de texto sobre archivos de audio y habilitar búsqueda semántica sobre contenido en árabe.
- **Procesamiento de contenido periodístico y archivos sonoros**: entidades que digitalizan archivos de audio pueden pasar volúmenes grandes por el modelo en un clúster modesto de CPU/GPU.
- **Prototipado de asistentes de voz**: servir como ASR base antes de integrar un LLM para aplicaciones de dictado, resumen o traducción de audio a texto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de WER, ni comparativas con otros modelos de ASR en árabe.

## Requisitos de hardware

- Tamaño de referencia: 241,75 millones de parámetros, ~1,4 GB de repo completo con los ficheros GGUF.
- En cuantización de 4 bits, peso aproximado en disco de ~150-250 MB, lo que permite ejecución en CPU y en cualquier GPU consumer moderna (RTX 2060, RTX 3060, RTX 4090, Apple Silicon).
- En CPU, Whisper small suele transcribir al menos en tiempo real en CPUs de escritorio recientes; para throughput elevado se recomienda GPU.
- Despliegue: `transcribe.cpp` (librería indicada en el Hub) y, por compatibilidad de formato, herramientas del ecosistema `whisper.cpp`/`llama.cpp` (Ollama lo soporta parcialmente mediante `whisper.cpp`).
- Para lotes grandes o producción, se puede usar el modelo base en PyTorch con Faster-Whisper o TGI/WhisperX, eligiendo el formato GGUF para entornos con menos recursos.
- Latencia y throughput concretos: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Idiomas | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| Whisper small-arabic-dialectal-v2-gguf (este modelo) | 241,75 M | Ventanas de 30 s de audio | Árabe y dialectos | Apache 2.0 | GGUF | Hugging Face |
| `openai/whisper-small` | 244,4 M | Ventanas de 30 s | Multilingüe (99 idiomas) | MIT | Safetensors, GGUF | Hugging Face |
| `oddadmix/whisper-small-arabic-dialectal-v2` (base) | 241,75 M | Ventanas de 30 s | Árabe y dialectos | Apache 2.0 | Pesos originales | Hugging Face |
| `openai/whisper-medium` | 769 M | Ventanas de 30 s | Multilingüe | MIT | Safetensors, GGUF | Hugging Face |

La ventaja principal frente a `whisper-small` original es la especialización en árabe dialectal; frente al modelo base en PyTorch, la conversión GGUF permite ejecución local más sencilla con `transcribe.cpp`. No se han encontrado comparativas de rendimiento publicadas.

## Limitaciones y advertencias

- **Modelo muy reciente y sin validación pública**: 0 descargas y 0 likes en el Hub; no hay evidencia pública de calidad ni de cobertura de dialectos concretos.
- **Solo árabe**: no se ha documentado soporte para castellano ni otros idiomas; aunque Whisper small es multilingüe de origen, el ajuste fino a árabe puede degradar el rendimiento en otras lenguas.
- **Riesgo de alucinación en pasajes silenciosos o con ruido**: es un comportamiento conocido de los modelos Whisper; conviene aplicar VAD y revisar transcripciones críticas.
- **Sesgos**: no hay documentación sobre sesgos ni evaluación de dialectos específicos (golfino, egipcio, levante, magrebí, etc.).
- **Cuantización no especificada**: el repo no detalla la precisión de cuantización (q4, q5, q8), lo que impide anticipar la pérdida exacta de WER.
- **Licencia**: Apache 2.0 permite uso comercial y modificación, pero obliga a conservar la atribución y el aviso de licencia. El modelo base es de `oddadmix`; los pesos originales también se distribuyen como Apache 2.0 según el Hub, aunque la información sobre el dataset de entrenamiento no se ha publicado.
- **Producción**: para despliegues críticos se recomienda validar WER en audio propio y comparar contra Whisper medium o modelos árabes específicos (como los de `Munsit` o `ArabicWhisper`), dado que no hay benchmarks oficiales.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/GhaythMahadin/whisper-small-arabic-dialectal-v2-gguf
- Modelo base: https://huggingface.co/oddadmix/whisper-small-arabic-dialectal-v2
- Whisper original de OpenAI: https://github.com/openai/whisper
- whisper.cpp (ecosistema GGUF compat): https://github.com/ggerganov/whisper.cpp
- transcribe.cpp (librería indicada en el Hub): no disponible como enlace verificado en la información proporcionada.
- Aplicación Sayrika (mencionada en la model card): no disponible como enlace en la información proporcionada.
