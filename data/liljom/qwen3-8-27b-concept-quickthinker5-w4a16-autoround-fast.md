# Liljom/Qwen3.8-27B-Concept-Quickthinker5-W4A16-AutoRound-fast

## Resumen

Qwen3.8-27B-Concept-Quickthinker5-W4A16-AutoRound-fast es un artefacto de investigación publicado por el usuario Liljom que apila dos ediciones de pesos sobre una cuantización int4 del modelo Qwen3.8-27B. La primera edición (Concept, de ConceptCountry) modifica las proyecciones `mlp.down_proj` de varias capas; la segunda (Quickthinker alpha 5, de Reflex Labs) altera filas concretas de `lm_head` y del módulo MTP para reducir la longitud del razonamiento. El resultado se sirve con el stack HyperQwen sobre vLLM con parches propios, pensado para una única RTX 3090.

El modelo parte de la build AutoRound-fast de HyperQwen, que combina los shards 1-6 de la cuantización W4A16 de dbirks con un `lm_head` int4-GPTQ y un módulo MTP draft procedentes de syvai. Sobre esa base se aplican las dos ediciones mediante "delta flips" sobre los pesos cuantizados, preservando las escalas originales. Dos módulos (`L52` y `L56` `mlp.down_proj`) se almacenan en BF16 porque la edición los saca del rango int4.

La relevancia del artefacto es metodológica: el propio autor advierte que es un "research artifact, not a recommendation". En su evaluación privada, esta build piensa un 37 % menos que la base sin editar, pero falla más a menudo la tarea más difícil, reduce la tasa de aceptación de MTP y consume más VRAM y menos caché KV. El autor decidió no adoptarla y servir en su lugar AR+Concept.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3.8) con módulo MTP draft; cuantización W4A16 |
| Parámetros totales | 6.260.690.960 (según safetensors del repo) |
| Parámetros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible (la evaluación se hizo con tope de 32k tokens) |
| Tipos de cuantización | int4 W4A16, group size 128, simétrica, compressed-tensors; `lm_head` int4-GPTQ; L52 y L56 `mlp.down_proj` en BF16 |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (compressed-tensors), servido con vLLM + parches HyperQwen |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer decoder-only de la familia Qwen3.8, con un módulo MTP (multi-token prediction) para decodificación especulativa. Sobre el checkpoint BF16 original se aplicó una cuantización AutoRound int4 W4A16 (group 128, simétrica, formato compressed-tensors) según el paper arXiv:2309.05516. La variante "fast" de HyperQwen sustituye el `lm_head` por uno int4-GPTQ, incorpora un módulo MTP draft y una cabeza draft de 40.960 filas procedentes de syvai.

No se ha realizado entrenamiento adicional: las dos ediciones son modificaciones directas de pesos ("weight edits"). La edición Concept aplica delta flips sobre `layers.{32,34,…,48}.mlp.down_proj.weight_packed` con la fórmula `q_new = clamp(q_p + round(W_concept/s) − round(W_base/s), −8, 7)`, preservando entre el 94 % y el 100 % de la edición por matriz. La edición Quickthinker alpha 5 modifica 12 filas de tokens "hedge" (Double, Could, Another, Wait, Maybe, Perhaps, Hold, Actually, Alternative, Hmm, Alternatively, Potential) en el `lm_head` int4-GPTQ, con fracción preservada p = 0.975 (6.692 flips, 21 clamps), y sincroniza esas mismas filas en `mtp.draft_lm_head`. Los módulos L52 y L56 `mlp.down_proj` se almacenan en BF16 porque la edición lleva una columna muy fuera del rango int4 (en L52, la columna 5247 pasa de norma 0.69 a ~51 con alpha 5); esto añade unos 0,24 GiB de VRAM y reduce la caché KV un 2,7 %.

## Capacidades

- Generación de texto conversacional en inglés.
- Razonamiento multi-paso con modo de "thinking" (etiquetas think), con esfuerzo de razonamiento configurable (low, medium; xhigh no probado).
- Procesamiento image-text-to-text según el pipeline declarado (heredado del modelo base Qwen3.8-27B).
- Decodificación especulativa mediante módulo MTP con k = 4.
- Reducción del número de tokens de razonamiento respecto a la base (hasta −37 % en la evaluación del autor).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según la model card.

## Casos de uso

- Evaluación de técnicas de edición de pesos: sirve como caso de estudio reproducible de cómo dos ediciones independientes sobre tensores disjuntos se combinan (o no) en un checkpoint cuantizado, con métricas de tokens de razonamiento, latencia y tasa de aceptación MTP.
- Investigación sobre reducción de "overthinking": permite medir el efecto de Quickthinker alpha 5 sobre la longitud del razonamiento en tareas duras, comparando con la base AR y con AR+Concept.
- Despliegue en una única RTX 3090: el stack HyperQwen con vLLM y parches MTP está pensado para servir el modelo en una GPU de 24 GB, útil para prototipos de inferencia local.
- Análisis de cuantización mixta: el uso de BF16 para L52 y L56 frente a int4 en el resto permite estudiar el impacto de mantener capas sensibles en precisión alta sobre calidad y consumo de VRAM.
- Estudio de decodificación especulativa: la caída de la tasa de aceptación MTP (0.651 → 0.620) al aplicar Quickthinker es un dato relevante para quienes investigan la interacción entre edición de pesos y draft heads.
- Referencia para pipelines de weight editing: el repositorio documenta paso a paso la lineage y las fórmulas de delta flip, lo que facilita replicar el procedimiento en otros checkpoints AutoRound.

