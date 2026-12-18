# getwavery/whisper-turbo

## Resumen

whisper-turbo es una conversión a formato GGUF del modelo de reconocimiento automático del habla (ASR) `openai/whisper-large-v3-turbo`, publicada por el usuario getwavery. Se trata de un espejo byte a byte del fichero generado por el proyecto transcribe.cpp (handy-computer) en el commit `18ada752005f`, con cuantización Q6_K, pensado para que Wavery Studio descargue los pesos desde un repositorio bajo su control. El repositorio contiene un único fichero de 692.536.896 bytes (aproximadamente 0,7 GB) con SHA-256 `b8b4d57e1a6fc49bcd7843faadf224c27cb27707e13db7e6dbfbfffe39878103`.

El modelo base, Whisper large-v3-turbo, es una variante destilada de Whisper large-v3 en la que el decodificador se reduce de 32 a 4 capas, lo que disminuye de forma notable la latencia de inferencia manteniendo una precisión cercana a la del modelo original. Los metadatos del Hub indican 808.904.208 parámetros de pesos completos. Su relevancia práctica radica en que permite ejecutar transcripción de voz de alta calidad en entornos locales y con requisitos de memoria moderados, sin depender de una API externa.

La ficha se basa únicamente en los metadatos del Hub y en la model card proporcionada; el autor no publica detalles adicionales sobre entrenamiento, idiomas o rendimiento medido.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper large-v3-turbo, decodificador de 4 capas) |
| Parámetros totales | 808.904.208 (metadatos del Hub) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Q6_K (único fichero publicado) |
| Idiomas soportados | No disponible en la información proporcionada |
| Licencia | MIT |
| Formato de pesos | GGUF |
| Tamaño del fichero | 692.536.896 bytes (~0,7 GB) |
| SHA-256 | `b8b4d57e1a6fc49bcd7843faadf224c27cb27707e13db7e6dbfbfffe39878103` |
| Modelo base | openai/whisper-large-v3-turbo |
| Librería | gguf |
| Pipeline | automatic-speech-recognition |

## Arquitectura y entrenamiento

El modelo subyacente es Whisper large-v3-turbo, una arquitectura encoder-decoder de tipo transformer para reconocimiento automático del habla. La innovación principal de la variante turbo es la reducción del decodificador a 4 capas (frente a las 32 de large-v3), lo que acelera la generación de tokens de texto sin degradar significativamente la calidad de transcripción. El repositorio no documenta el proceso de entrenamiento, el número de tokens utilizados, la composición del dataset ni si se aplicaron técnicas de ajuste como RLHF o DPO.

La contribución de este repositorio concreto es exclusivamente de conversión y cuantización: el proyecto transcribe.cpp (MIT) transforma los pesos originales de OpenAI a GGUF y los cuantiza a Q6_K. No se introduce ningún cambio en la arquitectura ni en los pesos más allá de la cuantización. Cada fichero se publica como versión inmutable, identificada por el nombre, y no se sobrescribe.

## Capacidades

- Reconocimiento automático del habla (transcripción de audio a texto).
- Inferencia local mediante el formato GGUF y el runtime transcribe.cpp 0.6.0.
- Cuantización Q6_K que reduce el tamaño de los pesos a ~0,7 GB.
- Capacidades multilingües: no confirmadas en la información disponible para este repositorio (el modelo base Whisper large-v3-turbo es multilingüe, pero la model card no lo detalla).
- Soporte de tool calling, agentes, visión o audio adicional: no disponible (el modelo es exclusivamente ASR).

## Casos de uso

