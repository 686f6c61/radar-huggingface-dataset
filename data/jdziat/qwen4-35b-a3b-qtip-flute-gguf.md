# jdziat/Qwen4-35B-A3B-QTIP-FLUTE-GGUF

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje de arquitectura Mixture-of-Experts (MoE) desarrollado por Qwen (Alibaba), con 256 expertos y un total de 55.518.065.792 parámetros según los metadatos del Hub. Esta publicación de `jdziat` no es el modelo original, sino una colección de builds GGUF post-entrenadas y multi-precisión (Q8_0, Q6_K, Q4_K, AllPQ4_2, AllPQ4_1, FLUTE 4-bit y QTIP 2-bit) en las que se preservan los 256 expertos sin poda en todas las variantes.

El interés de estas builds radica en que comprimen el modelo hasta permitir el despliegue de un MoE de 256 expertos en GPUs de 16 GB y 24 GB mediante el offload automático de la tabla de embeddings n-grama PLE a memoria RAM del sistema, y en que incluyen cabezas de decodificación especulativa emparejadas (DFlash2, EAGLE-4 y MTP). El autor reporta velocidades de prefill y decodificación significativamente superiores a la decodificación autorregresiva en configuraciones de nodo único como AMD Strix Halo.

La relevancia actual reside en la combinación de cuantizaciones agresivas sin poda de expertos con decodificación especulativa, lo que permite ejecutar un modelo MoE grande en hardware de consumo o de nodo único con pérdidas de calidad acotadas frente a las versiones de 8 bits.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) con 256 expertos; el modelo base es un transformer (no se detalla más en la información disponible) |
| Parámetros totales | 55.518.065.792 (metadatos del Hub); el identificador comercial indica 35B-A3B |
| Parámetros activos | 3B (según la denominación A3B del modelo base) |
| Longitud de contexto | Hasta 96K en una configuración de benchmark (`-np 8`); no se indica como valor oficial de la arquitectura |
| Tipos de cuantización | Q8_0, Q6_K, Q4_K, Q4_K_M, PQ4_1, PQ4_2, AllPQ4_1, AllPQ4_2, FLUTE 4-bit, QTIP 2-bit |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo base es `Qwen/Qwen4-35B-A3B`, un MoE con 256 expertos, del que esta publicación ofrece variantes post-entrenadas y cuantizadas. El dato exacto de parámetros activos corresponde a la denominación A3B (3B activos) y los parámetros totales registrados en el Hub son 55.518.065.792. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de técnicas como RLHF o DPO en la información proporcionada. Varias de las builds llevan el sufijo RLVR, lo que indica post-entrenamiento con aprendizaje por refuerzo con recompensa verificable, aunque no se detallan hiperparámetros.

La innovación principal de estas builds es la preservación íntegra de los 256 expertos en todos los niveles de precisión, incluido el nivel de 2 bits, en lugar de podar expertos poco frecuentes. Además, se incluyen tres mecanismos de decodificación especulativa emparejados: un drafter de difusión por bloques DFlash2 (`B=16`), una cabeza de borrador de bajo rango EAGLE-4 (`SLRH`) y una cabeza MTP de 1,18 GiB. El offload automático de la tabla PLE a RAM del sistema reduce la VRAM ocupada en GPU en 11,6 GiB.

## Capacidades

- Generación de texto conversacional y razonamiento multietapa, con niveles de esfuerzo configurables (`effort=low`, `xhigh_40k`).
- Generación de código en Python y otros lenguajes: los benchmarks del autor incluyen HumanEval, HumanEval+ y LiveCodeBench v6.
- Edición de código, con tasas reportadas de hasta 596,7 tok/s en cargas de edición.
- Razonamiento matemático: resultados de MATH-500 y evaluación por niveles L1-L5.
- Resolución de problemas algorítmicos competitivos: LiveCodeBench v6 con desgloses por dificultad y por plataforma (LeetCode, AtCoder).
- Generación estructurada de JSON: el autor reporta 170,2-182,3 tok/s en tareas de JSON.
- Decodificación especulativa nativa mediante cabezas DFlash2, EAGLE-4 y MTP emparejadas, que aceleran la generación entre 1,6x y 6x sobre la decodificación autorregresiva.
- Capacidad de operar en modo 2-bit con offload de PLE en RAM para GPUs de 16 GB.
- No se mencionan capacidades de visión, audio ni tool calling en la información disponible.

## Casos de uso

