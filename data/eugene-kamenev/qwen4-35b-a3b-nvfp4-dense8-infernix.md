# eugene-kamenev/Qwen4-35B-A3B-NVFP4-Dense8-Infernix

## Resumen

Qwen4-35B-A3B-NVFP4-Dense8-Infernix es un artefacto cuantizado del modelo multimodal Qwen4-35B-A3B, publicado por el usuario eugene-kamenev. Se trata de una conversion al formato propietario Infernix v3, preparada con la receta `qwen4_35b_a3b_dense8`, especificamente optimizada para inferencia en una unica GPU NVIDIA Blackwell, en concreto la DGX Spark GB10 (arquitectura `sm_121a`). El modelo hereda la arquitectura MoE del Qwen4 original, con 35.000 millones de parametros totales y 3.000 millones activos por token, y conserva el codificador de vision y el modulo MTP (multi-token prediction) del modelo base.

La relevancia de este artefacto reside en que permite ejecutar un modelo multimodal de gran tamano en hardware de consumo profesional con memoria unificada, mediante una combinacion de cuantizacion NVFP4 para los expertos enrutados y `q8_g32_fp16` para las proyecciones densas. Incorpora ademas un volumen complementario de busqueda n-gram (PLE) de aproximadamente 19 GiB en `fp8_e4m3fn`, pensado para acelerar la decodificacion mediante propuestas de tokens.

