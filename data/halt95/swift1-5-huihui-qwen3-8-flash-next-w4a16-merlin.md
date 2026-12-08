# halt95/Swift1.5-Huihui-Qwen3.8-Flash-Next-W4A16-Merlin

## Resumen

Swift1.5-Huihui-Qwen3.8-Flash-Next-W4A16-Merlin es una cuantizacion y fusion independiente del modelo Swift 1.5 de UkisAI, construido a partir de Qwen3.8-Flash-Next de Qwen. El checkpoint combina el modelo base Swift 1.5 con la ablacion de huihui-ai sobre las 96 proyecciones densas de salida, y anade una cuantizacion W4A16 de los expertos enrutados mediante Intel AutoRound. Se trata de un modelo de mezcla de expertos (MoE) de 125B parametros con capacidad de vision, empaquetado para ejecutarse en cuatro GPU RTX 3090 de 24 GB.

La relevancia de esta ficha es doble: por un lado, demuestra que un MoE de 125B puede servirse con contexto completo de 262.144 tokens en hardware Ampere de consumo (4x RTX 3090), gracias a una combinacion de cuantizacion selectiva, decodificacion especulativa con capa MTP y una tabla de embeddings n-grama de 51B parametros que reside en RAM del host. Por otro lado, es un derivado no oficial: no esta respaldado por UkisAI, huihui-ai ni Qwen, y su licencia es una mezcla de Swift Open License 1.0 y Qwen Community License 1.0.

El modelo esta pensado para despliegue con el motor Merlin 3.0.2.5 (no con vLLM estandar, a pesar de que la libreria declarada sea vllm), y su principal atractivo es la combinacion de contexto largo, vision y una version sin censura (abliterated) de la familia Qwen3.8.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) con capa MTP, atencion hibrida (Gated DeltaNet + full-attention QSA) y vision tower |
| Parametros totales | 123.958.298.771 (125B aprox.) |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | W4A16 (expertos enrutados INT4 g128), INT8 per channel (proyecciones Gated DeltaNet QKV/Z y salida), FP8 (tabla n-grama), BF16 (capas full-attention, shared experts, routers, embeddings, lm_head, norms, vision tower, otras capas MTP), KV cache FP8 |
| Idiomas soportados | en |
| Licencia | swift-open-license-1.0 (Swift Open License 1.0 y Qwen Community License 1.0) |
| Formato de pesos | safetensors (compressed-tensors), servido con Merlin 3.0.2.5 |

## Arquitectura y entrenamiento

El modelo es un MoE de 125B parametros con 512 expertos enrutados por capa y una capa MTP (multi-token prediction) usada para decodificacion especulativa. La arquitectura combina capas Gated DeltaNet (en 36 de 48 capas, con proyecciones QKV/Z y de salida en INT8 per channel) con capas de full-attention QSA (en BF16), un vision tower y una tabla de embeddings n-grama de 51B parametros almacenada en FP8 y residente en RAM del host durante el servicio. El lm_head actua tambien como cabeza de borrador (draft head) para la decodificacion especulativa.

El entrenamiento original corresponde a Qwen3.8-Flash-Next y a la fusion Swift 1.5 de UkisAI; esta ficha no dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO. La innovacion tecnica destacable de este checkpoint es la cuantizacion selectiva: los expertos enrutados se cuantizan a INT4 g128 con Intel AutoRound, mientras que las partes sensibles (atencion full, routers, embeddings, vision tower) se mantienen en BF16 para preservar calidad. La ablacion de huihui-ai elimina la censura en las 96 proyecciones densas de salida.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles.
- Razonamiento con modo thinking (etiquetas think) y esfuerzo configurable (medio en las pruebas publicadas).
- Capacidades de vision: pipeline image-text-to-text, con vision tower en BF16.
- Contexto largo de hasta 262.144 tokens.
- Decodificacion especulativa mediante capa MTP y cabeza de borrador.
- Version abliterated/uncensored: responde sin los filtros de rechazo del modelo original.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles declarado.

## Casos de uso

- Analisis de documentos largos con vision: el modelo puede procesar hasta 262K tokens de contexto, lo que permite introducir contratos, informes o libros completos junto con imagenes de tablas o graficos y obtener un resumen o extraccion estructurada en una sola pasada.
- Procesamiento de imagenes tecnicas: gracias al vision tower en BF16, es adecuado para describir diagramas, capturas de pantalla o figuras de papers y generar texto explicativo en ingles.
- Despliegue en laboratorio con hardware de consumo: al caber en 4x RTX 3090 con 115 GiB en disco y 96 GiB de RAM host, permite experimentar con un MoE de 125B sin acceso a A100/H100.
- Generacion de texto sin restricciones para investigacion: la version abliterated es util para estudiar comportamientos del modelo sin filtros de rechazo, siempre que se respete la licencia.
- Servicio de chat concurrente: con 719 tok/s agregados en 8 peticiones simultaneas de 16K, es viable para prototipos de atencion al cliente o asistentes internos en ingles.
- Prefill de prompts largos: con 7.076 tok/s en un prompt de 100K, resulta adecuado para tareas de resumen o pregunta-respuesta sobre corpus extensos donde el coste de prefill domina.
- Evaluacion de tecnicas de cuantizacion: sirve como banco de pruebas para comparar W4A16 + FP8 KV + decodificacion especulativa frente a alternativas en BF16.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son de rendimiento de inferencia, no de calidad (MMLU, HumanEval, GSM8K no disponibles).

