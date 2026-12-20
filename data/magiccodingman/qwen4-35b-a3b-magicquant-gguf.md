# magiccodingman/Qwen4-35B-A3B-MagicQuant-GGUF

## Resumen

`magiccodingman/Qwen4-35B-A3B-MagicQuant-GGUF` es una colección de cuantizaciones GGUF híbridas del modelo base `Qwen/Qwen4-35B-A3B`, un transformer de mezcla de expertos (MoE) de 35B de parámetros totales con aproximadamente 3B activos por token, según indica el propio nombre del repositorio. El autor, `magiccodingman`, aplica su sistema MagicQuant: un pipeline de descubrimiento y validación de recetas de cuantización guiado por benchmarks, que selecciona configuraciones tensor a tensor en lugar de aplicar plantillas genéricas. El resultado son 19 recetas GGUF (denominadas MQ-A a MQ-F, además de variantes derivadas de BF16 y de NVIDIA NVFP4) evaluadas con métricas de divergencia KL y delta de perplejidad.

La relevancia de esta ficha es doble. Por un lado, permite ejecutar un MoE de 35B en hardware de consumo gracias a cuantizaciones de 2 a 4 bits que reducen el peso principal a entre ~11,9 GB y ~23,1 GB. Por otro lado, el repositorio publica una tabla comparativa inusualmente detallada con KLD y PPL Δ % por receta, lo que facilita decisiones de despliegue informadas. Los pesos completos declarados en los metadatos del Hub suman 56.376.690.560 parámetros, y el repositorio ocupa 837,9 GB en total.

Se trata de un repositorio de cuantizaciones, no de un modelo entrenado desde cero: la licencia Apache 2.0 y las capacidades funcionales heredan del modelo base Qwen4-35B-A3B y de la variante NVFP4 de NVIDIA.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE), multimodal según etiquetas del repo |
| Parámetros totales | 56.376.690.560 (metadatos del Hub); ~35B según el nombre del modelo |
| Parámetros activos | ~3B (según el sufijo A3B del nombre; no confirmado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | GGUF: Q4_K_M, Q3_K_XL, Q2_K_XL, Q3, IQ2_S, IQ2_XXS, NVFP4-TNG-P-Q4, NVFP4-MQ-A-Q4, MQ-A/B/C/D/E/F |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con MTP y, según el autor, "Engram" en el total) |
| Modelo base | Qwen/Qwen4-35B-A3B y nvidia/Qwen4-35B-A3B-NVFP4 |
| Descargas / likes | 1.089 descargas, 0 likes |
| Fecha de creación | 2026-12-19 |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer MoE de Qwen con 35B de parámetros totales y aproximadamente 3B activos, lo que implica un enrutamiento disperso por token que reduce el coste de inferencia respecto a un modelo denso de tamaño equivalente. El repositorio etiqueta el modelo como multimodal, aunque la model card no detalla qué modalidades adicionales al texto soporta ni la arquitectura del codificador correspondiente. Tampoco se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO.

La innovación técnica de este repositorio no está en el entrenamiento, sino en el proceso de cuantización. MagicQuant es un sistema de descubrimiento de híbridos GGUF guiado por benchmarks que evalúa cada receta candidata con dos métricas: divergencia KL (KLD) frente a la distribución de referencia y delta porcentual de perplejidad (PPL Δ %). Las recetas supervivientes se comparan dentro de cada campaña de origen (BF16 o NVFP4), de modo que la fidelidad solo es comparable entre variantes de la misma fuente. El autor menciona además que los tamaños "Main GB" incluyen MTP y sobrecarga de ficheros, mientras que "Total GB" añade Engram, un componente adicional cuyo papel exacto no se describe en detalle.

## Capacidades

- Generación de texto conversacional: el repositorio está etiquetado como `conversational` y `endpoints_compatible`.
- Razonamiento y matemáticas: capacidades heredadas del modelo base Qwen4, no verificadas con benchmarks en esta ficha.
- Generación de código: capacidad esperable en la familia Qwen, no documentada explícitamente aquí.
- Multimodalidad: el tag `multimodal` sugiere soporte de entrada más allá del texto, sin detalle de modalidades.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible; el campo de idiomas del Hub está vacío.
- Modo de razonamiento extendido: no disponible.

