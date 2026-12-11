# jeonghyeon00/Qwen4-35B-A3B-W4A16-FP8PLE-MTP-Updated

## Resumen

Qwen4-35B-A3B-W4A16-FP8PLE-MTP-Updated es una cuantizacion de 4 bits del modelo multimodal Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario jeonghyeon00. Se trata de un derivado de la cuantizacion W4A16 original de Tech2wild al que se le han sustituido unicamente las cabezas de prediccion multi-token (MTP) por los pesos oficiales actualizados el 7 de diciembre de 2026, lo que acelera la decodificacion especulativa sin alterar las salidas del modelo base.

El modelo subyacente es un transformer disperso de tipo mixture-of-experts con 56.800 millones de parametros totales y aproximadamente 3.000 millones activos por token (de ahi el sufijo A3B), con capacidad de vision y una ventana de contexto de 256K tokens. La cuantizacion reduce el peso en disco a unos 45,7 GB y permite servir el modelo con vLLM en GPUs de 32 GiB o mas, incluyendo tarjetas consumer de gama alta, usando cache KV en FP8 y volcado a disco de la tabla PLE.

La relevancia de esta ficha radica en que combina tres optimizaciones practicas: cuantizacion INT4 de los expertos enrutados, decodificacion especulativa MTP con tres tokens borrador y una tabla de embeddings n-gram PLE en FP8 que se puede descargar a disco. El resultado es un throughput medido de 246,15 tokens por segundo con una tasa de aceptacion MTP del 67 por ciento, muy por encima de la version anterior de las mismas cabezas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (qwen4_moe) con cabezas MTP |
| Parametros totales | 56.823.261.843 (56,8 B) |
| Parametros activos | ~3 B por token (sufijo A3B del modelo base) |
| Longitud de contexto | 262.144 tokens (256K) |
| Tipos de cuantizacion | INT4 simetrico grupo 32 (MSE) en expertos enrutados; BF16 en atencion, normas, expertos compartidos y vision; FP8 en tabla PLE n-gram |
| Idiomas soportados | Ingles, coreano y chino (segun la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con `compressed-tensors` (`pack-quantized`) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con mezcla de expertos en el que solo se activan aproximadamente 3.000 millones de parametros por token, lo que reduce el coste computacional de inferencia frente a un modelo denso del mismo tamano. Incorpora un modulo de vision para entrada image-text-to-text, una tabla de embeddings n-gram PLE en FP8 y cabezas de prediccion multi-token (MTP) que actuan como borrador para decodificacion especulativa. Los detalles sobre el corpus de entrenamiento, el numero de tokens y las fases de RLHF o DPO del modelo base no estan disponibles en la informacion proporcionada.

Esta ficha concreta no reentrena ni recuantiza el modelo completo: parte del checkpoint W4A16 de Tech2wild (commit `ee8dacf4`) y sustituye unicamente los 1.565 tensores `mtp.*` de los shards 21 a 23 por los pesos oficiales de `Qwen/Qwen4-35B-A3B-FP8` (commit `aeea6b31`). De los tensores MTP, 29 se copian en BF16 de forma identica byte a byte y 768 tensores de expertos enrutados se desquantizan desde FP8 E4M3 con escala por bloques de 128x128 y se recuantizan a INT4 simetrico grupo 32, con un RMSE relativo global de 0,094633. El resto de pesos del modelo base permanece identico byte a byte al checkpoint original.

## Capacidades

- Generacion de texto y razonamiento en ingles, coreano y chino.
- Procesamiento de imagenes como entrada (pipeline image-text-to-text), verificado con una prueba de imagen PNG roja de 64x64 que el modelo identifica correctamente.
- Aritmetica basica y calculo, verificado en la prueba de humo en coreano (17 + 25 = 42).
- Generacion de codigo, con velocidad de decodificacion medida especificamente sobre prompts de codigo en ingles.
- Modo de razonamiento (thinking) activado por defecto, desactivable por peticion mediante el parser de razonamiento `qwen4`.
- Tool calling y function calling nativo, con parser `qwen4` y eleccion automatica de herramienta en vLLM.
- Decodificacion especulativa MTP con tres tokens borrador y comparticion de indice entre iteraciones.
- Soporte de contexto largo de hasta 256K tokens con cache KV en FP8.
- Capacidad multilingue limitada a los tres idiomas declarados.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede mantener conversaciones multi-turno con historial extenso gracias a su ventana de 256K tokens, y el tool calling permite conectarlo a sistemas de consulta de pedidos o gestion de tickets sin intermediarios adicionales.
- Generacion de codigo en produccion: con tool calling y un throughput de unos 246 tokens por segundo en prompts de codigo, es viable integrarlo en pipelines de CI/CD para autocompletado, revision de parches o generacion de pruebas unitarias.
- Asistente multimodal de documentacion: al aceptar imagenes, puede procesar capturas de pantalla, diagramas o documentos escaneados junto con texto para extraer informacion estructurada o responder preguntas sobre el contenido visual.
- Despliegue en hardware de gama alta consumer: con unos 31 a 32 GiB de VRAM totales usando cache KV FP8 y PLE volcado a disco, cabe en una unica GPU de 32 GiB o mas, lo que permite prototipado local sin clúster dedicado.
- Razonamiento multi-paso con agentes: el modo thinking y la decodificacion especulativa MTP permiten cadenas de razonamiento largas con menor latencia por token, adecuadas para agentes que planifican y ejecutan subtareas.
- Servicio de inferencia de alto rendimiento con vLLM: la configuracion documentada con `--speculative-config` y `--enable-prefix-caching` esta pensada para servir peticiones concurrentes con reutilizacion de prefijos, util en entornos de API interna.
- Procesamiento de texto en coreano y chino: para equipos que necesitan un modelo con soporte nativo de estos idiomas y buen rendimiento de decodificacion (276,54 tokens por segundo medidos en prosa coreana).

## Benchmarks y rendimiento

La model card no incluye resultados de benchmarks academicos estandar (MMLU, HumanEval, GSM8K). Si incluye mediciones de velocidad y aceptacion de la decodificacion especulativa comparando las cabezas MTP antiguas y las actualizadas, sobre la misma GPU, build de vLLM y prompts (temperatura 0, max_tokens 512, thinking desactivado, 3 tokens especulativos, cache KV FP8, contexto 256K, PLE volcado a disco):

| Metrica | MTP antiguo | MTP actualizado | Cambio |
|---|---:|---:|---:|
| Velocidad media de decodificacion | 198,79 tok/s | 246,15 tok/s | +23,8% |
| Codigo (EN) | 202,54 tok/s | 245,93 tok/s | +21,4% |
| Prosa (EN) | 186,93 tok/s | 215,99 tok/s | +15,5% |
| Prosa (KO) | 206,90 tok/s | 276,54 tok/s | +33,7% |
| Tasa de aceptacion MTP global | 48,1% | 67,0% | +18,9 pp |
| Longitud media de aceptacion | 2,444 tok/paso | 3,010 tok/paso | +23,2% |
| Aceptacion posicion 0 / 1 / 2 | 82,2% / 45,4% / 16,9% | 84,3% / 65,9% / 50,8% | Pos 2 x3,0 |

No se han publicado resultados de benchmarks de calidad (razonamiento, codigo, matematicas) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 31 a 32 GiB con cache KV FP8 de 4 GiB y PLE volcado a disco.
- Tamano en disco del repositorio: 45,7 GB.
- GPU recomendadas: cualquier GPU con 32 GiB o mas de VRAM; la configuracion de ejemplo usa `--kv-cache-memory 4294967296` (4 GiB) para ajustar el contexto de 256K.
- GPU consumer: cabe en tarjetas de 32 GiB o mas; el autor referencia explicitamente un perfil para RTX 3090 en el repositorio de cuantizacion original (`tonyd2wild/Qwen4-35B-A3B-RTX3090`).
- Opciones de despliegue: vLLM es el motor documentado y soportado (con `--trust-remote-code`, `--speculative-config`, `--engram-config` y `--kv-cache-dtype fp8`); dispone de imagen Docker oficial de vLLM con hash fijado. No se documentan otros motores como llama.cpp, Ollama o TGI para este checkpoint.
- Latencia y throughput: 246,15 tokens por segundo de media en decodificacion con MTP de 3 tokens, con picos de 276,54 tokens por segundo en prosa coreana. Para servir multiples peticiones se recomienda sustituir `--kv-cache-memory` por `--gpu-memory-utilization 0.85`.
- RAM de sistema: el volcado a disco del PLE mantiene el uso de RAM del host bajo, con un limite de unos 18 GiB que funciona sin problemas segun la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-W4A16-FP8PLE-MTP-Updated (esta ficha) | 56,8 B totales / ~3 B activos | 256K | INT4 W4A16 + FP8 PLE + MTP | Apache 2.0 | Hugging Face, 78 descargas |
| Tech2wild/Qwen4-35B-A3B-W4A16-FP8PLE | 56,8 B totales / ~3 B activos | 256K | INT4 W4A16 + FP8 PLE, MTP antiguo | Apache 2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B-FP8 | 56,8 B totales / ~3 B activos | 256K | FP8 | Apache 2.0 | Hugging Face (oficial) |
| Qwen/Qwen4-35B-A3B | 56,8 B totales / ~3 B activos | 256K | BF16 | Apache 2.0 | Hugging Face (oficial) |

Frente al checkpoint de Tech2wild, esta version mejora la velocidad de decodificacion un 23,8 por ciento sin cambiar las salidas. Frente a las versiones oficiales en FP8 y BF16, ofrece menor huella de VRAM y de disco a costa de una cuantizacion mas agresiva de los expertos enrutados. No se dispone de datos de benchmarks de calidad para comparar el rendimiento cognitivo entre estas variantes.

## Limitaciones y advertencias

- La cuantizacion INT4 de los expertos enrutados introduce error respecto al modelo original (RMSE relativo de 0,094633 en los tensores MTP recuantizados), con posible degradacion en tareas sensibles a la precision numerica.
- El modelo solo declara soporte de ingles, coreano y chino; el rendimiento en castellano u otros idiomas no esta verificado.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se documentan evaluaciones de fidelidad factual.
- El modo thinking esta activado por defecto, lo que incrementa el consumo de tokens si no se desactiva explicitamente por peticion.
- Requiere `--trust-remote-code` y un build concreto de vLLM; no se garantiza compatibilidad con otras versiones o motores de inferencia.
- El volcado a disco del PLE anade dependencia de I/O de disco durante la inferencia, lo que puede afectar la latencia en almacenamiento lento.
- El checkpoint depende de dos repositorios de terceros (Tech2wild y tonyd2wild) ademas del modelo oficial; la trazabilidad de la cadena de cuantizacion debe verificarse antes de un uso en produccion.
- Aunque la licencia es Apache 2.0, conviene revisar los terminos del modelo base Qwen4-35B-A3B para confirmar las condiciones de uso comercial.
- El numero de descargas (78) y de likes (1) es bajo, por lo que la validacion por parte de la comunidad es limitada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/jeonghyeon00/Qwen4-35B-A3B-W4A16-FP8PLE-MTP-Updated
- Modelo base oficial: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Version FP8 oficial (fuente de los pesos MTP actualizados): https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Checkpoint W4A16 original: https://huggingface.co/Tech2wild/Qwen4-35B-A3B-W4A16-FP8PLE
- Repositorio de cuantizacion para RTX 3090: https://huggingface.co/tonyd2wild/Qwen4-35B-A3B-RTX3090
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
