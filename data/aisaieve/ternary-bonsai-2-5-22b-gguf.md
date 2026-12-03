# Aisaieve/Ternary-Bonsai-2.5-22B-GGUF

## Resumen

Ternary Bonsai 2.5 22B GGUF es un derivado estructural del modelo Ternary Bonsai 2.5 27B de Prism ML, publicado por el usuario Aisaieve. Se trata de un recorte por profundidad: se eliminan 12 de los 64 bloques del transformer original y se renumeran los tensores supervivientes sin reentrenar, destilar ni recuantizar. El resultado conserva los pesos ternarios, las escalas de grupo 128 y la base de Hadamard por bloques exactamente como los distribuyó Prism ML, pero con 22.320 millones de parámetros y un fichero de 4,63 GiB.

El modelo emplea una arquitectura híbrida de atención con 14 capas de atención completa y 38 capas de atención lineal gated-DeltaNet, con una longitud de contexto declarada de 262.144 tokens. Está empaquetado en formato GGUF para llama.cpp con cuantización ternaria de 1,75 bits por peso, lo que permite inferencia en GPUs de consumo con 8 GB de VRAM. Según la model card, alcanza 36,13 tokens por segundo en decodificación sobre la GPU de portátil de 8 GB empleada en las mediciones.

La relevancia de esta ficha radica en que documenta un compromiso explícito entre tamaño y capacidad: frente al modelo profesor de 64 bloques, este recorte retiene el 87,5 % de HellaSwag y el 83,2 % de MMLU, con una pérdida de 12,0 puntos porcentuales en MMLU. Es una opción agresiva dentro de la zona aprobada por perplejidad, pensada para despliegues en dispositivo donde 0,32 GiB y unos 1,4 t/s adicionales importan más que 12 puntos de MMLU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido: 14 capas de atención completa + 38 capas de atención lineal gated-DeltaNet (52 bloques de 64) |
| Parametros totales | 22.318.756.160 (22,32 B, incluidos 2,54 B de embedding y lm_head) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 262.144 tokens (techo declarado, sin longitud ejecutable garantizada) |
| Tipos de cuantizacion | Ternaria g128 en base de Hadamard por bloques, 1,75 bits por peso (PTQ1_0) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |
| Modelo base | prism-ml/Ternary-Bonsai-2.5-27B-gguf |
| Bloques eliminados | 9, 10, 14, 15, 16, 17, 28, 29, 30, 31, 32, 33 |
| Tamano de fichero | 4,63 GiB (4.971.940.192 bytes) |
| Torre de vision | Genérica, compatible con cualquier mmproj de la familia 2.5 27B |
| LoRA compatible | Ternary-Bonsai-2.5-22B-Uncensored-LoRA.gguf |

## Arquitectura y entrenamiento

El modelo es un transformer híbrido que combina atención completa con atención lineal. De los 52 bloques supervivientes, 14 usan atención completa y 38 usan gated-DeltaNet, un mecanismo de atención lineal recurrente. La derivación es puramente estructural: se eliminan todos los tensores `blk.N.*` de los 12 bloques seleccionados, se renumeran los bloques restantes de forma contigua, se ajusta la clave `qwen35.block_count` a 52, se reconstruye la lista `prism.hadamard.weight_names` y se escribe explícitamente `qwen35.attention.recurrent_layers`. No se tocan `token_embd.weight`, `output_norm.weight`, `output.weight` ni las tablas de signos de Hadamard, que se indexan por anchura del tensor y no por nombre de peso, por lo que la renumeración no las altera.

No hubo reentrenamiento, destilación ni recuantización: cada tensor superviviente se copia byte a byte del fichero `Ternary-Bonsai-2.5-27B-PTQ1_0.gguf` original de 64 bloques y 26,90 B de parámetros. La selección de los 12 bloques a eliminar se ancló en perplejidad sobre wikitext-2 mediante una ablación completa de 64 capas y un barrido de profundidad de 8 a 24 capas eliminadas bajo cuatro estrategias de selección. La propia model card advierte que ese anclaje es evidencia débil: la curva de perplejidad solo se inflexiona entre 12 y 14 capas eliminadas, mientras que el daño medible en capacidades ya aparece con 8 capas (HellaSwag −4,75 pp, p = 3,5e-4 tras corrección de Holm). La perplejidad lanza la alarma entre 4 y 6 capas más tarde que la capacidad, y las 12 eliminaciones se sitúan en el último punto antes de la inflexión.

