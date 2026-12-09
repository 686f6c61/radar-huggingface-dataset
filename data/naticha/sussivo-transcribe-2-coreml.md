# NatiCha/sussivo-transcribe-2-coreml

## Resumen

Sussivo-transcribe-2-coreml es una conversión a Core ML del modelo Cohere Transcribe 2.0 de CohereLabs, publicada por el usuario NatiCha para su uso en la aplicación Sussivo para macOS. No se trata de un modelo nuevo: los pesos son los originales de Cohere, cuantizados a 8 bits, y dos partes de la red se reescribieron para mantenerse dentro del rango float16 del Neural Engine de Apple sin alterar el cálculo. El resultado es un paquete de modelos Core ML compilados que ejecutan reconocimiento automático del habla en silicio de Apple, incluido el Neural Engine.

El repositorio contiene tres submodelos compilados (frontend de audio a características log-Mel, encoder a longitud fija de 35 segundos y decoder con caché de clave-valor) más un fichero de vocabulario y tokens de prompt. El pipeline declarado es automatic-speech-recognition y la licencia es Apache 2.0, la misma que el modelo original. El tamaño del repositorio es de 2,1 GB.

La relevancia de esta ficha es limitada: se trata de un artefacto de despliegue específico para una aplicación concreta, no de un modelo entrenado de forma independiente. Los datos sobre arquitectura interna, entrenamiento, idiomas y benchmarks dependen enteramente del modelo base Cohere Transcribe 2.0, cuya información no se incluye en la documentación proporcionada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: Cohere Transcribe 2.0; conversión a Core ML con frontend, encoder y decoder) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible (la ventana de audio de entrada está limitada a 35 s por el encoder fijo) |
| Tipos de cuantización | 8 bits (pesos cuantizados); cómputo en float16 para el Neural Engine |
| Idiomas soportados | no disponible (remite a la model card de Cohere Transcribe 2.0) |
| Licencia | Apache 2.0 |
| Formato de pesos | Core ML compilado (.mlmodelc) |

## Arquitectura y entrenamiento

El artefacto es una conversión, no un entrenamiento. La model card indica que los pesos proceden de Cohere Transcribe 2.0 y que se cuantizaron a 8 bits. La red se dividió en tres componentes Core ML: un frontend que transforma audio de 16 kHz mono de hasta 35 segundos en características log-Mel, un encoder a longitud fija de 35 segundos y un decoder que ejecuta un paso de decodificación con caché de clave-valor. Dos partes de la red se reescribieron para evitar desbordamientos fuera del rango float16 del Neural Engine, manteniendo el mismo cómputo.

No se proporciona información sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF o DPO, ni innovaciones técnicas del modelo base. La única innovación documentada es la propia conversión: la adaptación a Core ML con cuantización a 8 bits y la reescritura de operaciones para el Neural Engine de Apple.

## Capacidades

- Reconocimiento automático del habla (ASR) sobre audio de 16 kHz mono.
- Procesamiento de segmentos de audio de hasta 35 segundos por pasada (limitación impuesta por el encoder de longitud fija).
- Decodificación con caché de clave-valor, lo que permite generación autorregresiva token a token.
- Ejecución en silicio de Apple, incluido el Neural Engine, mediante Core ML.
- Capacidades multilingües: no disponibles en la documentación proporcionada (remite a la model card de Cohere Transcribe 2.0).
- Soporte de tool calling, agentes, visión, audio de entrada distinto de ASR o modo de razonamiento: no documentado.

## Casos de uso

- Transcripción de reuniones en la app Sussivo para Mac: es el caso de uso explícito del artefacto; la aplicación lo descarga como modelo de voz opcional y lo ejecuta localmente en el Neural Engine, lo que evita enviar audio a servidores externos.
- Transcripción local con privacidad: al ejecutarse en Core ML sobre el dispositivo, el audio no abandona el Mac, adecuado para entornos con requisitos de confidencialidad.
- Procesamiento por segmentos de hasta 35 segundos: útil para notas de voz, dictado corto o fragmentación de audio largo en trozos que el encoder fijo pueda procesar.
- Integración en aplicaciones macOS nativas: desarrolladores que ya usan Core ML pueden cargar los tres submodelos y el vocabulario para construir su propio pipeline ASR, siempre que adapten el código de carga (no es un reemplazo directo para otras apps).
- Prototipado de ASR en Apple Silicon: sirve para evaluar el rendimiento del modelo base Cohere Transcribe 2.0 en hardware Apple antes de comprometerse con un despliegue mayor.
- Inferencia en entornos sin GPU dedicada: al apoyarse en el Neural Engine, puede ejecutarse en portátiles Mac sin tarjeta gráfica discreta, aunque el rendimiento concreto no está documentado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el artefacto está pensado para memoria unificada de Apple Silicon, no para GPU con VRAM dedicada.
- GPU recomendadas: no aplica; el destino es el Neural Engine y la GPU integrada de los chips Apple (series M).
- ¿Cabe en GPU de consumo? El artefacto está diseñado para Mac con Apple Silicon; el tamaño del repositorio es de 2,1 GB, pero no se especifica el consumo de memoria en ejecución.
- Opciones de despliegue: Core ML (librería coreml); no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Sussivo-transcribe-2-coreml | no disponible | audio de hasta 35 s | Apache 2.0 | Core ML (.mlmodelc) | Hugging Face, 0 descargas |
| Cohere Transcribe 2.0 (base) | no disponible | no disponible | Apache 2.0 | no disponible | Hugging Face (CohereLabs) |
| Whisper (variantes) | no disponible en esta ficha | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas de la misma categoría. La comparación más directa es con el modelo base Cohere Transcribe 2.0, del que este artefacto es una conversión con cuantización a 8 bits.

## Limitaciones y advertencias

- Es una conversión, no un modelo nuevo: cualquier limitación del modelo base Cohere Transcribe 2.0 se hereda sin cambios.
- La cuantización a 8 bits puede introducir una degradación de precisión respecto a los pesos originales; no se documenta su magnitud.
- La ventana de audio está fijada en 35 segundos por el encoder; audios más largos requieren segmentación externa.
- Los ficheros son modelos Core ML compilados pensados para el código de Sussivo; no son un reemplazo directo para otras aplicaciones.
- No se documentan sesgos, riesgo de alucinación, idiomas soportados ni limitaciones idiomáticas; se remite a la model card de Cohere.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base y de cualquier dependencia.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación comunitaria.
- No hay información sobre latencia, throughput ni consumo de memoria en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/NatiCha/sussivo-transcribe-2-coreml
- Modelo base Cohere Transcribe 2.0: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
