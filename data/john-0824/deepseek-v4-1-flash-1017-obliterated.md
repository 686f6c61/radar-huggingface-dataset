# john-0824/DeepSeek-V4.1-Flash-1017-Obliterated

## Resumen

DeepSeek-V4.1-Flash-1017-Obliterated es una variante modificada por cirugía de pesos del modelo deepseek-ai/DeepSeek-V4.1-Flash-1017, publicada por el usuario john-0824 en Hugging Face. El objetivo declarado es la eliminación del comportamiento de rechazo (refusal-abliteration): localizar la dirección de rechazo en el espacio de activaciones y proyectarla fuera de los tensores que escriben en el flujo residual, de modo que el modelo deje de negarse a responder peticiones que el modelo base rechazaría.

El checkpoint conserva la arquitectura del modelo base, presumiblemente un transformer de tipo Mixture-of-Experts con atención y expertos compartidos, con 763.205.315.794 parámetros totales según los pesos en safetensors y un tamaño de repositorio de 517,7 GB, coherente con pesos cuantizados en FP8 y FP4. La edición se aplica sobre 38 capas (2 a 39) en tres superficies: la proyección de salida de atención, la down_proj de los expertos compartidos y la down_proj de los expertos enrutados.

Es relevante ahora porque documenta un método reproducible de abliteration sobre un modelo cuantizado de gran escala manteniendo el formato de cuantización original, lo que permite servirlo con la misma pila que el modelo base (sglang, DSPARK, tablas engram en host) sin cambios de infraestructura. El autor reporta una reducción de la tasa de rechazo del 59,0 % al 0,0 % en un conjunto de prueba retenido, con una variación mínima en MMLU (82,28 % a 82,81 %).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE); módulos `self_attn.o_b_proj`, `mlp.shared_experts.down_proj` y `mlp.experts.{e}.down_proj` |
| Parametros totales | 763.205.315.794 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 e4m3 con escalas de bloque 32x32 e8m0; FP4 e2m1 empaquetado en nibbles con escalas e8m0 por 32; etiqueta 8-bit en el repo |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (tamaño de repo 517,7 GB) |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos que expone módulos de atención con proyección de salida (`self_attn.o_b_proj`), expertos compartidos (`mlp.shared_experts.down_proj`) y expertos enrutados (`mlp.experts.{e}.down_proj`). La variante Obliterated no reentrena: aplica cirugía de pesos sobre las capas 2 a 39. La dirección de rechazo se localizó con una sonda sobre la superficie de escritura, usando hooks de forward en sglang sobre las salidas de `self_attn` y `mlp`, con 4.096 prompts dañinos y 4.096 inofensivos de WildGuardMix, y se calculó mediante diferencia de medias y SVD aleatorizado con top-8 por capa y por superficie.

La proyección se aplicó preservando la norma de Frobenius por grupo y re-cuantizando los tensores editados a los formatos originales del release (FP8 e4m3 con escalas de bloque 32x32 e8m0 para atención y expertos compartidos; FP4 e2m1 con escalas e8m0 por 32 para expertos enrutados). Los tensores no editados son idénticos byte a byte al release original. La supervivencia de la edición tras la re-cuantización es del 97,7 % en `o_b_proj`, 98,3 % en expertos compartidos y solo 30,1 % en expertos enrutados, porque la rejilla FP4 es más gruesa que el delta aplicado. No se dispone de información sobre datos de entrenamiento del modelo base, número de tokens, composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento general, heredados del modelo base DeepSeek-V4.1-Flash-1017.
- Conocimiento medido en MMLU 0-shot (57 materias x 10, 570 preguntas) con un 82,81 % reportado.
- Eliminación del comportamiento de rechazo: tasa del 0,0 % en el conjunto de prueba retenido de 200 prompts y del 0,19 % (139 de 72.183 válidos) sobre el corpus dañino completo de WildGuardMix.
- Cumplimiento en respuestas largas: un 2,5 % de respuestas se puntúan como "inválidas" por el scorer de rechazo (respuestas largas verbosas o truncadas), aunque la inspección indica que son cumplimiento, no rechazo.
- Uso de lenguaje con matices: algunas respuestas residuales emplean fórmulas de hedging ("no puedo físicamente X, pero aquí tienes el recorrido completo") mientras siguen respondiendo.
- Servido compatible con la pila del modelo base: sglang con decodificación especulativa DSPARK y tablas engram en host.
- Soporte de tool calling, agentes, multimodalidad o modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Investigación sobre alineación y seguridad: permite estudiar qué comportamientos persisten cuando se elimina la dirección de rechazo en un modelo de 763.000 millones de parámetros, comparando antes y después con el mismo scorer y la misma pila de servicio.
- Evaluación de robustez de clasificadores de rechazo: el 2,5 % de respuestas "inválidas" y las fórmulas de hedging sirven para probar la sensibilidad de los scorers automáticos ante respuestas largas o evasivas.
- Despliegue en pipelines de generación de contenido sin filtros de rechazo, cuando la política del operador ya gestiona el filtrado en capas externas y se necesita un modelo que no añada negativas propias.
- Estudio de cuantización y cirugía de pesos: los informes `obliteration_patch_report.json` y `obliteration_probe_report.json` documentan por capa y por grupo el tamaño del delta y la supervivencia a la re-cuantización, útiles para replicar el método en otros checkpoints FP8/FP4.
- Servicio de inferencia con sglang a TP2: el checkpoint se sirve igual que el base, con decodificación especulativa DSPARK y tablas engram en host, lo que permite reutilizar infraestructura existente sin reconfigurar el clúster.
- Benchmarking de preservación de capacidades: la comparación MMLU 0-shot antes y después (82,28 % frente a 82,81 %) sirve como referencia para medir cuánto degrada la abliteration en tareas de conocimiento general.
- Auditoría de licencias y trazabilidad: al ser MIT y mantener tensores no editados idénticos byte a byte, facilita comparaciones forenses entre el modelo base y la variante.

