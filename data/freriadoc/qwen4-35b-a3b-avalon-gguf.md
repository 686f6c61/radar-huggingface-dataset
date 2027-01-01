# freriadoc/Qwen4-35B-A3B-Avalon-GGUF

## Resumen

Qwen4-35B-A3B-Avalon-GGUF es un paquete de pesos cuantizados en formato GGUF del modelo Qwen4-35B-A3B, publicado por el usuario freriadoc. Está diseñado específicamente para Avalon, un fork de llama.cpp que permite ejecutar modelos MoE grandes en una única GPU de 20 GB manteniendo los expertos en memoria del sistema y un caché de expertos en la GPU.

El modelo base es un MoE de 256 expertos enrutados (8 activos) más 1 compartido por capa, 40 capas, con una tabla de embeddings n-gram por capa (PLE) de 20.500 millones de valores y un contexto nativo de 1M (medido en 256k en esta implementación). Los archivos usan tipos de cuantización propietarios de Avalon (IQ4_K, IQ5_K, IQ6_K) portados desde ik_llama.cpp, con GPTQ aplicado a cada experto enrutado.

Es relevante porque demuestra que es posible ejecutar un modelo MoE de ~43.900 millones de parámetros totales en hardware de consumo con una degradación de calidad muy baja (KL medio de 0,0507 frente a BF16, con un 92,97 % de coincidencia top-1). Solo es compatible con Avalon desde el commit `32e1250dd` (5 de diciembre de 2026).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con tabla de embeddings n-gram por capa (PLE) y mecanismo MTP para decodificación especulativa |
| Parametros totales | 43.857.900.672 |
| Parametros activos | 3B (según nomenclatura A3B; no confirmado en los datos) |
| Longitud de contexto | 1M nativo; medido a 256k en esta implementación |
| Tipos de cuantizacion | IQ4_K, IQ5_K, IQ6_K (expertos); Q8_0 (parte densa y hyper-connection FFN); BF16 (opción en `hc-bf16/`); Q5_1 (tabla PLE); F32 (normas); GPTQ en expertos enrutados |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors no disponible en este repo) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es una arquitectura MoE con 256 expertos enrutados, de los cuales se activan 8 por token, más un experto compartido por capa, a lo largo de 40 capas. Incluye una tabla de embeddings n-gram por capa (PLE) de 20.500 millones de valores que se almacena aparte. Los pesos densos (atención, routers, expertos compartidos, embeddings, LM head y hyper-conexiones) se cuantizan a Q8_0 y las normas a F32 (3,1 GB).

El proceso de cuantización aplica GPTQ a cada experto enrutado, usando una matriz de importancia de Unsloth y una calibración de 163.840 tokens (web multilingüe, diálogos, código, tool calls, JSON y matemáticas), sin 12-gramas en común con el conjunto de calidad. La asignación por capas es: capas 0–3 con gate y up en IQ5_K y down en IQ6_K; capas 4–13 con gate, up y down en IQ5_K; capas 14–39 con gate y up en IQ4_K y down en IQ5_K. Los expertos se empaquetan por capa (up | gate | down contiguos) para que el llenado del caché de GPU sea una sola copia por experto.

Incluye un cabeza borrador MTP (multi-token prediction) en Q8_0 de 0,93 GB para decodificación especulativa con 2 tokens de borrador, tomada de ggml-org/Qwen4-35B-A3B-GGUF (revisión `a13293c`, pesos del 7 de diciembre de 2026), sin sus token embeddings ni LM head, que Avalon toma prestados del modelo principal. También incorpora soporte FR-Spec para listas de vocabulario por idioma (`--spec-draft-vocab`).

## Capacidades

