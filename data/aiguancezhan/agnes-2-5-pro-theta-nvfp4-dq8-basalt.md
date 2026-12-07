# aiguancezhan/Agnes-2.5-Pro-Theta-NVFP4-DQ8-Basalt

## Resumen

Agnes-2.5-Pro-Theta es un modelo de lenguaje multimodal desarrollado por Agnes AI, del que no se dispone de información pública adicional más allá de lo que referencia esta ficha. La entrada analizada no es el modelo original, sino una conversión cuantizada publicada por el usuario aiguancezhan bajo el identificador `Agnes-2.5-Pro-Theta-NVFP4-DQ8-Basalt`, empaquetada en formato Basalt v2 a partir de los pesos oficiales en BF16.

El paquete ocupa 123,26 GiB en un único archivo `.basalt` e incluye la torre de visión original. Los expertos enrutados (arquitectura MoE) se han cuantizado a NVFP4 con códigos E2M1, escalas de grupo UE4M3 y escala de tensor FP32; las proyecciones densas y la tabla PLE/n-gram se han cuantizado a Q8_0. El contexto declarado alcanza 1.048.576 tokens mediante YaRN x4 sobre una ventana original de 262.144 tokens.

La relevancia de esta publicación es fundamentalmente técnica: sirve como solicitud de soporte al motor Basalt para leer las secciones de visión incluidas en el pack. El motor todavía no procesa `vision/agnes.tensors`, por lo que la visión debe permanecer desactivada. Incluye un benchmark propio con resultados de aguja en 1M de contexto, prefill y decodificación sobre hardware consumer de gama alta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE) y torre de visión; detalles no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | Hasta 1.048.576 tokens con YaRN x4 (ventana original 262.144 tokens) |
| Tipos de cuantizacion | NVFP4 (expertos enrutados: E2M1 + escalas UE4M3 + escala de tensor FP32), Q8_0 (proyecciones densas y tabla PLE/n-gram), BF16 (torre de visión) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (según la licencia del checkpoint original) |
| Formato de pesos | Basalt v2 (archivo único `.basalt`, 123,26 GiB) |

## Arquitectura y entrenamiento

La información disponible confirma que el modelo original emplea una arquitectura de mezcla de expertos con expertos enrutados y proyecciones densas, además de una torre de visión (`core.vision_engine.*`) y una tabla PLE/n-gram. También se menciona un drafter MTP (multi-token prediction) empaquetado en el mismo archivo con una plantilla de arquitectura coincidente, lo que sugiere decodificación especulativa. No se dispone de datos sobre el número de parámetros, la composición del dataset de entrenamiento, el volumen de tokens ni si se aplicaron técnicas de RLHF o DPO.

Esta entrada concreta no ha sido reentrenada ni modificada en sus pesos: el autor indica explícitamente que solo se ha aplicado cuantización sobre los pesos BF16 oficiales. La innovación técnica relevante del pack es el formato Basalt v2 de archivo único, que integra pesos cuantizados, tokenizer, drafter MTP y la torre de visión completa (333 tensores BF16, 0,84 GiB) en secciones separadas (`vision/agnes.tensors` y `vision/agnes.index.json`). El motor Basalt aún no lee esas secciones, solo `vision/mmproj`.

## Capacidades

- Generación de texto y razonamiento de propósito general, según la naturaleza del modelo base (no verificable con la información disponible).
- Procesamiento de contexto largo: hasta 1.048.576 tokens con YaRN x4, validado con 16 sondas de aguja en profundidades del 1 % al 98,5 % de prompts de 875K–990K tokens.
- Decodificación especulativa mediante drafter MTP incluido en el pack (`spec 6` en la configuración de referencia).
- Capacidad de visión potencial: la torre de visión viaja dentro del pack, pero el motor Basalt todavía no la procesa; las entradas de imagen no se aceptan aún.
- Soporte de tool calling, function calling, agentes y multilingüismo: no disponible en la información proporcionada.

## Casos de uso

- Análisis de documentación extensa: el modelo puede ingerir prompts de hasta 1M de tokens, lo que permite procesar libros técnicos completos, expedientes o bases de código en una sola pasada sin fragmentación.
- Recuperación de información en corpus masivos: los resultados de aguja 16/16 en ventanas de ~1M de tokens lo hacen adecuado para tareas de "needle in a haystack" sobre archivos históricos o jurídicos.
- Generación de código en pipelines largos: con contexto de 1M tokens puede mantener coherencia sobre repositorios completos, aunque la ausencia de datos sobre tool calling impide confirmar integración en CI/CD.
- Servicio de chat con memoria extendida: conversaciones multi-turno de cientos de miles de tokens sin truncamiento, útil en asistencia técnica especializada.
- Evaluación de motores de inferencia: el pack sirve como caso de prueba para el motor Basalt y para validar cuantizaciones NVFP4 en hardware consumer.
- Procesamiento por lotes de alta concurrencia: el throughput de prefill medido (5.763 tok/s en 1M) permite procesar documentos largos en servidores con GPUs de 24 GB y 16 GB.
- Investigación sobre cuantización: comparación de NVFP4 frente a Q8_0 en expertos enrutados y su impacto en calidad y velocidad.

