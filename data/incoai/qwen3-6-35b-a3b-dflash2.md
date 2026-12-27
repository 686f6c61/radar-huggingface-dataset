# incoai/Qwen3.6-35B-A3B-DFlash2

## Resumen

Qwen3.6-35B-A3B-DFlash2 es un modelo borrador (*draft model*) de decodificación especulativa desarrollado por Inco AI para acelerar la inferencia de Qwen/Qwen3.6-35B-A3B. No es un modelo de lenguaje autónomo: se ejecuta dentro de un servidor de decodificación especulativa (SGLang o vLLM) y propone bloques de tokens que el modelo objetivo verifica, manteniendo la salida idéntica a la del modelo base.

La innovación principal es su enfoque de *block diffusion*: en lugar de predecir tokens uno a uno, predice un bloque completo en una sola pasada y conserva los mejores candidatos en cada posición; un selector ligero traza después una ruta coherente a través de ellos. Además, incorpora convoluciones dinámicas de dos tomas en el *backbone* para evitar la degradación de la calidad del borrador hacia el final del bloque.

Con 526 millones de parámetros (frente a los 35B totales del modelo objetivo) y un tamaño de repositorio de 1,1 GB, ofrece aceleraciones de hasta 2,09× en concurrencia 1 y 1,89× en concurrencia 32 sobre decodificación autorregresiva, superando también al mecanismo MTP integrado de Qwen3.6. Su licencia Apache 2.0 y sus más de 60.000 descargas lo convierten en una pieza práctica para desplegar el modelo objetivo con menor latencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Borrador de block diffusion con selector de rutas candidatas y convoluciones dinamicas de dos tomas |
| Parametros totales | 526.251.520 (metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Modelo base | Qwen/Qwen3.6-35B-A3B |
| Tamano del repositorio | 1,1 GB |
| Libreria | transformers |
| Motores compatibles | SGLang, vLLM |

## Arquitectura y entrenamiento

DFlash 2 es un borrador de difusión por bloques para decodificación especulativa. Su arquitectura predice en una sola pasada un bloque completo de tokens y mantiene los candidatos más probables en cada posición del bloque; a continuación, un selector ligero elige una trayectoria coherente entre esos candidatos. Como refuerzo estructural, el *backbone* utiliza convoluciones dinámicas de dos tomas que evitan que la calidad de la predicción decaiga hacia el final del bloque, un problema habitual en borradores que predicen varios tokens en paralelo.

La decodificación es sin pérdida (*lossless*): la salida con decodificación voraz coincide exactamente con la del modelo objetivo y el muestreo preserva su distribución. El modelo está diseñado para proponer bloques de 8 tokens (7 tokens de borrador por paso de verificación), lo que se traduce en longitudes de aceptación medias de 4,41 a 5,34 tokens según la tarea. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO; al ser un borrador, su entrenamiento se orienta a la predicción de tokens del modelo objetivo y no a la alineación conversacional.

## Capacidades

- Generación de borradores de tokens en paralelo por bloque (block diffusion) para el modelo objetivo Qwen/Qwen3.6-35B-A3B.
- Preservación exacta de la distribución del modelo objetivo: decodificación voraz idéntica y muestreo equivalente.
- Aceleración de inferencia mediante verificación especulativa en 7 tokens por paso.
- Integración nativa con SGLang (algoritmo `DFLASH`) y vLLM (método `dflash`, requiere una rama concreta).
- Compatible con decodificación con razonamiento activado (*thinking*) del modelo objetivo, según la configuración de evaluación del autor.
- Soporte de concurrencia elevada: los benchmarks cubren concurrencia 1, 8 y 32.
- No es un modelo autónomo: no genera respuestas por sí mismo, no soporta tool calling, agentes, visión ni audio de forma directa.

## Casos de uso

- Servicio de chat de baja latencia: desplegar Qwen3.6-35B-A3B con DFlash 2 como borrador reduce el tiempo por respuesta hasta 2,09× en peticiones individuales, útil en interfaces conversacionales donde la latencia percibida es crítica.
- Generación de código asistida: en tareas HumanEval y MBPP el borrador logra longitudes de aceptación de 4,90 y 4,76 y aceleraciones de 1,90× y 1,83× (concurrencia 1), lo que acelera autocompletado y generación de código en IDE.
- Razonamiento matemático en producción: con GSM8K y MATH-500 el modelo alcanza 5,21 y 5,34 tokens aceptados por paso, ideal para pipelines que resuelven problemas paso a paso con cadenas de razonamiento largas.
- Inferencia de alto rendimiento en GPU de centro de datos: en concurrencia 32 sobre MATH-500 se alcanzan 6.483 tokens/s frente a 3.432 autorregresivos, adecuado para plataformas de inferencia que atienden muchas peticiones simultáneas con una sola GPU (el autor usó una NVIDIA GB300).
- Reducción de coste por token en servidores existentes: al ser un borrador de 526M parámetros y 1,1 GB, se acopla al modelo de 35B sin aumentar sustancialmente la huella de memoria y aporta ganancias de throughput de 1,46× a 1,89× según tarea y concurrencia.
- Sustitución del MTP integrado: en todos los escenarios medidos DFlash 2 supera al MTP nativo de Qwen3.6 (por ejemplo, 5,21 frente a 4,92 de longitud de aceptación en GSM8K), por lo que es un reemplazo directo en despliegues que ya usan especulación.
- Evaluación comparativa de motores: permite medir el efecto de SGLang frente a vLLM usando la misma configuración de especulación en pruebas de rendimiento.

## Benchmarks y rendimiento

Las mediciones del autor se realizaron con SGLang sobre una NVIDIA GB300, con FlashInfer para la atención del modelo objetivo y FlashAttention 4 para la del borrador, bloque de especulación de 8 (7 tokens de borrador), temperatura 1,0, top-p 0,95, top-k 20, máximo de 4096 tokens nuevos, razonamiento activado y 32 peticiones por dataset y concurrencia con semilla 42.

### Longitud de aceptación (concurrencia 1)

| Tarea | MTP | DFlash 2 |
|---|---:|---:|
| GSM8K | 4,92 | 5,21 |
| MATH-500 | 5,02 | 5,34 |
| HumanEval | 4,44 | 4,90 |
| MBPP | 4,36 | 4,76 |
| MT-Bench | 4,26 | 4,41 |

### Throughput a concurrencia 1 (tokens/s y aceleración frente a autorregresivo)

| Tarea | Autorregresivo | MTP | DFlash 2 |
|---|---:|---:|---:|
| GSM8K | 358,6 | 505,1 (1,41×) | 670,0 (1,87×) |
| MATH-500 | 358,8 | 542,1 (1,51×) | 749,4 (2,09×) |
| HumanEval | 358,7 | 480,1 (1,34×) | 680,3 (1,90×) |
| MBPP | 361,0 | 474,2 (1,31×) | 660,1 (1,83×) |
| MT-Bench | 360,5 | 425,4 (1,18×) | 550,0 (1,53×) |

### Throughput a concurrencia 8

| Tarea | Autorregresivo | MTP | DFlash 2 |
|---|---:|---:|---:|
| GSM8K | 1.524,0 | 1.850,0 (1,21×) | 2.323,7 (1,52×) |
| MATH-500 | 1.600,0 | 2.391,2 (1,49×) | 3.018,2 (1,89×) |
| HumanEval | 1.595,9 | 2.126,1 (1,33×) | 2.814,4 (1,76×) |
| MBPP | 1.503,4 | 2.024,6 (1,35×) | 2.532,5 (1,68×) |
| MT-Bench | 1.460,6 | 1.727,4 (1,18×) | 2.146,2 (1,47×) |

### Throughput a concurrencia 32

| Tarea | Autorregresivo | MTP | DFlash 2 |
|---|---:|---:|---:|
| GSM8K | 2.499,4 | 2.957,5 (1,18×) | 3.971,2 (1,59×) |
| MATH-500 | 3.432,0 | 5.201,4 (1,52×) | 6.483,1 (1,89×) |
| HumanEval | 3.060,7 | 4.361,9 (1,43×) | 5.621,9 (1,84×) |
| MBPP | 2.777,0 | 3.700,0 (1,33×) | 5.025,9 (1,81×) |
| MT-Bench | 2.535,3 | 3.082,5 (1,22×) | 3.705,5 (1,46×) |

## Requisitos de hardware

- El borrador pesa 1,1 GB en safetensors (526M parámetros), por lo que la memoria adicional en VRAM es marginal frente a los aproximadamente 35B del modelo objetivo.
- Las mediciones publicadas se hicieron sobre una NVIDIA GB300. No se han publicado cifras para A100, H100, RTX 4090 u otras GPU.
- No cabe como modelo independiente: si se ejecuta solo no produce respuestas, pero sí cabe cómodamente en cualquier GPU consumer junto al modelo objetivo cuantizado.
- Despliegue soportado en SGLang (versión 1.0.1, algoritmo `DFLASH`) y vLLM (requiere la rama del PR 52816, método `dflash`). Otros motores se detallan en el blog del autor.
- Configuración de atención usada por el autor: FlashInfer para el modelo objetivo y FlashAttention 4 para el borrador (GPU de generación Blackwell).
- Throughput estimado: de 550 tokens/s (MT-Bench, concurrencia 1) a 6.483 tokens/s (MATH-500, concurrencia 32) en GB300, con aceleraciones de 1,46× a 1,89× sobre autorregresivo.
- Latencia: no se publican valores de TTFT ni latencia por petición; la longitud de aceptación media (4,41–5,34 tokens por paso de verificación) es el principal indicador indirecto.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Throughput publicado (concurrencia 1, MATH-500) | Licencia | Disponibilidad |
|---|---|---|---:|---:|---|---|
| Qwen3.6-35B-A3B-DFlash2 | Borrador de especulacion (block diffusion) | 526M | no disponible | 749,4 tok/s (2,09×) | Apache 2.0 | Hugging Face |
| Qwen3.6-35B-A3B (MTP integrado) | Especulacion nativa (multi-token prediction) | no disponible | no disponible | 542,1 tok/s (1,51×) | no disponible en la informacion | Integrado en el modelo base |
| Qwen3.6-35B-A3B sin especulacion | Decodificacion autorregresiva pura | 35B totales / A3B activos | no disponible | 358,8 tok/s (1,00×) | no disponible en la informacion | Hugging Face |
| DFlash (version original) | Borrador de especulacion (block diffusion) | no disponible | no disponible | no disponible | no disponible en la informacion | Articulo ICML 2026 y repositorio z-lab/dflash |

## Limitaciones y advertencias

- No es un modelo autónomo: requiere el modelo objetivo Qwen3.6-35B-A3B y un motor con soporte de especulación. En la model card figura `inference: false`.
- Riesgo de alucinación heredado del modelo objetivo; el borrador no lo incrementa porque la verificación es sin pérdida, pero tampoco lo corrige.
- El soporte en vLLM depende de una rama concreta del repositorio (PR 52816), lo que implica riesgo de incompatibilidad con versiones estables futuras.
- Requiere configuraciones de atención específicas (FlashInfer y FlashAttention 4) en el entorno medido; el rendimiento puede variar en GPU sin soporte de FlashAttention 4 (Blackwell).
- No se dispone de datos sobre idiomas soportados, sesgos, contexto máximo ni cuantizaciones disponibles; la ficha del borrador no los documenta.
- Licencia Apache 2.0: permite uso comercial, pero las condiciones del modelo objetivo dependen de la licencia de Qwen/Qwen3.6-35B-A3B, no del borrador.
- En producción conviene fijar el bloque de especulación (7 tokens de borrador, bloque de 8) porque los resultados dependen de esa configuración; valores distintos pueden reducir la tasa de aceptación.
- La medición se hace con razonamiento activado y límite de 4096 tokens nuevos; tareas de salida muy corta o muy larga pueden alterar las aceleraciones.
- El rendimiento publicado corresponde a una sola GPU GB300; extrapolar a otras arquitecturas sin medir es arriesgado.

## Enlaces

- Pagina del modelo en Hugging Face: https://huggingface.co/incoai/Qwen3.6-35B-A3B-DFlash2
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Blog del autor: https://inco.ai/blog/dflash2/
- Repositorio GitHub: https://github.com/z-lab/dflash
- SGLang: https://github.com/sgl-project/sglang
- vLLM: https://github.com/vllm-project/vllm (PR 52816: https://github.com/vllm-project/vllm/pull/52816)
- Paper original DFlash (ICML 2026, Chen, Liang, Liu): no se proporciona URL directa en la informacion disponible.