- Generación de texto conversacional y razonamiento en un modelo MoE de gran escala.
- Codificación y tareas de matemáticas, con calibración específica incluyendo código, JSON y matemáticas.
- Tool calling y function calling (incluido en el conjunto de calibración).
- Razonamiento agéntico multietapa: el modelo muestra un KL medio de 0,1432 en textos de tipo "agent", el más alto de las categorías, lo que indica mayor sensibilidad a la cuantización en este dominio.
- Capacidades multilingües: la calibración incluye web multilingüe y el conjunto de calidad reporta una categoría "multilingual" con KL medio de 0,0260.
- Decodificación especulativa mediante cabeza MTP (2 tokens de borrador) con FR-Spec para vocabularios por idioma.
- Contexto extenso: 1M nativo, medido a 256k en esta implementación.

## Casos de uso

- Asistente de código en local: el modelo puede ejecutarse en una GPU de 20 GB con los expertos en RAM, integrable en un flujo de desarrollo que requiere tool calling y generación de código, con un KL de 0,0129 en la categoría de código.
- Atención al cliente multilingüe: su KL de 0,0260 en textos multilingües y el soporte conversacional permiten gestionar conversaciones multi-turno con contexto largo (hasta 256k medidos) sin necesidad de GPU de gama alta.
- Automatización de agentes con tool calling: aunque la categoría "agent" es la más sensible a la cuantización (KL 0,1432), sigue mejorando respecto a los archivos de diciembre de 14 (0,1998) y a Strata Balanced (0,1944); puede usarse en pipelines de agente con llamadas a funciones.
- Análisis de documentos extensos: con 256k de contexto medido, es adecuado para resumir o extraer información de documentos largos directamente en el equipo local.
- Investigación sobre cuantización y MoE: el repositorio incluye comparativas de KL por tipo de texto y por tipo de cuantización, lo que lo convierte en material para experimentar con decodificación especulativa (MTP) y caché de expertos en GPU.
- Despliegue en hardware ROCm: el soporte de ROCm y las mediciones en RX 6800 XT, RX 7800 XT y RX 7900 XT permiten usar el modelo en entornos AMD con mejoras de velocidad de decodificación del 3–5,7 % según la tarjeta.

## Benchmarks y rendimiento

La model card reporta métricas de fidelidad de cuantización (divergencia KL frente a BF16) en lugar de benchmarks de tareas estándar como MMLU o HumanEval. Conjunto de calidad de Strata (`quant_quality`, 5 textos, 4.995 posiciones):

| Cuantización | Archivos (pesos + PLE) | KL medio | KL mediana | KL p99 | Coincidencia top-1 |
|---|---|---|---|---|---|
| Este modelo (GPTQ, 31 dic) | 23,7 + 15,4 GB | 0,0507 | 0,0062 | 0,83 | 92,97 % |
| Este modelo, archivos del 14 dic | 23,6 + 15,4 GB | 0,0651 | 0,0074 | 1,16 | 91,87 % |
| Strata Balanced (dos ejecuciones) | 22,6 + 21,8 GB | 0,0676 / 0,0678 | 0,0085 / 0,0082 | 1,15 / 1,07 | 91,71 / 91,87 % |
| Unsloth UD-Q4_K_XL | 24,7 + 11,5 GB | 0,0723 | 0,0089 | 1,31 | 91,25 % |
| Unsloth UD-Q3_K_XL | no disponible | 0,0920 | 0,0138 | 1,35 | 89,61 % |
| Strata Compact | 11,5 + 21,8 GB | 0,342 | 0,0931 | 4,20 | 79,42 % |

KL medio por tipo de texto:

| Tipo | Este modelo (GPTQ) | Archivos del 14 dic | Strata Balanced (1.ª ejec.) | Unsloth UD-Q4_K_XL |
|---|---|---|---|---|
| Code | 0,0129 | 0,0136 | 0,0226 | 0,0175 |
| Docs | 0,0263 | 0,0316 | 0,0369 | 0,0351 |
| English | 0,0448 | 0,0517 | 0,0492 | 0,0598 |
| Multilingual | 0,0260 | 0,0290 | 0,0347 | 0,0269 |
| Agent | 0,1432 | 0,1998 | 0,1944 | 0,2222 |