## Capacidades

- Generación de texto conversacional en inglés.
- Razonamiento y conocimiento general, con retención del 83,2 % de MMLU del profesor.
- Comprensión de sentido común y continuación de texto, con retención del 87,5 % de HellaSwag.
- Soporte de visión mediante una torre mmproj genérica de la familia 2.5 27B, sin modificar, que sirve tanto para el 27B como para el 24B y el 22B.
- Compatibilidad con LoRA específica del autor (variante Uncensored) para ajuste fino.
- Inferencia en dispositivo gracias a la cuantización ternaria de 1,75 bits y al tamaño de 4,63 GiB.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según la model card.
- Modo thinking, audio u otras capacidades especiales: no disponible en la información proporcionada.

## Casos de uso

- Despliegue en portátiles con GPU de 8 GB: el fichero de 4,63 GiB cabe en VRAM de consumo y permite ejecutar un modelo de 22 B de parámetros con decodificación a 36,13 t/s, adecuado para asistentes locales sin conexión.
- Prototipado rápido de aplicaciones conversacionales: la licencia Apache 2.0 y el formato GGUF permiten integrar el modelo en llama.cpp sin fricción legal ni conversión adicional, ideal para validar flujos de chat antes de escalar a modelos mayores.
- Procesamiento de documentos largos en inglés: el techo declarado de 262.144 tokens permite alimentar contratos, informes o transcripciones extensas, aunque la model card no garantiza una longitud ejecutable real y conviene validar el comportamiento en la ventana efectiva.
- Aplicaciones de visión-lenguaje en dispositivo: al aceptar cualquier mmproj de la familia 2.5 27B, se puede reutilizar la torre de visión existente para tareas de descripción de imágenes o extracción de información visual en entornos con recursos limitados.
- Ajuste fino ligero con LoRA: la existencia de una LoRA compatible del mismo autor facilita adaptar el modelo a dominios específicos sin reentrenar los 22 B de parámetros, manteniendo el empaquetado ternario.
- Evaluación comparativa de técnicas de poda: investigadores que estudien pruning estructurado pueden usar este modelo como referencia reproducible, ya que la model card documenta los 22 variantes de poda y los criterios de selección de bloques.
- Generación de texto de bajo coste en producción: para tareas donde 12 puntos de MMLU menos son aceptables a cambio de menor huella de memoria y mayor velocidad, el modelo ofrece un punto de operación intermedio entre el 24B y el 27B de la familia.

## Benchmarks y rendimiento

| Benchmark | Ternary Bonsai 2.5 22B | Profesor 64 bloques (27B) | Retencion |
|---|---|---|---|
| MMLU | 59,4 % | 71,4 % (implícito) | 83,2 % |
| HellaSwag | 66,3 % | 75,8 % (implícito) | 87,5 % |
| Perplejidad (512 tokens) | −4,8 % respecto al profesor | referencia | — |
| Perplejidad (2048 tokens) | −5,9 % respecto al profesor | referencia | — |
| Decodificacion | 36,13 t/s | no disponible | — |