- Generación de código en producción sobre GPU de 24 GB: la build `256E-AllPQ4_2-RLVR` ocupa 19,6 GiB de pesos en GPU y alcanza un 88,4% en HumanEval+ y un 68,38% avg@3 en LiveCodeBench v6, lo que la hace adecuada para asistencia de código integrada en pipelines de CI/CD en hardware de una sola GPU.
- Despliegue en estación de trabajo con GPU de 16 GB: la build `256E-QTIP2-SE4-RLVR` ocupa 11,0 GiB de VRAM en GPU y mantiene un 91,0% en MATH-500 y un 46,0% en LiveCodeBench v6 a effort=low, suficiente para tareas de razonamiento y código en un equipo de consumo.
- Servidor de inferencia en nodo único AMD Strix Halo: con 128 GB de memoria compartida, `256E-AllPQ4_1-RLVR` más DFlash2-B16 y EAGLE-4 alcanza 3.438,5 tok/s de prefill exacto y 520,6 tok/s en edición de código, adecuado para un servicio de asistencia a desarrolladores sin GPUs discretas.
- Edición de código a gran escala: las tasas de 520,6-596,7 tok/s en cargas de edición permiten refactorización o parcheo de repositorios completos en tiempos de respuesta interactivos.
- Razonamiento matemático y problemas algorítmicos: la build AllPQ4_2 obtiene un 100% en MATH-500 (100/100, todos los niveles 20/20) y un 82,86% pass@3 en LiveCodeBench v6, útil para evaluación automatizada de soluciones o generación de explicaciones paso a paso.
- Generación de JSON estructurado a 170-182 tok/s: apto para APIs que requieren salidas estructuradas en pipelines de extracción de datos o automatización de formularios.
- Inferencia multilingüe en inglés y chino: el modelo soporta ambos idiomas, lo que permite atender consultas técnicas o conversacionales en esos mercados.
- Experimentación con decodificación especulativa: el paquete de cabezas DFlash2, EAGLE-4 y MTP emparejadas permite a investigadores comparar estrategias de drafting (difusión por bloques frente a borrador de bajo rango frente a MTP lineal) en un modelo MoE real.

## Benchmarks y rendimiento

| Benchmark | AllPQ4_2-RLVR | FLUTE4-RLVR | Q6_K-RLVR | Q8_0 | Stock UD-Q4_K_XL | Base BF16 |
|---|---|---|---|---|---|---|
| WikiText-2 PPL | 6,71 | 6,66 | no disponible | 6,69 | no disponible | no disponible |
| MATH-500 | 100,0% | no disponible | no disponible | no disponible | no disponible | no disponible |
| HumanEval+ | 88,4% | 89,6% | no disponible | no disponible | 88,4% | no disponible |
| LiveCodeBench v6 avg@3 | 68,38% | 54,0% (low) | no disponible | no disponible | 52,0% (low) | 70,86% |
| LiveCodeBench Hard | no disponible | no disponible | 39,1% | no disponible | 34,8% | no disponible |

Otros resultados reportados por el autor:

| Métrica | Valor |
|---|---|
| QTIP2-SE4-RLVR MATH-500 | 91,0% |
| QTIP2-SE4-RLVR LiveCodeBench v6 (low) | 46,0% |
| FLUTE4-RLVR HumanEval | 96,3% (pico 98,2%) |
| FLUTE4-RLVR LiveCodeBench Easy | 100,0% |
| AllPQ4_2 LiveCodeBench v6 por nivel | Easy 94,6% / Med 78,9% / Hard 47,5% |
| AllPQ4_2 LiveCodeBench por plataforma | LeetCode 74,1% / AtCoder 65,2% |
| AllPQ4_2 pass@3 LiveCodeBench | 82,86% |
| AllPQ4_2 LiveCodeBench como % de Base BF16 | 96,5% |
| AllPQ4_2 pp2048 en H100 NVL | 2.710 tok/s |
| AllPQ4_2 tg128 en H100 NVL | 163,2 tok/s |
| AllPQ4_2 en Strix Halo | 80-103 tok/s (1,6x-2,1x sobre 49,9 tok/s AR) |
| AllPQ4_1-RLVR pp2048 en Strix Halo | 3.438,5 tok/s (pico 3.437) |
| AllPQ4_1-RLVR tg128 puro AR | 100,2 tok/s |
| AllPQ4_1-RLVR cálculos greenfield | 146,2 tok/s (pico 300,8) |
| AllPQ4_1-RLVR edición de código | 520,6 tok/s (JuDi 524,5; bruto 596,7) |
| AllPQ4_1-RLVR JSON | 170,2-182,3 tok/s |
| AllPQ4_1-RLVR matemáticas | 135,6-163,0 tok/s |

## Requisitos de hardware

