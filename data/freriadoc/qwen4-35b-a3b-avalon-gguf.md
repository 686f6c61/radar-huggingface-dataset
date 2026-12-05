# freriadoc/Qwen4-35B-A3B-Avalon-GGUF

## Resumen

Qwen4-35B-A3B-Avalon-GGUF es una cuantización GGUF del modelo Qwen4-35B-A3B, desarrollada por el usuario freriadoc para su uso exclusivo con Avalon, un fork de llama.cpp orientado a ejecutar modelos MoE de gran tamaño en una única GPU de 20 GB. El modelo base, Qwen4-35B-A3B, es un transformer de tipo mixture-of-experts con 256 expertos enrutados (8 activos por token) más un experto compartido por capa, 40 capas y una ventana de contexto nativa de 1M de tokens (medida aquí en 256k). Los pesos reales en safetensors suman 43.815.957.632 parámetros.

La particularidad de este paquete es que los expertos enrutados emplean tres tipos de cuantización (IQ4_K, IQ5_K e IQ6_K) portados desde ik_llama.cpp con identificadores de tipo propios de Avalon, junto con un layout de expertos empaquetado por capa. Por ello, los ficheros solo cargan en Avalon desde el commit `32e1250dd` (5 de diciembre de 2026); llama.cpp estándar e ik_llama.cpp los rechazan. La receta prioriza calidad sobre tamaño: 5,09 bits por peso de experto de media, frente a los 4,85 bits del paquete Balanced de Strata.

El modelo resulta relevante porque demuestra que es posible servir un MoE de ~44B parámetros totales con contexto de 256k en hardware de consumo (una RX 7900 XT de 20 GB) manteniendo los expertos y la tabla PLE en RAM del sistema, con velocidades de generación de 122-146 t/s y prefill de ~5.000 t/s. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (256 expertos enrutados, 8 activos + 1 compartido por capa, 40 capas), con tabla de embeddings n-gram por capa (PLE) de 20,5 B valores y cabeza MTP para decodificación especulativa |
| Parametros totales | 43.815.957.632 |
| Parametros activos | 8 de 256 expertos enrutados por token (más el compartido); total de activos no disponible |
| Longitud de contexto | 1M nativo; medido aquí a 256k |
| Tipos de cuantizacion | Expertos enrutados: IQ4_K (capas 4-33, gate/up), IQ5_K (capas 4-33 down; capas 0-3 y 34-39 gate/up), IQ6_K (capas 0-3 y 34-39 down); parte densa en Q8_0; hyper-connections BF16; norms F32; tabla PLE en Q5_1. Media de 5,09 bits por peso de experto |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (3 shards: 12,3 GB + 11,4 GB + 15,4 GB para la tabla PLE); cabeza MTP separada en Q8_0 (2,0 GB) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 40 capas, 256 expertos enrutados de los que se activan 8 por token, más un experto compartido por capa. Incorpora una innovación poco habitual: una tabla de embeddings n-gram por capa (PLE) de 20,5 mil millones de valores, que en esta cuantización se almacena en Q5_1 (15,4 GB) con un RMSE relativo de 0,038 frente a BF16, y que Avalon lee desde RAM fila a fila. La arquitectura incluye además hyper-connections en BF16 y una cabeza MTP (multi-token prediction) que actúa como draft head para decodificación especulativa.

Los detalles de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF/DPO) no están disponibles en la información proporcionada. Respecto a la cuantización, los expertos se generaron a partir de la conversión BF16 de Unsloth usando su importance matrix, con un esquema de bits diferenciado por capas: las capas centrales (4-33) reciben IQ4_K/IQ5_K a 4,83 bits, mientras que las capas de los extremos (0-3 y 34-39) suben a IQ5_K/IQ6_K a 5,88 bits. Los expertos se empaquetan por capa en orden up | gate | down contiguo, de modo que llenar la caché de GPU requiere una sola copia por experto.

## Capacidades

- Generación de texto conversacional multi-turno con contexto largo (hasta 256k medidos, 1M nativos).
- Razonamiento y procesamiento de prompts extensos gracias a la ventana de contexto.
- Decodificación especulativa mediante cabeza MTP (draft de 2 tokens), que acelera la generación en textos predecibles.
- Capacidades multilingües: no disponible en la información proporcionada.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponible en la información proporcionada.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Asistente conversacional de contexto largo en hardware de consumo: con 256k tokens de contexto y ~122 t/s de generación en una RX 7900 XT de 20 GB, permite mantener conversaciones o documentos extensos en una sola sesión sin truncar.
- Análisis de documentos largos: el prefill de ~5.000 t/s a 32k y ~4.952 t/s a 250k permite procesar contratos, informes o bases de código completas en una pasada, manteniendo los expertos en RAM y liberando VRAM para la caché de expertos.
- Despliegue local en estaciones de trabajo con GPU de 20 GB: el flag `--fit` coloca los pesos densos en GPU y los expertos en RAM, lo que hace viable servir un MoE de 44B parámetros en un equipo con 64 GB de RAM DDR4 sin GPUs de datacenter.
- Prototipado e investigación sobre MoE y cuantización: el paquete sirve como banco de pruebas para evaluar el impacto de IQ4_K/IQ5_K/IQ6_K y de la caché de expertos de Avalon frente a otros esquemas (Strata Balanced/Compact).
- Generación asistida con decodificación especulativa: la cabeza MTP con draft de 2 tokens es útil en cargas de trabajo de texto predecible (resúmenes, completado de plantillas) donde la tasa de aceptación del draft es alta.
- Inferencia por lotes pequeños de un solo slot: la configuración recomendada (`--parallel 1`) encaja en escenarios de un único usuario o servicio personal donde prima la velocidad de generación sobre el throughput agregado.
- Evaluación comparativa de cuantizaciones: el conjunto de test `quant_quality` (5 × 1.000 tokens) permite reproducir la comparación de acuerdo top-1 y divergencia KL frente a BF16.

