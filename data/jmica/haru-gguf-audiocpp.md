# Jmica/Haru-GGUF-audiocpp

## Resumen

Haru-4B GGUF para audio.cpp es una conversión al formato GGUF del checkpoint Haru-4B desarrollado por Higurashi AI, empaquetada por el usuario Jmica para su uso con la librería audio.cpp. El modelo está etiquetado como audio-to-audio: recibe audio y produce audio, lo que lo sitúa en la categoría de modelos generativos de voz y audio conversacional. Esta conversión concreta incluye los pesos del backbone en cuantización Q8_0, el tokenizer, el códec de audio y la configuración del modelo en un único archivo GGUF de aproximadamente 6,6 GB.

La relevancia de esta ficha radica en que permite ejecutar un modelo de audio de 4B parámetros en entornos locales mediante audio.cpp, una alternativa a otros runtimes de inferencia. El paquete integra el códec acústico VibeVoice (licencia MIT) junto con los pesos del modelo base (licencia Apache 2.0), y requiere un loader específico introducido en el PR #1560 del repositorio audio.cpp.

La información pública disponible es escasa: el repositorio no registra descargas ni interacciones, no declara idiomas soportados y la model card se limita a instrucciones de descarga y empaquetado. Los detalles sobre arquitectura interna, datos de entrenamiento y benchmarks del modelo base no se incluyen en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Haru-4B de Higurashi AI; detalles no incluidos en la informacion) |
| Parametros totales | 4B (según nombre del modelo base Haru-4B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (backbone); el ecosistema Haru incluye además perfiles IQ2_S/IQ4_XS para la variante 122B |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (modelo); códec VibeVoice embebido bajo licencia MIT |
| Formato de pesos | GGUF (archivo único Haru-4B-Q8_0.gguf, ~6,6 GB) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo base Haru-4B en los materiales proporcionados. Por la etiqueta de pipeline (audio-to-audio) y la inclusión de un códec acústico VibeVoice en el paquete GGUF, se trata de un modelo generativo de audio que opera sobre representaciones discretas producidas por dicho códec. El paquete incluye el backbone cuantizado a Q8_0, el tokenizer, el códec y la configuración, lo que sugiere una arquitectura de tipo modelo de lenguaje sobre tokens de audio.

Tampoco se detallan el volumen de datos de entrenamiento, la composición del dataset ni si se aplicaron técnicas de alineación como RLHF o DPO. La model card únicamente describe el proceso de empaquetado para audio.cpp y remite a la guía de configuración de Haru para la variante de 122B, que emplea un perfil `qat-iq` para preservar los pesos de expertos en cuantizaciones IQ2_S e IQ4_XS, lo que indica que la familia Haru incluye variantes con arquitectura de mezcla de expertos (MoE) en el modelo grande, aunque no se confirma para el 4B.

## Capacidades

- Generación audio-a-audio: el pipeline declarado es audio-to-audio, orientado a tareas de voz y audio generativo.
- Procesamiento de audio mediante códec acústico VibeVoice embebido en el paquete GGUF.
- Ejecución local a través de audio.cpp con un loader específico (PR #1560).
- Soporte de tool calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible; el repositorio no declara idiomas.
- Modo thinking, visión o audio de entrada adicional: no disponible en la información proporcionada.

## Casos de uso

- Síntesis de voz local: ejecutar el modelo con audio.cpp en una máquina de desarrollo para generar locuciones a partir de audio de referencia, sin depender de servicios en la nube, gracias al paquete GGUF autocontenido.
- Prototipado de asistentes de voz: integrar el modelo en un pipeline de conversación por turnos donde la entrada y la salida sean audio, usando el códec VibeVoice incluido para la codificación y decodificación.
- Investigación en modelos generativos de audio: servir como checkpoint de referencia de 4B parámetros para experimentos de evaluación y comparación con otros modelos audio-a-audio.
- Conversión de voz (voice conversion) en entornos controlados: emplear la naturaleza audio-a-audio del modelo para transformar características de una grabación de entrada en una salida sintetizada.
- Despliegue en estaciones de trabajo sin GPU de datacenter: el tamaño de 6,6 GB en Q8_0 permite cargar el modelo en equipos con memoria unificada o GPU de consumo, facilitando pruebas offline.
- Integración en herramientas de accesibilidad: generar audio sintético para lectores de pantalla o interfaces habladas en aplicaciones de escritorio que ya utilicen audio.cpp como backend.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo Q8_0 ocupa aproximadamente 6,6 GB, por lo que se necesita al menos esa cantidad de memoria más el overhead del runtime de audio.cpp y del códec.
- GPU recomendadas: no disponibles en la información proporcionada; por tamaño, una GPU con 8-12 GB de VRAM (por ejemplo, RTX 3060 12 GB, RTX 4070) sería el mínimo razonable para el archivo Q8_0, aunque no se confirma compatibilidad.
- GPU de consumo: probablemente cabe en GPUs consumer con 8 GB o más de VRAM en Q8_0, sujeto a verificación con el loader de audio.cpp.
- Opciones de despliegue: audio.cpp con el loader de Haru (PR #1560); no se indica soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de rendimiento ni especificaciones detalladas de modelos comparables de la misma categoría (audio-a-audio de tamaño similar) que permitan una comparación rigurosa.

## Limitaciones y advertencias

- Información pública muy limitada: el repositorio no declara idiomas, contexto, arquitectura ni benchmarks, lo que dificulta evaluar su idoneidad para producción.
- Dependencia de un runtime específico: requiere el loader de Haru en audio.cpp (PR #1560), lo que limita la portabilidad frente a formatos estándar como llama.cpp.
- Licencias mixtas: los pesos del modelo son Apache 2.0, pero el códec VibeVoice embebido es MIT; es necesario revisar los avisos de terceros incluidos antes de redistribuir.
- Riesgo de alucinación y artefactos de audio: no se documentan evaluaciones de calidad ni de fidelidad de la síntesis.
- Sin datos de sesgos: no se ha publicado información sobre sesgos demográficos, acentos o idiomas cubiertos.
- Cuantización única Q8_0 en este repositorio: no se ofrecen variantes más pequeñas (Q4, IQ) para el 4B, lo que eleva el requisito de memoria.
- Fecha de creación futura (2026-12-09) en los metadatos: conviene verificar la vigencia y el mantenimiento del repositorio antes de adoptarlo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Jmica/Haru-GGUF-audiocpp
- Archivo de pesos: https://huggingface.co/Jmica/Haru-GGUF-audiocpp/resolve/main/Haru-4B-Q8_0.gguf
- Modelo base: https://huggingface.co/higurashi-ai/Haru-4B
- Variante 122B GGUF: https://huggingface.co/higurashi-ai/Haru-122B-A10B-Preview-GGUF
- PR del loader en audio.cpp: https://github.com/0xShug0/audio.cpp/pull/1560
- Guía de configuración de Haru: https://github.com/JarodMica/audio.cpp/blob/16fd7964bd7d6ad1517cf12451ca4a69b4596d57/docs/community_models/haru.md