- VRAM de pesos en GPU: 11,0 GiB con QTIP 2-bit (build `256E-QTIP2-SE4-RLVR`), 16,0 GiB con AllPQ4_1, 19,6 GiB con AllPQ4_2, 21,0 GiB con FLUTE 4-bit. La build AllPQ4_2 ocupa 23,16 GiB de VRAM total incluso con contexto de 96K y `-np 8`.
- Cabezas de drafting: DFlash2-B16 de 315 MiB (Q4_K_M) o 428 MiB (Q8_0); EAGLE-4 de 21 MiB; MTP de 1,18 GiB.
- RAM del sistema: es necesario liberar al menos 12 GiB de RAM para el offload automático de la tabla PLE (11,6 GiB). El archivo en disco es 11,6 GiB mayor que la VRAM ocupada por los pesos.
- GPU compatibles: el autor reporta pruebas en H100 NVL y en AMD Strix Halo (128 GB). Las builds de 2 bits caben en GPUs de 16 GB y las de 4 bits en GPUs de 24 GB mediante el offload de PLE.
- Opciones de despliegue: es obligatorio usar la última versión de Newt (https://github.com/jdziat/newt). El `llama.cpp` upstream no soporta FLUTE 4-bit, QTIP 2-bit, AllPQ4_2, AllPQ4_1, offload automático de PLE, drafting DFlash2 ni los kernels de la cabeza EAGLE-4.
- Rendimiento máximo reportado: 3.438,5 tok/s de prefill exacto en Strix Halo con AllPQ4_1 más DFlash2 y EAGLE-4; 2.710 tok/s de prefill y 163,2 tok/s de decodificación en H100 NVL con AllPQ4_2.
- El tamaño del repositorio es de 396,8 GB, ya que aloja todas las variantes de precisión.

## Comparativa con modelos similares

| Modelo | Parámetros totales | Activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-QTIP-FLUTE-GGUF (jdziat) | 55.518.065.792 (metadatos Hub; 35B-A3B en nomenclatura) | 3B | hasta 96K en benchmark | Apache 2.0 | GGUF | 256 expertos sin podar; builds de 2 a 8 bits; requiere Newt |
| Qwen/Qwen4-35B-A3B (base BF16) | no disponible en la información | no disponible | no disponible | no disponible | safetensors (presumible) | Base BF16 de 69 GB; 70,86% LiveCodeBench v6 |
| ISTA-DASLab Q4_K_S | mismo modelo base | mismo | no disponible | Apache 2.0 (presumible) | GGUF | WikiText-2 PPL 0,48 peor que AllPQ4_2; HumanEval+ inferior |
| Stock UD-Q4_K_XL | mismo modelo base | mismo | no disponible | Apache 2.0 (presumible) | GGUF | LiveCodeBench 52,0% a effort=low frente a 54,0% de FLUTE4 |

No se dispone de datos de modelos de otros fabricantes en la información proporcionada para una comparativa cruzada.

## Limitaciones y advertencias

- El modelo solo declara soporte para inglés y chino; no se ha verificado el comportamiento en otros idiomas.
- El identificador comercial dice 35B-A3B, pero los metadatos del Hub registran 55.518.065.792 parámetros totales; conviene verificar cuál es el total real del modelo base antes de planificar el hardware.
- Es obligatorio usar Newt; las builds no funcionan en `llama.cpp` estándar ni en herramientas de uso común como Ollama, vLLM o TGI con los kernels especiales.
- El offload de PLE requiere al menos 12 GiB de RAM libre en el sistema, además de los 11-21 GiB de pesos en GPU.
- El repositorio ocupa 396,8 GB; descargar todas las variantes puede ser problemático en discos pequeños.
- Riesgo de alucinación: no se han publicado tasas de alucinación ni evaluaciones de fiabilidad para estas builds.
- En las builds de 2 bits, el rendimiento cae hasta un 91,0% en MATH-500 y un 46,0% en LiveCodeBench v6, frente al 100% y 68,38% de la build de 4,5 bits, lo que limita su uso en tareas de razonamiento exigente.
- La licencia Apache 2.0 aplica a las builds según los metadatos, pero no se especifica en la información si el modelo base tiene restricciones adicionales de uso comercial.
- Las cifras de rendimiento provienen del autor de la publicación y no de una evaluación independiente.
- Algunos resultados mezclan configuraciones de esfuerzo (`effort=low`, `xhigh_40k`) y contextos distintos (hasta 96K), por lo que no son directamente comparables entre sí.
- La model card no documenta los datos de entrenamiento del fine-tuning ni de RLVR, lo que impide auditar su composición.

## Enlaces

- Hugging Face: https://huggingface.co/jdziat/Qwen4-35B-A3B-QTIP-FLUTE-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Runtime Newt (repositorio): https://github.com/jdziat/newt
- Runtime Newt (releases): https://github.com/jdziat/newt/releases