Los valores del profesor se derivan de los porcentajes de retención declarados en la model card (83,2 % de MMLU y 87,5 % de HellaSwag), no de una tabla explícita de resultados absolutos del modelo base. La model card indica que la variante de 24B retiene el 93,7 % de HellaSwag y el 95,0 % de MMLU, de modo que los últimos cuatro bloques eliminados cuestan 8,4 puntos de MMLU, más del doble que los ocho anteriores. No se han publicado resultados de otros benchmarks (HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4,63 GiB de pesos más overhead de contexto y caché KV; la model card no desglosa el consumo total con contexto largo.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM; las mediciones se realizaron en una GPU de portátil de 8 GB.
- Cabe en GPU de consumo: sí, en tarjetas de 8 GB o más, como la gama RTX 4060/4070 en portátil o RTX 3060/4060 en escritorio.
- Opciones de despliegue: llama.cpp (librería declarada), con compatibilidad de endpoints indicada en los tags; vLLM, TGI u Ollama no se mencionan explícitamente en la información disponible.
- Latencia y throughput: 36,13 t/s en decodificación sobre la GPU de 8 GB empleada para las mediciones; no se proporcionan datos de prefill ni de latencia por token.
- Contexto largo: la model card no reclama una longitud ejecutable y remite a la sección de VRAM y contexto, por lo que el techo de 262.144 tokens debe validarse empíricamente según la memoria disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Bloques | Contexto | MMLU | HellaSwag | Licencia | Formato |
|---|---|---|---|---|---|---|---|
| Ternary Bonsai 2.5 22B (este) | 22,32 B | 52 de 64 | 262.144 | 59,4 % | 66,3 % | Apache 2.0 | GGUF ternario 1,75 bits |
| Ternary Bonsai 2.5 24B | no disponible | 56 de 64 (8 eliminados) | 262.144 | no disponible (retencion 95,0 %) | no disponible (retencion 93,7 %) | Apache 2.0 | GGUF ternario 1,75 bits |
| Ternary Bonsai 2.5 27B | 26,90 B | 64 de 64 | 262.144 | 71,4 % (implícito) | 75,8 % (implícito) | Apache 2.0 | GGUF ternario 1,75 bits |

La comparativa se limita a la propia familia porque la información proporcionada no incluye datos de modelos externos comparables. El 24B se presenta en la model card como la recomendación por defecto, con mejor retención de capacidades a cambio de 0,32 GiB adicionales y unos 1,4 t/s menos de decodificación. El 27B es el profesor y la referencia de máxima capacidad dentro de la familia.

## Limitaciones y advertencias

- Es un derivado comunitario, no una versión oficial de Prism ML: no está respaldado por el autor original ni constituye un tamaño oficial de 22B.
- La pérdida de capacidad es sustancial: 12,0 puntos de MMLU y 9,5 puntos de HellaSwag respecto al profesor, con un coste desproporcionado en los últimos cuatro bloques eliminados (8,4 puntos de MMLU).
- La selección de bloques se ancló en perplejidad, una evidencia que la propia model card califica de débil; el daño en capacidades aparece antes que la señal de perplejidad, y las 12 eliminaciones se sitúan en el borde de la zona segura según PPL, no con margen.
- Riesgo de alucinación: no cuantificado en la información disponible, pero esperable en un modelo con conocimiento reducido respecto al profesor.
- Limitación de idioma: solo inglés declarado, sin soporte multilingüe documentado.
- Contexto: el techo de 262.144 tokens es declarado y no se reclama una longitud ejecutable; el comportamiento en ventanas largas debe validarse.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero al ser un derivado conviene verificar las condiciones del modelo base y de la torre de visión mmproj utilizada.
- La model card advierte que las afirmaciones de capacidad de la v1 se basaron en perplejidad y se retiraron en la v2; las cifras actuales provienen de evaluación downstream emparejada.
- El rendimiento de 36,13 t/s corresponde a una GPU de portátil concreta de 8 GB y no debe extrapolarse sin medir en el hardware objetivo.

## Enlaces

- Hugging Face: https://huggingface.co/Aisaieve/Ternary-Bonsai-2.5-22B-GGUF
- Modelo base: https://huggingface.co/prism-ml/Ternary-Bonsai-2.5-27B-gguf
- Variante 24B: https://huggingface.co/Aisaieve/Ternary-Bonsai-2.5-24B-GGUF
- LoRA compatible: https://huggingface.co/Aisaieve/Ternary-Bonsai-2.5-22B-Uncensored-LoRA-GGUF
- Paper de referencia (arXiv:2406.11717): https://arxiv.org/abs/2406.11717
