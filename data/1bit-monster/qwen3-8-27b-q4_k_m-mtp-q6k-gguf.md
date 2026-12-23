# 1bit-MONSTER/Qwen3.8-27B-Q4_K_M-MTP-Q6K-GGUF

## Resumen

Qwen3.8-27B-Q4_K_M-MTP-Q6K-GGUF es una cuantizacion GGUF del modelo Qwen/Qwen3.8-27B publicada por el usuario 1bit-MONSTER. Se trata de una cuantizacion uniforme Q4_K_M del modelo completo (incluida la cabeza MTP) con el bloque de prediccion multi-token (`blk.64`, quince tensores, ocho cuantizables) mantenido en Q6_K. El archivo ocupa 15,73 GiB en disco y esta pensado para decodificacion especulativa con el drafter MTP integrado en el propio GGUF.

El autor la posiciona explicitamente como una opcion de velocidad, no de calidad: frente a la referencia BF16 mide un 93,627 % de mismo top-1 y una KLD media de 0,020742, por debajo del umbral de calidad que el propio autor fija en el 95 %. En una iGPU Strix Halo (Radeon 8060S, gfx1151) alcanza 18,93 tok/s con el drafter MTP activo y 12,51 tok/s sin el, con una tasa de aceptacion de borradores del 37,85 %.

Su relevancia practica es acotada pero concreta: es la configuracion sobre la que el autor midio todas sus cifras de rendimiento y ofrece la decodificacion con borrador mas rapida de su escalera de cuantizaciones, ademas de un prefill un 62 % superior al de la alternativa dinamica UD-Q4_K_M, a costa de peor fidelidad y mayor tamano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con cabeza de prediccion multi-token (MTP, bloque `blk.64`), segun la model card; arquitectura interna del modelo base no disponible |
| Parametros totales | No disponible (el recuento del repo no esta verificado y el autor advierte de no inferir tamano de pesos a partir de el) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible para el modelo base; las pruebas del autor usan `-c 4096` en servidor y `-c 512` en perplejidad |
| Tipos de cuantizacion | Q4_K_M uniforme para el cuerpo del modelo; Q6_K para el bloque MTP (`blk.64`) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (15,73 GiB en disco; repo de 16,9 GB) |

## Arquitectura y entrenamiento

El archivo es una cuantizacion, no un modelo entrenado desde cero. El modelo base es Qwen/Qwen3.8-27B y la relacion declarada es `quantized`. La receta aplicada es un Q4_K_M plano sobre todos los tensores, con la excepcion del bloque MTP `blk.64` (quince tensores, ocho cuantizables) fijado a Q6_K, lo que anade 0,08 GiB respecto a un Q4_K_M puro.

La innovacion tecnica relevante es el uso de ese bloque MTP como drafter para decodificacion especulativa dentro de llama.cpp, con `--spec-type draft-mtp --spec-draft-n-max 3`. El autor documenta que la ruta de perplejidad de `llama-perplexity` no carga `blk.64` (registra quince avisos de tensor no usado), por lo que la columna de KLD no puede medir el efecto de fijar la cabeza a Q6_K: el cambio solo afecta a bytes en disco y al comportamiento del drafter. No se dispone de datos sobre el corpus de entrenamiento, el numero de tokens, ni sobre fases de RLHF o DPO del modelo base.

## Capacidades

- Generacion de texto conversacional en ingles (`pipeline_tag: text-generation`, etiqueta `conversational`).
- Decodificacion especulativa nativa mediante el bloque MTP incluido en el propio archivo GGUF, con hasta 3 posiciones de borrador.
- Compatibilidad con endpoints (`endpoints_compatible`), lo que permite servirlo detras de una API tipo OpenAI con `llama-server`.
- Ejecucion en GPU integrada Strix Halo mediante la ruta GGUF de llama.cpp del motor 1bit.
- Razonamiento, codigo, matematicas, vision, tool calling, agentes y capacidades multilingues: no disponibles en la informacion proporcionada para esta ficha; la model card solo documenta metricas de calidad y velocidad de inferencia.