## Benchmarks y rendimiento

Datos publicados por el autor del pack, medidos con el motor Basalt `main` (build `qwen4exp`, commit `5ec03643`), doble GPU peer, KV int8, contexto 1M, YaRN x4, `expert-cache 4800`, `spec 6` y temperatura 0. Hardware: RTX 5090 D v2 (24 GB) + RTX 5060 Ti (16 GB), 189 GB de RAM, Ryzen 9 9950X.

| Prueba | Este pack (oficial) | Referencia Qwen3.8-FN |
|---|---|---|
| Aguja en 1M, 16 sondas | 16/16 (dos ejecuciones) | 16/16 |
| Prefill 1M (tok/s) | 5.763 (5468 / 5696 / 5763) | 5.046 |
| Decodificación profunda 1M (tok/s) | 116,6 (96,7 / 116,6) | 101,2 |
| Lectura corta máx/mín/media (tok/s) | 413,6 / 263,8 / 344,9 | 428,5 / 244,5 / 358,3 |
| Decodificación continua 32K (tok/s) | 306,0 | 286,7 |

Las pruebas de aguja se realizaron en profundidades del 1 % al 98,5 % sobre prompts de 875K–990K tokens. La lectura corta usó prompts de ~3K tokens con 512 tokens de salida en 3 ejecuciones, incluida la arrancada en frío. No se han publicado resultados de benchmarks académicos estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- El pack completo ocupa 123,26 GiB, por lo que requiere almacenamiento NVMe amplio y, en la configuración medida, 189 GB de RAM del sistema.
- VRAM: la configuración de referencia usa 24 GB (RTX 5090 D v2) más 16 GB (RTX 5060 Ti) en modo doble GPU peer, con caché de expertos de 4800 entradas.
- GPU recomendadas: RTX 5090, RTX 4090, A100 80 GB o H100 para despliegues en una sola GPU con mayor margen; la configuración medida demuestra viabilidad en GPUs consumer de gama alta combinadas.
- No cabe en una única GPU consumer de 16 GB o menos; requiere al menos 24 GB o reparto entre varias GPUs.
- Despliegue: exclusivamente mediante el motor Basalt (`basalt serve --config basalt-config.json`), compilado con `BASALT_MODELS=qwen4exp`. No hay soporte declarado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: prefill de 5.763 tok/s y decodificación de 116,6 tok/s a profundidad de 1M; 306 tok/s en decodificación continua a 32K, según las mediciones del autor.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Agnes-2.5-Pro-Theta (este pack) | no disponible | 1.048.576 (YaRN x4) | 16/16 aguja 1M; 5.763 tok/s prefill | Apache-2.0 | Hugging Face, formato Basalt |
| Qwen3.8-FN (referencia del benchmark) | no disponible | 1M (según configuración) | 16/16 aguja 1M; 5.046 tok/s prefill | no disponible | no disponible |
| Otros modelos de contexto largo | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparación directa publicada es contra Qwen3.8-FN, usada como referencia por el autor en las mismas condiciones de motor y hardware. No se dispone de datos suficientes para comparar con otras alternativas de la misma categoría.

## Limitaciones y advertencias

- La visión está incluida en el pack pero no es funcional: el motor Basalt no lee las secciones `vision/agnes.*`, por lo que `vision` debe permanecer en `off` y no se aceptan imágenes.
- El modelo solo es ejecutable con el motor Basalt compilado con `BASALT_MODELS=qwen4exp`; no hay soporte para otros runtimes.
- No se dispone de información sobre sesgos, riesgo de alucinación, idiomas soportados ni calidad en tareas específicas del modelo original.
- La licencia Apache-2.0 se hereda del checkpoint original; el uso del pack está sujeto además a la licencia del modelo original y a la legislación local.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado el mismo día (7 de diciembre de 2026), lo que indica ausencia de validación comunitaria.
- Los benchmarks publicados son mediciones de infraestructura (prefill, decodificación, aguja) y no evalúan calidad lingüística ni razonamiento.
- El autor advierte que no se ha editado ningún peso, solo cuantizado; posibles pérdidas de calidad por la cuantización NVFP4 no están documentadas.

## Enlaces

- Hugging Face: https://huggingface.co/aiguancezhan/Agnes-2.5-Pro-Theta-NVFP4-DQ8-Basalt
- Motor Basalt (jesdga95/basalt): no disponible como URL en la información proporcionada
- Modelo original Agnes-2.5-Pro-Theta (Agnes AI): no disponible como URL en la información proporcionada
- BENCHMARK.md (registros completos): incluido en el repositorio, sin URL directa en la información proporcionada
