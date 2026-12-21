# beileng/rewrite4-medium-q3km

## Resumen

rewrite4-medium-q3km es una cuantización GGUF Q3_K_M del modelo rewrite4-medium, un modelo de 27B parámetros densos desarrollado por el usuario beileng y afinado a partir de Qwen/Qwen3.8-27B. Está especializado en una tarea muy concreta: la reescritura de texto en chino (novela web, novelas y textos de rol) para eliminar el llamado "sabor a IA" o estilo de plantilla generado por modelos, preservando de forma íntegra etiquetas HTML, barras de estado y expresiones de dominios periféricos.

El modelo no está pensado para creación desde cero ni para continuación de texto, sino para reescritura supervisada con instrucciones específicas. Su relevancia actual radica en que ofrece una alternativa local (ejecutable con llama.cpp) para tareas de post-edición de ficción china, un nicho poco cubierto por los modelos generalistas, y en que su autor ha publicado una guía de cuantizaciones y una receta de muestreo concreta para evitar artefactos lingüísticos.

La versión Q3_K_M ocupa aproximadamente 12,8 GiB (13,7 GB) y está orientada a GPUs de 16 GiB que necesiten dejar margen para una caché KV amplia. El autor advierte de que existe una generación posterior (rewrite4-flash, basada en Qwen/Qwen4-35B-A3B con MoE disperso y entrenamiento por RL) que supera a este modelo en calidad, velocidad y facilidad de despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen/Qwen3.8-27B), con cabeza MTP de decodificación especulativa incrustada (blk.64.nextn.*) |
| Parametros totales | 27.320.697.856 (27,3B) |
| Parametros activos | No disponible (modelo denso, no MoE) |
| Longitud de contexto | No disponible de forma explícita en la model card; el autor recomienda configurar el servidor con 14336 o 16384 tokens |
| Tipos de cuantizacion | GGUF Q3_K_M (esta versión); el repositorio del autor ofrece además BF16, FP8, NVFP4, Q8_0, IQ4_XS, Q4_K_M e IQ3_XS |
| Idiomas soportados | Chino (zh); la model card menciona refuerzo de consistencia multilingüe sin detallar qué idiomas |
| Licencia | Apache-2.0 (los términos específicos se remiten a la licencia oficial de Qwen) |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo es un transformer denso de 27,3B parámetros construido sobre Qwen/Qwen3.8-27B como modelo base. El autor indica que fue entrenado sobre el conjunto de datos v15 en dos fases (la model card menciona "dos entrenamientos" y "SVD de rango preciso por capa", sin detallar hiperparámetros). No se especifica en la información disponible el número total de tokens de entrenamiento, la composición exacta del dataset ni si se empleó RLHF o DPO. Las etiquetas del repositorio incluyen "mtp" y "imatrix", lo que indica que el modelo conserva una cabeza de predicción multi-token (MTP) para decodificación especulativa y que la cuantización Q3_K_M se generó con una matriz de importancia (imatrix) derivada del dataset v15.

La innovación técnica destacable es la preservación de la cabeza MTP dentro del GGUF cuantizado, lo que permite usar decodificación especulativa con `--spec-type draft-mtp --draft-max 2` en llama.cpp sin necesidad de un modelo borrador externo. El autor también publica un borrador opcional (DFlash2) de 3,6 GiB, aunque señala que su aceleración es limitada.

## Capacidades

- Reescritura de texto en chino para eliminar el estilo de plantilla o "sabor a IA" en novelas web, novelas y textos de rol.
- Preservación íntegra de etiquetas HTML, barras de estado y expresiones de dominios periféricos durante la reescritura.
- Refuerzo de la consistencia de persona gramatical, de hablante y de lógica narrativa.
- Generación de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Decodificación especulativa mediante cabeza MTP incrustada, compatible con llama.cpp.
- Capacidad multilingüe mencionada de forma genérica por el autor, sin lista explícita de idiomas adicionales al chino.
- No se documentan en la información disponible capacidades de visión, audio, tool calling ni razonamiento multi-paso con etiquetas think.

