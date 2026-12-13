# casperhansen/Qwen4-35B-A3B-CatTrellis

## Resumen

Qwen4-35B-A3B-CatTrellis es una cuantizacion del modelo Qwen4-35B-A3B, un transformer de tipo Mixture of Experts (MoE) desarrollado por Qwen que combina 35 000 millones de parametros totales con 3000 millones de parametros activos por token, complementado con 20 000 millones de parametros de embeddings N-gram (PLE) y 2000 millones de parametros en un modulo de multi-token prediction (MTP). El autor de esta version cuantizada es casperhansen, que aplica su propia tecnica de compresion denominada CatTrellis, implementada en el repositorio DwarfTree.

El problema que resuelve esta publicacion es reducir el peso en disco del modelo base (que en FP8 ocuparia un espacio considerable) hasta aproximadamente 47-50 GiB por variante, manteniendo una fidelidad alta respecto al modelo original. Para ello emplea una asignacion de tasas de bits mixta guiada por sensibilidad, inicializacion block-LDLQ de doble cara (YAQA), reconstruccion por ventanas deslizantes, destilacion KL end-to-end en Stage 2 y una fase adicional de destilacion on-policy offline (Stage 2.5). Se publican tres variantes de tasa de bits (1.76, 2.05 y 2.25 bits por peso) en ramas separadas.

La relevancia actual radica en que permite desplegar un modelo MoE de 35B con contexto de 512K en infraestructura mas modesta, con perdidas de rendimiento medidas y acotadas en tareas agenticas (Terminal-Bench, AutomationBench) y con un KL medio respecto al original de entre 0.2264 y 0.2894. La licencia Apache 2.0 heredada del modelo base facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE) con modulo MTP y embeddings N-gram PLE |
| Parametros totales | 35 000 millones (35B) |
| Parametros activos | 3000 millones (3B) por token; mas 20B en PLE y 2B en MTP |
| Longitud de contexto | 512K tokens (segun la evaluacion del autor) |
| Tipos de cuantizacion | CatTrellis a 1.76 bpw, 2.05 bpw y 2.25 bpw (ramas separadas) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (heredada del modelo base) |
| Formato de pesos | no disponible de forma explicita; libreria vllm, tamano de repo 156.4 GB |
| Modelo base | Qwen/Qwen4-35B-A3B (revision 849378c8db0d) |
| Tamano por variante | 47.5 GiB (1.76 bpw), 48.7 GiB (2.05 bpw), 49.5 GiB (2.25 bpw) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con 35B de parametros totales y 3B activos por token, al que se anaden 20B de parametros en embeddings N-gram (PLE) y 2B en un cabezal de multi-token prediction (MTP) que actua como drafter especulativo de 3 pasos (Scheme-A). La cuantizacion CatTrellis se aplica sobre esta estructura con una calibracion Stage 0 de esfuerzo `xhigh`, asignacion de tasas de bits mixta guiada por sensibilidad por capa, inicializacion block-LDLQ de doble cara (YAQA) y reconstruccion por ventanas deslizantes.

El proceso de compresion incluye una Stage 2 de destilacion KL end-to-end con calibracion de parada estacionaria, un torre de vision cuantizada a 6 bits y una Stage 2.5 de destilacion on-policy offline iterativa (`xhigh`, Forward KL, codigos trellis congelados). No se detalla en la informacion disponible el volumen de tokens de entrenamiento del modelo base ni la composicion de su dataset, ni si se aplico RLHF o DPO en el modelo original.

## Capacidades

- Generacion de texto y razonamiento en modo `xhigh` (maximo esfuerzo de razonamiento), con `preserve_thinking=True` en las evaluaciones.
- Razonamiento agentico multi-paso, medido en Terminal-Bench 4.1 y AutomationBench v1.0.6.
- Uso de herramientas y ejecucion en entornos de terminal mediante `claude-code` (segun la evaluacion del autor).
- Capacidad de vision: el modelo incluye una torre de vision cuantizada a 6 bits en esta version.
- Decodificacion especulativa integrada mediante el drafter MTP de 3 pasos incluido en el paquete.
- Contexto largo de hasta 512K tokens.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Agentes autonomos de terminal: el modelo puede ejecutar tareas de linea de comandos y edicion de ficheros en entornos tipo `claude-code`, con un rendimiento medido de 5.73% a 9.38% en Terminal-Bench 4.1 segun la variante, adecuado para prototipado de agentes de codigo.
- Automatizacion de flujos de trabajo: con 47.67%-49.50% en AutomationBench v1.0.6 sobre 600 tareas, es util para orquestar acciones encadenadas con tool calling en pipelines internos.
- Analisis de documentos largos: la ventana de 512K tokens permite procesar repositorios completos, expedientes o libros tecnicos en una sola pasada sin troceado.
- Asistencia de codigo en produccion: la licencia Apache 2.0 y el soporte en vLLM permiten integrarlo en servidores de inferencia propios para autocompletado y revision de codigo.
- Despliegue en infraestructura con VRAM limitada: al ocupar 47.5-49.5 GiB, cabe en una unica GPU de 80 GB (A100/H100) o en dos GPU de 48 GB, lo que reduce el coste frente al modelo en FP8.
- Investigacion sobre cuantizacion: las tres variantes de bits por peso y los artefactos de evaluacion publicados permiten estudiar el compromiso entre tasa de compresion y fidelidad (KL de 0.2264 a 0.2894).
- Procesamiento multimodal con vision: la torre de vision a 6 bits permite tareas de descripcion de imagenes o extraccion de datos de capturas, aunque no se detallan metricas especificas.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card. Todas las evaluaciones agenticas se ejecutan a `xhigh`, contexto 512K, temperatura 1.0, top_p 0.95, top_k 20.

