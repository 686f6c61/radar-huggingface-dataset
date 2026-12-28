# incoai/GLM-5.3-DFlash2

## Resumen
GLM-5.3-DFlash2 es un modelo borrador (draft model) para decodificación especulativa, desarrollado por incoai (Inco AI) y publicado bajo licencia Apache 2.0. No es un modelo de lenguaje autocontenido: se ejecuta dentro de un servidor de decodificación especulativa (SGLang o vLLM) junto al modelo objetivo zai-org/GLM-5.3, para el que propone bloques de tokens que el modelo grande verifica.

La técnica es DFlash 2, un drafter de difusión por bloques (block diffusion) que predice un bloque completo de tokens en una sola pasada, conserva los mejores candidatos en cada posición y emplea un selector ligero para trazar una única trayectoria coherente. Dos convoluciones dinámicas de dos derivaciones (two-tap dynamic convolutions) en el backbone evitan la degradación de la calidad hacia el final del bloque. La decodificación es sin pérdidas: en modo greedy la salida coincide exactamente con el modelo objetivo y en muestreo se preserva su distribución.

Su relevancia es de eficiencia de inferencia: con bloques de especulación de 8 (7 tokens borrador por paso de verificación) reporta entre 2,16× y 3,39× de speedup frente a decodificación autorregresiva, por encima del MTP nativo de GLM-5.3. El repositorio ocupa 9,8 GB y sus pesos suman 2.459.424.256 parámetros según los metadatos del Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Drafter de difusión por bloques (block diffusion) con selector de trayectoria de candidatos y convoluciones dinámicas de dos derivaciones; etiqueta de librería qwen3 |
| Parametros totales | 2.459.424.256 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (se sirve como draft model sin cuantizar por defecto; existe un ejemplo de vLLM con el objetivo cuantizado a NVFP4 en incoai/GLM-5.3-NVFP4) |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento
DFlash 2 sustituye el borrador autorregresivo clásico por un modelo de difusión por bloques que predice simultáneamente un bloque entero de tokens en una única pasada. En cada posición del bloque mantiene los mejores candidatos y un selector ligero elige una trayectoria coherente entre ellos. El backbone incorpora convoluciones dinámicas de dos derivaciones para contrarrestar el deterioro de las predicciones al final del bloque, un problema típico de los borradores paralelos. La propuesta de bloque por defecto en la evaluación es de 8, con 7 tokens borrador por paso de verificación.

La decodificación es sin pérdidas respecto al modelo objetivo: con decodificación greedy la salida coincide exactamente con la de zai-org/GLM-5.3 y con muestreo se conserva la distribución del objetivo, de modo que el drafter no altera la calidad final. El entrenamiento se apoya en el modelo base zai-org/GLM-5.3 (también listado como drafter de origen), pero la model card no detalla número de tokens de entrenamiento, composición del dataset ni uso de RLHF o DPO para el drafter: no disponible.

## Capacidades
- Generación de tokens borrador para decodificación especulativa sobre zai-org/GLM-5.3: predice bloques completos en una pasada.
- Decodificación sin pérdidas: salida greedy idéntica al modelo objetivo y distribución preservada en muestreo.
- Aceleración de tareas de razonamiento y matemáticas (GSM8K, MATH-500), código (HumanEval, MBPP) y conversación (MT-Bench).
- Integración como draft model en SGLang (algoritmo DFLASH, backend de atención fa4) y en vLLM v0.28.0 o posterior.
- No soporta tool calling, agentes ni capacidades multimodales por sí mismo: es un componente de aceleración, no un modelo conversacional.
- Capacidades multilingües: no disponibles de forma explícita; heredadas indirectamente del modelo objetivo GLM-5.3.

