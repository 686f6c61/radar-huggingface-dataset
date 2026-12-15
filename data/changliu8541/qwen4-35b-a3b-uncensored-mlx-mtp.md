# changliu8541/Qwen4-35B-A3B-Uncensored-mlx-mtp

## Resumen

Qwen4-35B-A3B-Uncensored-mlx-mtp es una conversión a formato MLX (Apple silicon) del modelo Qwen4-35B-A3B en su variante "Uncensored", publicada por el usuario changliu8541. Se trata de un modelo de mezcla de expertos (MoE) de 35.000 millones de parámetros totales con 3.000 millones activos, cuantizado a 4 bits, y al que se ha añadido una cabeza de predicción MTP (multi-token prediction) procedente de la actualización de Qwen del 7 de diciembre para acelerar la decodificación especulativa.

El interés inmediato del modelo reside en la combinación de tres factores: la arquitectura MoE de Qwen4, la cuantización 4-bit para caber en memoria unificada de Apple silicon, y la integración de MTP con un runner propio que reporta incrementos de velocidad de entre el 11% y el 59% en decodificación tras el primer token. Los pesos del modelo base no se han modificado respecto a la versión MLX previa; el único añadido es un archivo de 486 MB con la cabeza MTP.

El modelo está orientado exclusivamente a generación de texto y su uso previsto es la inferencia local en Macs con chip Apple (probado en M4 Max con 64 GiB de memoria unificada). La licencia Apache 2.0 del modelo base se mantiene, aunque la etiqueta "Uncensored" implica que el ajuste fino ha eliminado parte de los filtros de seguridad habituales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos) tipo transformer, familia Qwen4 |
| Parametros totales | 35B (35.000 millones), segun nombre del modelo |
| Parametros activos | 3B (3.000 millones), segun nombre del modelo |
| Longitud de contexto | no disponible (el benchmark de replay usa 32.768 tokens) |
| Tipos de cuantizacion | 4-bit (MLX) |
| Idiomas soportados | no disponible (se mencionan pruebas con ingles, chino y espanol) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (7 shards 4-bit + 1 archivo MTP de 486 MB) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen4 MoE, con 35.000 millones de parámetros totales de los cuales 3.000 millones se activan por token. La conversión a MLX mantiene sin cambios los siete shards de pesos 4-bit de la versión previa Qwen4-35B-A3B-Uncensored-mlx, que a su vez deriva del fine-tune BF16 de AtomicChat (Qwen4-35B-A3B-Uncensored-GGUF). No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO en el modelo original.

La innovación técnica principal es la cabeza MTP (multi-token prediction) añadida en la actualización de Qwen del 7 de diciembre, que actúa como modelo borrador en decodificación especulativa. El runner incluido en el repositorio implementa varias optimizaciones: decodificación greedy que adapta hasta seis borradores, muestreo con dos borradores, una lista corta de 65.536 IDs comunes más los tokens del prompt para proponer borradores (cambiando al vocabulario completo en prompts multilingües), propuestas por repetición de spans repetidos, y una caché inicial de la cabeza de predicción limitada a los últimos 512 pares del prompt mientras el modelo objetivo siempre lee el prompt completo. El modelo objetivo verifica cada token propuesto. El punto de entrada estándar de mlx-lm ignora los tensores MTP; es necesario usar el runner incluido.

## Capacidades

- Generación de texto en modo chat y modo razonamiento (la plantilla activa por defecto el comportamiento de razonamiento; se puede desactivar con `--no-thinking`).
- Decodificación especulativa acelerada mediante la cabeza MTP, con verificación exacta de tokens por parte del modelo objetivo.
- Soporte multilingüe parcial: las pruebas de verificación incluyeron prompts en inglés, chino y español, aunque no se publica la lista completa de idiomas.
- Generación de código: se incluye un benchmark de replay con un corpus de Python de 32.768 tokens y un ejemplo de generación de funciones Python.
- Capacidad de seguir instrucciones de conversación multi-turno (pipeline `text-generation`, tag `conversational`).
- No se documentan capacidades de visión, audio, tool calling ni function calling en la información disponible.

## Casos de uso

- Inferencia local en Mac con Apple silicon: el modelo está empaquetado en MLX 4-bit y probado en un M4 Max con 64 GiB de memoria unificada, lo que permite ejecutar un MoE de 35B en un equipo de sobremesa Apple sin GPU dedicada.
- Asistentes de código en local: el replay con 32.768 tokens de Python demuestra continuaciones idénticas de 128 tokens con MTP activado, adecuado para autocompletado y generación de funciones en entornos sin conexión.
- Chat conversacional con razonamiento: la plantilla activa por defecto el modo de razonamiento y permite desactivarlo cuando se prioriza la latencia, útil para asistentes que alternan consultas rápidas y consultas que requieren cadena de pensamiento.
- Aceleración de la decodificación en producción local: con MTP activado en modo greedy y profundidad fija 1 se obtiene entre un 11% y un 59% más de tokens por segundo tras el primer token, lo que reduce el tiempo de respuesta percibido en aplicaciones interactivas.
- Procesamiento de prompts largos: el benchmark de 32.768 tokens muestra que el procesamiento del prompt domina el tiempo total (26,2 s sin MTP frente a 26,5 s con MTP), por lo que el modelo es adecuado para tareas de lectura y resumen de documentos extensos donde el coste de prefill es aceptable.
- Experimentación con decodificación especulativa: el repositorio incluye tests, scripts de benchmark y opciones de configuración (profundidad de borradores, vocabulario de borrador, primado de la cabeza MTP) que lo convierten en una plataforma para investigar técnicas de speculative decoding.
- Uso en entornos con requisitos de contenido permisivos: la variante "Uncensored" está pensada para aplicaciones donde los filtros de seguridad estándar resultan restrictivos, siempre que el despliegue asuma la responsabilidad de moderación propia.

