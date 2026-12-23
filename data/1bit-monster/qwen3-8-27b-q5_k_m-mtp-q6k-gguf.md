# 1bit-MONSTER/Qwen3.8-27B-Q5_K_M-MTP-Q6K-GGUF

## Resumen

Este repositorio contiene una cuantización GGUF del modelo Qwen3.8-27B, un transformer de 27.000 millones de parámetros desarrollado por Qwen (Alibaba), publicada por el usuario 1bit-MONSTER. La variante concreta aplica cuantización Q5_K_M al cuerpo completo del modelo y mantiene el bloque de predicción multi-token (MTP, `blk.64`, quince tensores de los cuales ocho son cuantizables) en Q6_K. El objetivo es ofrecer la opción de mayor calidad dentro de la escalera de cuantizaciones k-quant del autor, con un tamaño en disco de 18,23 GiB.

La relevancia de esta ficha radica en que documenta un caso de cuantización orientada a decodificación especulativa: el bloque MTP actúa como drafter en `llama-server` y eleva el rendimiento de decodificación de 11,04 tok/s a 15,92 tok/s en un Strix Halo (Radeon 8060S, gfx1151), con una tasa de aceptación de borradores del 54,55 %. El autor valida la calidad mediante divergencia KL frente a la referencia BF16, obteniendo un 95,848 % de coincidencia en el token top-1 sobre 80 chunks de `wiki.test.raw`.

El modelo base es de tipo conversacional, con etiquetas think según la model card, licencia Apache 2.0 y etiquetado de idioma únicamente en inglés. El repositorio ocupa 19,6 GB y acumula 530 descargas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.8), con bloque MTP (`blk.64`) para decodificación especulativa |
| Parametros totales | 27B (según el nombre del modelo base Qwen/Qwen3.8-27B; recuento sin verificar) |
| Parametros activos | No aplica (no es MoE según la información disponible) |
| Longitud de contexto | No disponible (el autor usa `-c 4096` en las pruebas de decodificación) |
| Tipos de cuantizacion | Q5_K_M (cuerpo) + Q6_K (bloque MTP); el autor referencia también Q4_K_M + MTP Q6_K |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-27B es un transformer de 27.000 millones de parámetros. Esta publicación no incluye detalles sobre el entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF o DPO), por lo que esos datos no están disponibles en la información proporcionada.

La innovación destacable de esta cuantización es la preservación del bloque de predicción multi-token (`blk.64`) en Q6_K mientras el resto del modelo se cuantiza a Q5_K_M. Este bloque funciona como drafter en decodificación especulativa: con `--spec-type draft-mtp --spec-draft-n-max 3`, el servidor propone hasta tres tokens por paso y los valida contra el modelo principal, logrando una tasa de aceptación del 54,55 % (390 de 715 borradores) y un incremento de throughput de 11,04 a 15,92 tok/s. El autor advierte de un punto ciego conocido: `llama-perplexity` no carga el bloque MTP (registra quince veces `unused tensor blk.64.*`), por lo que la métrica de KLD no evalúa el efecto de ese bloque.

## Capacidades

- Generación de texto conversacional en inglés.
- Razonamiento y modo de pensamiento mediante etiquetas think (según la model card del modelo base).
- Decodificación especulativa integrada mediante el bloque MTP incluido en el propio archivo GGUF.
- Compatibilidad con endpoints (`endpoints_compatible`) para despliegue como servicio de generación de texto.
- Capacidades multilingües: limitadas al inglés según la etiqueta de idioma del repositorio.
- Soporte de tool calling, function calling, visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Despliegue local en hardware Strix Halo: el archivo está optimizado y medido para la iGPU Radeon 8060S (gfx1151) con el motor 1bit y la ruta GGUF de llama.cpp, alcanzando 15,92 tok/s en decodificación con el drafter activo.
- Servicio de chat conversacional en inglés: el modelo está etiquetado como conversacional y es compatible con endpoints, por lo que puede exponerse mediante `llama-server` con una ventana de 4096 tokens configurada en las pruebas del autor.
- Aceleración de inferencia sin hardware adicional: al incluir el bloque MTP en el mismo GGUF, se obtiene decodificación especulativa sin necesidad de un modelo borrador separado, lo que simplifica el despliegue en equipos con memoria limitada.
- Evaluación de calidad de cuantizaciones: el repositorio documenta el procedimiento completo con `llama-perplexity` en modo KL-divergence frente a la referencia BF16, útil como plantilla reproducible para validar otras cuantizaciones del mismo modelo.
- Prototipado y experimentación en local: el tamaño de 18,23 GiB permite cargar el modelo en equipos con 24 GB de memoria unificada o VRAM, adecuado para desarrollo y pruebas antes de pasar a producción.
- Selección entre variantes de cuantización: el autor publica una escalera de k-quants (Q4_K_M y Q5_K_M) con métricas comparables, lo que permite elegir el equilibrio calidad/velocidad según el caso (Q5_K_M cuando prima la calidad; Q4_K_M cuando prima la velocidad).

## Benchmarks y rendimiento

Métricas de calidad medidas con `llama-perplexity` en modo KL-divergence frente a la referencia BF16 del mismo modelo:

| Metrica | Ladder de 16 chunks | Run de asentamiento de 80 chunks |
|---|---|---|
| Mean KLD | 0,007944 ± 0,000439 | 0,009380 ± 0,000222 |
| Same top-1 token | 95,833 ± 0,313 % | 95,848 ± 0,140 % |
| PPL(Q) / PPL(base) | 1,000911 ± 0,002358 | 1,007325 ± 0,001239 |
| Mean PPL(Q) | 7,464497 ± 0,293428 | 6,750670 ± 0,116225 |
| Mean PPL(base) | 7,457703 ± 0,293709 | 6,701580 ± 0,115092 |
| Cor(ln PPL(Q), ln PPL(base)) | 99,82 % | 99,74 % |
| RMS Δp | 2,278 ± 0,111 % | 2,725 ± 0,063 % |

Instrumento de calidad: `llama-perplexity` 0.8.0-dev (build 2, commit `8a263c4fa`) y build `a685a04e`, solo CPU (`-ngl 0`), sobre `wiki.test.raw`, 16 chunks × 512 = 4.080 posiciones puntuadas y 80 chunks × 512 = 40.960 posiciones, contra el vocabulario completo de 248.320 tokens sin truncado top-k.

Métricas de velocidad en Strix Halo (Radeon 8060S, gfx1151):

| Prueba | Resultado | Estado MTP |
|---|---|---|
| pp512 (prefill) | 476,78 ± 0,87 tok/s | No aplica (prefill) |
| Decode sin drafter | 11,04 tok/s | Desactivado |
| Decode con drafting | 15,92 tok/s | Activado (`--spec-type draft-mtp --spec-draft-n-max 3`) |
| Aceptación de borradores | 390 / 715 = 54,55 % | Activado |

Instrumento de velocidad: `llama-server -ngl 99 -c 4096 -np 1 -fa on`, prompt de 461 tokens, 128 tokens greedy, 5 repeticiones, máximo de las 5; `llama-bench -p 512 -n 8 -r 3` para prefill.

## Requisitos de hardware

- Tamaño en disco: 18,23 GiB (el repositorio ocupa 19,6 GB).
- VRAM/memoria estimada para inferencia: no disponible de forma explícita; el tamaño del archivo (18,23 GiB) más el contexto configurado (4096 tokens en las pruebas del autor) da una referencia práctica.
- GPU recomendadas: el autor lo mide en Strix Halo (Radeon 8060S iGPU, gfx1151) con `-ngl 99`; no se proporcionan mediciones en A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: no confirmado en la información disponible; el tamaño de 18,23 GiB sugiere que requiere al menos 24 GB de memoria unificada o VRAM.
- Opciones de despliegue: `llama.cpp` (ruta GGUF del motor 1bit), `llama-server` con `--spec-type draft-mtp` para activar la decodificación especulativa.
- Latencia y throughput: 476,78 tok/s en prefill (pp512) y 15,92 tok/s en decodificación con MTP activo en Strix Halo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-Q5_K_M-MTP-Q6K-GGUF (este) | 27B | No disponible | 95,848 % same top-1; 15,92 tok/s con MTP en Strix Halo | Apache 2.0 | Hugging Face, 530 descargas |
| Qwen3.8-27B-Q4_K_M-MTP-Q6K-GGUF | 27B | No disponible | 93,627 % same top-1 (por debajo del umbral del 95 % según el autor) | Apache 2.0 | Hugging Face (mismo autor) |
| Qwen3.8-27B BF16 (referencia) | 27B | No disponible | Referencia de calidad (PPL 6,7042 en 80 chunks) | Apache 2.0 | GGUF BF16 de 54,66 GB |

Otras alternativas de la misma categoría (otros modelos de 27B o cuantizaciones Q5_K_M de terceros) no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- El bloque MTP no se evalúa en la métrica de KLD porque `llama-perplexity` no lo carga; la calidad del drafter solo se refleja en la tasa de aceptación y la velocidad.
- La tasa de aceptación del 54,55 % se midió en un único entorno (Strix Halo) y con una configuración concreta (`--spec-draft-n-max 3`); el rendimiento puede variar en otro hardware o con otras tareas.
- El modelo está etiquetado únicamente en inglés; el rendimiento en otros idiomas no está documentado.
- La longitud de contexto no está especificada en la información disponible; las pruebas del autor usan 4096 tokens.
- El recuento de parámetros de 27B proviene del nombre del modelo base y no está verificado según la propia advertencia de Hugging Face.
- Riesgo de alucinación y sesgos conocidos: no documentados en la información proporcionada.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribución y aviso de licencia.
- Las mediciones de velocidad se tomaron en un equipo compartido, usando el máximo de 5 repeticiones como estimación menos contaminada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/1bit-MONSTER/Qwen3.8-27B-Q5_K_M-MTP-Q6K-GGUF
- Variante Q4_K_M + MTP Q6_K: https://huggingface.co/1bit-MONSTER/Qwen3.8-27B-Q4_K_M-MTP-Q6K-GGUF
- Colección de variantes Qwen3.8 del autor: https://huggingface.co/collections/1bit-MONSTER/qwen38-variants-1bit-monster-6b0efbb746440fc0c454e3f1
- Página del autor: https://huggingface.co/1bit-MONSTER#families
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
