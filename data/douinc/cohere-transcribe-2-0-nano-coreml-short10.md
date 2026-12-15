# douinc/cohere-transcribe-2.0-nano-coreml-short10

## Resumen

`douinc/cohere-transcribe-2.0-nano-coreml-short10` es una exportación experimental a Core ML del modelo de reconocimiento automático del habla Cohere Transcribe 2.0 Nano, optimizada específicamente para dictado de audio corto en iOS. La variante "Short10" reduce el trabajo de relleno (padding) que el encoder original dedica a clips breves: el encoder procesa únicamente las primeras 1.000 tramas mel, lo que acorta la latencia en grabaciones de menos de 10 segundos.

El modelo conserva los pesos multilingües del Nano original, sus 24 bloques de encoder y el decoder sin cambios: no hay reentrenamiento, poda de idiomas ni reducción del almacenamiento de pesos. La evaluación publicada cubre coreano e inglés con conmutación de código (code-switching), y sobre 969 grabaciones del dataset HiKE reporta una tasa de error mixta del 18,00 % frente al 18,04 % del Nano original, con una reducción del 23,1 % en el tiempo total de procesamiento en un iPhone 15 Pro con CPU únicamente.

Es relevante ahora porque demuestra una técnica de especialización por longitud de entrada para despliegue en dispositivo (on-device): en lugar de reentrenar, se recorta el presupuesto de cómputo del encoder para el caso de uso dominante en móvil (dictado corto), manteniendo el encoder de 35 segundos disponible para audio más largo.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder tipo transformer (24 bloques de encoder, decoder con caché externa), exportado a Core ML |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | Entrada limitada a 1.000 tramas mel (audio inferior a 10 s); salida de 438 posiciones (125 calculadas + relleno) |
| Tipos de cuantizacion | q8 (encoder y decoder en int8) |
| Idiomas soportados | Coreano (ko) e inglés (en), con conmutación de código |
| Licencia | Apache 2.0 |
| Formato de pesos | Core ML (`Short10.mlpackage` para el encoder; `cohere_decoder_cache_external_v3.mlmodelc` y `vocab.json` para decoder y vocabulario) |

## Arquitectura y entrenamiento

El modelo es una exportación Core ML del checkpoint `douinc/cohere-transcribe-2.0-nano-coreml`, que a su vez deriva de Cohere Transcribe 2.0 Nano. La arquitectura es encoder-decoder: el encoder recibe `input_features` (Float32, 1 × 128 × 3500) y `feature_length` (Int32, 1), y devuelve `hidden_states` (Float16, 1 × 438 × 1024) con 125 posiciones calculadas seguidas de relleno a cero. El decoder utiliza caché externa (`cohere_decoder_cache_external_v3.mlmodelc`) y un vocabulario separado (`vocab.json`).

La innovación de esta revisión es exclusivamente de inferencia: el encoder "Short10" limita la lectura a las primeras 1.000 tramas mel, reduciendo el cómputo desperdiciado en padding para clips cortos. No hubo reentrenamiento, poda de idiomas ni cambios en los pesos aprendidos; se preservan los 24 bloques del encoder y el decoder original. El flujo de uso previsto es FluidAudio 0.18.6, que aporta la entrada con padding habitual y enmascara las posiciones de salida no utilizadas. Los datos de evaluación provienen del dataset `thetaone-ai/HiKE` (969 grabaciones de menos de 10 segundos), con puntuación que aplica reemplazo de préstamos lingüísticos y promedia las puntuaciones por enunciado.

## Capacidades

- Reconocimiento automático del habla (ASR) en coreano e inglés.
- Conmutación de código (code-switching) coreano-inglés, evaluada explícitamente en HiKE.
- Dictado de audio corto optimizado para clips inferiores a 10 segundos (menos de 160.000 muestras mono a 16 kHz).
- Inferencia en dispositivo en iOS mediante Core ML, con ejecución en CPU (`encoderComputeUnits: .cpuOnly`, `decoderComputeUnits: .cpuOnly`).
- Integración con FluidAudio 0.18.6 para carga de modelos, padding de entrada y enmascarado de salida.
- No se documentan capacidades de tool calling, agentes, visión, audio de salida ni modo de razonamiento.

## Casos de uso

- Dictado de notas cortas en iOS: el modelo está diseñado para grabaciones de menos de 10 segundos, por lo que encaja en campos de texto por voz (búsqueda, mensajería, formularios) donde el usuario dicta una frase y espera transcripción casi inmediata en el propio dispositivo.
- Aplicaciones de mensajería con entrada bilingüe coreano-inglés: la evaluación en HiKE con conmutación de código lo hace adecuado para usuarios que mezclan ambos idiomas en una misma frase, un escenario frecuente en Corea del Sur.
- Asistentes de voz sin conexión: al ejecutarse en Core ML sobre CPU, permite transcripción local sin enviar audio a la nube, útil en apps con requisitos de privacidad o conectividad intermitente.
- Comandos de voz de una sola frase: con una latencia mediana de 487,6 ms en un iPhone 15 Pro (CPU, modelos precalentados), es viable para activar acciones o rellenar campos tras pulsar un botón de dictado.
- Transcripción de fragmentos en pipelines de audio más largos: dividiendo el audio en segmentos inferiores a 10 segundos y enrutando los segmentos largos al encoder original de 35 segundos, se puede construir un pipeline híbrido que aproveche la menor latencia en los tramos cortos.
- Evaluación comparativa de exportaciones Core ML: el repositorio incluye `SHA256SUMS` y métricas emparejadas frente al Nano original, lo que lo convierte en una referencia reproducible para medir el impacto de recortar el presupuesto de frames del encoder.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre 969 grabaciones de HiKE de menos de 10 segundos, en iPhone 15 Pro con iOS 27.2.1, CPU únicamente, modelos precalentados y orden de inferencia alternado:

| Metrica | Original Nano | Short10 |
|---|---:|---:|
| Tiempo de procesamiento mediano | 636,5 ms | 487,6 ms |
| Tiempo total de procesamiento | 629,76 s | 484,46 s |
| Tasa de error mixta | 18,04 % | 18,00 % |
| Tasa de error en puntos de interés | 30,09 % | 30,08 % |

El tiempo total de procesamiento se redujo un 23,1 %. Cambiaron doce transcripciones, once de ellas en clips de entre 8 y 10 segundos. El intervalo bootstrap pareado al 95 % para la diferencia de tasa de error mixta incluye cero (−0,121 a +0,008 puntos porcentuales). El teléfono declaró presión térmica grave en la mayoría de los pares. Los tiempos excluyen compilación, carga de modelos y cambio de modelo, y las 152 grabaciones más largas quedaron fuera de esta comparación emparejada.

## Requisitos de hardware

- VRAM/almacenamiento: el repositorio ocupa 0,5 GB; los pesos están cuantizados a q8.
- Plataforma objetivo: dispositivos Apple con Core ML; la evaluación se realizó en un iPhone 15 Pro con iOS 27.2.1.
- Unidades de cómputo: la configuración de ejemplo usa CPU únicamente para encoder y decoder (`encoderComputeUnits: .cpuOnly`, `decoderComputeUnits: .cpuOnly`); no se documenta uso de Neural Engine ni GPU.
- Latencia: mediana de 487,6 ms por clip de menos de 10 segundos en el dispositivo citado, con modelos precalentados y excluyendo compilación y carga.
- Despliegue: Core ML con FluidAudio 0.18.6; el paquete `Short10.mlpackage` debe compilarse en el dispositivo con `MLModel.compileModel` y cachearse en un directorio propio de esta revisión. No se documentan opciones para vLLM, llama.cpp, Ollama ni TGI.
- Gestión de longitud: el pipeline corto debe seleccionarse solo cuando el audio mono a 16 kHz tenga menos de 160.000 muestras; para 10 segundos o más debe usarse el encoder original de 35 segundos.

## Comparativa con modelos similares

No se han publicado comparativas con modelos de terceros en la información disponible. La única comparación documentada es interna, frente al encoder original del mismo modelo base:

| Modelo | Presupuesto de entrada | Tiempo mediano | Tasa de error mixta | Licencia |
|---|---|---:|---:|---|
| Cohere Transcribe 2.0 Nano (original) | 35 s | 636,5 ms | 18,04 % | Apache 2.0 |
| Cohere Transcribe 2.0 Nano Short10 | < 10 s | 487,6 ms | 18,00 % | Apache 2.0 |

## Limitaciones y advertencias

- Uso restringido a grabaciones inferiores a 10 segundos. El encoder lee solo las primeras 1.000 tramas mel; enviar audio más largo puede perder habla de forma silenciosa. Para 10 segundos o más hay que enrutar al encoder original de 35 segundos.
- El pipeline corto solo debe activarse con audio mono a 16 kHz de menos de 160.000 muestras; no hay validación automática de duración en el modelo, por lo que la comprobación debe hacerla la aplicación.
- Evaluación limitada a coreano e inglés; no hay datos publicados para otros idiomas.
- Exportación experimental: no se documenta soporte de producción ni garantías de estabilidad de la API.
- Los tiempos publicados excluyen compilación, carga de modelos y cambio de modelo, y se obtuvieron con modelos precalentados; en condiciones reales la latencia será mayor.
- El dispositivo de prueba declaró presión térmica grave en la mayoría de los pares, lo que puede afectar al rendimiento sostenido.
- La diferencia de tasa de error mixta no es estadísticamente significativa (el intervalo bootstrap al 95 % incluye cero); la mejora demostrada es de latencia, no de precisión.
- Riesgo de alucinación y sesgos: no se documentan análisis específicos en la información disponible.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribución y aviso; el repositorio incluye `NOTICE.md` con revisiones de origen y cambios que deben conservarse.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/douinc/cohere-transcribe-2.0-nano-coreml-short10
- Modelo base (Core ML): https://huggingface.co/douinc/cohere-transcribe-2.0-nano-coreml
- Encoder original de 35 segundos (revisión fijada): https://huggingface.co/douinc/cohere-transcribe-2.0-nano-coreml/tree/11a509d9deaab3369c8fbb9cbb77b9ae5f4420c8/q8/cohere_encoder.mlmodelc
- Dataset HiKE: https://huggingface.co/datasets/thetaone-ai/HiKE
- Código de puntuación HiKE: https://github.com/ThetaOne-AI/HiKE/tree/436f6aaa7390ab94c78a928baba47ec668a5621c
