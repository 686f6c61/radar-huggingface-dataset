# Luculent-Technology/VoidBall-Qwen-Draft-GGUF

## Resumen

VoidBall-Qwen-Draft-GGUF es un conjunto de modelos borrador (draft models) en formato GGUF desarrollado por Luculent-Technology, diseñados específicamente para el motor de decodificación especulativa L2 de VoidBall. Se trata de modelos destilados a partir de Qwen/Qwen3.5-2B y entrenados sobre rollouts on-policy de VoidBall y de tareas de código, JSON y tool calling generados con Qwen3.8-27B-MTP.

Su propósito no es la generación de texto de usuario final, sino servir como modelo auxiliar rápido que propone tokens que un modelo objetivo (target) mayor verifica en paralelo, acelerando la inferencia. La relevancia de este lanzamiento reside en que comparte tokenizer exactamente con varios modelos objetivo de la familia Qwen3.5 y Qwen3.8, lo que permite la decodificación especulativa sin traducción de vocabulario (vocab size de 248.320 tokens).

El modelo está disponible bajo licencia Apache 2.0 en dos cuantizaciones (Q3_K_S y Q8_0) con tamaños de 1,020 GB y 2,012 GB respectivamente, y el repositorio total ocupa 3,0 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (destilado de Qwen/Qwen3.5-2B; detalles internos no disponibles) |
| Parametros totales | No disponible (el recuento de parametros no esta verificado) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q3_K_S (1,020 GB), Q8_0 (2,012 GB) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

**Archivos del repositorio:**

| Archivo | Base | Cuantizacion | Tamano exacto |
|---|---|---|---|
| VoidBall-Qwen3.5-2B-Draft-Q3_K_S.gguf | Qwen/Qwen3.5-2B | Q3_K_S | 1.020 GB (0.950 GiB, 1.020.176.416 bytes) |
| VoidBall-Qwen3.5-2B-Draft-Q8_0.gguf | Qwen/Qwen3.5-2B | Q8_0 | 2.012 GB (1.874 GiB, 2.012.015.648 bytes) |

**Compatibilidad de tokenizer:** vocab size de 248.320 tokens, con tablas `tokenizer.ggml.tokens` y `tokenizer.ggml.merges` idénticas en GGUF. Objetivos compatibles: Qwen3.5-4B, Qwen3.5-9B y Luculent-Technology/Qwen3.8-27B-MTP-GGUF.

## Arquitectura y entrenamiento

El modelo se obtiene por destilación de Qwen/Qwen3.5-2B sobre rollouts on-policy de VoidBall junto con datos de código, JSON y tool calling generados por Qwen3.8-27B-MTP. No se especifican en la información disponible el número de tokens de entrenamiento, la composición detallada del dataset ni si se aplicaron técnicas de RLHF o DPO.

La innovación técnica destacable es su papel como modelo borrador dentro de un motor de decodificación especulativa: comparte tokenizer con modelos objetivo de mayor tamaño de las familias Qwen3.5 y Qwen3.8, lo que permite usarlo como draft en llama.cpp (`llama-server`) mediante los parámetros `-md`, `--spec-type draft-simple`, `--spec-draft-n-max` y `--draft-p-min`. El objetivo es proponer hasta 8 tokens candidatos (con `--spec-draft-n-max 8`) que el modelo objetivo verifica en una sola pasada.

## Capacidades

- Propuesta de tokens (drafting) para decodificación especulativa contra modelos objetivo con tokenizer compatible.
- Entrenado sobre datos de código, JSON y tool calling, además de rollouts on-policy de VoidBall.
- Pensado como componente de sistema de inferencia, no como modelo conversacional autónomo.
- No se documentan capacidades de visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Aceleración de inferencia en llama.cpp: usar el modelo como borrador (`-md`) junto a un objetivo compatible (Qwen3.5-4B, Qwen3.5-9B o Qwen3.8-27B-MTP-GGUF) dentro de `llama-server` con `--spec-type draft-simple`.
- Despliegue en GPUs de gama media: la cuantización Q3_K_S de ~1 GB deja margen de VRAM para el modelo objetivo en aceleradores de 24 GB como la A10G.
- Generación de JSON estructurado: el modelo está entrenado sobre datos JSON y propone tokens válidos para salidas estructuradas.
- Pipelines de tool calling: entrenado con datos de llamadas a herramientas, apropiado como borrador cuando el objetivo produce invocaciones de funciones.
- Servicio de código en entornos con presupuesto de memoria reducido: permite mantener el borrador en GPU junto a un objetivo cuantizado (por ejemplo IQ2_XXS en el benchmark del autor).
- Evaluación comparativa de configuraciones de decodificación especulativa: usar los dos tamaños (Q3_K_S vs Q8_0) para medir aceptación y throughput en el propio entorno antes de producción.

