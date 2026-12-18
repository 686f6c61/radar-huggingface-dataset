# MSohailNawaz/awaaz-urdu-whisper

## Resumen

Awaaz Urdu Whisper es un paquete de modelos de reconocimiento automático del habla (ASR) en urdu, distribuidos en formato ggml para whisper.cpp. Los publica el usuario MSohailNawaz y forman parte de Awaaz, una aplicación de dictado offline para Windows. No se trata de un modelo entrenado desde cero: son conversiones y cuantizaciones de dos checkpoints existentes, uno basado en whisper-small y otro en whisper-large-v3-turbo con un adaptador LoRA en urdu fusionado.

El repositorio incluye tres ficheros: una variante small cuantizada a q8_0 (264 MB), pensada para transcripción en vivo sobre CPU modestas, y dos variantes turbo (q8_0 de 874 MB y q4_0 de 474 MB) orientadas a mayor precisión. Todos los modelos entienden únicamente urdu y se ejecutan con whisper.cpp o cualquier envoltorio construido sobre él, como Whisper.net.

Su relevancia es práctica: ofrece pesos listos para usar en un ecosistema (ggml/whisper.cpp) donde los modelos de ASR en urdu son escasos, con métricas de precisión y velocidad publicadas sobre el conjunto de test FLEURS en urdu y checksums SHA-256 verificables.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper), convertido a ggml |
| Parametros totales | No disponible (variantes derivadas de whisper-small y whisper-large-v3-turbo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (ventana de audio de 30 s propia de Whisper) |
| Tipos de cuantizacion | q8_0 y q4_0 (ggml); el autor probó q5_0 pero no lo publicó |
| Idiomas soportados | Urdu (ur) únicamente |
| Licencia | Apache-2.0 |
| Formato de pesos | ggml (.bin) para whisper.cpp |

## Arquitectura y entrenamiento

Los modelos siguen la arquitectura Whisper de OpenAI (encoder-decoder transformer con atención, entrada de audio de 16 kHz mono y ventana de 30 segundos). No hay entrenamiento nuevo por parte del autor del repositorio: el trabajo consiste en conversión de formato y cuantización.

La variante small se obtiene convirtiendo el checkpoint de khawajaaliarshad/whisper-small-urdu a ggml con el script de conversión de whisper.cpp y cuantizándolo a q8_0. Las variantes turbo parten de openai/whisper-large-v3-turbo, al que se fusiona el adaptador LoRA de awaaz-se-alfaaz/whisper-turbo-v3-urdu; el modelo fusionado se convierte a ggml y se cuantiza por separado a q8_0 y q4_0. El autor indica que q8_0 produjo el mismo texto que f16 en sus pruebas con aproximadamente la mitad del tamano.

## Capacidades

- Reconocimiento automático del habla en urdu, con salida de texto transcrito.
- Transcripción en tiempo casi real en CPU con la variante small q8_0 (0,15 s de proceso por segundo de audio con 8 hilos).
- Mayor precisión en la variante turbo q8_0, con 16,4 % de palabras erróneas en FLEURS urdu.
- Variante turbo q4_0 equilibrada: 18,7 % de palabras erróneas y aproximadamente un 30 % más rápida que q8_0 en CPU.
- Ejecución totalmente offline mediante whisper.cpp y derivados (Whisper.net, entre otros).
- No soporta tool calling, agentes, visión ni otras modalidades: es exclusivamente ASR de audio a texto en un único idioma.

## Casos de uso

- Dictado offline en escritorio: es el caso original de la aplicación Awaaz; la variante small q8_0 permite transcribir voz en vivo con unos 300 MB de memoria en una CPU corriente.
- Transcripción de reuniones y notas de voz en urdu: la variante turbo q8_0 reduce errores a costa de unos 1,5 GB de memoria y 0,51 s por segundo de audio con 8 hilos.
- Subtitulado de contenido en urdu: se puede procesar audio pregrabado por lotes con whisper-cli y generar transcripciones para vídeo o pódcast.
- Integración en aplicaciones .NET: al estar en ggml, se usa desde Whisper.net sin dependencias de nube ni GPU.
- Procesamiento en equipos sin GPU: las tres variantes están pensadas para CPU; la small mantiene el ritmo de habla en vivo y la q4_0 turbo ofrece un compromiso de precisión y velocidad.
- Archivado y búsqueda de audio en urdu: transcripción por lotes de grabaciones para indexar y buscar contenido textual.
- Entornos con requisitos de privacidad: al ejecutarse localmente y sin conexión, el audio no sale del equipo, lo que encaja en contextos con datos sensibles.

## Benchmarks y rendimiento

Evaluación publicada por el autor sobre el conjunto de test FLEURS en urdu (299 clips), con whisper.cpp en CPU (Intel i7-10700), comparando texto tras eliminar puntuación y diacríticos y normalizar variantes ortográficas:

| Fichero | Palabras erróneas | s por s de audio (8 hilos) | s por s de audio (4 hilos) |
|---|---|---|---|
| ggml-turbo-urdu-awaaz-q8_0.bin | 16,4 % | 0,51 | 0,67 |
| ggml-turbo-urdu-awaaz-q4_0.bin | 18,7 % | 0,35 | 0,45 |
| ggml-small-urdu-q8_0.bin | 25,9 % | 0,15 | 0,18 |

En los primeros 100 clips, el turbo q8_0 obtuvo un 14,4 % de palabras erróneas, frente a un mínimo del 21 % en los demás modelos públicos de Whisper en urdu que el autor probó. No se han publicado resultados de benchmarks adicionales (por ejemplo, MMLU o HumanEval no aplican a un modelo ASR) en la información disponible.

## Requisitos de hardware

- Memoria en inferencia: aproximadamente 300 MB para small q8_0, 1,1 GB para turbo q4_0 y 1,5 GB para turbo q8_0, según el autor.
- GPU: no se especifican GPU recomendadas; los modelos están orientados a CPU. whisper.cpp puede compilarse con soporte CUDA, pero no hay datos de rendimiento en GPU en la información disponible.
- Cabe en cualquier equipo de consumo: incluso la variante turbo q8_0 necesita menos de 2 GB de memoria, por lo que funciona en portátiles corrientes.
- Despliegue: whisper.cpp (whisper-cli) y envoltorios como Whisper.net. No se mencionan vLLM, Ollama ni TGI, que no aplican a modelos ggml de ASR.
- Latencia y throughput: 0,15 s por segundo de audio (small q8_0, 8 hilos) hasta 0,67 s por segundo de audio (turbo q8_0, 4 hilos), medidos en un Intel i7-10700.
- Requisito de entrada: audio a 16 kHz mono.

## Comparativa con modelos similares

| Modelo | Base | Tamano del fichero | Precisión (FLEURS urdu) | Licencia | Formato |
|---|---|---|---|---|---|
| ggml-turbo-urdu-awaaz-q8_0 | whisper-large-v3-turbo + LoRA urdu | 874 MB | 16,4 % palabras erróneas | Apache-2.0 | ggml |
| ggml-turbo-urdu-awaaz-q4_0 | whisper-large-v3-turbo + LoRA urdu | 474 MB | 18,7 % palabras erróneas | Apache-2.0 | ggml |
| ggml-small-urdu-q8_0 | whisper-small-urdu | 264 MB | 25,9 % palabras erróneas | Apache-2.0 | ggml |
| Otros modelos públicos de Whisper en urdu probados por el autor | Diversos | No disponible | ≥ 21 % en los primeros 100 clips | No disponible | No disponible |

El autor indica que el turbo q8_0 supera a todos los modelos públicos de Whisper en urdu que probó, pero no detalla sus nombres ni sus métricas completas.

## Limitaciones y advertencias

- Solo entiende urdu; no es multilingüe.
- El rendimiento se midió en CPU; no hay datos de precisión o latencia en GPU.
- La cuantización introduce errores adicionales: q4_0 pierde aproximadamente 2,3 puntos de precisión frente a q8_0 en FLEURS.
- El autor advierte de que los modelos pueden cometer errores y que el texto debe revisarse antes de confiar en él.
- La variante small tiene un 25,9 % de palabras erróneas, adecuada para dictado en vivo pero no para transcripción de alta fidelidad.
- La licencia Apache-2.0 permite uso comercial, pero los créditos de entrenamiento corresponden a los autores originales de los checkpoints base (Apache-2.0 y MIT).
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción ni mantenimiento continuado.
- Fechas de creación y actualización en el futuro (2026) según los metadatos de Hugging Face; conviene verificar la vigencia del repositorio.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/MSohailNawaz/awaaz-urdu-whisper
- Modelo base small: https://huggingface.co/khawajaaliarshad/whisper-small-urdu
- Modelo base turbo con LoRA: https://huggingface.co/awaaz-se-alfaaz/whisper-turbo-v3-urdu
- whisper-small de OpenAI: https://huggingface.co/openai/whisper-small
- whisper-large-v3-turbo de OpenAI: https://huggingface.co/openai/whisper-large-v3-turbo
- whisper.cpp: https://github.com/ggml-org/whisper.cpp
- Conjunto de datos FLEURS: https://huggingface.co/datasets/google/fleurs
