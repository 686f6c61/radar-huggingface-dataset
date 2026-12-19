# atdheu10/quran-whisper-ggml

## Resumen

`atdheu10/quran-whisper-ggml` es una conversión a formato GGML para `whisper.cpp` del modelo `tarteel-ai/whisper-base-ar-quran`, desarrollado originalmente por Tarteel AI. Se trata de un modelo de reconocimiento automático del habla (ASR) basado en la arquitectura Whisper de OpenAI, en su variante `base` (unos 74 millones de parámetros), afinado específicamente para árabe coránico. El autor de la conversión, `atdheu10`, publica el fichero `ggml-quran-base.bin` en precisión float16 sin modificar los pesos del modelo original.

El modelo resuelve la transcripción de recitación del Corán en árabe, un dominio con vocabulario, pronunciación y estructura muy particulares que los modelos Whisper genéricos suelen transcribir con errores. Al estar en formato GGML, puede ejecutarse localmente con `whisper.cpp` en CPU o GPU sin necesidad de Python ni de dependencias pesadas, lo que facilita su integración en aplicaciones de escritorio, móviles o servidores con recursos limitados.

La relevancia de esta ficha radica en que documenta una conversión ligera (147.951.465 bytes, aproximadamente 0,14 GB) de un modelo especializado, con licencia Apache 2.0 y soporte exclusivo para árabe. No se dispone de información sobre benchmarks, pipeline de inferencia ni datos de entrenamiento más allá de lo indicado en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (transformer encoder-decoder) |
| Parametros totales | no disponible (variante `base` de Whisper, aproximadamente 74 millones segun la arquitectura estandar) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | float16 (GGML) |
| Idiomas soportados | arabe (`ar`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGML (`ggml-quran-base.bin`) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Whisper `base` de OpenAI, un transformer encoder-decoder diseñado para tareas de reconocimiento automático del habla y traducción. El modelo original `tarteel-ai/whisper-base-ar-quran` fue afinado por Tarteel AI sobre datos de recitación coránica en árabe, partiendo del checkpoint Whisper base. No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO.

La conversión realizada por `atdheu10` es una transformación de formato a GGML en precisión float16, sin cambios en los pesos ni en la arquitectura. El fichero resultante ocupa 147.951.465 bytes y tiene el hash SHA-256 `aaebca10e2a65a6dda073a6b3ac59900f91887628acf872c565a0198ee850ead`. No se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Reconocimiento automático del habla (ASR) en árabe, especializado en recitación coránica.
- Transcripción de audio a texto en árabe con vocabulario y pronunciación coránicos.
- Ejecución local mediante `whisper.cpp` en CPU o GPU.
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- No se documenta soporte multilingüe más allá del árabe.
- No se documentan capacidades de visión, audio generativo ni modo de razonamiento explícito.

## Casos de uso

- Transcripción de recitación coránica en aplicaciones móviles o de escritorio: el modelo puede convertir audio de recitadores en texto árabe gracias a su afinado específico y a su formato GGML, que permite ejecución local sin conexión.
- Verificación de memorización (hifz) en herramientas educativas: se puede comparar la transcripción del audio del estudiante con el texto coránico de referencia para detectar errores de pronunciación o versículos omitidos.
- Indexación y búsqueda de audio coránico: transcribir grabaciones de recitaciones para generar metadatos y permitir búsquedas por texto en archivos de audio.
- Subtitulado automático de vídeos de recitación: generar subtítulos en árabe para contenido religioso en plataformas de vídeo, ejecutando el modelo en servidores con recursos limitados.
- Integración en pipelines de procesamiento de audio en servidores sin GPU: al estar en formato GGML, puede ejecutarse en CPU con `whisper.cpp`, lo que reduce costes de infraestructura.
- Aplicaciones de asistencia a personas con discapacidad auditiva: transcripción en tiempo casi real de recitaciones en entornos con hardware modesto.
- Procesamiento por lotes de archivos de audio coránico: transcripción masiva de grabaciones para construir corpus de texto alineado con audio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el fichero GGML en float16 ocupa aproximadamente 0,14 GB, por lo que la huella de memoria es reducida.
- GPU recomendadas: no disponible; al ser un modelo `base` de Whisper en GGML, es viable en GPU consumer como RTX 3060, RTX 4090 o superiores, así como en GPUs de datacenter (A100, H100) si se requiere mayor throughput.
- Cabe en GPU consumer: sí, con margen amplio, dado el tamaño del fichero.
- Opciones de despliegue: `whisper.cpp` (formato nativo GGML); no se documentan otras opciones como vLLM, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `atdheu10/quran-whisper-ggml` | ~74 M (base) | no disponible | no disponible | Apache 2.0 | Hugging Face (GGML) |
| `tarteel-ai/whisper-base-ar-quran` | ~74 M (base) | no disponible | no disponible | Apache 2.0 | Hugging Face (pesos originales) |
| Whisper base de OpenAI | ~74 M | no disponible | no disponible en esta ficha | MIT | Hugging Face / OpenAI |

No se dispone de datos de rendimiento comparativo en la información proporcionada. La diferencia principal entre este modelo y el original de Tarteel AI es el formato (GGML frente a pesos originales), y frente a Whisper base de OpenAI, el afinado específico para árabe coránico.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; al estar afinado solo en árabe coránico, su rendimiento fuera de ese dominio puede degradarse.
- Riesgo de alucinación: no se documenta; los modelos ASR pueden producir transcripciones incorrectas en audio ruidoso o con pronunciación atípica.
- Limitaciones de contexto o idioma: soporte exclusivo para árabe (`ar`); no se documenta soporte para otros idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución; se debe mantener el aviso de licencia y crédito a Tarteel AI.
- Caveats para producción: el modelo es una conversión de formato sin validación adicional documentada; no se han publicado benchmarks ni evaluaciones de calidad. El repositorio tiene 0 descargas y 0 likes, lo que indica ausencia de validación comunitaria. La fecha de creación y actualización es 2026-12-18, posterior a la fecha actual, lo que debe verificarse antes de su uso.

## Enlaces

- Hugging Face: https://huggingface.co/atdheu10/quran-whisper-ggml
- Modelo base: https://huggingface.co/tarteel-ai/whisper-base-ar-quran