## Casos de uso

- Post-edición de novelas web en chino: el modelo reescribe capítulos completos para reducir el estilo de plantilla manteniendo las etiquetas HTML y las barras de estado propias de las plataformas de publicación, gracias a su entrenamiento específico en ese formato.
- Limpieza de textos de rol o fanfiction generados por otros modelos: se usa como segunda pasada para eliminar muletillas y estructuras repetitivas, con la ventaja de que el modelo está entrenado para no alterar el contenido semántico de los dominios periféricos.
- Integración en un pipeline local de escritura asistida: al ejecutarse con llama.cpp sobre una GPU de 16 GiB, puede servir como servicio local (`llama-server`) al que se envían borradores y se reciben versiones reescritas con una ventana de contexto de 16384 tokens.
- Evaluación de calidad de reescritura en investigación: el autor menciona el uso de un modelo puntuador (`jevnovel3 0.8B`) para comparar original y reescritura, lo que permite montar un bucle de evaluación automática con este modelo como generador.
- Prototipado de servicios de edición para autores: un editor puede desplegar el modelo en una máquina con RTX 4090 de 24 GiB o RTX 4080 de 16 GiB y ofrecer reescritura por lotes de capítulos con la receta de muestreo recomendada (`temperature = 0.90, min_p = 0.08`).
- Investigación sobre estilos de escritura: al estar disponible en múltiples cuantizaciones (BF16, FP8, Q4_K_M, Q3_K_M, IQ3_XS), permite estudiar el impacto de la cuantización en la calidad de la reescritura comparando la misma entrada entre formatos.
- Despliegue en entornos con poca memoria: la versión Q3_K_M de 12,8 GiB cabe en GPUs de 12-16 GiB con contexto reducido, lo que permite usarla en estaciones de trabajo modestas para reescritura de fragmentos cortos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona un informe técnico (`TECHNICAL_REPORT.md`) y una comparación cualitativa de un fragmento reescrito, pero no incluye tablas de MMLU, HumanEval, GSM8K ni métricas equivalentes.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 12,8 GiB para los pesos Q3_K_M, más la caché KV correspondiente al contexto configurado; el autor recomienda 16 GiB de VRAM para dejar margen a una caché KV amplia.
- GPU recomendadas: RTX 4080 / RTX 4090 (16-24 GiB) para la versión Q3_K_M; el autor indica que las versiones IQ4_XS y Q4_K_M están pensadas para 16 GiB y 24 GiB respectivamente, y que FP8 y Q8_0 requieren 32-48 GiB o más.
- Cabe en GPU de consumo: sí, en tarjetas de 16 GiB o superiores con contexto moderado; la versión IQ3_XS (11,4 GiB) está orientada a GPUs de 12 GiB.
- Opciones de despliegue: llama.cpp (`llama-server`), con soporte de decodificación especulativa MTP; el repositorio también enlaza versiones NVFP4 para vLLM en Blackwell y FP8 para servicio de alta VRAM.
- Latencia y throughput estimados: no disponibles. El autor indica que la decodificación especulativa con MTP acelera la generación, pero no publica cifras de tokens por segundo.
- Parámetros de muestreo recomendados: `temperature = 0.90`, `min_p = 0.08`, `top_p = 1.0`, `top_k = 0`, `repeat_penalty = 1.0`, `max_tokens = 10240`; el autor advierte de que usar `top_p`/`top_k` o penalizaciones de repetición provoca errores gramaticales y omisiones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rewrite4-medium-q3km | 27,3B densos | No disponible (recomendado 14336-16384) | Reescritura de novela china, GGUF Q3_K_M | Apache-2.0 | Hugging Face, llama.cpp |
| rewrite4-medium-bf16 | 27,3B densos | No disponible | Mismo modelo en precisión completa (50,9 GiB) | Apache-2.0 | Hugging Face |
| rewrite4-flash (Q3_K_M / Q4_K_M / NVFP4) | MoE con 3B activos sobre Qwen/Qwen4-35B-A3B | No disponible | Generación posterior con RL (GRM + BRPO); el autor la declara superior en calidad, velocidad y despliegue | No disponible en la información proporcionada | Hugging Face |
| Qwen/Qwen3.8-27B (modelo base) | 27,3B densos | No disponible | Modelo generalista de Qwen | No disponible en la información proporcionada | Hugging Face |

