# audiohacking/flemma

## Resumen

FLEMMA (audiohacking/flemma) es un repositorio de pesos en formato GGUF para el sistema FLEMMA, una demo de videollamada con IA cara a cara en tiempo real que se ejecuta íntegramente en un único AMD Strix Halo (gfx1151). Los pesos incluidos corresponden al modelo de síntesis de voz Qwen3-TTS 0.6B Base, convertido a GGUF Q8_0 con llama.cpp, junto con su tokenizador de voz empaquetado como mmproj. El repositorio no contiene un modelo nuevo: es una conversión cuantizada del modelo base Qwen/Qwen3-TTS-12Hz-0.6B-Base, con la particularidad de que el mmproj incluye el encoder necesario para clonación de voz, algo que las conversiones GGUF genéricas no incorporan.

El modelo resuelve el problema de ejecutar TTS con clonación de voz de baja latencia en hardware consumer de AMD, un ecosistema tradicionalmente menos cubierto que el de NVIDIA. Con 602 millones de parámetros y un tamaño de repositorio de 1,2 GB, está pensado para integrarse en pipelines de conversación en tiempo real mediante llama.cpp `llama-server` y un parche específico de FLEMMA que añade streaming de baja latencia exacto.

Es relevante ahora porque demuestra que un stack completo de videollamada con IA (visión, ASR, TTS y avatares) puede correr en una sola APU Strix Halo, y porque publica un mmproj con encoder de clonación que cubre una carencia de las conversiones GGUF habituales del modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen3-TTS 12Hz, tokenizador de voz en mmproj) |
| Parámetros totales | 602.341.376 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q8_0 (talker y mmproj) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El repositorio contiene dos artefactos: `qwen3tts/qwen3-tts-0.6b-q8_0.gguf`, el "talker" de Qwen3-TTS 0.6B Base cuantizado a Q8_0, y `qwen3tts/mmproj-qwen3-tts-0.6b-q8_0.gguf`, el tokenizador de voz (encoder más codec) empaquetado como mmproj, también en Q8_0. Ambos se generaron con `convert_hf_to_gguf.py` de llama.cpp, usando `--outtype q8_0` y `--mmproj` para el tokenizador. La innovación destacable del mmproj es que incluye el encoder necesario para clonación de voz, ausente en las conversiones GGUF genéricas.

No se dispone de información sobre la arquitectura interna del modelo base, el volumen o composición de los datos de entrenamiento, ni sobre si se aplicaron técnicas de alineación como RLHF o DPO. Tampoco se documentan innovaciones de decodificación más allá del parche de streaming `strix/llama.cpp-qwen3tts-stream.patch` que FLEMMA aplica a llama.cpp para obtener streaming de baja latencia exacto. El resto de modelos del sistema FLEMMA (Qwen3-VL GGUF, Whisper, Kokoro, AVTR-1, LivePortrait/Ditto) se descargan de sus fuentes originales y no forman parte de este repositorio.

## Capacidades

- Síntesis de voz (text-to-speech) a partir de texto, mediante el talker Qwen3-TTS 0.6B.
- Clonación de voz: el mmproj incluye el encoder necesario, a diferencia de las conversiones GGUF genéricas.
- Streaming de baja latencia exacto gracias al parche de llama.cpp incluido en el proyecto FLEMMA.
- Integración en un pipeline de videollamada en tiempo real cara a cara con IA.
- Ejecución en GPU AMD vía ROCm (gfx1151, Strix Halo).
- Compatibilidad con endpoints (tag `endpoints_compatible`) y con `llama-server` de llama.cpp.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling, agentes, visión, audio de entrada o modo de razonamiento: no documentados para este artefacto.

## Casos de uso