## Benchmarks y rendimiento

Los datos publicados miden tokens por segundo después del primer token en un M4 Max con GPU de 40 núcleos, con ocho chats frescos de una sola petición, 128 tokens generados por prompt, razonamiento por defecto y parada EOS desactivada. Se suman los 127 tokens cronometrados por respuesta y se divide por el tiempo total de decodificación; se reporta la mediana entre ensayos. La línea base es el mismo modelo y runtime con MTP desactivado.

| Runtime y ajustes | MTP off (tok/s) | MTP on (tok/s) | Cambio | Ensayos off / on |
|---|---:|---:|---:|---:|
| oMLX 0.8.5, greedy, fixed 1 | 152,6 | 172,1 | +12,7% | 3 / 3 |
| oMLX 0.8.6rc2, greedy, fixed 1 | 152,4 | 169,4 | +11,2% | 3 / 2 |
| Standalone MLX, greedy | 91,9 | 146,0 | +58,8% | 3 / 3 |
| Standalone MLX, muestreo por defecto | 89,9 | 131,7 | +46,5% | 2 / 2 |

En el replay de 32.768 tokens de Python, la decodificación pasó de 81,0 a 166,9 tokens/s con continuaciones idénticas de 128 tokens; el tiempo total de la petición fue de 26,2 s sin MTP y 26,5 s con MTP, dominado por el procesamiento del prompt. Los spans repetidos aportaron 58 tokens borrador aceptados en ese ejemplo. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- Tamaño del repositorio: 31,8 GB (31,75 GB de datos de pesos según la model card), correspondiente a siete shards 4-bit más un archivo MTP de 486 MB.
- Memoria: probado en un M4 Max con 64 GiB de memoria unificada; no se especifica el mínimo, pero el tamaño de pesos exige al menos ~32 GB de memoria disponible más overhead de contexto y KV cache.
- GPU recomendadas: Apple silicon con memoria unificada amplia (M4 Max de 40 núcleos de GPU es la referencia medida). No hay soporte documentado para GPU NVIDIA u otras plataformas, al estar empaquetado en MLX.
- Cabe en GPU de consumo: sí, en equipos Apple con 64 GiB o más de memoria unificada; no en GPUs de consumo con 24 GB o menos.
- Opciones de despliegue: oMLX (app nativa, con ajustes Lightning MTP, Fixed y 1 draft token recomendados), o el runner standalone incluido que requiere la build fijada de mlx-lm para Qwen4 y Python 3.15 en un entorno arm64. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: entre 90 y 172 tokens/s de decodificación según runtime y ajustes MTP; el prefill de 32.768 tokens ronda los 26 s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Plataforma |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-mlx-mtp (este) | 35B totales / 3B activos | no disponible | 4-bit MLX | Apache 2.0 | Apple silicon (MLX) |
| Qwen4-35B-A3B-Uncensored-mlx | 35B totales / 3B activos | no disponible | 4-bit MLX | Apache 2.0 | Apple silicon (MLX) |
| Qwen/Qwen4-35B-A3B | 35B totales / 3B activos | no disponible | no disponible | Apache 2.0 | no disponible |
| AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF | 35B totales / 3B activos | no disponible | GGUF (BF16 origen) | no disponible | GGUF |

La diferencia principal frente a Qwen4-35B-A3B-Uncensored-mlx es la inclusión de la cabeza MTP y el runner con decodificación especulativa, que aporta entre un 11% y un 59% de mejora en decodificación. Frente al modelo base de Qwen, la variante "Uncensored" ha recibido un ajuste fino que reduce los filtros de seguridad, y frente a la versión GGUF de AtomicChat, esta conversión está orientada exclusivamente a MLX en Apple silicon.

## Limitaciones y advertencias

- La variante "Uncensored" ha eliminado parte de los filtros de seguridad del modelo base; en producción es necesario implementar moderación propia y evaluar los riesgos legales y reputacionales.
- Riesgo de alucinación no cuantificado: no se publican benchmarks de calidad ni evaluaciones de fidelidad.
- La model card no documenta la lista completa de idiomas soportados; las pruebas multilingües se limitan a inglés, chino y español.
- La longitud de contexto no está especificada; el único dato empírico es un replay de 32.768 tokens.
- Dependencia estricta de la build fijada de mlx-lm para Qwen4: el punto de entrada estándar de mlx-lm ignora los tensores MTP, por lo que sin el runner incluido se pierde la aceleración.
- Las respuestas con muestreo pueden diferir incluso con la misma semilla; solo la decodificación greedy garantiza coincidencia exacta con la línea base.
- En oMLX 0.8.5 se registró un aviso de normalización de centrado, aunque los pesos del checkpoint no se modificaron.
- El rendimiento medido corresponde a un M4 Max de 40 núcleos; en hardware inferior la velocidad y la viabilidad de la cuantización 4-bit pueden degradarse.
- No hay soporte documentado para GPUs NVIDIA ni para servidores de inferencia estándar (vLLM, TGI), lo que limita el despliegue fuera de Apple silicon.
- El recuento de parámetros del repositorio no está verificado y no debe usarse para inferir el tamaño de pesos o la VRAM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/changliu8541/Qwen4-35B-A3B-Uncensored-mlx-mtp
- Modelo MLX base (versión previa): https://huggingface.co/changliu8541/Qwen4-35B-A3B-Uncensored-mlx
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Fine-tune BF16 de AtomicChat (GGUF): https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF
- Datos de benchmark del repositorio: benchmarks.json (incluido en el repositorio del modelo)
