# haiping/Qwen3-Reranker

## Resumen

Qwen3-Reranker (publicado por el usuario haiping) es un ajuste fino del modelo Qwen/Qwen3-Reranker-0.6B, un reranker basado en la familia Qwen3 con 595.776.512 parámetros. El modelo se ha especializado en una tarea vertical muy concreta: emparejar una nueva solicitud de reparación doméstica residencial con órdenes de trabajo históricas. Resuelve el problema de recuperación semántica en el dominio de mantenimiento del hogar, donde el vocabulario técnico y las descripciones ambiguas de los clientes dificultan el matching directo.

El ajuste cubre tres tipos de petición: recuperar registros con el mismo tipo de problema, excluir problemas descartados explícitamente y razonar sobre condiciones que relacionan estancias o elementos. Los dominios abarcan fontanería, climatización, electrodomésticos, carpintería, cubiertas, piscinas y control de plagas, entre otros.

Es relevante porque demuestra cómo un reranker pequeño (0,6B) puede especializarse mediante LoRA con datos sintéticos y superar a su modelo base en una tarea de negocio concreta, manteniendo la licencia Apache-2.0 y el formato estándar de Hugging Face para despliegue directo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), adaptado como reranker con cabeza de clasificación binaria sobre logits `[no, yes]` |
| Parametros totales | 595.776.512 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (safetensors); FP8 con proyecciones MLP down en BF16 para el motor velox |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16), formato velox (`.vi`) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-Reranker-0.6B, un transformer decoder-only de la familia Qwen3 configurado para ranking de texto. La puntuación se obtiene como P("yes") a partir de los logits `[no, yes]` del último token, siguiendo el formato de prompt del modelo base. La instrucción de entrenamiento fue: "Given a description, retrieve past records about the same subject with the same kind of issue". La query se formatea como "New request: ..." y el documento como "Request: ... | Technician: ...".

El ajuste se realizó con LoRA (r = 16, alpha = 32) sobre las proyecciones q, k, v, o, gate, up y down, con los pesos base congelados. Se usaron LR 2e-4, batch 32, 1,2 épocas y 99.337 pares. El adaptador se fusionó y los pesos publicados son una interpolación `base + 0.5 * (fine-tuned - base)`, que conserva la mayor parte de la ganancia de dominio con menor pérdida en recuperación general. Los datos son exclusivamente sintéticos, generados a partir de una taxonomía de 52 ítems y 249 tuplas (ítem, fallo, causa), con órdenes de trabajo y formulaciones de solicitud variadas, incluyendo casos donde el síntoma reportado difiere del hallazgo del técnico. Se añadieron filas de destilación para preservar las puntuaciones del modelo base en pares sin etiquetar y se eliminaron solicitudes con Jaccard ≥ 0,6 respecto a las descripciones de evaluación. No se usaron datos de clientes.

## Capacidades

- Ranking de pares (query, documento) en el dominio de reparaciones domésticas y órdenes de trabajo.
- Recuperación de registros con el mismo tipo de problema ("retrieve").
- Exclusión de problemas descartados explícitamente ("exclude").
- Razonamiento sobre condiciones relacionales entre estancias o elementos ("reason").
- Cobertura de dominios: inodoros, grifos, HVAC, calderas, conductos de aire, calentadores de agua, piscinas, puertas, ventanas, puertas de garaje, tejados, canalones, interior y exterior, armarios, electrodomésticos (frigorífico, lavadora, secadora, lavavajillas, horno, microondas), control de plagas y limpieza.
- Cobertura de tipos de orden: inspección, reparación, mantenimiento y sustitución.
- Puntuación calibrada con umbral recomendado de 0,3 sobre P(yes).
- Integración en rutas de recuperación de texto completo junto a un modelo de chat de 27B que juzga los candidatos superiores en retrieve y reason.
- No se documentan capacidades de generación de texto libre, tool calling ni agentes; el modelo es un reranker puro.

## Casos de uso

- Enrutamiento de solicitudes de reparación: dado un ticket nuevo de un cliente, el modelo puntúa órdenes históricas y devuelve las más similares para que el técnico consulte precedentes. Adecuado por su entrenamiento específico en "retrieve" y su umbral calibrado de 0,3.
- Filtrado de diagnósticos descartados: cuando el cliente indica "fuga en el baño, no del inodoro", el modelo aplica la lógica de "exclude" para no recuperar órdenes de inodoro y sí de otras causas. La tasa de acierto en exclude sube de 0,52 en el base a 0,92 en este ajuste.
- Detección de causas raíz cruzadas: para peticiones del tipo "problema en una habitación causado por un elemento en otra", el modelo activa la etiqueta "reason". En producción se recomienda combinarlo con un modelo mayor que juzgue los candidatos, según la propia model card.
- Asistencia a técnicos en campo: integrado en una aplicación móvil que, tras la descripción del cliente, muestra las cinco órdenes más relevantes con su técnico y resolución, reduciendo el tiempo de diagnóstico.
- Priorización de mantenimiento preventivo: al puntuar solicitudes contra el histórico de mantenimiento e inspección, el modelo permite agrupar casos por ítem y fallo para planificar visitas.
- Construcción de un motor de búsqueda interno sobre el histórico de órdenes: el reranker actúa como segunda etapa tras un retriever léxico o denso, mejorando la precisión del top-k en un corpus de 450 órdenes sintéticas.
- Evaluación de calidad de datos: al puntuar pares (solicitud, orden) se pueden detectar órdenes mal etiquetadas o descripciones de cliente atípicas que no encajan con la taxonomía.