## Casos de uso
- Servido de alto rendimiento de GLM-5.3 en producción: desplegar SGLang con `--speculative-algorithm DFLASH` y este drafter reduce la latencia por token entre 2,16× y 3,39× en concurrencia 1, útil para APIs interactivas.
- Atención al cliente y chat multi-turno: en MT-Bench, una tarea de diálogo, se obtiene 244,3 tok/s frente a 113,2 tok/s autorregresivos (2,16×), mejorando el tiempo percibido de respuesta.
- Razonamiento matemático por lotes: en MATH-500 con concurrencia 32 alcanza 3.559,8 tok/s frente a 1.251,8 tok/s autorregresivos (2,84×), adecuado para pipelines de evaluación o generación de datasets sintéticos.
- Generación de código en pipelines de CI/CD: en HumanEval con concurrencia 32 logra 3.589,1 tok/s (2,75×) permitiendo revisar o completar código a mayor escala sin cambiar la calidad del modelo objetivo.
- Sustitución del MTP nativo de GLM-5.3: en todas las tareas evaluadas DFlash 2 supera al MTP (por ejemplo, longitud de aceptación de 5,94 frente a 5,12 en GSM8K), por lo que es la opción preferente cuando el servidor lo soporta.
- Despliegue con objetivo cuantizado en vLLM: combinado con incoai/GLM-5.3-NVFP4, permite servir GLM-5.3 en formato NVFP4 manteniendo la aceleración especulativa.

## Benchmarks y rendimiento

Longitud de aceptación (tokens de salida por paso de verificación; mayor es mejor):

| Tarea | MTP | DFlash 2 |
| :--- | ---: | ---: |
| GSM8K | 5,12 | 5,94 |
| MATH-500 | 5,05 | 6,02 |
| HumanEval | 4,85 | 5,48 |
| MBPP | 4,34 | 4,95 |
| MT-Bench | 3,81 | 4,19 |

Throughput a concurrencia 1 (tok/s y speedup frente a autorregresivo):

| Tarea | Autoregresivo | MTP | DFlash 2 |
| :--- | ---: | ---: | ---: |
| GSM8K | 113,4 | 292,6 (2,58×) | 366,6 (3,23×) |
| MATH-500 | 113,1 | 297,4 (2,63×) | 383,3 (3,39×) |
| HumanEval | 113,7 | 292,9 (2,58×) | 363,7 (3,20×) |
| MBPP | 113,4 | 266,5 (2,35×) | 336,5 (2,97×) |
| MT-Bench | 113,2 | 206,8 (1,83×) | 244,3 (2,16×) |

Throughput a concurrencia 8:

| Tarea | Autoregresivo | MTP | DFlash 2 |
| :--- | ---: | ---: | ---: |
| GSM8K | 535,3 | 1.094,5 (2,04×) | 1.310,4 (2,45×) |
| MATH-500 | 549,6 | 1.145,6 (2,08×) | 1.409,7 (2,56×) |
| HumanEval | 554,4 | 1.133,8 (2,05×) | 1.360,6 (2,45×) |
| MBPP | 554,2 | 1.049,7 (1,89×) | 1.277,4 (2,31×) |
| MT-Bench | 544,5 | 807,0 (1,48×) | 895,5 (1,64×) |

Throughput a concurrencia 32:

| Tarea | Autoregresivo | MTP | DFlash 2 |
| :--- | ---: | ---: | ---: |
| GSM8K | 1.142,7 | 2.283,6 (2,00×) | 2.694,5 (2,36×) |
| MATH-500 | 1.251,8 | 2.943,2 (2,35×) | 3.559,8 (2,84×) |
| HumanEval | 1.303,1 | 3.016,9 (2,32×) | 3.589,1 (2,75×) |
| MBPP | 1.292,8 | 2.790,2 (2,16×) | 3.380,4 (2,61×) |
| MT-Bench | 1.262,7 | 2.119,5 (1,68×) | 2.345,0 (1,86×) |

Condiciones de evaluación: SGLang sobre cuatro NVIDIA GB300 (TP4), FlashAttention 4 para la atención del drafter, tamaño de bloque 8, parámetros recomendados de GLM-5.3 (temperatura 1,0, top-p 0,95, esfuerzo de razonamiento Max), máximo de 4096 tokens nuevos y 128 muestras a concurrencia 1 y 1.024 a concurrencia 8 y 32.

