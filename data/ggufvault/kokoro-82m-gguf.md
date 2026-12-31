# ggufvault/Kokoro-82M-GGUF

## Resumen

Kokoro-82M-GGUF es la redistribución en formato GGUF de Kokoro-82M, un modelo de síntesis de voz (TTS) desarrollado originalmente por Hexgrad y publicado en Hugging Face como `hexgrad/Kokoro-82M`. Esta versión concreta la mantiene el usuario `ggufvault`, que ha convertido los pesos originales a cuantizaciones estáticas K-Quant mediante `llama.cpp` para su uso en entornos locales como Ollama, LM Studio, llama.cpp, Jan u Open WebUI.

El modelo base se presenta como un TTS de unos 82 millones de parámetros derivado de la estirpe StyleTTS2-LJSpeech, aunque los metadatos del Hub registran 5.815.552 parámetros de pesos completos, una discrepancia que conviene tener presente. La ficha del repositorio etiqueta el pipeline como `text-generation`, si bien las etiquetas y el propósito declarado apuntan a `text-to-speech`. Esta doble etiqueta puede provocar que herramientas de despliegue lo traten como un modelo de lenguaje genérico cuando en realidad es un modelo de voz.

Su relevancia radica en la combinación de tamaño reducido y licencia Apache 2.0, lo que facilita ejecutarlo en CPU o en GPU de gama baja sin infraestructura dedicada. No obstante, la información disponible sobre arquitectura interna, idiomas efectivos y calidad de audio es limitada y parcialmente contradictoria, por lo que las cifras deben tomarse con cautela.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible en la información proporcionada (el modelo base procede de la estirpe StyleTTS2-LJSpeech) |
| Parámetros totales | 82M según el nombre del modelo; 5.815.552 según los metadatos del Hub |
| Parámetros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quant estáticas generadas con llama.cpp) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La información proporcionada no detalla la arquitectura interna del modelo base. La model card de esta cuantización indica que deriva de `hexgrad/Kokoro-82M`, cuyo linaje es `yl4579/StyleTTS2-LJSpeech`, un sistema de síntesis de voz basado en StyleTTS2 entrenado sobre el corpus LJSpeech. No se especifica número de capas, tipo de bloques, mecanismo de atención, ni detalles del decodificador de audio o del vocoder.

Respecto al proceso de cuantización, se emplean cuantizaciones estáticas K-Quant mediante `llama.cpp` en cuatro niveles (Q8_0, Q6_K, Q5_K_M y Q4_K_M). La calibración se realizó con un corpus llamado `audio_speech_probes`, descrito como un corpus de prosodia para TTS neuronal y audio-LLM, con composición de "Speech Prosody + Codec Dialogue + Anchor", y parámetros `--chunks 40` y `--chunk 512` (aproximadamente 20.480 tokens de calibración). No se indica si el modelo original recibió ajuste por RLHF, DPO u otra técnica de alineación, ni el volumen o composición del dataset de entrenamiento.

## Capacidades

- Síntesis de voz (texto a audio) en inglés, según las etiquetas del repositorio (`text-to-speech`, `en`).
- Generación de texto etiquetada por el pipeline del Hub (`text-generation`), aunque esta capacidad es cuestionable dado el propósito declarado de TTS.
- Extracción de características (`feature-extraction`), según las etiquetas del repositorio.
- Ejecución local mediante llama.cpp, Ollama, LM Studio, Jan, KoboldCpp y Open WebUI, con compatibilidad con endpoints de la API de OpenAI cuando se usa `llama-server`.
- Soporte de cuantizaciones K-Quant para CPU y GPU (Metal, CUDA, Vulkan, AVX2/AVX512).
- No se documenta soporte de tool calling, uso de agentes, razonamiento multi-paso, visión, audio de entrada ni modo de razonamiento explícito.

## Casos de uso

