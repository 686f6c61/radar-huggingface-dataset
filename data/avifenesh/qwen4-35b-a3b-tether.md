# Avifenesh/Qwen4-35B-A3B-Tether

## Resumen

Qwen4-35B-A3B-Tether es un modelo borrador (drafter) para decodificación especulativa, no un modelo de lenguaje autónomo. Lo publica el usuario Avifenesh y está diseñado específicamente para proponer tokens a Qwen4-35B-A3B, el modelo base de Qwen sobre el que se construye. Su innovación principal es que evita duplicar la caché KV: en lugar de mantener un segundo estado de atención, lee las páginas de atención y el estado recurrente del modelo objetivo mediante un mecanismo denominado Tether.

El checkpoint contiene 520.429.600 parámetros en BF16, distribuidos en cinco capas de borrador que leen las capas de atención 11, 19, 27, 35 y 39 y las capas recurrentes 10, 18, 26, 34 y 38 del modelo objetivo. Cada lectura de atención cubre hasta 1.024 posiciones, con un selector de rango 256 que puntúa una lista corta de 16 candidatos y un bloque de ocho posiciones que admite hasta siete tokens de propuesta.

Es relevante porque aborda uno de los costes ocultos de la decodificación especulativa clásica: la memoria adicional de una segunda caché KV. Al reutilizar el estado del modelo objetivo, el borrador reduce la huella de memoria del pipeline especulativo. La contrapartida es que requiere un motor con integración Tether específica y no puede generar texto por sí solo: los pesos del objetivo, el tokenizador, las tablas de embeddings y la cabeza de vocabulario provienen de la instalación del modelo objetivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen4_tether (versión 4), borrador de decodificación especulativa con cinco capas que leen atención y estado recurrente del objetivo |
| Parametros totales | 520.429.600 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | lecturas de atención de hasta 1.024 posiciones (incluye 16 tokens iniciales); bloque de 8 posiciones con hasta 7 tokens de propuesta |
| Tipos de cuantizacion | pesos en BF16; el export permite cuantizar proyección y cabeza en NVFP4 |
| Idiomas soportados | no disponible (heredados del modelo objetivo) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (model.safetensors, 143 tensores) |

## Arquitectura y entrenamiento

El modelo es un borrador de decodificación especulativa, no un transformer generativo completo. Su configuración declara la arquitectura `qwen4_tether` en versión 4. Consta de cinco capas de borrador que leen las capas de atención 11, 19, 27, 35 y 39 del objetivo, así como las capas recurrentes 10, 18, 26, 34 y 38. Cada lectura de atención cubre hasta 1.024 posiciones, incluidas 16 iniciales. Un selector de rango 256 puntúa una lista corta de 16 candidatos y el bloque de ocho posiciones permite hasta siete tokens de propuesta. El checkpoint incluye además la proyección para los embeddings n-gram del objetivo.

La clave técnica es el mecanismo Tether: el borrador lee las páginas de atención y el estado recurrente del modelo objetivo en lugar de mantener una segunda caché KV propia. Aun así necesita los pesos del borrador, memoria de trabajo y un residual del objetivo guardado. El modelo objetivo verifica las propuestas. El checkpoint contiene 143 tensores con digest SHA-256 `608e93b278412cdcc1c1660a747bbf073453b16c20d1f4119c6360f7115fdc3e`. No se dispone de información sobre el dataset de entrenamiento, el número de tokens utilizados ni si hubo fases de RLHF o DPO.

## Capacidades

- Propuesta de tokens para decodificación especulativa sobre Qwen4-35B-A3B: genera candidatos que el modelo objetivo verifica.
- Lectura del estado del objetivo sin caché KV duplicada: reutiliza páginas de atención y estado recurrente del modelo base.
- Selección de candidatos mediante selector de rango 256 sobre una lista corta de 16 propuestas.
- Propuesta de hasta siete tokens por bloque de ocho posiciones.
- Proyección de embeddings n-gram del objetivo incluida en el checkpoint.
- No genera texto de forma autónoma: carece de tokenizador, embeddings y cabeza de vocabulario propios.
- No se documentan capacidades de tool calling, agentes, visión, audio ni multilingüismo propias; dependen íntegramente del modelo objetivo.

## Casos de uso