## Requisitos de hardware
- El drafter tiene 2.459.424.256 parámetros y el repositorio pesa 9,8 GB; no se publican cifras de VRAM específicas para su inferencia.
- Debe ejecutarse junto al modelo objetivo zai-org/GLM-5.3, cuyo peso domina los requisitos de memoria; los pesos completos de GLM-5.3 no están detallados en la información disponible.
- La configuración evaluada usa cuatro NVIDIA GB300 con paralelismo de tensor TP4; también existe un ejemplo de vLLM con el objetivo cuantizado a NVFP4 (incoai/GLM-5.3-NVFP4) para reducir memoria.
- Uso en GPU de consumo: no disponible; no se documenta ninguna configuración de una sola GPU.
- Opciones de despliegue: SGLang 1.0.1 o posterior (algoritmo DFLASH, backend de atención `fa4`) y vLLM v0.28.0 o posterior. llama.cpp y Ollama no aparecen soportados en la model card.
- Latencia y throughput estimados: 366,6 tok/s a concurrencia 1 en GSM8K (3,23×) y 3.589,1 tok/s en HumanEval a concurrencia 32 (2,75×) en la configuración GB300 descrita.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Rendimiento relativo | Licencia | Disponibilidad |
|---|---|---:|---|---|---|---|
| incoai/GLM-5.3-DFlash2 | Drafter de difusión por bloques | 2.459.424.256 | no disponible | Speedup 2,16×–3,39× vs. autorregresivo; longitud de aceptación 3,81–6,02 | Apache 2.0 | Hugging Face, SGLang, vLLM |
| MTP nativo de zai-org/GLM-5.3 | Drafter incluido en el objetivo | no disponible | no disponible | Speedup 1,48×–2,63×; longitud de aceptación 3,81–5,12 | La del modelo objetivo | Incluido en GLM-5.3 |
| DFlash 1 (Chen et al., ICML 2026) | Drafter de difusión por bloques | no disponible | no disponible | no disponible en esta ficha | no disponible | Paper ICML 2026 |

## Limitaciones y advertencias
- No es un modelo independiente: solo funciona como draft model dentro de SGLang o vLLM junto a zai-org/GLM-5.3. La model card marca `inference: false`.
- Solo es compatible con el objetivo GLM-5.3; usarlo con otros modelos no está documentado.
- Los speedups reportados corresponden a una configuración concreta (cuatro GB300, bloque 8, fa4); en otros hardwares o configuraciones las ganancias pueden ser menores.
- El tráfico elevado de concurrencia reduce el speedup: en MT-Bench pasa de 2,16× a concurrencia 1 a 1,86× a concurrencia 32.
- No se documentan sesgos, riesgos de alucinación ni idiomas soportados para el drafter; en la práctica hereda los del objetivo GLM-5.3.
- Licencia Apache 2.0, permisiva para uso comercial, pero el uso en producción debe cumplir también la licencia de zai-org/GLM-5.3.
- Flujo de decodificación sin pérdidas verificado por el autor para greedy y muestreo; no se publican evaluaciones independientes de terceros.

## Enlaces
- Hugging Face: https://huggingface.co/incoai/GLM-5.3-DFlash2
- Modelo base: https://huggingface.co/zai-org/GLM-5.3
- Ejemplo con objetivo NVFP4 para vLLM: https://huggingface.co/incoai/GLM-5.3-NVFP4
- Blog de DFlash 2: https://inco.ai/blog/dflash2/
- Repositorio GitHub de DFlash: https://github.com/z-lab/dflash
- Repositorio SGLang: https://github.com/sgl-project/sglang
- Paper DFlash (ICML 2026): Chen, Liang y Liu, "DFlash: Block Diffusion for Flash Speculative Decoding" (citado en la model card; no se proporciona URL directa)