- Transcripción local de reuniones y notas de voz: el modelo puede ejecutarse en un equipo de escritorio sin conexión a internet, convirtiendo grabaciones en texto con un fichero de ~0,7 GB que cabe en memoria RAM convencional.
- Subtitulado automático de vídeo: integrado en un pipeline de postproducción mediante transcribe.cpp, permite generar subtítulos en local con baja latencia gracias al decodificador reducido de la variante turbo.
- Aplicaciones de accesibilidad: transcripción en tiempo real de audio para personas con discapacidad auditiva, desplegable en dispositivos con recursos limitados al no requerir GPU de gran memoria.
- Procesamiento por lotes de archivos de audio: al ser un fichero GGUF inmutable y versionado, encaja en pipelines reproducibles donde se necesita fijar la versión exacta del modelo mediante su SHA-256.
- Integración en herramientas de escritorio: el repositorio está pensado para que Wavery Studio descargue los pesos desde un repositorio controlado, lo que facilita la distribución empaquetada de la funcionalidad de transcripción.
- Evaluación y benchmarking de runtimes ASR: al ser un espejo byte a byte del fichero de handy-computer, sirve para comparar el rendimiento de transcribe.cpp frente a otras implementaciones (whisper.cpp, faster-whisper) con pesos idénticos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: aproximadamente 0,7 GB para los pesos en Q6_K, más el overhead del runtime y del buffer de audio; el consumo total dependerá de la implementación (transcribe.cpp) y no está documentado.
- GPU recomendadas: no disponible en la información proporcionada. Por el tamaño del fichero, el modelo cabe en GPUs de consumo como RTX 3060, RTX 4060 o superiores, así como en CPU.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con al menos 2 GB de memoria libre, aunque no hay datos oficiales que lo confirmen.
- Opciones de despliegue: transcribe.cpp 0.6.0 (runtime objetivo declarado). No se mencionan vLLM, llama.cpp, Ollama ni TGI en la model card.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| getwavery/whisper-turbo (Q6_K) | 808.904.208 | No disponible | GGUF | MIT | Hugging Face (0 descargas) |
| openai/whisper-large-v3-turbo | No disponible en esta ficha | No disponible | Safetensors (modelo original) | MIT | Hugging Face |
| handy-computer/whisper-large-v3-turbo-gguf | No disponible en esta ficha | No disponible | GGUF | MIT | Hugging Face (fuente del espejo) |

La diferencia entre este repositorio y su fuente (handy-computer) es únicamente el alojamiento: los ficheros son byte a byte idénticos. Frente al modelo original de OpenAI, la diferencia es el formato (GGUF cuantizado Q6_K frente a pesos sin cuantizar) y el runtime objetivo (transcribe.cpp frente a las librerías de OpenAI).

## Limitaciones y advertencias

- Repositorio espejo: no aporta mejoras ni cambios respecto al fichero original de handy-computer; cualquier actualización del upstream requerirá un nuevo fichero con otro nombre.
- Solo se publica una cuantización (Q6_K); no hay versiones Q4, Q5 u Q8 para ajustar el compromiso entre tamaño y precisión.
- La model card no documenta idiomas soportados, longitud de contexto ni métricas de rendimiento; estos datos deben consultarse en la página del modelo base `openai/whisper-large-v3-turbo`.
- Riesgo de alucinación típico de los modelos Whisper en segmentos de audio con silencio, ruido o habla muy degradada; conviene aplicar filtros de confianza en producción.
- Sesgos: no documentados en la información disponible; heredados del modelo base de OpenAI.
- Licencia MIT: permite uso comercial con atribución a OpenAI (pesos) y al proyecto transcribe.cpp (conversión y cuantización), según indica la propia model card.
- Runtime específico: el fichero está pensado para transcribe.cpp 0.6.0; la compatibilidad con otras implementaciones GGUF (llama.cpp, whisper.cpp) no está garantizada.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en producción.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/getwavery/whisper-turbo
- Modelo base: https://huggingface.co/openai/whisper-large-v3-turbo
- Fuente del fichero GGUF: https://huggingface.co/handy-computer/whisper-large-v3-turbo-gguf/tree/18ada752005f5fddef499256f9a458d0b37a203a
- Runtime transcribe.cpp: https://github.com/handy-computer/transcribe.cpp