La comparativa directa con otros modelos de reescritura en chino no está disponible en la información proporcionada. El propio autor recomienda migrar a rewrite4-flash para nuevos despliegues.

## Limitaciones y advertencias

- El modelo está diseñado exclusivamente para reescritura, no para creación desde cero ni continuación de texto; usarlo fuera de esa tarea puede degradar la calidad.
- Los idiomas soportados se limitan al chino según los metadatos; el refuerzo multilingüe mencionado no está detallado y no debe asumirse para otros idiomas.
- La cuantización Q3_K_M introduce pérdida de precisión: el autor advierte de que en contextos largos puede haber "desviaciones de detalle" y recomienda probar varios fragmentos antes de usarla en producción.
- El uso de `top_p`, `top_k` o penalizaciones de repetición provoca errores gramaticales y omisiones de palabras según las pruebas del autor; es obligatorio usar la receta con `min_p`.
- La ventana de contexto efectiva no está documentada; el autor recomienda 14336 o 16384 tokens en el servidor y un máximo de 10240 tokens generados para evitar truncamientos.
- La licencia Apache-2.0 se matiza con la condición de que los términos específicos se remiten a la licencia oficial de Qwen, lo que conviene verificar antes de un uso comercial.
- El autor declara que el modelo es solo para fines de investigación y pide no usarlo para generación ilegal o inapropiada.
- Existe riesgo de alucinación y de sesgos propios del corpus de entrenamiento (novela web china), no cuantificados en la información disponible.
- El modelo ha quedado superado por rewrite4-flash según el propio autor, por lo que no es la opción recomendada para nuevos proyectos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/beileng/rewrite4-medium-q3km
- Informe técnico: https://huggingface.co/beileng/rewrite4-medium-q3km/blob/main/TECHNICAL_REPORT.md
- Colección rewrite4-medium: https://huggingface.co/collections/beileng/rewrite4-medium-6b12d7539eeb5c5782b1138e
- Colección rewrite4-flash (BRPO): https://huggingface.co/collections/beileng/rewrite4-flashbrpo-6b266c8c240dc30859539fbe
- rewrite4-flash NVFP4: https://huggingface.co/beileng/rewrite4-flash-in-brpo-nvfp4
- rewrite4-flash GGUF Q4_K_M: https://huggingface.co/beileng/rewrite4-flash-in-brpo-q4km
- rewrite4-flash GGUF Q3_K_M: https://huggingface.co/beileng/rewrite4-flash-in-brpo-q3km
- rewrite4-medium-bf16: https://huggingface.co/beileng/rewrite4-medium-bf16
- rewrite4-medium-fp8: https://huggingface.co/beileng/rewrite4-medium-fp8
- rewrite4-medium-nvfp4: https://huggingface.co/beileng/rewrite4-medium-nvfp4
- rewrite4-medium-q8_0: https://huggingface.co/beileng/rewrite4-medium-q8_0
- rewrite4-medium-iq4xs: https://huggingface.co/beileng/rewrite4-medium-iq4xs
- rewrite4-medium-q4km: https://huggingface.co/beileng/rewrite4-medium-q4km
- rewrite4-medium-iq3xs: https://huggingface.co/beileng/rewrite4-medium-iq3xs
- rewrite4-medium-dflash2 (borrador opcional): https://huggingface.co/beileng/rewrite4-medium-dflash2