| Variante | Ficheros (GiB) | KL medio (295K pos) | Top-1 | Tier-1 xhigh 16K Runaway / Loop | Terminal-Bench 4.1 (claude-code, 3x) | AutomationBench v1.0.6 (600 tareas) |
|---|---:|---:|---:|---:|---:|---:|
| Qwen4-35B-A3B-FP8 (baseline) | — | — | — | 31.2% / 12.50% | 13.54% (26/192) | 51.33% (308/600) |
| 2.25 bpw | 49.5 | 0.2264 | 84.98% | 28.1% / 6.25% | 9.38% (18/192) | 47.67% (286/600) |
| 2.05 bpw | 48.7 | 0.2446 | 84.01% | 28.1% / 0.00% | 8.85% (17/192) | 49.50% (297/600) |
| 1.76 bpw | 47.5 | 0.2894 | 81.93% | 28.1% / 18.75% | 5.73% (11/192) | 48.17% (289/600) |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval ni GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 48-50 GiB para los pesos segun variante, mas overhead de KV cache para contexto largo (a 512K tokens el consumo de cache es significativo y requiere planificacion).
- GPU recomendadas: una A100 80 GB o H100 80 GB por instancia; dos GPU de 48 GB (L40S, A6000 Ada) mediante tensor parallelism.
- Cabe en GPU de consumo: no en una sola RTX 4090 (24 GB); seria necesario repartir entre varias GPU o usar offloading, con impacto en latencia.
- Opciones de despliegue: vLLM (libreria declarada), con soporte del drafter MTP incluido; no se confirma compatibilidad con llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles. El uso de 3B parametros activos y decodificacion especulativa MTP sugiere throughput alto, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Terminal-Bench 4.1 | AutomationBench | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---:|---|---|
| Qwen4-35B-A3B-FP8 | 35B | 3B | 512K | 13.54% | 51.33% | Apache 2.0 | Hugging Face |
| CatTrellis 2.25 bpw | 35B | 3B | 512K | 9.38% | 47.67% | Apache 2.0 | Hugging Face |
| CatTrellis 2.05 bpw | 35B | 3B | 512K | 8.85% | 49.50% | Apache 2.0 | Hugging Face |
| CatTrellis 1.76 bpw | 35B | 3B | 512K | 5.73% | 48.17% | Apache 2.0 | Hugging Face |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Perdida de rendimiento medible frente al baseline FP8: en Terminal-Bench 4.1 la caida va de 4.16 a 7.81 puntos porcentuales segun variante; en AutomationBench la caida maxima es de 3.66 puntos.
- Riesgo de alucinacion y de bucles: la variante 1.76 bpw muestra un 18.75% de "Loop" en la prueba Tier-1, muy superior al 6.25% de 2.25 bpw y al 12.50% del baseline.
- Fidelidad decreciente con la compresion: el KL medio pasa de 0.2264 (2.25 bpw) a 0.2894 (1.76 bpw) y el Top-1 baja de 84.98% a 81.93%.
- Las metricas publicadas son del propio autor de la cuantizacion y no han sido replicadas de forma independiente en la informacion disponible.
- Sesgos conocidos: no disponibles.
- Idiomas soportados: no disponibles; la model card no detalla cobertura linguistica.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen/Qwen4-35B-A3B por si anade terminos adicionales.
- El repositorio ocupa 156.4 GB porque agrupa las tres ramas; descargar una sola variante reduce el peso a unos 47-50 GiB.
- No se documenta compatibilidad con runtimes distintos de vLLM, lo que limita opciones de despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/casperhansen/Qwen4-35B-A3B-CatTrellis
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio DwarfTree (implementacion CatTrellis): https://github.com/casper-hansen/DwarfTree
- Artefactos de evaluacion: https://huggingface.co/datasets/casperhansen/CatTrellis-eval-results
- Rama 2.25 bpw: https://huggingface.co/casperhansen/Qwen4-35B-A3B-CatTrellis/tree/2.25bpw
- Rama 2.05 bpw: https://huggingface.co/casperhansen/Qwen4-35B-A3B-CatTrellis/tree/2.05bpw
- Rama 1.76 bpw: https://huggingface.co/casperhansen/Qwen4-35B-A3B-CatTrellis/tree/1.76bpw