- Videollamada con IA en tiempo real: el par de GGUF (talker más mmproj) se carga en `llama-server` con el parche de streaming de FLEMMA para generar respuestas habladas de baja latencia dentro de una conversación cara a cara.
- Clonación de voz en asistentes locales: el encoder incluido en el mmproj permite condicionar la síntesis con una muestra de voz de referencia, útil para asistentes personalizados que mantengan una identidad vocal consistente.
- Despliegue en hardware AMD consumer: al estar cuantizado a Q8_0 y orientado a gfx1151, permite montar un servicio de TTS en una APU Strix Halo sin GPU NVIDIA, reduciendo coste de infraestructura.
- Prototipado de agentes conversacionales con voz: combinado con Whisper para ASR y Qwen3-VL para visión, forma un stack completo de agente multimodal que escucha, ve y responde hablando en una sola máquina.
- Integración en aplicaciones de accesibilidad: lectura en voz alta con voz clonada del propio usuario para personas que pierden la capacidad de hablar, ejecutándose en local sin enviar datos de voz a la nube.
- Evaluación de llama.cpp para TTS: sirve como referencia práctica de conversión de un modelo Qwen3-TTS a GGUF con mmproj, útil para equipos que quieran replicar el proceso con otras variantes del modelo base.
- Demos de investigación en interacción humano-máquina: la naturaleza todo-en-uno del sistema FLEMMA facilita experimentos de conversación multimodal con latencia controlada en un único equipo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio pesa 1,2 GB en total (talker Q8_0 más mmproj Q8_0); se requiere espacio adicional para el contexto y el resto del pipeline FLEMMA.
- GPU de referencia: AMD Strix Halo (gfx1151) con ROCm; es el hardware para el que se ha validado el sistema según la model card.
- GPU NVIDIA: no se documenta soporte específico; al ser GGUF para llama.cpp, podría ejecutarse en otras GPU compatibles con llama.cpp, pero no está verificado en la información disponible.
- Cabe en hardware consumer tipo APU Strix Halo; no se especifican requisitos para GPU consumer discretas.
- Opciones de despliegue: llama.cpp `llama-server` con el parche `strix/llama.cpp-qwen3tts-stream.patch`; el script `setup_flemma.sh` descarga los pesos automáticamente.
- Latencia y throughput: no disponibles; la model card solo indica que el parche añade streaming de baja latencia exacto.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| audiohacking/flemma (Qwen3-TTS 0.6B Q8_0) | 602 M | no disponible | GGUF | Apache-2.0 | mmproj con encoder de clonación; orientado a Strix Halo |
| Qwen/Qwen3-TTS-12Hz-0.6B-Base | 0,6 B | no disponible | safetensors (original) | Apache-2.0 | Modelo base sin cuantizar; requiere stack de inferencia original |
| Conversiones GGUF genéricas de Qwen3-TTS | 0,6 B | no disponible | GGUF | Apache-2.0 | Sin encoder de clonación en el mmproj según la model card |

No se dispone de datos de rendimiento comparativo entre estas opciones en la información proporcionada.

## Limitaciones y advertencias

- El repositorio no es un modelo autónomo: está diseñado para el sistema FLEMMA y depende de su parche de llama.cpp para el streaming de baja latencia.
- Solo se incluyen los pesos del TTS; el resto del pipeline (visión, ASR, avatares) se descarga de fuentes externas.
- Idiomas soportados no documentados; no se puede garantizar cobertura multilingüe.
- No hay información sobre sesgos, riesgo de alucinación o calidad de la clonación en voces fuera de dominio.
- La clonación de voz conlleva riesgos de suplantación de identidad y uso indebido; aunque la licencia es Apache-2.0, conviene aplicar controles de consentimiento en producción.
- No se documentan requisitos de contexto ni límites de longitud de entrada para el texto a sintetizar.
- El soporte está validado para AMD Strix Halo con ROCm; el comportamiento en otras GPU no está verificado.
- Al ser una conversión de pesos, hereda las limitaciones del modelo base Qwen3-TTS 0.6B, no detalladas en la información disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/audiohacking/flemma
- Repositorio del proyecto FLEMMA: https://github.com/audiohacking/flemma-demo
- Modelo base: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-0.6B-Base
