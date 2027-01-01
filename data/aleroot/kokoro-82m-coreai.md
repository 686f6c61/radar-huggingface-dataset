# aleroot/Kokoro-82M-CoreAI

## Resumen

Kokoro-82M-CoreAI es una conversión del modelo de síntesis de voz Kokoro-82M (desarrollado originalmente por hexgrad) a dos grafos optimizados para Core AI, el framework de inferencia en CPU de Apple para macOS. El autor de esta conversión es aleroot, que publica el modelo en Hugging Face con licencia Apache 2.0 y tan solo 0,2 GB de pesos en el repositorio. El modelo base cuenta con 82 millones de parámetros y está diseñado para generar voz de alta calidad en inglés estadounidense e italiano.

El problema que resuelve es la inferencia de TTS en CPU de Mac sin depender de PyTorch: al convertir el modelo en dos grafos (`text.aimodel` y `sound.aimodel`) ejecutables por Core AI en macOS 27, se consigue una latencia muy baja (unos 145 ms para 5 segundos de audio en un Apple M6) y una fidelidad espectral prácticamente idéntica al modelo original (correlación 0.998). Es relevante para desarrolladores que quieran integrar síntesis de voz local y ligera en aplicaciones de escritorio de Apple, sin GPU dedicada ni servicios en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TTS neuronal basada en Kokoro-82M, dividida en dos grafos Core AI (texto a prosodia/fonemas y fonemas a audio) |
| Parametros totales | 82 millones (modelo base Kokoro-82M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible; límites de entrada: 512 tokens y 2048 frames |
| Tipos de cuantizacion | No disponible; el artefacto es una conversión a grafos Core AI, no una cuantización de pesos convencional |
| Idiomas soportados | Inglés estadounidense (en) e italiano (it) |
| Licencia | Apache 2.0 |
| Formato de pesos | Grafos Core AI (`text.aimodel`, `sound.aimodel`), tablas TSV y voces en `.f32`; no safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base Kokoro-82M es un sistema de síntesis de voz neuronal con 82 millones de parámetros entrenado por hexgrad. En esta conversión, el pipeline se descompone en dos grafoss: `text.aimodel` recibe tokens int32[1,T] y un vector de estilo float32[1,256], y produce duraciones, prosodia y fonemas; `sound.aimodel` recibe prosodia, fonemas, alineamiento int32[L] y estilo, y genera audio a 24 kHz con salida [600 L]. El vector de estilo se obtiene de la fila `phonemes - 1` de los ficheros de voz `voices/<language>/<name>.f32`, que contienen 510 filas de 256 valores.

Los ficheros `english.tsv` e `italian.tsv` se encargan de convertir palabras a fonemas, ordenados por bytes para permitir búsquedas sobre el fichero mapeado en memoria. No se dispone de detalles sobre el dataset de entrenamiento original (número de tokens de audio, composición ni si hubo RLHF). La ventaja técnica principal de esta versión es la exactitud y el rendimiento en CPU: según las mediciones del autor en un Apple M6 con CPU únicamente, 5 segundos de sonido tardan aproximadamente 145 ms y la correlación espectral con el modelo PyTorch-equivalente es de 0.998.

## Capacidades

- Síntesis de voz (texto a audio) en inglés estadounidense e italiano.
- Generación de prosodia y alineamiento temporal explícitos entre fonemas y frames de audio.
- Control de estilo por voz mediante vectores de estilo precalculados (510 filas por voz).
- Conversión de palabras a fonemas mediante tablas TSV optimizadas para búsqueda.
- Ejecución local en CPU de Apple (Core AI, macOS 27) sin GPU ni PyTorch.
- Salida de audio a 24 kHz con longitudes exactas, sin necesidad de padding.
- No incluye tool calling, agentes, visión ni otras capacidades multimodales.

## Casos de uso

- **Lectura de texto en aplicaciones de escritorio de Mac**: el modelo integra TTS en inglés o italiano dentro de una app nativa sin enviar datos a la nube, con latencia de ~145 ms por 5 s de audio en CPU.
- **Asistentes de voz locales**: para dictado o respuestas habladas en herramientas independientes, aprovechando el bajo consumo de recursos de 82 M de parámetros.
- **Accesibilidad**: conversión de contenido escrito (documentos, correos, artículos) a audio para usuarios con discapacidad visual, con ejecución local y gratuita gracias a la licencia Apache 2.0.
- **Pruebas automáticas de voces o prosodia**: los grafos exponen duraciones, prosodia y alineamiento, lo cual facilita la inspección y creación de pipelines de evaluación de síntesis.
- **Generación de audio para prototipos y demos**: al ser un modelo pequeño y con licencia permisiva, sirve para generar voces de marcador en demos de aplicaciones o juegos.
- **Pipelines de búsqueda y soporte en italiano**: la inclusión del italiano permite generar respuestas habladas en local para agentes telefónicos o chatbots internos, con tablas de fonemas específicas.
- **Formación y docencia**: el modelo permite demostrar el flujo completo TTS (tokens → fonemas → prosodia → audio) y la exportación a grafos Core AI con `export.py` y `tables.py`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor sí aporta mediciones internas:

| Metrica | Valor |
|---|---|
| Plataforma | Apple M6, macOS 27.3.1, solo CPU |
| Latencia | ~145 ms para 5 segundos de sonido |
| Correlación espectral con PyTorch | 0.998 (una frase) |
| Duraciones | Iguales al modelo PyTorch con la misma fuente armónica |
| Límites del modelo | 512 tokens y 2048 frames |
| Frecuencia de salida | 24 kHz |

## Requisitos de hardware

- **VRAM**: no aplica; la inferencia es en CPU de Mac mediante Core AI.
- **GPU recomendadas**: ninguna; el diseño apunta a la CPU de Apple Silicon (medido en Apple M6).
- **Consumer GPU**: no procede, ya que los grafos Core AI no están pensados para CUDA ni para GPUs dedicadas.
- **Sistema operativo**: macOS 27 obligatorio.
- **Opciones de despliegue**: Core AI de Apple; no se mencionan vLLM, llama.cpp, Ollama ni TGI (son frameworks para LLM, no aplicables a este formato).
- **Latencia y throughput**: aproximadamente 145 ms para 5 s de audio en Apple M6 (CPU), es decir, casi tiempo real con margen ~34x.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Formato | Licencia | Contexto/limites |
|---|---|---|---|---|---|
| Kokoro-82M-CoreAI | 82 M | en, it | Grafos Core AI | Apache 2.0 | 512 tokens / 2048 frames |
| Kokoro-82M (original, hexgrad) | 82 M | en, y otros según modelo base | safetensors/PyTorch | Apache 2.0 | no disponible |
| Otros TTS ligeros (p. ej. Piper) | ~5-20 M | múltiples | ONNX | Apache 2.0 (Piper) / según voz | no disponible |

La comparativa con alternativas solo puede hacerse de forma cualitativa: no se dispone de resultados de benchmark objetivos del modelo en la información disponible, y los datos de Kokoro-82M original y de otros TTS ligeros no se detallan en la búsqueda.

## Limitaciones y advertencias

- Requiere macOS 27: no es ejecutable en Linux, Windows ni GPUs NVIDIA, lo cual limita su portabilidad.
- Los pesos son grafos Core AI (`text.aimodel`, `sound.aimodel`), no cuantizaciones estándar; no se pueden usar en vLLM, llama.cpp ni Ollama.
- Solo soporta dos idiomas (inglés estadounidense e italiano); no cubre castellano.
- El proceso de inferencia exige construir correctamente tokens, estilo y alineamiento; un error en `style` (fila `phonemes - 1`) o en longitudes puede deteriorar el audio.
- Riesgo de alucinación y distorsión en textos con caracteres fuera del alfabeto cubierto por los TSV de fonemas.
- No se proporcionan datos sobre sesgos de voces ni sobre el dataset original de entrenamiento.
- Licencia Apache 2.0 permisiva para uso comercial, pero se debe revisar `NOTICE` para respetar las licencias de las fuentes y dependencias citadas.
- El repositorio tiene 0 descargas y 0 likes, lo que indica que la conversión no está todavía ampliamente validada por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aleroot/Kokoro-82M-CoreAI
- Modelo base Kokoro-82M: https://huggingface.co/hexgrad/Kokoro-82M
- Repositorio de scripts (`export.py`, `tables.py`, `NOTICE`) incluido en el propio repositorio de Hugging Face del modelo.
- No se han encontrado otros enlaces (papers, blogs, demos) en la información disponible.