## Benchmarks y rendimiento

Calidad frente a BF16 (tabla PLE a Q8_0) en el test `quant_quality` (5 × 1.000 tokens):

| Cuantizacion | Ficheros (pesos + PLE) | Acuerdo top-1 | Divergencia KL media |
|---|---|---|---|
| Este modelo (Avalon IQ4K) | 23,7 + 15,4 GB | 92,37 % | 0,0627 |
| Strata Balanced | 22,6 + 21,8 GB | 91,71 / 91,87 % | 0,0676 / 0,0678 |
| Strata Compact | 11,5 + 21,8 GB | 79,42 % | 0,342 |

Velocidad en RX 7900 XT 20 GB (RDNA3, PCIe 3.0 x16), Ryzen 7 3800XT, 64 GB DDR4-3200, ROCm 10.2, contexto 256k, MTP draft de 2 tokens, KV q8_0/q4_0:

| Caso | Avalon generación | Avalon prefill | Strata Compact generación | Strata Compact prefill |
|---|---|---|---|---|
| Chat corto | 122,2 t/s | no disponible | 87,8 t/s | no disponible |
| Prompt 19k | 133,6 t/s | 5.245 t/s | 83,9 t/s | 1.100 t/s |
| Contexto 32k | 146,5 t/s | 5.232 t/s | 85,2 t/s | 1.041 t/s |
| Contexto 131k | 136,5 t/s | 5.149 t/s | 65,3 t/s | 566 t/s |
| Contexto 250k | 123,0 t/s | 4.952 t/s | 47,3 t/s | 304 t/s |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 20 GB de GPU recomendados; los pesos densos se colocan en GPU y el resto de la VRAM se usa como caché de expertos.
- RAM del sistema: 64 GB recomendados (los expertos y la tabla PLE, 36 GB, permanecen en RAM).
- GPU probada: AMD RX 7900 XT 20 GB (RDNA3) con ROCm 10.2. Otras GPU no están documentadas en la información disponible.
- Cabe en GPU de consumo: sí, en una GPU de 20 GB con el fork Avalon; no carga en llama.cpp estándar ni en ik_llama.cpp.
- Opciones de despliegue: exclusivamente Avalon (fork de llama.cpp), mediante `llama-server` con los flags indicados en la model card; requiere el commit `32e1250dd` o posterior.
- Latencia y throughput: 122-146 t/s de generación y ~5.000 t/s de prefill en el hardware de referencia; el rendimiento con MTP depende de la predecibilidad del texto.
- Almacenamiento: ~39,1 GB de repo (3 shards del modelo) más 2,0 GB de la cabeza MTP.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Calidad (top-1 vs BF16) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Avalon-GGUF (este) | 43,8 B totales, 8 expertos activos | 256k medidos / 1M nativos | 92,37 % | Apache 2.0 | Solo Avalon |
| Strata Balanced | no disponible | no disponible | 91,71-91,87 % | no disponible | Strata |
| Strata Compact | no disponible | no disponible | 79,42 % | no disponible | Strata |

No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Compatibilidad restringida: los ficheros solo cargan en Avalon desde el commit `32e1250dd`; llama.cpp estándar e ik_llama.cpp los rechazan por los identificadores de tipo propios y el layout empaquetado.
- Dependencia de un fork no estándar: Avalon es un proyecto de un único autor, lo que implica riesgo de mantenimiento y de soporte a largo plazo.
- Requisito de RAM elevado: 64 GB recomendados; sin ellos, los expertos y la tabla PLE (36 GB) no caben y el modelo no puede ejecutarse.
- Sesgos conocidos: no disponible en la información proporcionada.
- Riesgo de alucinación: no cuantificado en la información proporcionada; aplicable el riesgo general de los modelos de lenguaje.
- Limitaciones de idioma: los idiomas soportados no están documentados.
- Uso comercial: permitido bajo Apache 2.0, con las condiciones de la licencia del modelo base.
- Contexto: aunque el modelo base declara 1M nativo, la medición de este paquete se realizó a 256k; el rendimiento más allá de esa marca no está verificado.
- Rendimiento dependiente del hardware: las cifras de velocidad corresponden a una RX 7900 XT con ROCm; en otras GPU o con CUDA no hay datos publicados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/freriadoc/Qwen4-35B-A3B-Avalon-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio de Avalon: https://github.com/freriadoc/Avalon
- Conversión BF16 y tabla PLE de Unsloth: https://huggingface.co/unsloth
- Cabeza MTP de ggml-org: https://huggingface.co/ggml-org/Qwen4-35B-A3B-GGUF
- ik_llama.cpp (origen de los tipos IQ4_K, IQ5_K, IQ6_K): https://github.com/ikawrakow/ik_llama.cpp
- llama.cpp: https://github.com/ggml-org/llama.cpp
- buun-llama-cpp (base de la caché de expertos): https://github.com/spiritbuun/buun-llama-cpp