## Benchmarks y rendimiento

Evaluación del reranker solo, PyTorch BF16, precisión con umbral 0,3, conjunto held-out (40 descripciones, 492 pares):

| Modelo | retrieve | exclude | reason |
|---|---|---|---|
| Qwen3-Reranker-0.6B | 0.81 | 0.52 | 0.81 |
| este modelo | 0.84 | 0.92 | 0.83 |

Ruta de texto completo (reranker + modelo de chat de 27B que juzga los candidatos superiores para retrieve y reason; las exclusiones usan solo el reranker):

| | held-out | dev |
|---|---|---|
| reranker base en la misma ruta | 0.789 | 0.879 |
| este modelo | 0.892 | 0.912 |

Recuperación en dominio general, nDCG@10 sobre 50 queries, rerankeando pools juzgados por humanos:

| | SciFact | NFCorpus | DuRetrieval |
|---|---|---|---|
| Qwen3-Reranker-0.6B | 0.733 | 0.329 | 0.945 |
| este modelo | 0.713 | 0.329 | 0.924 |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,2 GB en BF16 (595,8 M parámetros × 2 bytes) más overhead de activaciones y tokenizer; en FP8, alrededor de 0,6 GB para los pesos cuantizados con las proyecciones MLP down en BF16.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para BF16 en lotes pequeños; A100, H100 o L40S para despliegues de alto throughput con lotes grandes.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4080, RTX 4090 y GPUs integradas con suficiente memoria compartida para lotes pequeños.
- Opciones de despliegue: transformers (formato safetensors, drop-in del modelo base), motor velox mediante `velox import-qwen3-reranker` con el fichero `.vi`, y servidores compatibles con la API de transformers (endpoints_compatible según los tags).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| este modelo (haiping/Qwen3-Reranker) | 595,8 M | no disponible | retrieve 0,84 / exclude 0,92 / reason 0,83 (held-out) | Apache-2.0 | Hugging Face |
| Qwen/Qwen3-Reranker-0.6B | 595,8 M | no disponible | retrieve 0,81 / exclude 0,52 / reason 0,81 (held-out) | Apache-2.0 | Hugging Face |
| Ruta con modelo de chat de 27B (referencia de la model card) | no disponible | no disponible | 0,789 held-out / 0,879 dev con reranker base | no disponible | no disponible |

La comparativa con rerankers de propósito general de otros fabricantes (por ejemplo, de la familia BGE o Cohere Rerank) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Los datos de entrenamiento y evaluación son sintéticos; las formulaciones reales de clientes pueden diferir y degradar el rendimiento.
- El conjunto held-out de "reason" es pequeño (12 descripciones con 35 positivos), por lo que la métrica de razonamiento tiene alta incertidumbre.
- El matching por causa raíz compartida con síntomas distintos sigue siendo el caso más débil para un reranker de 0,6B; la model card recomienda que un modelo mayor juzgue esas peticiones en producción.
- La recuperación en dominio general se degrada ligeramente respecto al base: SciFact baja de 0,733 a 0,713 y DuRetrieval de 0,945 a 0,924. No debe usarse como reranker generalista sin evaluar.
- Riesgo de alucinación no aplica en sentido generativo (el modelo solo puntúa), pero sí de falsos positivos en el ranking cuando la solicitud es ambigua.
- Sesgos conocidos: no documentados; al entrenarse con datos sintéticos generados desde una taxonomía cerrada de 52 ítems, puede no generalizar a ítems o fallos fuera de esa taxonomía.
- Licencia Apache-2.0, permite uso comercial sin restricciones adicionales más allá de las del modelo base.
- El repositorio tiene muy pocas descargas (37) y ningún "like", lo que sugiere escasa validación comunitaria independiente.
- El modelo se publicó en diciembre de 2026 según los metadatos; verificar la vigencia de los artefactos antes de integrarlos en producción.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/haiping/Qwen3-Reranker)
- [Modelo base Qwen/Qwen3-Reranker-0.6B](https://huggingface.co/Qwen/Qwen3-Reranker-0.6B)
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información proporcionada.