## Casos de uso

- Despliegue en estación de trabajo con GPU de consumo: las recetas Q2_K_XL (12-17 GB de peso principal) y Q3_K_XL (17-21 GB) permiten ejecutar un MoE de 35B en GPUs de 24 GB como la RTX 4090 o la RTX 3090, con la penalización de perplejidad documentada en la tabla (2 % a 10 % según la receta).
- Servicio de chat conversacional en local: la etiqueta `conversational` y la compatibilidad con endpoints permiten montar un servidor de inferencia con llama.cpp u Ollama para asistentes de texto con privacidad de datos.
- Evaluación comparativa de cuantizaciones: la tabla de KLD y PPL Δ % sirve directamente para elegir el punto de la frontera calidad/tamaño adecuado a cada presupuesto de VRAM, por ejemplo NVFP4-TNG-P-Q4 (KLD 0,0189, 23,1 GB) frente a MQ-B-Q4_K_M (KLD 0,0429, 22,6 GB).
- Experimentación en investigación sobre cuantización: el repositorio y el proyecto MagicQuant permiten reproducir metodologías de selección de recetas tensor a tensor y contrastar con las recetas UD de Unsloth incluidas como referencia.
- Integración en pipelines con endpoints compatibles: el tag `endpoints_compatible` facilita exponer el modelo a través de APIs compatibles con OpenAI en entornos de desarrollo.
- Prototipado de aplicaciones multimodales: si el tag `multimodal` se confirma en el modelo base, podría emplearse en tareas que combinen texto e imagen, aunque esta ficha no puede confirmar las modalidades exactas.

## Benchmarks y rendimiento

La model card no publica benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.). Lo que sí publica es una tabla de métricas de fidelidad de cuantización por receta, que se reproduce a continuación (KLD menor es mejor; PPL Δ % menor es mejor):

| Receta | KLD | PPL Δ % | Main GB | Total GB |
|---|---:|---:|---:|---:|
| NVFP4-TNG-P-Q4 | 0,018930 | 0,086 | 23,120 | 43,600 |
| MQ-B-Q4_K_M | 0,042855 | 0,640 | 22,634 | 63,595 |
| MQ-A-Q4_K_M | 0,046487 | 0,804 | 21,568 | 62,529 |
| MQ-B-Q3_K_XL | 0,047520 | 0,335 | 21,313 | 62,274 |
| MQ-D-Q3_K_XL | 0,052755 | 0,598 | 20,506 | 61,467 |
| NVFP4-MQ-A-Q4 | 0,066634 | 1,447 | 19,897 | 40,377 |
| UD-Q3_K_XL (Unsloth) | 0,068694 | 0,949 | 19,361 | 60,322 |
| MQ-A-Q3_K_XL | 0,079967 | 1,954 | 18,270 | 59,231 |
| MQ-C-Q3_K_XL | 0,090401 | 2,440 | 17,978 | 58,939 |
| MQ-C-Q2_K_XL | 0,097897 | 2,061 | 17,032 | 57,993 |
| MQ-E-Q2_K_XL | 0,110628 | 2,920 | 16,850 | 57,810 |
| UD-Q2_K_XL (Unsloth) | 0,124855 | 3,282 | 16,162 | 57,122 |
| MQ-A-Q2_K_XL | 0,152998 | 4,385 | 14,955 | 55,916 |
| UD-IQ2_S (Unsloth) | 0,195632 | 6,657 | 14,020 | 54,981 |
| MQ-D-Q2_K_XL | 0,218026 | 7,128 | 13,389 | 54,349 |
| MQ-B-Q2_K_XL | 0,240535 | 9,278 | 12,927 | 53,888 |
| MQ-F-Q2_K_XL | 0,280878 | 10,350 | 12,212 | 53,173 |
| UD-IQ2_XXS (Unsloth) | 0,302107 | 11,028 | 11,877 | 52,837 |
| MQ-A-Q3 | 0,311901 | 12,799 | no disponible | no disponible |