No se han publicado resultados de benchmarks de tareas estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el diseño de Avalon permite ejecutar el modelo en una única GPU de 20 GB, manteniendo los expertos en RAM del sistema y usando la VRAM para el caché de expertos, la atención y el borrador MTP.
- GPU recomendadas por medición reportada: RX 6800 XT (mejora de paso de decodificación de −2,4 a −4,8 % con hyper-connection FFN en Q8_0), RX 7800 XT (generación +3,0 a +5,7 %) y RX 7900 XT (−1,5 % de paso). No se reportan mediciones en NVIDIA (A100, H100, RTX 4090).
- Compatibilidad con GPU de consumo: sí, con el fork Avalon y una GPU de 20 GB o más.
- Opciones de despliegue: exclusivamente Avalon (fork de llama.cpp), desde el commit `32e1250dd`. llama.cpp estándar e ik_llama.cpp rechazan estos archivos porque los expertos usan tipos de cuantización IQ4_K, IQ5_K e IQ6_K con IDs propios de Avalon.
- Latencia y throughput: no se reportan cifras absolutas de tokens por segundo; solo mejoras relativas por tarjeta gráfica (ver arriba).
- Tamaño total del repositorio: 88,2 GB.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Calidad (KL medio) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Avalon-GGUF (este) | 43,86B totales, ~3B activos | 1M nativo, 256k medido | 0,0507 | Apache 2.0 | Solo Avalon |
| Strata Balanced | no disponible | no disponible | 0,0676 / 0,0678 | no disponible | Paquete GGUF |
| Unsloth UD-Q4_K_XL | no disponible | no disponible | 0,0723 | no disponible | GGUF |
| Strata Compact | no disponible | no disponible | 0,342 | no disponible | GGUF |

Nota: todas las comparativas se evalúan sobre el mismo conjunto de calidad de Strata (`quant_quality`, 4.995 posiciones). Los modelos comparados son cuantizaciones del mismo modelo base; no hay datos de modelos de otra familia en la información disponible.

## Limitaciones y advertencias

- Compatibilidad restringida: los archivos solo cargan en Avalon desde el commit `32e1250dd`; llama.cpp estándar e ik_llama.cpp los rechazan por el uso de tipos de cuantización IQ4_K/IQ5_K/IQ6_K con IDs propios.
- Riesgo de alucinación: no se han publicado evaluaciones de fiabilidad factual; las métricas KL solo miden fidelidad frente a BF16, no corrección.
- Sensibilidad en dominios agénticos: el KL medio en textos de tipo "agent" es 0,1432, el más alto de todas las categorías, lo que indica mayor deriva respecto a BF16 en tareas agénticas.
- Idiomas: la información no especifica la lista completa de idiomas soportados; la calibración y el conjunto de calidad incluyen categorías multilingüe y English.
- Licencia: Apache 2.0, permisiva para uso comercial, pero sujeta a la disponibilidad del runtime Avalon (fork de llama.cpp).
- Requisitos de infraestructura: el diseño presupone un sistema con suficiente RAM del sistema para mantener los expertos (20,6 GB de expertos enrutados) y una GPU de 20 GB para el caché y la parte densa.
- Contexto: aunque el modelo tiene 1M nativo, la medición reportada en esta implementación es de 256k.
- El tamaño total del repositorio (88,2 GB) incluye archivos alternativos (opción `hc-bf16/` y MTP completo), no todos necesarios para la inferencia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/freriadoc/Qwen4-35B-A3B-Avalon-GGUF
- Runtime Avalon (fork de llama.cpp): https://github.com/freriadoc/Avalon
- Issue de Avalon sobre hyper-connection FFN: https://github.com/freriadoc/Avalon/issues/148
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- MTP draft head de ggml-org: https://huggingface.co/ggml-org/Qwen4-35B-A3B-GGUF
- Revisión anterior de los archivos: https://huggingface.co/freriadoc/Qwen4-35B-A3B-Avalon-GGUF/revision/dadca510e986
