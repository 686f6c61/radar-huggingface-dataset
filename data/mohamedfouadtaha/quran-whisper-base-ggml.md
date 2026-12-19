# mohamedfouadtaha/quran-whisper-base-ggml

## Resumen

Quran Whisper (base) en formato whisper.cpp es una conversión del modelo Tarteel AI `whisper-base-ar-quran`, un fine-tune de OpenAI Whisper base especializado en reconocimiento automático de habla (ASR) en árabe coránico. El autor, mohamedfouadtaha, ha convertido los pesos originales a formato GGML y los ha cuantizado a `q5_1`, reduciendo el tamaño a 59,7 MB para permitir inferencia completamente offline en dispositivos móviles.

El modelo está pensado para una tarea muy concreta: identificar la sura y aleya de una recitación coránica a partir de audio. Se utiliza en la aplicación «المصحف», donde la función «تعرّف على التلاوة» analiza el audio localmente en el dispositivo sin subirlo a ningún servidor. La arquitectura subyacente es Whisper base de OpenAI (transformer encoder-decoder), con un contexto de decodificador de 448 posiciones según la configuración original.

Su relevancia radica en que demuestra un flujo de trabajo reproducible de conversión y cuantización de un modelo ASR especializado para despliegue en el borde (edge), con licencia Apache-2.0 y sin dependencias de nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper base (transformer encoder-decoder) |
| Parametros totales | no disponible (Whisper base tiene aproximadamente 74 millones, dato no confirmado en la ficha) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 448 posiciones en el decodificador (según `max_target_positions` de la configuración original) |
| Tipos de cuantizacion | q5_1 (formato GGML) |
| Idiomas soportados | Árabe (ar) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGML (`.bin`), compatible con whisper.cpp |

## Arquitectura y entrenamiento

El modelo es una conversión directa de `tarteel-ai/whisper-base-ar-quran`, un fine-tune de OpenAI Whisper base sobre datos de recitación coránica en árabe. La arquitectura es la de Whisper: un encoder de audio y un decoder de texto basados en transformer, con una ventana de contexto de decodificador de 448 posiciones. El proceso de conversión se realizó con `models/convert-h5-to-ggml.py` de whisper.cpp y posteriormente se cuantizó con `whisper-quantize` al formato `q5_1`.

No se ha realizado ningún reentrenamiento ni modificación de los pesos más allá de la conversión de formato y la cuantización. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO en el modelo original.

## Capacidades

- Reconocimiento automático de habla (ASR) en árabe coránico.
- Identificación de sura y aleya a partir de una recitación (caso de uso principal declarado).
- Inferencia completamente offline en dispositivos móviles gracias al formato GGML cuantizado.
- Ejecución mediante whisper.cpp, lo que permite integración en aplicaciones nativas sin dependencias de servidor.
- No se documentan capacidades de tool calling, agentes, visión, audio adicional ni modo de razonamiento extendido.
- Capacidad multilingüe limitada al árabe (etiqueta `ar`).

## Casos de uso

- Identificación de sura y aleya en aplicaciones coránicas: el modelo recibe un fragmento de recitación y determina la sura y aleya correspondientes, funcionando en el dispositivo sin conexión, tal como se implementa en la app «المصحف».
- Reconocimiento de recitación en tiempo real en móviles: al estar cuantizado a 59,7 MB en formato GGML, puede ejecutarse en smartphones con recursos limitados mediante whisper.cpp.
- Aplicaciones educativas de memorización del Corán: permite verificar qué versículo está recitando el usuario y comparar con la referencia, todo localmente.
- Herramientas de accesibilidad para personas con discapacidad auditiva: transcripción de recitaciones coránicas en árabe en entornos sin conectividad.
- Sistemas de búsqueda por voz en corpus coránicos: indexación y recuperación de versículos a partir de consultas habladas.
- Integración en dispositivos embebidos o Raspberry Pi: el tamaño reducido y la cuantización q5_1 permiten despliegue en hardware con poca memoria.
- Aplicaciones de análisis de recitación en entornos sin red: mezquitas, escuelas o dispositivos aislados donde no se puede depender de servicios en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 60 MB para los pesos cuantizados a q5_1; el consumo total en memoria depende del runtime de whisper.cpp y del buffer de audio (del orden de cientos de MB en la práctica).
- GPU recomendadas: no se especifican; el modelo está orientado a CPU y dispositivos móviles.
- Cabe en GPU consumer: sí, en cualquier GPU consumer moderna e incluso en CPUs y móviles.
- Opciones de despliegue: whisper.cpp (formato GGML nativo), integración en aplicaciones móviles mediante bindings de whisper.cpp; no se mencionan vLLM, Ollama ni TGI (no aplicables a este formato).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| quran-whisper-base-ggml (este) | no disponible (Whisper base) | 448 (decoder) | Árabe | Apache-2.0 | GGML q5_1 |
| tarteel-ai/whisper-base-ar-quran | no disponible (Whisper base) | 448 (decoder) | Árabe | Apache-2.0 | safetensors (original) |
| OpenAI Whisper base | ~74 M (no confirmado en la ficha) | 448 (decoder) | Multilingüe | Apache-2.0 | safetensors / GGML |

La diferencia principal frente al modelo original de Tarteel AI es el formato y la cuantización: este repositorio ofrece pesos GGML q5_1 listos para whisper.cpp, mientras que el original está en formato Hugging Face. Frente a Whisper base de OpenAI, este modelo está especializado en árabe coránico.

## Limitaciones y advertencias

- El modelo está especializado exclusivamente en árabe coránico; su rendimiento fuera de ese dominio no está documentado.
- Al estar cuantizado a q5_1, puede haber una ligera pérdida de precisión respecto a los pesos originales en punto flotante.
- No se han publicado benchmarks ni métricas de evaluación en la información disponible, por lo que no se puede cuantificar su precisión objetivamente.
- Riesgo de alucinación en transcripciones fuera del dominio coránico o con audio de baja calidad.
- La licencia Apache-2.0 permite uso comercial, pero se recomienda revisar las condiciones del modelo base original de Tarteel AI y de OpenAI Whisper.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que es una publicación reciente y sin validación comunitaria extensa.
- No se documentan sesgos específicos más allá de los inherentes al modelo base y al corpus de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/mohamedfouadtaha/quran-whisper-base-ggml
- Modelo base original: https://huggingface.co/tarteel-ai/whisper-base-ar-quran
- Tarteel AI en Hugging Face: https://huggingface.co/tarteel-ai
- OpenAI Whisper: https://github.com/openai/whisper
- whisper.cpp: https://github.com/ggml-org/whisper.cpp
