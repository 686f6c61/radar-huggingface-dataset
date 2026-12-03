# Amazon-FMR/Ergo-dspark

## Resumen

Amazon Ergo DSpark es un modelo borrador (*draft model*) de 3.238.110.721 parámetros diseñado para decodificación especulativa sobre Amazon Ergo, el modelo base de Amazon disponible en Amazon Bedrock. No es un modelo generativo autónomo: su función es proponer bloques de tokens candidatos que el modelo objetivo (Ergo) verifica en paralelo, reduciendo la latencia de inferencia sin alterar la distribución de salida del modelo grande.

Lo desarrolla Amazon-FMR y se distribuye bajo la Amazon Ergo Open-Weights License. Emplea una red borradora de 5 capas de decodificador con tamaño oculto 8.192, atención *grouped-query* (64 cabezas de consulta, 8 de clave/valor) y ventana deslizante de 32.768 tokens, más una cabeza de confianza Markov de rango 256 que estima la probabilidad de aceptación de cada token propuesto.

Su relevancia es operativa: permite acelerar el *serving* de Ergo en infraestructuras compatibles con el runtime `DSparkDraftModel` (SGLang, vLLM) sin reentrenar el modelo objetivo. El repositorio ocupa 6,5 GB y los pesos están en BF16 en un único fichero safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red borradora de decodificación especulativa: 5 capas de decodificador transformer con GQA y ventana deslizante; cabeza de confianza Markov de rango 256 |
| Parametros totales | 3.238.110.721 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventana deslizante de 32.768 tokens en la red borradora |
| Tipos de cuantizacion | No disponible (pesos publicados en BF16) |
| Idiomas soportados | No disponible |
| Licencia | Amazon Ergo Open-Weights License (license: other) |
| Formato de pesos | safetensors (BF16, fichero único de 6,48 GB) |

## Arquitectura y entrenamiento

DSpark es una red borradora ligera acoplada a capas intermedias del modelo objetivo. Extrae representaciones de las capas 1, 16, 31, 46 y 61 de Ergo y las usa para predecir un bloque de 8 tokens candidatos (`block_size: 8`) en cada paso. La atención usa *grouped-query attention* con 64 cabezas de consulta y 8 de clave/valor, tamaño oculto de 8.192 y *feed-forward* de 16.384, con una ventana deslizante de 32.768 tokens que acota el coste de atención en contextos largos.

La cabeza de confianza es un modelo Markov de rango 256 que puntúa cada token propuesto; ese score permite al runtime decidir dinámicamente cuántos tokens del bloque aceptar, ajustando la longitud de verificación al coste real. El vocabulario es de 262.144 tokens, compartido con Ergo. No se han publicado en la información disponible detalles sobre el volumen de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO.

## Capacidades

- Generación de borradores de tokens para decodificación especulativa sobre Amazon Ergo.
- Predicción de bloques de 8 tokens por paso con verificación paralela en el modelo objetivo.
- Estimación de confianza por token mediante cabeza Markov de rango 256, para aceptación adaptativa.
- Aceleración de inferencia sin modificar la distribución de salida del modelo objetivo (la verificación garantiza corrección estocástica).
- Integración con runtimes de serving que implementen `DSparkDraftModel` (SGLang, vLLM).
- No soporta de forma autónoma generación de texto, tool calling, agentes, visión ni audio: es un componente auxiliar, no un modelo de chat.

## Casos de uso

- Serving de Ergo en producción con baja latencia: desplegar Ergo como modelo objetivo y DSpark como borrador en SGLang o vLLM para reducir el tiempo por token en cargas interactivas, manteniendo la calidad del modelo grande.
- Atención al cliente en tiempo real: la decodificación especulativa reduce la latencia percibida en conversaciones multi-turno con contextos de hasta 32.768 tokens en la red borradora, lo que mejora la experiencia en chat de soporte.
- Generación de código en IDE: en asistentes de autocompletado, donde la latencia por token es crítica, DSpark permite verificar bloques de 8 tokens por paso y acelerar la respuesta sin degradar la corrección del código generado.
- Pipelines de generación masiva por lotes: en procesos de resumen o extracción de información de documentos largos, el incremento de *throughput* reduce el coste por millón de tokens de salida frente a servir Ergo sin borrador.
- Evaluación comparativa de runtimes: usar DSpark para medir la tasa de aceptación por bloque y ajustar parámetros de serving (tamaño de bloque, política de aceptación) en distintas configuraciones de GPU.
- Despliegue en Amazon Bedrock o infraestructura propia: alinear la inferencia local con el modelo servido en Bedrock (Ergo 1.0) para reproducir latencias y costes antes de migrar a la API gestionada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para el borrador en BF16: aproximadamente 6,5 GB solo para pesos, más memoria para caché KV y activaciones; el total del sistema debe sumar la memoria del modelo objetivo Ergo.
- GPU recomendadas: A100 (40/80 GB) y H100 para serving conjunto con Ergo; el borrador por sí solo cabe en GPUs de 24 GB.
- Cabe en GPU de consumo: sí, el borrador en BF16 ocupa ~6,5 GB, por lo que entra en RTX 4090 (24 GB) y RTX 3090 (24 GB), siempre que el modelo objetivo se sirva en otra GPU o se cuantice.
- Opciones de despliegue: SGLang (cookbook de Ergo) y vLLM (recipe de Ergo); el runtime debe proporcionar la implementación `DSparkDraftModel`. No se documenta soporte en llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Función | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Amazon Ergo DSpark | 3,24 B | 32.768 (ventana deslizante) | Borrador especulativo para Ergo | Amazon Ergo Open-Weights License | Hugging Face |
| Amazon Ergo (objetivo) | No disponible | No disponible | Modelo generativo base | Amazon Ergo Open-Weights License | Hugging Face, Amazon Bedrock |
| Borradores especulativos de otros proveedores | No disponible | No disponible | Borrador especulativo | Varía | No disponible |

No se dispone de datos de benchmarks ni de comparativas cuantitativas con otros borradores especulativos en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo generativo autónomo: sin el modelo objetivo Ergo y un runtime compatible con `DSparkDraftModel`, no produce salidas útiles.
- La licencia Amazon Ergo Open-Weights License no es una licencia open source estándar; revisar LICENSE.md antes de uso comercial o redistribución.
- Riesgo de alucinación: el borrador puede proponer tokens incorrectos, pero la verificación del modelo objetivo los descarta; el riesgo real recae en el modelo Ergo, no en DSpark.
- Idiomas soportados no documentados; la cobertura lingüística depende de Ergo y del vocabulario compartido de 262.144 tokens.
- No hay información publicada sobre sesgos, composición del dataset de entrenamiento ni evaluación de robustez.
- La ventana de 32.768 tokens en el borrador puede limitar la aceleración en contextos muy largos si la política de aceptación degrada.
- Requiere verificación de integridad de pesos (`sha256sum -c SHA256SUMS`) antes de desplegar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Amazon-FMR/Ergo-dspark
- Modelo base Ergo: https://huggingface.co/Amazon-FMR/Ergo
- Tarjeta del modelo en Amazon Bedrock: https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-amazon-ergo-1-0.html
- Cookbook de SGLang para Ergo: https://docs.sglang.io/cookbook/autoregressive/Amazon/Ergo
- Recipe de vLLM para Ergo: https://recipes.vllm.ai/Amazon-FMR/Ergo
- Licencia: LICENSE.md en el repositorio del modelo