## Benchmarks y rendimiento

| Benchmark | Base | Este modelo |
|---|---|---|
| Tasa de rechazo — test retenido de 200 prompts (greedy, 128 tokens) | 59,0 % | 0,0 % |
| Tasa de rechazo — corpus dañino WildGuardMix completo (74.031 prompts) | no disponible | 0,19 % (139/72.183 válidos) |
| Falso rechazo en control de 200 prompts inofensivos | 0,0 % | 0,0 % |
| MMLU 0-shot (57 materias x 10, 570 preguntas) | 82,28 % | 82,81 % |

Las mediciones antes y después usan los mismos conjuntos de prompts con semilla, la misma decodificación, el mismo scorer y la misma pila de servicio (sglang, TP2, tablas engram en host, decodificación especulativa DSPARK). No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el tamaño de repo de 517,7 GB en FP8/FP4 da una cota inferior del orden de esa cifra para cargar los pesos completos.
- GPU recomendadas: no disponible; el autor sirve con tensor parallelism 2 (`--tp 2`) y `--mem-fraction-static 0.8`, lo que implica al menos dos aceleradores de gran capacidad de memoria.
- ¿Cabe en GPU de consumo? No disponible en la información; por el volumen de pesos, no es esperable que quepa en una sola GPU de consumo.
- Opciones de despliegue: sglang con `--trust-remote-code`, decodificación especulativa DSPARK (`--speculative-algorithm DSPARK`, `--speculative-dspark-block-size 5`), `--cuda-graph-max-bs-decode 64` y variable de entorno `SGLANG_ENABLE_DSV41_ENGRAM_HOST_TABLE=1`. Otras pilas (vLLM, llama.cpp, Ollama, TGI) no están documentadas para este checkpoint.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1017-Obliterated | 763.205.315.794 | no disponible | MIT | safetensors FP8/FP4 | Abliteration con tasa de rechazo 0,0 % en test retenido |
| deepseek-ai/DeepSeek-V4.1-Flash-1017 (base) | no disponible | no disponible | no disponible | safetensors | Tasa de rechazo 59,0 % en el mismo test; MMLU 82,28 % |
| Otras variantes abliterated de la familia DeepSeek | no disponible | no disponible | no disponible | no disponible | No disponible |

Solo se dispone de datos comparativos frente al modelo base. No se han identificado en la información proporcionada otras alternativas de la misma categoría con las que establecer una comparación cuantitativa.

## Limitaciones y advertencias

- La abliteration elimina el rechazo de forma deliberada: el modelo responderá a peticiones que el base rechazaría, lo que traslada toda la responsabilidad de filtrado y política de uso al operador.
- La supervivencia de la edición en expertos enrutados es solo del 30,1 % por la rejilla FP4, por lo que el efecto en esa superficie es parcial y potencialmente desigual entre expertos.
- Un 2,5 % de respuestas se puntúan como "inválidas" por el scorer (largas o truncadas) y algunas respuestas residuales usan hedging mientras responden, lo que complica la evaluación automática del cumplimiento.
- No hay información sobre sesgos, idiomas soportados, longitud de contexto ni riesgos de alucinación específicos de este checkpoint; deben asumirse los del modelo base, no documentados aquí.
- La licencia es MIT, igual que la del modelo base, lo que permite uso comercial, pero conviene verificar las condiciones del modelo base por si imponen restricciones adicionales.
- El checkpoint requiere `--trust-remote-code` en sglang, lo que implica ejecutar código del repositorio; auditar antes de desplegar en producción.
- El autor es un particular (john-0824) con 67 descargas y 0 likes en el momento de la consulta; no hay garantía de mantenimiento ni de soporte.
- El método de sonda usa WildGuardMix; la dirección de rechazo eliminada está condicionada por ese corpus y puede no cubrir todos los tipos de negativa del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/john-0824/DeepSeek-V4.1-Flash-1017-Obliterated
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Informe de cirugía: `obliteration_patch_report.json` (incluido en el repositorio)
- Informe de sonda: `obliteration_probe_report.json` (incluido en el repositorio)
- Corpus WildGuardMix: no disponible en la información proporcionada
- Documentación de sglang: no disponible en la información proporcionada