El modelo no es un modelo original, sino un derivado cuantizado de RadixArk/Qwen4-35B-A3B-NVFP4, que a su vez deriva de Qwen/Qwen4-35B-A3B. Requiere un motor de inferencia especifico (Infernix-dgx-spark-gb10) y no es compatible con runtimes genericos como llama.cpp, vLLM o TGI en su formato nativo. Su licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (texto + vision) con MTP y cabezas de cribado; artefacto en formato Infernix v3 |
| Parametros totales | 35.000 millones (heredados de Qwen4-35B-A3B) |
| Parametros activos | 3.000 millones (heredados de Qwen4-35B-A3B) |
| Longitud de contexto | Hasta 1.048.576 tokens nativos; 262.144 recomendados en servido (`infernix-serve`) |
| Tipos de cuantizacion | Expertos enrutados `nvfp4_mul` (W4A16 por defecto, opcional W4A4); proyecciones densas `q8_g32_fp16`; cabezas MTP `q4_g64_fp16` + cribas `q2_g64_fp16`; vision, tablas PLE y normas en `bf16`/`fp32`; volumen n-gram en `fp8_e4m3fn` |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.infernix` (formato propietario Infernix v3) + volumen `.infernix.ngram` + manifiesto `.conversion.json` |

## Arquitectura y entrenamiento

El modelo subyacente Qwen4-35B-A3B es un transformer de tipo mezcla de expertos (MoE) con 35.000 millones de parametros totales y 3.000 millones activos por token, con capacidad multimodal (image-text-to-text) gracias a un codificador de vision integrado. El artefacto Infernix preserva los componentes `text`, `vision` y `mtp`, e incorpora un cabezal de propuesta (`--proposal`), cabezas de cribado (`--screen-heads`) y reutilizacion n-gram (`--ngram-reuse`). La disposicion de cuantizacion distribuye 40 capas con 256 expertos cada una en formato `nvfp4_mul`, mientras que las proyecciones densas (cabeza de salida, mezcladores Hyper-Connection, proyecciones QSA, expertos compartidos y proyecciones de entrada/salida GDN) se almacenan en `q8_g32_fp16` con `A16Only`.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo original; estos datos no figuran en la model card proporcionada. La innovacion tecnica destacable de este artefacto es la ruta rapida `Dense8` de dos terminos W4A16 A4R (`expert-a4-residual` y `expert-a4-residual-decode`), que acelera la inferencia de los expertos enrutados en hardware Blackwell. Tambien se preserva la compatibilidad del tokenizador `Qwen4Tokenizer` (con `normalizer: null` e `ignore_merges: true`), de modo que los 201 tokens multibyte no fusionados y las entradas no NFC tokenizan igual que `tiktoken`.

## Capacidades

- Generacion de texto y razonamiento multimodal (image-text-to-text) mediante el codificador de vision incluido.
- Razonamiento multi-paso con modo de pensamiento configurable (`--preserve-thinking`, `--reasoning-effort high`, `--reasoning-loop off`).
- Decodificacion especulativa mediante MTP (multi-token prediction) y propuestas n-gram con volumen PLE dedicado.
- Cribado de cabezas LM (`--lm-head-draft`) para acelerar la seleccion de tokens.
- Soporte de contexto muy largo (hasta 1.048.576 tokens nativos, 262.144 recomendados en servido).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia multimodal en DGX Spark GB10: el artefacto esta disenado especificamente para ejecutarse en una unica GPU Blackwell con memoria unificada, permitiendo desplegar un modelo de 35B con vision en un equipo compacto.
- Procesamiento de documentos largos con imagenes: gracias a su contexto nativo de hasta 1.048.576 tokens y su codificador de vision, puede analizar contratos, informes o manuales extensos que combinen texto e imagenes en una sola pasada.
- Razonamiento con modo de pensamiento: util para tareas analiticas complejas donde se requiere cadena de razonamiento explicita, ajustando `--reasoning-effort`.
- Servicio concurrente de chat: con `--max-concurrency 8` y KV en `bf16`, puede atender varias sesiones simultaneas con latencias medidas de TTFT entre 341 ms y 6.596 ms segun profundidad de contexto y concurrencia.
- Aceleracion de generacion mediante decodificacion especulativa: el uso combinado de MTP y n-gram permite throughput de generacion de 116-218 tokens/s segun configuracion, adecuado para asistentes interactivos.
- Investigacion sobre cuantizacion NVFP4: sirve como referencia para estudiar el impacto de la cuantizacion de expertos MoE en FP4 con proyecciones densas en 8 bits sobre calidad y velocidad.
- Despliegue en entornos con memoria unificada limitada: el formato Infernix con expertos residentes en GPU (`INFERNIX_EXPERTS_ON_GPU=1`) permite mantener el modelo completo en memoria sin swapping.

## Benchmarks y rendimiento

Rendimiento medido con `llama-benchy` en NVIDIA DGX Spark GB10 (`sm_121a`) usando `infernix-serve`:

| Test | c | pp t/s | tg t/s | TTFT (ms) | Total (ms) | Tokens |
|---|---:|---:|---:|---:|---:|---:|
| `pp2048 tg128 @ d0` | c1 | 5.999* | 130,6 | 341 | 1.314 | 2048+128 |
| `pp2048 tg128 @ d0` | c2 | 5.532 | 170,8 | 692 | 2.155 | 2048+128 |
| `pp2048 tg128 @ d0` | c4 | 5.298 | 207,8 | 1.436 | 3.726 | 2048+128 |
| `pp2048 tg128 @ d4096` | c1 | 6.180* | 120,8 | 994 | 2.045 | 2048+128 |
| `pp2048 tg128 @ d4096` | c2 | 5.773 | 170,5 | 1.923 | 3.339 | 2048+128 |
| `pp2048 tg128 @ d4096` | c4 | 5.558 | 198,2 | 4.005 | 6.442 | 2048+128 |
| `pp2048 tg128 @ d8192` | c1 | 6.066* | 116,4 | 1.688 | 2.779 | 2048+128 |
| `pp2048 tg128 @ d8192` | c2 | 5.315 | 165,2 | 3.496 | 5.002 | 2048+128 |
| `pp2048 tg128 @ d8192` | c4 | 5.634 | 218,6 | 6.596 | 8.831 | 2048+128 |

El asterisco indica valores marcados como tales en la model card original. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM / memoria estimada: el artefacto principal ocupa aproximadamente 21,8 GiB y el volumen n-gram complementario unos 19,1 GiB; el repositorio completo suma 43,9 GB. Se requiere memoria unificada suficiente para alojar ambos volumenes si se usa la decodificacion n-gram.
- GPU recomendadas: NVIDIA DGX Spark GB10 (arquitectura `sm_121a`, Blackwell) como plataforma objetivo; el artefacto esta optimizado para una unica GPU Blackwell.
- Compatibilidad con GPU de consumo: no se especifica compatibilidad con RTX 4090 u otras GPU consumer; el motor requiere `sm_121a` y rutas OMMA especificas de Blackwell.
- Opciones de despliegue: exclusivamente `infernix-serve` del repositorio Infernix-dgx-spark-gb10 (commit `9340aadc320a3199f0a18e5a96d347bec546f897` o posterior). No es compatible con vLLM, llama.cpp, Ollama ni TGI en su formato nativo.
- Latencia y throughput: TTFT de 341 ms a 6.596 ms segun profundidad de contexto y concurrencia; generacion de 116,4 a 218,6 tokens/s; prefill de 5.298 a 6.180 tokens/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-NVFP4-Dense8-Infernix (este) | 35B totales / 3B activos | 1.048.576 nativo; 262.144 servido | Apache 2.0 | Infernix v3, motor propietario |
| RadixArk/Qwen4-35B-A3B-NVFP4 | 35B totales / 3B activos | no disponible | Apache 2.0 | NVFP4, disponible en HF |
| Qwen/Qwen4-35B-A3B | 35B totales / 3B activos | no disponible | Apache 2.0 | BF16, disponible en HF |

No se dispone de datos de rendimiento de los modelos comparables en la informacion proporcionada, por lo que no es posible establecer una comparacion cuantitativa de calidad.

## Limitaciones y advertencias

- Dependencia de un motor propietario: solo funciona con `infernix-serve` del repositorio Infernix-dgx-spark-gb10, lo que limita la portabilidad y crea dependencia de una unica implementacion.
- Restriccion de hardware: requiere GPU NVIDIA Blackwell con `sm_121a`; no se garantiza su funcionamiento en otras arquitecturas.
- Idiomas soportados no documentados: la model card no especifica la cobertura linguistica, lo que impide evaluar su idoneidad multilingue.
- Sin benchmarks de calidad: no se han publicado resultados de MMLU, HumanEval, GSM8K ni similares, por lo que no es posible validar la degradacion introducida por la cuantizacion NVFP4.
- Riesgo de alucinacion: no documentado en la informacion disponible, pero inherente a los modelos generativos de este tamano.
- Sesgos conocidos: no documentados en la informacion proporcionada.
- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la consulta, creado el 2026-12-11, lo que reduce la validacion comunitaria.
- Uso comercial: permitido bajo Apache 2.0, heredado del modelo base, sin restricciones adicionales documentadas.
- El volumen n-gram anade aproximadamente 19 GiB de requisitos de memoria si se emplea la decodificacion n-gram.

## Enlaces

- Hugging Face: https://huggingface.co/eugene-kamenev/Qwen4-35B-A3B-NVFP4-Dense8-Infernix
- Modelo base cuantizado: https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio del motor: https://github.com/eugene-kamenev/Infernix-dgx-spark-gb10
- Commit del motor requerido: https://github.com/eugene-kamenev/Infernix-dgx-spark-gb10/commit/9340aadc320a3199f0a18e5a96d347bec546f897
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