## Casos de uso

- Inferencia local en equipos con GPU integrada Strix Halo: el archivo esta calibrado para esa plataforma (`-ngl 99 -c 4096 -np 1 -fa on`) y entrega 18,93 tok/s con drafter activo, lo que lo hace viable para asistentes conversacionales en una unica maquina sin GPU dedicada.
- Servicio de chat con latencia interactiva: con 12,51 tok/s en decodificacion plana y 18,93 tok/s con MTP, el modelo sostiene respuestas de mas de 100 tokens en pocos segundos, adecuado para interfaces de chat de un solo usuario (`-np 1`).
- Procesamiento por lotes con prefill intensivo: 560,3 tok/s de pp512 permiten digerir prompts largos en tareas de resumen o extraccion donde el cuello de botella es la lectura del contexto y no la generacion.
- Evaluacion comparativa de cuantizaciones: el autor publica la metodologia completa (`llama-perplexity` con `--kl-divergence-base` sobre `wiki.test.raw`, 16 chunks x 512 posiciones, vocabulario completo de 248.320 tokens), de modo que el archivo sirve como punto de referencia reproducible en estudios de KLD.
- Despliegue con `llama-server` como backend compatible con API: la etiqueta `endpoints_compatible` y el uso documentado de `llama-server` permiten integrarlo en aplicaciones existentes que esperen un endpoint de completado.
- Prototipado de decodificacion especulativa: es la configuracion sobre la que el autor midio la tasa de aceptacion de borradores (335/885 = 37,85 %), util para validar pipelines de drafting antes de pasar a produccion.

## Benchmarks y rendimiento

Metricas de calidad frente a la referencia BF16, medidas con `llama-perplexity` 0.8.0-dev (commit `8a263c4fa`), solo CPU (`-ngl 0`, 16 hilos), sobre `wiki.test.raw`, 16 chunks x 512 = 4.080 posiciones puntuadas, con logits completos sobre el vocabulario de 248.320 tokens:

| Metrica | Valor |
|---|---|
| KLD media | 0,020742 ± 0,000743 |
| Mismo top-1 | 93,627 ± 0,382 % |
| PPL(Q) / PPL(base) | 1,007025 ± 0,003702 |
| PPL(Q) media | 7,510092 ± 0,296156 |
| PPL(base) media | 7,457703 ± 0,293709 |
| Correlacion ln PPL(Q) / ln PPL(base) | 99,56 % |
| RMS Δp | 3,592 ± 0,144 % |

Rendimiento en Strix Halo (Radeon 8060S iGPU, gfx1151), mismo build `8a263c4fa`:

| Prueba | Resultado | Estado MTP |
|---|---|---|
| pp512 (prefill) | 560,3 ± 65,5 tok/s | no aplica |
| Decodificacion plana | 12,51 tok/s | desactivado |
| Decodificacion con drafting | 18,93 tok/s | activado (`--spec-type draft-mtp --spec-draft-n-max 3`) |
| Aceptacion de borradores | 335/885 = 37,85 % | activado |

Comparacion con otras cuantizaciones del mismo modelo, segun los datos del autor:

| Archivo | Tamano | KLD media | Mismo top-1 | Decodificacion plana | Decodificacion con drafter | pp512 |
|---|---|---|---|---|---|---|
| Este archivo (Q4_K_M + MTP Q6_K) | 15,73 GiB | 0,020742 | 93,627 % | 12,51 tok/s | 19,18 tok/s | 609 pp512 |
| Unsloth UD-Q4_K_M | 15,43 GiB | 0,009719 | 95,980 % | +0,30 tok/s sobre este | 14,17 tok/s | 376 pp512 |
| Q5_K_M + MTP Q6_K | 18,23 GiB | no disponible | 95,833 % | no disponible | no disponible | no disponible |

Nota del autor: la KLD es identica entre escalones de la escalera k-quant porque `llama-perplexity` no carga `blk.64`; no se trata de un error de copia.