| Metrica | 4x RTX 3090 |
|---|---|
| Decode, un stream (4K) | 178 tok/s |
| Decode, un stream (262K) | 203 tok/s |
| Decode agregado, 8 peticiones simultaneas | 719 tok/s |
| Prefill (prompt de 100K) | 7.076 tok/s |
| Contexto maximo | 262K |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM: el checkpoint ocupa aproximadamente 115 GiB, distribuido en 4x RTX 3090 de 24 GB (96 GB totales de VRAM). No cabe en una sola GPU de consumo.
- RAM del host: 96 GiB minimo, necesarios para mantener la tabla n-grama de 51B parametros en FP8 fuera de la VRAM.
- Disco: aproximadamente 115 GiB para el checkpoint, mas el motor y las cache.
- GPU probadas: 4x RTX 3090 (Ampere). Otras tarjetas: consultar la matriz de hardware del motor Merlin (no disponible en esta ficha).
- GPU recomendadas: no hay datos para A100, H100 u otras; el unico conjunto probado es 4x RTX 3090.
- Opciones de despliegue: motor Merlin 3.0.2.5 (repositorio halt95/merlin-engine), con servidor compatible OpenAI en 127.0.0.1:8000. vLLM, llama.cpp, Ollama o TGI no estan soportados segun la model card.
- Parametro de servicio: usar `--ple fp8` (por defecto); el pack n-grama INT6 se rechaza para este modelo.
- Latencia y throughput: ver tabla de benchmarks (178-203 tok/s en un stream, 719 tok/s agregados, 7.076 tok/s de prefill).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Swift1.5-Huihui-Qwen3.8-Flash-Next-W4A16-Merlin | 125B (MoE) | 262K | Swift Open 1.0 + Qwen Community 1.0 | Hugging Face, motor Merlin |
| ukisai/Swift1.5-Qwen3.8-Flash-Next (base) | 125B (MoE) | no disponible | no disponible | Hugging Face |
| huihui-ai/Huihui-Qwen3.8-Flash-Next-abliterated (base) | no disponible | no disponible | no disponible | Hugging Face |
| Intel/Qwen3.8-Flash-Next-W4A16-AutoRound | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de rendimiento de calidad para establecer una comparativa cuantitativa con alternativas de la misma categoria. Las alternativas listadas son los modelos base y la referencia de cuantizacion citada en la model card.

## Limitaciones y advertencias

- Solo soporta ingles; no se declaran otros idiomas.
- Es un derivado no oficial: no esta respaldado por UkisAI, huihui-ai ni Qwen.
- La version abliterated elimina los filtros de rechazo, lo que aumenta el riesgo de generar contenido danino, sesgado o inapropiado; requiere moderacion externa en produccion.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no hay datos de evaluacion de fidelidad en la informacion disponible.
- La licencia es una combinacion de Swift Open License 1.0 y Qwen Community License 1.0; es necesario revisar ambas antes de uso comercial.
- El despliegue depende de un motor especifico (Merlin 3.0.2.5) y no funciona con vLLM estandar, a pesar de la etiqueta library_name: vllm.
- Requiere 96 GiB de RAM host ademas de la VRAM; no es viable en equipos con menos memoria.
- La cuantizacion W4A16 puede degradar la calidad frente al modelo en BF16; no se han publicado metricas de esa degradacion.
- El pack n-grama INT6 no es compatible con este modelo; debe usarse `--ple fp8`.

## Enlaces

- Hugging Face: https://huggingface.co/halt95/Swift1.5-Huihui-Qwen3.8-Flash-Next-W4A16-Merlin
- Modelo base Swift 1.5: https://huggingface.co/ukisai/Swift1.5-Qwen3.8-Flash-Next
- Ablacion de huihui-ai: https://huggingface.co/huihui-ai/Huihui-Qwen3.8-Flash-Next-abliterated
- Motor Merlin: https://github.com/halt95/merlin-engine
- Bench card: https://github.com/halt95/merlin-engine/blob/merlin-v3.0.2.5/models/swift1.5-huihui/benchmarks/2026-11-12/BENCH-CARD.md
- Changelog: https://github.com/halt95/merlin-engine/blob/merlin-v3.0.2.5/docs/CHANGELOG.md
- Matriz de hardware: https://github.com/halt95/merlin-engine/blob/merlin-v3.0.2.5/docs/merlin/hardware-matrix.md
- Referencia de cuantizacion AutoRound: https://huggingface.co/Intel/Qwen3.8-Flash-Next-W4A16-AutoRound
- Referencia FP8 n-grama: https://huggingface.co/RadixArk/Qwen3.8-Flash-Next-NVFP4
- Licencia: https://huggingface.co/halt95/Swift1.5-Huihui-Qwen3.8-Flash-Next-W4A16-Merlin/blob/main/LICENSE
