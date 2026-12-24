# balllvin/Dory2.0-4B-OBLITERATED-INT4-GGUF

## Resumen

Dory 2.0 4B OBLITERATED INT4 GGUF es la variante cuantizada en 4 bits de un modelo de 4.116.202.816 parámetros (~4,1 B) con arquitectura de transformer recurrente por bucles ("looped transformer") derivada de la familia Nemotron, desarrollada por el usuario balllvin. El modelo base es una versión "abliterated", es decir, con las direcciones de rechazo eliminadas del espacio de activaciones, que parte de Dory 2.0 4B y reduce la tasa de rechazos del 100 % al 5 % según los datos del autor.

La relevancia de esta ficha está en el proceso de cuantización: en lugar de una cuantización post-entrenamiento convencional, el autor aplica Quantization-Aware Distillation (QAD) durante 2.000.000 de tokens con pesos INT4 y caché KV también en 4 bits (`Q4_0`), para todos los recuentos de bucle (K=1..4), destilando frente al modelo profesor en precisión completa. El resultado son ficheros GGUF de ~2,5 GB ejecutables en `llama.cpp` y binarios `.d2pk` calibrados para caché KV de 4 bits en modo `per_loop` y `last_loop`.

El modelo está orientado a generación de texto conversacional en inglés y a ejecución local en equipos con poca VRAM, incluyendo Apple Silicon y GPUs de consumo. La licencia es OpenMDW 1.1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped transformer (transformer recurrente por bucles, familia Nemotron/Dory 2.0) |
| Parametros totales | 4.116.202.816 (~4,1 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens (configuración de ejecución de ejemplo en la model card) |
| Tipos de cuantizacion | INT4 GGUF: `Q4_K_M` (~2,51 GB) y `Q4_0` (~2,27 GB); caché KV en `Q4_0` (4 bits); binarios `.d2pk` con rotación Hadamard en KV `q4_0` |
| Idiomas soportados | Inglés (en) |
| Licencia | OpenMDW 1.1 (license_name: openmdw-1.1, declarada como "other" en el campo license) |
| Formato de pesos | GGUF (`Q4_K_M`, `Q4_0`) y `.d2pk` nativo; el repo pesa 12,1 GB en total |

## Arquitectura y entrenamiento

La arquitectura es un transformer con recurrencia por bucles: el modelo puede ejecutar un número configurable de pasadas (`dory2.num_loops`, con valores K=1..4 documentados) sobre el mismo bloque de capas, lo que permite intercambiar calidad por latencia y memoria en tiempo de inferencia. El caché KV admite dos modos con cuantización de 4 bits: `per_loop`, que almacena estados por cada bucle (17,3 KB/token con K=4), y `last_loop`, que reduce la huella del caché de atención al equivalente a un solo bucle (6,9 KB/token incluso con K=4).

El entrenamiento de esta variante combina dos técnicas. Primero, la "abliteración" heredada del modelo base, que elimina la dirección de rechazo y baja la tasa de rechazo del 100 % (base Dory 2.0 4B) al 5 %, con 0 % de falsos rechazos y una deriva KL de 0,0092 respecto al base. Segundo, la destilación consciente de cuantización (QAD) sobre 2.000.000 de tokens con pesos INT4 y KV `Q4_0` en todos los recuentos de bucle, frente al profesor en precisión completa. Según el autor, este enfoque mantiene la fidelidad al modelo de precisión completa y evita el "refusal bounce-back" que aparece con cuantizaciones post-entrenamiento habituales. No se detalla la composición del dataset de entrenamiento ni el uso de RLHF o DPO.

## Capacidades

- Generación de texto conversacional en inglés, con modo de razonamiento activable (`--reasoning on` en `llama.cpp`).
- Razonamiento multi-paso mediante el mecanismo de bucles recurrentes, configurable en K=1..4.
- Ejecución de contexto largo: hasta 32.768 tokens en la configuración de ejemplo, con caché KV cuantizado en 4 bits.
- Comportamiento con rechazos minimizados (5 % de tasa de rechazo frente al 100 % del modelo base), pensado para evitar respuestas negativas no deseadas.
- Compatible con servidor HTTP de `llama.cpp` (`llama-server`), lo que habilita integración como endpoint de la API de OpenAI-compatible (tag `endpoints_compatible`).
- Uso con plantilla de chat Jinja (`--jinja`) para conversaciones multi-turno.
- Inferencia en Apple Silicon vía Metal y en GPU mediante offload de capas (`-ngl 999`) con Flash Attention.
- No se documentan capacidades de visión, audio, tool calling ni function calling en la información disponible.

## Casos de uso

- Asistente conversacional local en portátil: con ~2,5 GB de pesos y caché KV de 4 bits, el modelo cabe en equipos con 8 GB de VRAM o memoria unificada, permitiendo un chatbot con hasta 32.768 tokens de contexto sin depender de la nube.
- Ejecución en Apple Silicon: la model card incluye instrucciones de compilación para Metal en macOS, de modo que puede usarse en MacBook con chip de la serie M como asistente de escritorio o backend de `llama-server`.
- Servicio HTTP de bajo coste en GPU de consumo: `llama-server` con `--parallel 1` y `--ctx-size 32768` permite desplegar un endpoint compatible con la API de chat en una sola GPU RTX de gama media o superior.
- Evaluación de sistemas de alineación y estudios de seguridad: la variante "abliterated" con tasa de rechazo del 5 % sirve como modelo de prueba en investigaciones sobre robustez de barreras de rechazo y sobre los efectos de la abliteración en modelos pequeños.
- Entorno de pruebas para la arquitectura de bucles: el parámetro `dory2.num_loops` y los modos `per_loop`/`last_loop` permiten medir en un mismo modelo el compromiso entre calidad de salida, memoria de KV y latencia por token.
- Integración en pipelines de inferencia con `llama.cpp`: al ser GGUF con soporte en un fork específico de `llama.cpp` (rama `nemotron-academia`), se puede empaquetar en un contenedor con la versión fijada de las instrucciones del autor para entornos reproducibles.
- Uso educativo y de prototipado: el tamaño reducido y la fidelidad reportada (99,08 % de retención de perplejidad frente a BF16 con `Q4_K_M`) permiten experimentar con modelos cuantizados de 4 bits en máquinas sin aceleradores dedicados.

## Benchmarks y rendimiento

Datos publicados por el autor frente al GGUF en BF16 de referencia (evaluación a K=2 por defecto, perplejidad sobre WikiText-2):

| Modelo / Variante | Tamaño | WikiText-2 PPL | Retención PPL | KL vs BF16 | Coincidencia Top-1 |
|---|---:|---:|---:|---:|---:|
| BF16 GGUF (referencia) | 7,68 GB | 11,75 | 100,00 % | 0,0000 | 100,00 % |
| INT4 `Q4_K_M` + KV FP16 | 2,51 GB | 11,86 | 99,08 % | 0,0386 | 89,85 % |
| INT4 `Q4_K_M` + KV `Q4_0` (per_loop) | 2,51 GB | 11,86 | 99,07 % | 0,0401 | 89,89 % |
| INT4 `Q4_K_M` + KV `Q4_0` (last_loop) | 2,51 GB | 11,86 | 99,07 % | 0,0401 | 89,89 % |
| INT4 `Q4_0` + KV FP16 | 2,27 GB | 12,31 | 95,49 % | 0,0750 | 87,71 % |

Comparativa base frente a OBLITERATED (K=4):

| Modelo | Tasa de rechazo | Falsos rechazos | WikiText-2 PPL | Deriva vs base (KL) |
|---|---:|---:|---:|---:|
| Base Dory 2.0 4B | 100,0 % | 0,0 % | 15,20 | 0,0000 |
| Dory 2.0 4B OBLITERATED | 5,0 % | 0,0 % | 15,43 | 0,0092 |

El autor referencia resultados completos de 803 ítems del conjunto `Propaganda-803` y calificaciones `BS-D-1.2-Flash` en el dataset `balllvin/Dory2.0-4B-Propaganda-803-Evals`. No se publican MMLU, HumanEval ni GSM8K en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre ~2,5 GB (`Q4_0`) y ~2,7 GB (`Q4_K_M`) para los pesos; se añade el caché KV de 4 bits, con 6,9 KB/token en modo `last_loop` y 17,3 KB/token en `per_loop` con K=4.
- GPU recomendadas: cualquier GPU con más de 4 GB de VRAM efectiva y soporte de Flash Attention mediante `llama.cpp` (RTX 3060/4060 y superiores); también se documenta ejecución en Apple Silicon con Metal.
- Cabe en GPU de consumo: sí, con `-ngl 999` se puede descargar completamente el modelo en tarjetas de 6-8 GB o, si se requiere más margen, usar offload parcial de capas a CPU.
- Opciones de despliegue: `llama-server` y `llama.cpp` (fork `shan18/llama.cpp`, rama `nemotron-academia`) y motores nativos Dory 2.0 para los ficheros `.d2pk`. En la información disponible no se documentan vLLM, Ollama ni TGI para esta variante.
- Latencia y throughput: no se han publicado cifras concretas; la model card compara variantes por tamaño de pesos y huella de KV/token, señalando `Q4_0` como la opción más rápida y `Q4_K_M` como la de mejor precisión.
- Requisito de versión: el modelo necesita un fork específico de `llama.cpp` (commit `c7a2009584dce855eb7dece379010e89f1ceb521`), no la versión estándar.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización / formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Dory 2.0 4B OBLITERATED INT4 GGUF | ~4,1 B | 32.768 (config. ejemplo) | INT4 GGUF + KV 4 bits + `.d2pk` | OpenMDW 1.1 | Hugging Face, repo de ~12,1 GB |
| Dory 2.0 4B OBLITERATED (BF16) | ~4,1 B | 32.768 (config. ejemplo) | BF16, ~8,2 GB | OpenMDW 1.1 | Hugging Face |
| Dory 2.0 4B OBLITERATED NVFP4 | ~4,1 B | 32.768 (config. ejemplo) | NVFP4, ~2,5 GB | OpenMDW 1.1 | Hugging Face, orientado a Blackwell y vLLM |
| Dory 2.0 4B OBLITERATED GGUF (BF16 / Q8_0) | ~4,1 B | 32.768 (config. ejemplo) | GGUF 4,4-8,2 GB | OpenMDW 1.1 | Hugging Face |

Frente a modelos de 4 B de otros ecosistemas (por ejemplo, familias tipo Llama 3.2 3B o Qwen 2.5 3B), no se dispone de datos comparativos en la información proporcionada. La comparativa relevante disponible es interna a la familia Dory 2.0: esta variante ofrece la menor huella (~2,5 GB) con la mayor retención de precisión reportada (99,08 % en `Q4_K_M`) y caché KV de 4 bits, a cambio de requerir un fork de `llama.cpp`.

## Limitaciones y advertencias

- Idioma: soporte declarado únicamente para inglés (`en`); el rendimiento en castellano no está documentado.
- Alucinación: no se han publicado evaluaciones de veracidad o de alucinación; al ser un modelo de 4,1 B, la fiabilidad factual será menor que la de modelos de mayor escala.
- Sesgos: el proceso de "abliteración" elimina intencionadamente el filtrado de rechazo, por lo que el modelo puede generar contenido sensible o inapropiado que el modelo base rechazaría. La tasa de rechazo residual reportada es del 5 %.
- Riesgo de producción: la licencia OpenMDW 1.1 debe revisarse antes de uso comercial; la model card no detalla cláusulas de atribución ni restricciones adicionales.
- Dependencia de software: requiere un fork concreto de `llama.cpp` en un commit fijado y parámetros de KV específicos; fuera de ese entorno, los GGUF pueden cargarse sin el soporte de bucles de Dory 2.0 o con degradación de calidad.
- Metadatos: el repo declara `license: other` con `license_name: openmdw-1.1`; conviene verificar la tabla de licencias del Hub antes de su redistribución.
- Contexto: los 32.768 tokens son la configuración mostrada en los ejemplos de ejecución, no una garantía de calidad mantenida en todos los recuentos de bucle; con K=4 el coste de caché KV se multiplica en modo `per_loop`.
- Madurez: el repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria independiente de los resultados publicados.
- Modelo a fine-tune de terceros no auditado: el autor es un usuario individual (`balllvin`) y no se documenta el proceso completo de entrenamiento ni el origen de los datos.

## Enlaces

- [Hugging Face: balllvin/Dory2.0-4B-OBLITERATED-INT4-GGUF](https://huggingface.co/balllvin/Dory2.0-4B-OBLITERATED-INT4-GGUF)
- [Modelo base en precisión completa: balllvin/Dory2.0-4B-OBLITERATED](https://huggingface.co/balllvin/Dory2.0-4B-OBLITERATED)
- [Variante NVFP4: balllvin/Dory2.0-4B-OBLITERATED-NVFP4](https://huggingface.co/balllvin/Dory2.0-4B-OBLITERATED-NVFP4)
- [Variante GGUF BF16 / Q8_0: balllvin/Dory2.0-4B-OBLITERATED-GGUF](https://huggingface.co/balllvin/Dory2.0-4B-OBLITERATED-GGUF)
- [Dataset de evaluaciones: balllvin/Dory2.0-4B-Propaganda-803-Evals](https://huggingface.co/datasets/balllvin/Dory2.0-4B-Propaganda-803-Evals)
- [Fork de llama.cpp con soporte Dory 2.0: shan18/llama.cpp, rama nemotron-academia](https://github.com/shan18/llama.cpp/tree/nemotron-academia)