- Narración de artículos y documentos en inglés: el modelo puede convertir texto plano en audio local sin depender de servicios en la nube, aprovechando su tamaño reducido para ejecutarse en portátiles.
- Generación de avisos y locuciones para aplicaciones: integrado mediante `llama-server` con API compatible con OpenAI, permite producir clips de voz en un flujo de trabajo existente.
- Prototipado de asistentes conversacionales locales: combinado con un LLM y un framework de orquestación, el modelo aporta la etapa de salida hablada en inglés con consumo de memoria mínimo.
- Accesibilidad para lectura de contenido en pantalla: puede leer noticias, correos o documentación en entornos sin conexión a internet, lo que resulta útil para usuarios con necesidades de lectura asistida.
- Pruebas de prosodia en investigación de voz: el corpus de calibración orientado a prosodia y diálogo sugiere que la cuantización busca preservar la naturalidad en pausas y puntuación, útil para experimentos comparativos entre cuantizaciones.
- Evaluación comparativa de cuantizaciones: investigadores pueden medir el impacto de Q4_K_M frente a Q8_0 en calidad de audio usando un mismo modelo base y hardware limitado.
- Generación de audio para prototipos de videojuegos o aplicaciones interactivas: su huella de memoria (del orden de cientos de MB) permite incrustarlo en dispositivos con recursos restringidos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona la existencia de un corpus de calibración (`audio_speech_probes`) y de parámetros de cuantización, pero no aporta métricas objetivas de calidad de audio (como MOS), inteligibilidad o comparativas frente a otras cuantizaciones o modelos.

## Requisitos de hardware

- VRAM/RAM mínima estimada para Q8_0 y Q6_K: aproximadamente 0,6 GB según la tabla de la model card; el tamaño de fichero declarado para estas cuantizaciones es de 0,01 GB.
- Q4_K_M y Q5_K_M: no se indican tamaños de fichero ni requisitos de memoria en la información disponible.
- El modelo cabe holgadamente en cualquier GPU de consumo (RTX 3060, RTX 4090, tarjetas con 4 GB o más) y también en CPU con AVX2 o superior.
- Aceleración recomendada: CUDA, Metal, Vulkan o ROCm cuando estén disponibles; funciona íntegramente en CPU por su tamaño.
- Opciones de despliegue documentadas: `llama.cpp` (CLI y servidor con API OpenAI), Ollama (`ollama run hf.co/ggufvault/Kokoro-82M-GGUF:Q4_K_M`), LM Studio, Jan, KoboldCpp y Open WebUI.
- Latencia y throughput: no disponibles. Los comandos de ejemplo de la model card sugieren `-c 8192` y `-ngl 99`, pero no se aportan mediciones reales de velocidad.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ggufvault/Kokoro-82M-GGUF | ~82M (5,8M según metadatos) | No disponible | TTS GGUF en inglés | Apache 2.0 | Hugging Face |
| hexgrad/Kokoro-82M | ~82M | No disponible | TTS en inglés | Apache 2.0 | Hugging Face |
| StyleTTS2-LJSpeech | No disponible | No disponible | TTS en inglés | No disponible | Hugging Face |

No se dispone de datos de rendimiento comparativos entre estas variantes ni de otros modelos TTS de tamaño equivalente en la información proporcionada.

## Limitaciones y advertencias

- La ficha etiqueta el pipeline como `text-generation` pese a tratarse de un modelo TTS; esto puede confundir a herramientas que esperen generar texto y provocar errores de uso.
- Existe una discrepancia entre el tamaño indicado en el nombre (82M) y los metadatos del Hub (5.815.552 parámetros); conviene verificar el modelo base antes de asumir capacidades concretas.
- El alcance idiomático declarado es solo inglés (`en`); no hay evidencia de soporte multilingüe.
- No se documentan sesgos conocidos ni evaluaciones de calidad o inteligibilidad, por lo que el riesgo de artefactos de audio no puede cuantificarse.
- Al ser una cuantización, puede haber pérdida de calidad frente al modelo original en BF16; la card afirma que Q8_0 es casi indistinguible de BF16, pero no lo respalda con métricas.
- La licencia Apache 2.0 permite uso comercial, aunque el modelo hereda las condiciones de su base; conviene revisar también la licencia original de `hexgrad/Kokoro-82M`.
- El repositorio tiene tamaño declarado de 0,0 GB y 710 descargas, lo que sugiere un proyecto reciente y poco evaluado por la comunidad; use en producción requiere validación propia.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Kokoro-82M-GGUF
- Modelo base: https://huggingface.co/hexgrad/Kokoro-82M
- Linaje upstream: https://huggingface.co/yl4579/StyleTTS2-LJSpeech
- Perfil del cuantizador: https://huggingface.co/ggufvault
- Repository de llama.cpp: https://github.com/ggml-org/llama.cpp
- Matriz de características de cuantización: https://github.com/ggml-org/llama.cpp/wiki/Feature-matrix