## Benchmarks y rendimiento

El autor publica un benchmark A/B sobre `Qwen3.8-27B-MTP-IQ2_XXS.gguf` en una NVIDIA A10G de 24 GB:

| Configuracion | Code (tok/s) | JSON (tok/s) | Tool (tok/s) | Prose (tok/s) | Avg tok/s | Avg Accept | Avg Speedup |
|---|---:|---:|---:|---:|---:|---:|---:|
| Baseline (sin especulacion) | 45,31 | 45,23 | 45,17 | 45,10 | 45,20 | - | 1,00x |
| MTP integrado (`--spec-draft-n-max 3`) | 78,94 | 83,10 | 82,58 | 57,94 | 75,64 | 71,4% | 1,67x |
| Draft 1 GB (Q3_K_S) | 35,73 | 43,60 | 41,12 | 25,55 | 36,50 | 77,0% | 0,81x |
| Draft 2 GB (Q8_0) | 38,47 | 40,76 | 44,02 | 25,04 | 37,07 | 79,0% | 0,82x |

Observación relevante: con estas configuraciones, los borradores Q3_K_S y Q8_0 obtienen tasas de aceptación altas (77,0% y 79,0%) pero una ganancia negativa (0,81x y 0,82x) frente al baseline; el MTP integrado del objetivo obtiene 1,67x. No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM para el borrador: ~1,0 GB con Q3_K_S y ~2,0 GB con Q8_0, sin contar activaciones ni contexto.
- Debe cargarse junto al modelo objetivo; la VRAM total depende del objetivo. El benchmark del autor usa una NVIDIA A10G de 24 GB.
- GPUs compatibles: cualquier GPU soportada por llama.cpp con capacidad para borrador y objetivo simultáneamente; el benchmark está medido en A10G 24 GB.
- Opciones de despliegue: `llama-server` con parámetros `-md`, `--spec-type draft-simple`, `--spec-draft-n-max` y `--draft-p-min`, y offload completo con `-ngl 99 -ngld 99`.
- Latencia y throughput: en el benchmark con Qwen3.8-27B-MTP-IQ2_XXS en A10G, el borrador Q3_K_S alcanza 36,50 tok/s de media y el Q8_0 37,07 tok/s, frente a 45,20 tok/s del baseline.

## Comparativa con modelos similares

| Alternativa | Parametros | Tamano en disco | Funcion | Licencia | Comentario |
|---|---|---|---|---|---|
| MTP integrado de Qwen3.8-27B-MTP | Integrado en el objetivo | - | Borrador nativo | Segun el modelo objetivo | 75,64 tok/s, 1,67x en el benchmark del autor |
| VoidBall Qwen Draft Q3_K_S | No disponible (base Qwen3.5-2B) | 1,020 GB | Borrador externo Q3_K_S | Apache 2.0 | 36,50 tok/s, 0,81x |
| VoidBall Qwen Draft Q8_0 | No disponible (base Qwen3.5-2B) | 2,012 GB | Borrador externo Q8_0 | Apache 2.0 | 37,07 tok/s, 0,82x |

No se dispone de datos comparativos con otros modelos borrador en la información proporcionada.

## Limitaciones y advertencias

- El benchmark publicado muestra una ralentización (0,81x-0,82x) frente al baseline en las configuraciones probadas; no debe asumirse una aceleración por el hecho de usar un borrador.
- No es un modelo conversacional autónomo: su salida debe ser verificada por el modelo objetivo.
- La utilidad depende estrictamente de la compatibilidad de tokenizer; solo se documentan Qwen3.5-4B, Qwen3.5-9B y Qwen3.8-27B-MTP-GGUF.
- No hay información sobre sesgos, idiomas soportados, longitud de contexto ni recuento verificado de parámetros.
- El modelo se ha publicado el 2026-12-24 con 0 descargas y 0 likes en el momento de la consulta: no existe validación externa de la comunidad.
- Licencia Apache 2.0: uso comercial permitido, pero conviene verificar las condiciones del modelo base Qwen/Qwen3.5-2B.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Luculent-Technology/VoidBall-Qwen-Draft-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Modelo objetivo citado: https://huggingface.co/Luculent-Technology/Qwen3.8-27B-MTP-GGUF