Nota del autor: las comparaciones de fidelidad deben hacerse dentro de la misma campaña de origen (BF16 o NVFP4); las recetas NVFP4 y las derivadas de BF16 no son directamente equiparables entre sí.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, según "Main GB"): entre ~11,9 GB (UD-IQ2_XXS) y ~23,1 GB (NVFP4-TNG-P-Q4); añadir overhead de contexto KV y buffers de ejecución.
- GPU recomendadas: RTX 4090/3090 (24 GB) para recetas Q2_K_XL y Q3_K_XL; A100 40/80 GB, H100 o RTX 6000 Ada para recetas Q4 y NVFP4 sin compresión agresiva.
- Cabe en GPU de consumo: sí, en GPUs de 24 GB con recetas de 2 a 3 bits; las recetas Q4 (~20-23 GB de pesos) dejan poco margen en 24 GB y requieren contexto corto o descarga parcial a RAM.
- Opciones de despliegue: llama.cpp y Ollama para GGUF en local; vLLM y TGI si se convierte o si se usa la variante NVFP4 en GPUs NVIDIA compatibles; el tag `endpoints_compatible` sugiere servidores con API compatible con OpenAI.
- Latencia y throughput estimados: no disponibles en la información proporcionada. Al ser un MoE con ~3B activos, el throughput esperado es sustancialmente mayor que el de un denso de 35B, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Fidelidad / rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-MagicQuant (este repo) | ~35B totales, ~3B activos | no disponible | KLD 0,0189-0,312 según receta | Apache 2.0 | GGUF en HF |
| Qwen/Qwen4-35B-A3B (base BF16) | ~35B totales, ~3B activos | no disponible | Referencia de fidelidad | Apache 2.0 | HF |
| nvidia/Qwen4-35B-A3B-NVFP4 | ~35B totales | no disponible | Fuente de la campaña NVFP4 | no disponible | HF |
| Qwen4-35B-A3B-GGUF (Unsloth, UD) | ~35B totales | no disponible | KLD 0,0687-0,302 en recetas UD | Apache 2.0 | GGUF en HF |

La comparativa relevante es frente a las recetas UD de Unsloth: en el tramo Q3_K_XL, MQ-B (KLD 0,0475) y MQ-D (KLD 0,0528) superan a UD-Q3_K_XL (KLD 0,0687) con tamaños principales ligeramente mayores; en el tramo Q2_K_XL, MQ-C (KLD 0,0979) mejora a UD-Q2_K_XL (KLD 0,1249); y en el tramo IQ2, UD-IQ2_S (KLD 0,1956) queda por delante de MQ-D-Q2_K_XL (KLD 0,2180). No se dispone de comparación con otros MoE de tamaño similar (por ejemplo, familias Mixtral o DeepSeek) porque la información proporcionada no incluye sus datos.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; heredados del modelo base Qwen4-35B-A3B.
- Riesgo de alucinación: no evaluado en esta ficha; el modelo base no publica métricas de factualidad en la información disponible.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no están disponibles, lo que impide garantizar un uso multilingüe o de contexto largo.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia de la variante NVFP4 de NVIDIA, que no se especifica en la información disponible.
- Caveats de producción: las recetas de 2 bits (Q2_K_XL, IQ2) presentan deltas de perplejidad de entre el 2 % y el 11 %, con KLD de hasta 0,30; no son adecuadas para tareas sensibles a la fidelidad. Las recetas NVFP4 requieren hardware NVIDIA con soporte FP4 para aprovechar su ventaja de tamaño.
- El repositorio pesa 837,9 GB en total y contiene 19 recetas; descargar el conjunto completo no es necesario, pero exige seleccionar cuidadosamente el fichero GGUF concreto.
- El autor advierte que las comparaciones de KLD y PPL solo son válidas dentro de la misma campaña de origen (BF16 o NVFP4).
- El repositorio tiene 0 likes y 1.089 descargas, con fecha de creación muy reciente (diciembre de 2026); la validación comunitaria es escasa.
- El campo de pipeline y el de idiomas están vacíos en el Hub, lo que dificulta la integración automática en algunas plataformas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/magiccodingman/Qwen4-35B-A3B-MagicQuant-GGUF
- Proyecto MagicQuant (GitHub): https://github.com/magiccodingman/MagicQuant
- Página de soporte del autor: https://sayou.biz/support
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante NVFP4 de NVIDIA: https://huggingface.co/nvidia/Qwen4-35B-A3B-NVFP4
- Cuantizaciones UD de Unsloth (referencia): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
