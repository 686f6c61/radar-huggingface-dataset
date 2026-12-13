# Majipa/LFM3-1.7B-GGUF

## Resumen

LFM3-1.7B-GGUF es un repositorio de cuantizaciones GGUF del modelo base LiquidAI/LFM3-1.7B, publicado por el usuario Majipa. No se trata de un modelo nuevo, sino de una coleccion de ficheros cuantizados en el rango de 1 a 8 bits (formatos IQ, Q y TQ) generados con llama.cpp para permitir la inferencia local del modelo original en hardware modesto, incluidos equipos sin GPU dedicada o con GPUs de gama baja.

El modelo base LFM3-1.7B lo desarrolla Liquid AI y cuenta con 1.728.801.600 parametros totales (aproximadamente 1,7 mil millones), segun los datos de safetensors del repositorio. El repositorio ocupa 27,9 GB en total, suma de todas las variantes de cuantizacion disponibles, y esta etiquetado como compatible con endpoints y orientado a generacion de texto conversacional.

La relevancia de este repositorio es practica: ofrece al usuario una matriz completa de compromisos entre tamano en disco, velocidad de generacion y fidelidad respecto a BF16, con mediciones propias de cross-entropy y divergencia KL sobre WikiText-2, ademas de benchmarks de velocidad en un equipo concreto. Esto permite elegir la cuantizacion adecuada con datos objetivos en lugar de a ciegas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base LiquidAI/LFM3-1.7B; el repositorio solo contiene cuantizaciones GGUF) |
| Parametros totales | 1.728.801.600 (1,7 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la informacion proporcionada (los benchmarks se ejecutan a 2048 tokens; la model card del publicador menciona 32K en sus pruebas) |
| Tipos de cuantizacion | IQ1_M, IQ1_S, Q1_0, TQ1_0, IQ2_M, IQ2_S, IQ2_XS, IQ2_XXS, Q2_0, Q2_K, Q2_K_S, TQ2_0, IQ3_M, IQ3_S, IQ3_XS, IQ3_XXS, Q3_K_L, Q3_K_M, Q3_K_S, IQ4_NL, IQ4_XS, Q4_0, Q4_1, Q4_K_M, Q4_K_S, Q5_0, Q5_1, Q5_K_M, Q5_K_S, Q6_K, Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | lfm-open-license-v1.0 (etiquetada como "other") |
| Formato de pesos | GGUF (un fichero por cuantizacion) |

## Arquitectura y entrenamiento

La arquitectura del modelo base no se detalla en la informacion proporcionada; este repositorio unicamente distribuye conversiones a GGUF del modelo LiquidAI/LFM3-1.7B, por lo que las decisiones de arquitectura, datos de entrenamiento, tokens vistos y tecnicas de alineacion (RLHF/DPO) corresponden al modelo original y no se documentan aqui.

Lo que si documenta el autor del repositorio es el proceso de cuantizacion: las variantes IQ (IQ1, IQ2, IQ3, IQ4) y Q2_K_S se generaron usando una imatrix calculada sobre el conjunto de entrenamiento de WikiText-2, mientras que el resto de variantes Q y TQ se generaron en modo "plain" (sin imatrix). Los pesos BF16 se usaron como referencia para construir las cuantizaciones y para calcular las metricas de fidelidad.

## Capacidades

- Generacion de texto conversacional (pipeline text-generation, etiqueta "conversational").
- Inferencia local mediante llama.cpp, incluido el modo de descarga directa desde Hugging Face con `llama-cli -hf`.
- Compatibilidad con endpoints (etiqueta endpoints_compatible).
- Despliegue en CPU pura y con offload parcial a GPU via Vulkan.
- No se documentan en la informacion disponible capacidades de vision, audio, tool calling, agentes ni modo de razonamiento extendido para este repositorio.
- Cobertura multilingue: no disponible.

## Casos de uso

- Prototipado en portatiles sin GPU dedicada: con Q4_K_M (1,02 GiB) el modelo cabe holgadamente en 8 GiB de RAM y permite iterar sobre prompts conversacionales sin infraestructura adicional.
- Despliegue en equipos con GPU de 4 GiB: el autor valida el funcionamiento con una GTX 1650 mediante offload automatico Vulkan, dejando en CPU las capas que no caben en VRAM; util para demos locales y pruebas de integracion.
- Seleccion de cuantizacion basada en datos: las tablas de cross-entropy y KL permiten elegir, por ejemplo, IQ4_XS (0,93 GiB, KL 0,0736) frente a Q4_K_M (1,02 GiB, KL 0,0637) segun el equilibrio tamano/fidelidad requerido.
- Evaluacion comparativa de calidad de cuantizacion: investigadores pueden reproducir el protocolo de WikiText-2 (1.020 tokens puntuados sobre 4 fragmentos de 512 tokens) para contrastar metodos de cuantizacion.
- Generacion de texto en entornos con restricciones de almacenamiento: las variantes de 1 bit (Q1_0, 0,40 GiB) permiten incluir el modelo en imagenes de contenedor o dispositivos embebidos, asumiendo la perdida de calidad documentada (cross-entropy 10,49 frente a 2,69 de BF16).
- Benchmarking de rendimiento en hardware de gama baja: la tabla de tokens/s por formato sirve como referencia para estimar throughput en CPUs de 4 nucleos y GPUs de 4 GiB.

## Benchmarks y rendimiento

Benchmarks de velocidad del autor (Intel Core i5-9300H, 4 nucleos, 7,6 GiB RAM; GTX 1650 4 GiB VRAM con offload Vulkan; 4 hilos de CPU, contexto de 2048 tokens, 32 tokens de prompt y 16 generados):

| Formato | Tamano (GiB) | Prompt (tok/s) | Generacion (tok/s) | Generacion vs Q8_0 |
|---|---:|---:|---:|---:|
| IQ1_M | 0,48 | 438,48 | 89,36 | 1,62x |
| IQ1_S | 0,45 | 516,05 | 103,49 | 1,88x |
| Q1_0 | 0,40 | 638,56 | 108,54 | 1,97x |
| TQ1_0 | 0,50 | 231,34 | 46,50 | 0,84x |
| IQ2_M | 0,63 | 413,90 | 72,16 | 1,31x |
| IQ2_XXS | 0,53 | 465,87 | 82,99 | 1,50x |
| Q2_0 | 0,59 | 480,18 | 127,92 | 2,32x |
| Q2_K | 0,70 | 442,57 | 90,66 | 1,64x |
| IQ3_M | 0,81 | 423,77 | 60,28 | 1,09x |
| Q3_K_M | 0,85 | 410,17 | 69,39 | 1,26x |
| IQ4_XS | 0,93 | 452,57 | 61,77 | 1,12x |
| Q4_K_M | 1,02 | 405,34 | 83,40 | 1,51x |
| Q5_K_M | 1,17 | 307,84 | 72,68 | 1,32x |
| Q6_K | 1,33 | 328,10 | 66,81 | 1,21x |
| Q8_0 (referencia) | 1,72 | 337,03 | 55,15 | 1,00x |

Metricas de calidad (WikiText-2, 1.020 tokens puntuados, nats/token, menor es mejor):

| Formato | Cross-entropy | KL vs BF16 |
|---|---:|---:|
| BF16 (referencia) | 2,6872 | 0,0000 |
| IQ1_M | 4,9617 | 2,3399 |
| Q1_0 | 10,4902 | 7,9048 |
| IQ2_M | 3,0860 | 0,5231 |
| Q2_K | 3,5649 | 0,9293 |
| IQ3_M | 2,8264 | 0,1785 |
| Q3_K_M | 2,8295 | 0,2182 |
| IQ4_XS | 2,7388 | 0,0736 |
| Q4_K_M | 2,7181 | 0,0637 |
| Q5_K_M | 2,7063 | 0,0228 |
| Q6_K | 2,6945 | 0,0077 |
| Q8_0 | 2,6905 | 0,0015 |

El autor advierte de que el benchmark de velocidad del publicador (Liquid AI, Q4_0 a 32K de contexto con offload a GPU) no corresponde a mediciones de estos ficheros. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM: desde 0,40 GiB (Q1_0) hasta 1,72 GiB (Q8_0) de pesos; el espacio adicional depende del contexto y del backend.
- GPU validadas por el autor: NVIDIA GeForce GTX 1650 (4 GiB VRAM) con offload Vulkan automatico.
- CPU validada: Intel Core i5-9300H (4 nucleos, 8 hilos logicos) con 7,6 GiB de RAM.
- Cabe en cualquier GPU consumer moderna (4 GiB o mas) e incluso en CPU pura; la variante Q4_K_M (1,02 GiB) es el punto de partida recomendado por el autor.
- Despliegue: llama.cpp (probado con `llama-cli -hf`), con soporte de descarga directa desde Hugging Face; no se documentan otros backends en la informacion disponible.
- Throughput medido: 55,15 tok/s (Q8_0) hasta 127,92 tok/s (Q2_0) en generacion, y 231,34 a 638,56 tok/s en prompt, sobre el hardware indicado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| LFM3-1.7B-GGUF (este repo) | 1,7 B | no disponible | lfm-open-license-v1.0 | GGUF (31 variantes) | Cuantizaciones de 1 a 8 bits con metricas de calidad publicadas |
| LiquidAI/LFM3-1.7B (base) | 1,7 B | no disponible | lfm-open-license-v1.0 | safetensors/BF16 | Modelo original; referencia para las cuantizaciones |
| Otras cuantizaciones GGUF del mismo modelo | 1,7 B | no disponible | lfm-open-license-v1.0 | GGUF | No se dispone de datos comparativos en la informacion proporcionada |

No se dispone de datos de benchmarks de tareas para comparar con modelos alternativos de tamano similar; la comparativa se limita a parametros, licencia y formato.

## Limitaciones y advertencias

- Las cuantizaciones de 1 y 2 bits presentan degradacion severa: Q1_0 alcanza cross-entropy 10,49 y KL 7,90 frente a BF16, y TQ1_0/TQ2_0 muestran valores similares (12,48); no son aptas para uso en produccion.
- Incluso IQ1_M e IQ1_S tienen KL superior a 2,3, muy por encima de lo aceptable para tareas sensibles a la fidelidad.
- La licencia lfm-open-license-v1.0 esta etiquetada como "other"; es necesario revisar sus terminos antes de cualquier uso comercial.
- Las metricas de calidad se calculan sobre un unico conjunto (WikiText-2, 1.020 tokens) y pueden no reflejar el comportamiento en otros dominios o idiomas.
- El benchmark de velocidad corresponde a un hardware concreto (i5-9300H + GTX 1650) y no es extrapolable directamente a otros equipos.
- Los idiomas soportados no estan documentados; no se puede garantizar un rendimiento adecuado en castellano.
- No se documentan capacidades de tool calling, agentes ni modo de razonamiento; no deben asumirse.
- Riesgo de alucinacion y sesgos del modelo base: no disponible en la informacion proporcionada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Majipa/LFM3-1.7B-GGUF
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Model card del modelo base (seccion edge-inference): https://huggingface.co/LiquidAI/LFM3-1.7B#edge-inference
- CSV de benchmarks de velocidad: benchmarks.csv (en el repositorio)
- CSV de calidad: quality.csv (en el repositorio)
