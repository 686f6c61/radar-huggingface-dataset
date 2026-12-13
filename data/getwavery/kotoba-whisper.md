# getwavery/kotoba-whisper

## Resumen

kotoba-whisper es una conversión al formato GGUF del modelo kotoba-tech/kotoba-whisper-v2.0, un sistema de reconocimiento automático del habla (ASR) derivado de la familia Whisper de OpenAI y ajustado por kotoba-tech para la transcripción de audio en japonés. Esta publicación concreta, alojada por el usuario getwavery, no introduce un modelo nuevo: empaqueta los pesos originales en una única cuantización Q6_K de 649.351.872 bytes, pensada para su uso con el motor transcribe.cpp 0.6.0 que emplea la aplicación Wavery Studio.

El modelo subyacente cuenta con 756.431.888 parámetros y una arquitectura transformer encoder-decoder característica de Whisper, diseñada para convertir audio en texto. La relevancia de esta ficha radica en que ofrece una vía de despliegue ligera y portable del ASR japonés de kotoba-whisper fuera del ecosistema Python habitual, a través de un runtime en C++ optimizado para CPU.

La licencia Apache 2.0 del modelo original se mantiene intacta tras la cuantización, lo que permite uso comercial. No obstante, la información publicada por el autor es mínima: no se detallan idiomas soportados, composición del dataset de ajuste ni resultados de benchmarks en esta página.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (familia Whisper) |
| Parametros totales | 756.431.888 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s propia de Whisper, no confirmada en esta publicacion) |
| Tipos de cuantizacion | Q6_K (unica publicada) |
| Idiomas soportados | no disponible en esta publicacion (el modelo base esta orientado al japones) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La arquitectura corresponde a Whisper, un transformer encoder-decoder que procesa espectrogramas Mel de audio y genera tokens de texto de forma autorregresiva. El modelo base kotoba-whisper-v2.0 fue desarrollado por kotoba-tech como un ajuste fino de Whisper para transcripción en japonés, incorporando mejoras de segmentación y puntuación respecto a versiones anteriores de la familia kotoba-whisper.

Esta publicación no aporta información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. Tampoco documenta innovaciones técnicas más allá de la propia conversión a GGUF y la cuantización Q6_K, que reduce el tamaño de los pesos manteniendo una precisión cercana a la de los pesos originales en coma flotante. El único artefacto publicado es inmutable: su nombre incluye la versión y no se sobrescribe, de modo que cualquier reconversión futura se publicaría como un archivo nuevo.

## Capacidades

- Reconocimiento automático del habla: transcripción de audio a texto, tarea principal del pipeline automatic-speech-recognition.
- Transcripción en japonés: el modelo base está ajustado específicamente para este idioma, aunque esta publicación no lo declara explícitamente en sus metadatos.
- Segmentación y puntuación: el ajuste de kotoba-tech sobre Whisper mejora la división en segmentos y la puntuación del texto transcrito.
- Ejecución en runtime C++: compatible con transcribe.cpp 0.6.0, lo que permite inferencia sin dependencias de Python.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible en esta publicación.
- Modo thinking, visión o audio de entrada más allá del propio ASR: no disponible.

## Casos de uso

- Transcripción de reuniones en japonés: el modelo convierte grabaciones de audio en actas de texto, aprovechando el ajuste específico de kotoba-whisper para segmentación y puntuación en este idioma.
- Subtitulado de vídeo: integrado en transcribe.cpp, permite generar pistas de subtítulos para contenido audiovisual japonés en pipelines de postproducción sin depender de Python.
- Aplicaciones de escritorio con inferencia local: al ser un GGUF de 0,6 GB ejecutable en C++, encaja en herramientas de escritorio que transcriben audio sin conexión ni servicios en la nube.
- Archivado y búsqueda de audio: transcripción por lotes de archivos de audio para indexar y buscar contenido hablado en japonés.
- Accesibilidad: generación de transcripciones en tiempo casi real para personas con discapacidad auditiva en entornos donde el audio es japonés.
- Preprocesado de datos para entrenamiento: conversión de corpus de audio japonés a texto para construir datasets de otros modelos o sistemas de análisis.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo Q6_K pesa 649.351.872 bytes (unos 0,6 GB); en GPU la huella de memoria es reducida, del orden de 1 a 2 GB incluyendo buffers de activación, aunque no se han publicado mediciones.
- GPU recomendadas: no disponible; por tamaño, cualquier GPU con 2 GB o más de memoria debería poder alojarlo, pero no hay datos oficiales.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier tarjeta con al menos 2 GB de VRAM (por ejemplo, GTX 1050 Ti o superiores), si bien esta afirmación no está verificada por el autor.
- Opciones de despliegue: transcribe.cpp 0.6.0 es el runtime objetivo declarado. No se indica compatibilidad con llama.cpp, Ollama, vLLM o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| getwavery/kotoba-whisper (esta publicacion) | 756.431.888 | no disponible | GGUF Q6_K | Apache 2.0 | Hugging Face |
| kotoba-tech/kotoba-whisper-v2.0 | no disponible en esta ficha | no disponible | safetensors (original) | Apache 2.0 | Hugging Face |
| openai/whisper-large-v3 | 1.550 millones | ventana de audio de 30 s | safetensors, GGUF | Apache 2.0 | Hugging Face |
| openai/whisper-small | 244 millones | ventana de audio de 30 s | safetensors, GGUF | Apache 2.0 | Hugging Face |

La comparación con whisper-large-v3 y whisper-small se ofrece como referencia de categoría; los datos de esos modelos no proceden de la información proporcionada en esta ficha y deben verificarse en sus páginas oficiales.

## Limitaciones y advertencias

- La model card es extremadamente escueta: no documenta idiomas, dataset, benchmarks ni limitaciones conocidas.
- El modelo base está orientado al japonés; su uso en otros idiomas puede degradar la calidad de transcripción.
- Riesgo de alucinación en pasajes de audio con ruido, silencios prolongados o habla solapada, comportamiento habitual en la familia Whisper.
- Sesgos lingüísticos y demográficos heredados del modelo original y de sus datos de ajuste, no documentados en esta publicación.
- Solo se publica una cuantización Q6_K; no hay variantes Q4, Q5 u Q8 para ajustar el equilibrio entre tamaño y precisión.
- La compatibilidad se declara exclusivamente con transcribe.cpp 0.6.0; otros runtimes GGUF no están verificados.
- El repositorio tiene 0 descargas y 0 likes, y fue creado y actualizado en la misma marca temporal, lo que sugiere una publicación reciente y sin validación comunitaria.
- La licencia Apache 2.0 permite uso comercial, pero la atribución a los autores originales de los pesos sigue siendo obligatoria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/getwavery/kotoba-whisper
- Modelo base: https://huggingface.co/kotoba-tech/kotoba-whisper-v2.0
- Revisión concreta del modelo base: https://huggingface.co/kotoba-tech/kotoba-whisper-v2.0/tree/7eb575277d18909a4af8a24e3ae8cce2e99794ae
- Runtime transcribe.cpp: https://github.com/handy-computer/transcribe.cpp