## Benchmarks y rendimiento

Evaluación privada del autor: una RTX 3090, vLLM con MTP (k = 4), esfuerzo de razonamiento medium, 4 tareas duras × 4 semillas (16 llamadas por build). AR = base AutoRound-fast sin editar.

| Métrica | AR | AR+Concept | AR+Concept+QT5 (este) |
|---|---|---|---|
| Tokens de razonamiento (suma) | 164.805 | 119.857 | 103.322 (−37 % / −14 %) |
| Tiempo de pared (suma) | 2.810 s | 2.040 s | 1.746 s (−38 % / −14 %) |
| Tareas duras superadas de 16 / score medio | 13 / 0.868 | 12 / 0.913 | 11 / 0.798 |
| Tarea más difícil (H3b) superadas de 4 / score | 3 / 0.750 | 3 / 0.983 | 2 / 0.523 |
| Tope 32k, respuesta vacía | 1 | 0 | 1 |
| Tasa de aceptación MTP | 0.651 | 0.658 | 0.620 |
| Caché KV (tokens) | 225.046 | 225.046 | 219.065 |

A esfuerzo low (suite completa de 94 llamadas, 2 ejecuciones por build frente a AR+Concept), QT5 sobre Concept no acortó claramente el razonamiento (tier duro −2 %, dispersión entre ejecuciones ±10 %), la decodificación fue un 4-9 % más lenta y la aceptación MTP bajó de 0.738 a 0.712. El autor indica que el modelo base upstream fue evaluado en GSM8K, MATH-500 y MMLU-Pro, pero no se publican cifras concretas en la información disponible.

## Requisitos de hardware

- VRAM estimada: el repo ocupa 16,1 GB en safetensors; el autor indica un coste adicional de ~0,24 GiB por los dos módulos en BF16, lo que sitúa el consumo en torno a los 16-17 GB de pesos, más caché KV y overhead del runtime.
- GPU recomendada: RTX 3090 (24 GB), que es el objetivo declarado del stack HyperQwen. No se documentan pruebas en A100, H100 ni RTX 4090.
- Cabe en GPU consumer: sí, en RTX 3090 según el autor; en GPUs de 16 GB o menos no hay datos.
- Despliegue: vLLM con los parches de HyperQwen (incluido el parche de vocabulario del draft MTP). vLLM sin esos parches no está probado. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: en la evaluación del autor, 16 llamadas sumaron 1.746 s en la build QT5 frente a 2.040 s en AR+Concept y 2.810 s en AR, con decodificación un 4-9 % más lenta a esfuerzo low.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Este modelo (AR+Concept+QT5) | 6.260.690.960 | no disponible | apache-2.0 | Pensamiento reducido, peor score en tarea difícil, MTP y KV degradados |
| AR+Concept (build previa del mismo autor) | mismo base | no disponible | apache-2.0 | La build que el autor sí adopta: −27 % de pensamiento sin coste de calidad, MTP ni KV |
| AR (AutoRound-fast de HyperQwen) | mismo base | no disponible | apache-2.0 | Base sin editar: más tokens de razonamiento, mejor score en H3b, mejor MTP |
| Qwen3.8-27B (BF16 original) | no disponible | no disponible | apache-2.0 | Modelo de referencia sin cuantizar |

No se dispone de comparación con modelos de otras familias en la información proporcionada.

## Limitaciones y advertencias

- El propio autor lo etiqueta como "research artifact, not a recommendation": no lo adoptó para servir.
- La evaluación se basa en 16 llamadas puntuadas por build a temperatura 1.0; una diferencia de una llamada no es concluyente.
- No probado a esfuerzo xhigh; el upstream solo evaluó en GSM8K, MATH-500 y MMLU-Pro.
- Peor rendimiento en la tarea más difícil (H3b: 2 de 4 frente a 3 de 4 en las otras builds) y score medio inferior (0.798 frente a 0.868 y 0.913).
- Coste en VRAM (~+0,24 GiB por los módulos BF16) y reducción de caché KV (−2,7 %).
- Menor tasa de aceptación MTP (0.620), lo que penaliza la decodificación especulativa.
- Solo inglés; sin datos sobre tool calling, agentes o capacidades multilingües.
- Requiere los parches de HyperQwen sobre vLLM; el despliegue con vLLM estándar no está probado.
- Riesgo de alucinación y sesgos: no documentados específicamente en la información disponible, aunque se heredan los del modelo base Qwen3.8-27B.
- Licencia Apache-2.0 permite uso comercial, pero las ediciones de pesos y la dependencia de parches de serving deben verificarse antes de producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Liljom/Qwen3.8-27B-Concept-Quickthinker5-W4A16-AutoRound-fast
- Modelo base de la cuantización: https://huggingface.co/dbirks/Qwen3.8-27B-W4A16-AutoRound
- Build previa AR+Concept: https://huggingface.co/Liljom/Qwen3.8-27B-Concept-W4A16-AutoRound-fast
- Edición Concept: https://huggingface.co/ConceptCountry/qwen-concept-27b
- Edición Quickthinker: https://huggingface.co/scar-ai/Qwen3.8-27B-Quickthinker
- Variante fast de HyperQwen: https://huggingface.co/syvai/qwen3.8-27b-3090-fast-variant
- Modelo original: https://huggingface.co/Qwen/Qwen3.8-27B
- Repositorio HyperQwen: https://github.com/syv-ai/HyperQwen
- Informe completo de evaluación: https://claude.ai/artifact/SscXkuciQGhHpgwhWqoGBz
- Paper de AutoRound: https://arxiv.org/abs/2309.05516