## Requisitos de hardware

- VRAM/GPU: el archivo pesa 15,73 GiB, por lo que requiere al menos ese espacio en memoria de GPU o en memoria unificada; el autor lo ejecuta con `-ngl 99` sobre una iGPU Strix Halo (Radeon 8060S, gfx1151) en modo de memoria compartida.
- GPU dedicadas: no disponible; el autor no publica mediciones en A100, H100 ni RTX 4090.
- GPU de consumo: no disponible; el tamano de 15,73 GiB excede la VRAM de tarjetas de 12 GB y 16 GB, por lo que solo cabria en tarjetas de 24 GB o superiores, dato no confirmado en la informacion proporcionada.
- Despliegue: `llama-server` (con `-ngl 99 -c 4096 -np 1 -fa on`), `llama-bench` y `llama-perplexity` del proyecto llama.cpp, build 0.8.0-dev commit `8a263c4fa`; tambien etiquetado como compatible con endpoints.
- Latencia y throughput: 560,3 ± 65,5 tok/s de prefill (pp512), 12,51 tok/s de decodificacion plana y 18,93 tok/s con drafter MTP, medidos como maximo de 5 repeticiones con prompt de 461 tokens y 128 tokens greedy.
- Nota sobre el entorno de medida: el autor advierte de que la maquina de pruebas es compartida y que el maximo de 5 repeticiones es la estimacion menos contaminada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad (mismo top-1 vs BF16) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este archivo (Q4_K_M + MTP Q6_K) | no disponible | no disponible | 93,627 % | Apache 2.0 | GGUF, 15,73 GiB |
| Unsloth UD-Q4_K_M | no disponible | no disponible | 95,980 % | Apache 2.0 (heredada del base) | GGUF, 15,43 GiB |
| Q5_K_M + MTP Q6_K | no disponible | no disponible | 95,833 % | Apache 2.0 (heredada del base) | GGUF, 18,23 GiB |

Las tres opciones derivan del mismo modelo base Qwen/Qwen3.8-27B y comparten licencia. La diferencia esta en el compromiso entre fidelidad, tamano y velocidad bajo decodificacion especulativa: la cuantizacion dinamica de Unsloth gana en fidelidad y bytes, mientras que este archivo gana en velocidad con drafter y en prefill.

## Limitaciones y advertencias

- Calidad por debajo del umbral del propio autor: 93,627 % de mismo top-1 frente al 95 % que el autor fija como barra minima. No es una opcion de calidad.
- La cabeza MTP no se evalua en la ruta de perplejidad: `llama-perplexity` no carga `blk.64`, por lo que la KLD publicada no refleja el efecto de la cuantizacion de esa cabeza.
- Solo ingles: la model card declara unicamente `en`; no hay evidencia de rendimiento multilingue.
- Sin datos de sesgos, alucinacion, tool calling ni capacidades de agente para este archivo; no disponibles en la informacion proporcionada.
- Licencia Apache 2.0, permisiva para uso comercial, pero el usuario debe verificar las condiciones del modelo base Qwen/Qwen3.8-27B.
- Entorno de medida particular: todas las cifras de velocidad proceden de una iGPU Strix Halo con una maquina compartida; no son extrapolables a GPU dedicadas.
- Requiere una version reciente de llama.cpp con soporte de `--spec-type draft-mtp`; versiones antiguas no aprovecharan el bloque MTP y caeran a los 12,51 tok/s de decodificacion plana.
- El recuento de parametros del repositorio no esta verificado y el autor advierte explicitamente de no inferir tamano de pesos ni VRAM a partir de el.

## Enlaces

- Hugging Face: https://huggingface.co/1bit-MONSTER/Qwen3.8-27B-Q4_K_M-MTP-Q6K-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Perfil del autor: https://huggingface.co/1bit-MONSTER
- Coleccion de variantes Qwen3.8: https://huggingface.co/collections/1bit-MONSTER/qwen38-variants-1bit-monster-6b0efbb746440fc0c454e3f1
