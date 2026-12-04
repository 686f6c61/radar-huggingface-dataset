# MSohailNawaz/awaaz-urdu-whisper

## Resumen

Awaaz Urdu Whisper es una colección de dos modelos de reconocimiento automático del habla (ASR) para urdu, distribuidos en formato ggml y cuantizados a q8_0 para su uso con whisper.cpp y cualquier implementación derivada como Whisper.net. El autor, MSohailNawaz, no entrena modelos nuevos: convierte y cuantiza checkpoints existentes para que funcionen en la aplicación Awaaz, un dictado por voz offline para Windows. El repositorio tiene 1,1 GB y licencia Apache-2.0.

El primero de los ficheros, `ggml-small-urdu-q8_0.bin` (264 MB), deriva de whisper-small-urdu de khawajaaliarshad y está pensado para transcripción en tiempo real sobre CPU convencional con unos 300 MB de memoria. El segundo, `ggml-turbo-urdu-awaaz-q8_0.bin` (874 MB), fusiona el adaptador LoRA de awaaz-se-alfaaz sobre whisper-large-v3-turbo y prioriza precisión a costa de más recursos de cómputo.

La relevancia es práctica: el urdu cuenta con pocos recursos ASR abiertos y estos ficheros ofrecen una vía lista para producción local, sin dependencia de servicios en la nube y con checksums SHA-256 publicados para verificar la integridad de las descargas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper de OpenAI) |
| Parametros totales | no disponible (whisper-small ~244 M; whisper-large-v3-turbo ~809 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | ventana de audio de 30 s por segmento (estándar Whisper) |
| Tipos de cuantizacion | q8_0 (única publicada) |
| Idiomas soportados | urdu (ur) exclusivamente |
| Licencia | Apache-2.0 |
| Formato de pesos | ggml (.bin) para whisper.cpp |

## Arquitectura y entrenamiento

Ambos ficheros son conversiones de pesos, no reentrenamientos. El modelo small se convirtió desde el checkpoint de Hugging Face de khawajaaliarshad/whisper-small-urdu mediante el script de conversión de whisper.cpp y se cuantizó a q8_0. El modelo turbo se obtuvo fusionando el adaptador LoRA de awaaz-se-alfaaz/whisper-turbo-v3-urdu sobre openai/whisper-large-v3-turbo, convirtiendo el resultado a ggml y cuantizando igualmente a q8_0.

La arquitectura subyacente es la de Whisper: un encoder que procesa espectrogramas mel de 80 canales en ventanas de 30 segundos y un decoder autorregresivo con atención multitarea. No se documentan en la información disponible el volumen de datos de entrenamiento, la composición del corpus urdu ni si hubo fases de RLHF o DPO en los modelos originales. El autor indica que la cuantización q8_0 produjo el mismo texto que f16 en sus pruebas con aproximadamente la mitad del tamaño.

## Capacidades

- Transcripción de voz a texto en urdu, con salida de texto plano.
- Funcionamiento completamente offline, sin llamadas a API externas.
- Ejecución en CPU mediante whisper.cpp, sin necesidad de GPU.
- Compatibilidad con Whisper.net y otras implementaciones basadas en whisper.cpp.
- Dos perfiles de rendimiento: small para baja latencia en tiempo real y turbo para mayor precisión.
- Procesamiento de audio de 16 kHz mono en ventanas de 30 segundos.
- No soporta tool calling, function calling, agentes, visión, audio de entrada distinto de voz ni modos de razonamiento extendido.

## Casos de uso

- Dictado por voz en escritorio Windows: integrado en Awaaz, el modelo small permite transcribir habla en vivo sobre CPU con unos 300 MB de memoria, adecuado para equipos sin GPU.
- Subtitulado de vídeo en urdu: el modelo turbo, con menor tasa de error, se usaría para generar subtítulos en lotes sobre grabaciones ya existentes donde la latencia no es crítica.
- Actas y notas de reuniones: transcripción de conversaciones multi-hablante en urdu con el modelo turbo, revisando manualmente el texto antes de su uso dado el riesgo de error.
- Atención al cliente en urdu: transcripción de llamadas grabadas para su clasificación y análisis posterior, ejecutándose en servidores locales por motivos de privacidad.
- Investigación lingüística: generación de corpus transcritos de urdu para estudios fonéticos o de modelado del lenguaje, aprovechando que el modelo es abierto y verificable por checksum.
- Aplicaciones de accesibilidad: entrada de texto por voz para usuarios con movilidad reducida en entornos sin conexión, donde el modelo small ofrece respuesta en tiempo real.
- Preprocesado de pipelines de datos: conversión masiva de archivos de audio en urdu a texto antes de alimentar otros sistemas de NLP, usando whisper.cpp en paralelo sobre CPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo afirma que la cuantización q8_0 produjo el mismo texto que f16 en sus pruebas internas, sin cifras de WER ni comparaciones cuantitativas.

## Requisitos de hardware

- Modelo small q8_0 (264 MB): inferencia en CPU con aproximadamente 300 MB de memoria; cabe en cualquier equipo de escritorio moderno.
- Modelo turbo q8_0 (874 MB): requiere más cómputo y memoria; el autor recomienda "un ordenador más potente" sin especificar cifras.
- GPU: no se documentan requisitos de VRAM ni GPUs recomendadas; el diseño apunta a ejecución en CPU mediante whisper.cpp.
- Cabe en GPU de consumo si se compila whisper.cpp con soporte CUDA, pero no hay datos publicados de VRAM ni throughput.
- Opciones de despliegue: whisper.cpp (whisper-cli), Whisper.net y cualquier wrapper basado en ggml.
- Latencia y throughput: no disponibles; el modelo small se describe como capaz de seguir habla en vivo en CPU ordinaria.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Awaaz Urdu Whisper small q8_0 | ~244 M | 30 s | ggml q8_0 | Apache-2.0 | Hugging Face |
| Awaaz Urdu Whisper turbo q8_0 | ~809 M | 30 s | ggml q8_0 | Apache-2.0 | Hugging Face |
| openai/whisper-small | ~244 M | 30 s | safetensors | Apache-2.0 | Hugging Face |
| openai/whisper-large-v3-turbo | ~809 M | 30 s | safetensors | MIT | Hugging Face |

La diferencia frente a los modelos originales de OpenAI es el ajuste al urdu y la conversión a ggml para ejecución local; no hay datos de rendimiento comparativo publicados.

## Limitaciones y advertencias

- Solo reconoce urdu; el uso con otros idiomas producirá transcripciones incorrectas.
- No se han publicado métricas de WER ni evaluaciones independientes; el rendimiento real es desconocido.
- El autor advierte explícitamente de que los modelos pueden cometer errores y que el texto debe revisarse antes de confiar en él.
- El audio debe ser 16 kHz mono; otras frecuencias o canales requieren preprocesado.
- Ventana de 30 segundos por segmento, heredada de Whisper, lo que limita el contexto acústico en grabaciones largas sin segmentación.
- El repositorio tiene 0 descargas y 0 likes, por lo que no hay evidencia de uso en producción ni validación comunitaria.
- Riesgo de sesgo hacia el acento y registro del corpus de entrenamiento original, no documentado.
- Licencia Apache-2.0 permite uso comercial, pero el modelo turbo deriva de whisper-large-v3-turbo (MIT) y el small de whisper-small (Apache-2.0); conviene conservar la atribución a los autores originales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MSohailNawaz/awaaz-urdu-whisper
- Modelo base small: https://huggingface.co/khawajaaliarshad/whisper-small-urdu
- Adaptador LoRA turbo: https://huggingface.co/awaaz-se-alfaaz/whisper-turbo-v3-urdu
- whisper-small de OpenAI: https://huggingface.co/openai/whisper-small
- whisper-large-v3-turbo de OpenAI: https://huggingface.co/openai/whisper-large-v3-turbo
- Repositorio whisper.cpp: https://github.com/ggml-org/whisper.cpp