- Aceleración de inferencia en producción sobre Qwen4-35B-A3B: el borrador propone tokens que el objetivo verifica, aumentando el throughput de decodificación sin duplicar la caché KV, lo que resulta adecuado en entornos con memoria limitada.
- Despliegue en hardware de una sola GPU: la integración Flare está pensada para un único dispositivo, probada en una NVIDIA DGX Spark, lo que permite servir el pipeline especulativo en estaciones de trabajo con GB10.
- Servicios de chat de baja concurrencia: con `--max-concurrency 1` y chunk de prefill de 256, el pipeline encaja en escenarios de peticiones seriales donde prima la latencia de decodificación.
- Reducción de huella de memoria en pipelines especulativos: al leer el estado del objetivo en lugar de mantener una segunda caché KV, se libera memoria que puede destinarse a contexto o a mayor lote.
- Evaluación de decodificación especulativa en investigación: el checkpoint y su configuración permiten reproducir experimentos de aceptación de propuestas y medir el impacto de la cuantización NVFP4 en proyección y cabeza.
- Integración en motores compatibles con Tether: útil para equipos que ya operan Flare o motores con soporte de Tether y quieren añadir especulación sin reescribir su pila de inferencia.

## Benchmarks y rendimiento

El autor reporta mediciones de throughput, no de calidad. Se ejecutaron 14 prompts seriales de 33 a 1.163 tokens de entrada en dos arranques frescos del servidor sobre GB10, con un calentamiento por arranque y sin reutilización de prefijo.

| Metrica | Valor |
|---|---|
| Tokens/s de decodificación (arranque 1) | 90,42 |
| Tokens/s de decodificación (arranque 2) | 88,82 |
| Tokens/s incluyendo prefill (ambos arranques) | 77,69 |
| Secuencias idénticas entre arranques | 1 de 14 |

Cada petición emitió 96 tokens con un logprob, semilla 42, temperatura 1, top-k 20, top-p 0,95 y EOS ignorado. El propio autor advierte que la prueba mide throughput en un conjunto pequeño de prompts y que la calidad de salida y la equivalencia con la decodificación solo del objetivo quedan abiertas. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el checkpoint ocupa 1,0 GB en BF16; a ello se suma la memoria de trabajo del borrador, el residual guardado del objetivo y la caché KV del modelo objetivo (compartida, no duplicada).
- GPU recomendadas: NVIDIA DGX Spark con GB10 es la configuración probada por el autor; no se documentan otras.
- Cabe en GPU de consumo: no disponible; no se han publicado pruebas en RTX 4090 u otras GPU de consumo.
- Despliegue: motor Flare 0.7.3 con integración Qwen4 Tether, exportación mediante `ignition export` con `--speculative-method tether` y servidor nativo con `flare run`; requiere el objetivo NVFP4 en la revisión `79ff2f57e1debb9133b79db88fccacb63019268c`.
- Throughput medido: 88,82 a 90,42 tokens/s de decodificación y 77,69 tokens/s incluyendo prefill en GB10.
- Limitación de despliegue: la integración Flare apunta a una sola GPU y depende de versiones concretas de PyTorch (2.14.1+cu132), Ignition y b12x.

## Comparativa con modelos similares

No se dispone de información sobre otros borradores de decodificación especulativa comparables en la documentación proporcionada. La comparación con alternativas como EAGLE, Medusa o borradores propios de Qwen no está disponible en los datos consultados.

| Modelo | Parametros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| Qwen4-35B-A3B-Tether | 520.429.600 (borrador) | lecturas de hasta 1.024 posiciones | Apache 2.0 | publicado |
| Alternativas de borrador | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No es un modelo autónomo: no puede generar texto por sí solo y requiere el objetivo Qwen4-35B-A3B, su tokenizador, embeddings y cabeza de vocabulario.
- Dependencia de motor: necesita un motor con integración Tether y un checkpoint objetivo compatible; no funciona con vLLM, llama.cpp u Ollama estándar.
- Aceptación variable: el rendimiento depende de la carga de trabajo, la longitud de contexto, los parámetros de muestreo y la cuantización.
- Reproducibilidad limitada: una semilla fija no garantiza salidas idénticas entre motores o rutas de ejecución; solo 1 de 14 secuencias coincidió entre arranques.
- Calidad no evaluada: el autor deja abierta la equivalencia de calidad frente a la decodificación solo con el objetivo.
- Integración de una sola GPU: el soporte Flare está limitado a un dispositivo.
- Licencia: el borrador es Apache 2.0, pero el modelo objetivo se distribuye por separado bajo su propia licencia, que debe revisarse para uso comercial.
- Sin datos de sesgos, alucinación o cobertura de idiomas propios: dependen del modelo objetivo y no se documentan en esta ficha.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Avifenesh/Qwen4-35B-A3B-Tether
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia del objetivo: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Integración Qwen4 Tether (Flare recipes): https://github.com/avifenesh/hyperflare-recipes/tree/e4c0256930915819e1e0284768d45295dc3ec4f3
- Objetivo NVFP4: https://huggingface.co/local-inference-lab/Qwen4-35B-A3B-NVFP4
- Backport de almacenamiento (NVIDIA): https://github.com/NVIDIA/hyperflare-inference/pull/948
- Cambios de FlashInfer: https://github.com/local-inference-lab/flashinfer/pull/403
