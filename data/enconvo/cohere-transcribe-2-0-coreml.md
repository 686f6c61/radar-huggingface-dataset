# enconvo/cohere-transcribe-2.0-coreml

## Resumen

Enconvo/cohere-transcribe-2.0-coreml es una conversión a Core ML de Cohere Transcribe 2.0 (2.1B parámetros), un modelo de reconocimiento automático de voz desarrollado por Cohere. El paquete está diseñado para ejecutarse íntegramente en la Neural Engine de un iPhone con 8 GB de memoria, y se distribuye como modelo de voz en local dentro de la aplicación de Enconvo para iOS.

La conversión parte del modelo original CohereLabs/cohere-transcribe-2.0 (licencia Apache 2.0) y de una conversión previa a Core ML de FluidInference. Enconvo introduce dos cambios: dividir el encoder de 16 bits en seis fragmentos tras cada octava parte de sus 48 capas, y comprimir los pesos del encoder a 8 bits mediante paletas k-means por tensor. El decoder de 16 bits y el vocabulario se copian sin modificar.

Es relevante ahora porque permite transcripción multilingüe (15 idiomas) en local en dispositivos Apple, sin conexión a servidores, sobre hardware móvil limitado. El repositorio ocupa 2,3 GB y no cuenta con respaldo oficial de Cohere ni de FluidInference.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (encoder de 48 capas dividido en 6 fragmentos Core ML) |
| Parametros totales | 2,1B (denominación del modelo base Cohere Transcribe 2.0) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Encoder en 8 bits con paletas k-means por tensor; decoder en 16 bits |
| Idiomas soportados | en, fr, de, es, it, pt, nl, pl, el, ar, ja, zh, ko, vi (15 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | Core ML (.mlmodelc) + vocab.json |
| Pipeline | automatic-speech-recognition |
| Requisito de sistema | iOS 26 o posterior (iOS 18 compila el modelo de forma incorrecta para la Neural Engine) |
| Tamano del repositorio | 2,3 GB |

## Arquitectura y entrenamiento

El modelo es un transformer encoder-decoder orientado a reconocimiento automático de voz. La conversión a Core ML divide el encoder original de 16 bits (48 capas) en seis submodelos (`cohere_encoder_s0.mlmodelc` a `cohere_encoder_s5.mlmodelc`) que se ejecutan secuencialmente: el primero recibe las características de entrada y devuelve `hidden_out` y `valid`; los cuatro intermedios consumen `hidden` y `valid` y devuelven `hidden_out`; el último produce `hidden_states`. El decoder se mantiene en `cohere_decoder_cache_external_v4.mlmodelc` y el vocabulario en `vocab.json`.

Enconvo no proporciona detalles sobre los datos de entrenamiento del modelo original (número de tokens, composición del dataset, si hubo RLHF o DPO). La única innovación técnica documentada en esta conversión es la compresión del encoder a 8 bits mediante paletas k-means por tensor, junto con la segmentación del encoder para que la Neural Engine pueda compilar y mantener cada fragmento por separado en memoria.

## Capacidades

- Transcripción automática de voz (ASR) multilingüe en 15 idiomas.
- Detección y transcripción de contenido mixto: la model card reporta métricas específicas para chino, inglés y frases que mezclan ambos idiomas en una misma oración.
- Ejecución completamente en dispositivo (on-device) sobre la Neural Engine de iPhone con 8 GB de memoria, sin conexión de red.
- Integración con Fluidaudio y distribución mediante la app de Enconvo para iOS.
- No se documentan capacidades de tool calling, function calling, agentes, visión ni audio de entrada más allá de la propia tarea ASR.

## Casos de uso

- Transcripción de reuniones y notas de voz en local en el iPhone: la app de Enconvo descarga el modelo y procesa audio sin enviar datos a la nube, lo que es adecuado para contenido sensible y para uso sin conectividad.
- Dictado multilingüe en aplicaciones móviles: con 15 idiomas soportados, el modelo puede transcribir voz en español, inglés, chino, árabe, japonés, etc., dentro de una app de productividad o mensajería.
- Subtitulado de grabaciones personales: transcripción de vídeos y audios pregrabados en el dispositivo, aprovechando la ventana de contexto no documentada y la independencia de red.
- Operación offline en entornos sin cobertura: trabajo de campo, viajes o situaciones de red restringida donde no es viable un servicio ASR en servidor.
- Transcripción bilingüe de conversaciones: la model card reporta métricas para frases que mezclan chino e inglés, útil en entornos de trabajo con cambio de idioma dentro de una misma intervención.
- Prototipado de aplicaciones ASR en iOS: desarrolladores que necesitan un modelo Core ML listo para integrar en la Neural Engine sin entrenar ni convertir su propio modelo, aunque con la restricción de iOS 26.

## Benchmarks y rendimiento

La model card reporta errores (caracteres erróneos en chino o palabras en inglés) sobre 67 grabaciones, 501 segundos, ejecutadas en un Mac:

| Configuracion | Chino | Ingles | Ambos en una frase |
|---|---|---|---|
| 16 bits, sin dividir | 3,93 % | 4,07 % | 15,19 % |
| Estos archivos (8 bits, divididos) | 3,80 % | 4,07 % | 14,29 % |

El propio autor advierte de que se trata de un conjunto pequeño y que estos resultados demuestran que la conversión no ha roto el comportamiento, no qué versión es mejor. No se han publicado resultados de benchmarks estándar (WER, MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria: el repositorio ocupa 2,3 GB; el modelo está diseñado para caber íntegro en la Neural Engine de un iPhone con 8 GB de memoria.
- GPU/núcleo recomendado: Neural Engine de iPhone; la model card no documenta especificaciones de ejecución en otros aceleradores.
- Cabe en GPU consumer: no se documenta; la conversión está orientada a Apple Neural Engine, no a CUDA.
- Opciones de despliegue: Core ML en iOS 26 o posterior mediante la app de Enconvo y Fluidaudio. No se documentan soportes para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No disponible. La información suministrada no incluye modelos comparables de la misma categoría además del propio modelo base CohereLabs/cohere-transcribe-2.0 (del que esta ficha es una conversión a Core ML) y la conversión intermedia de FluidInference.

## Limitaciones y advertencias

- Requisito estricto de iOS 26 o posterior: la model card indica que iOS 18 compila este modelo de forma incorrecta para la Neural Engine.
- El repositorio no está respaldado oficialmente por Cohere ni por FluidInference.
- La evaluación de precisión se realizó sobre un conjunto pequeño (67 grabaciones, 501 s) en un Mac; no hay validación publicada en iPhone real ni en un rango amplio de condiciones de audio.
- No hay información sobre sesgos, robustez ante ruido, acentos, longitud de audio soportada o rendimiento fuera de los idiomas medidos (solo se miden chino e inglés).
- Riesgo de alucinación en transcripción: no se documentan tasas de inserción o repetición de texto en silencios o audio degradado.
- Licencia Apache 2.0, permisiva para uso comercial, pero conviene verificar la licencia y los términos del modelo base CohereLabs/cohere-transcribe-2.0 antes de distribución en producción.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; sin garantías de mantenimiento continuo por parte del autor.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/enconvo/cohere-transcribe-2.0-coreml
- Modelo original: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Conversión Core ML intermedia: https://huggingface.co/FluidInference/cohere-transcribe-2.0-coreml
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Commit del modelo original: `e7a14c47621a0b2f905fe22e42f601ac0e218201`
- Commit de la conversión de FluidInference: `3f6bb6d6f043ce1b3f642a1e879f3aea01ece01c`
