# calebt9990/sentinel-curator-222m-a70m-c1

## Resumen

Sentinel-Curator-222M-A70M-C1 es un modelo de clasificación y puntuación de calidad de datos de preentrenamiento, desarrollado por el usuario independiente calebt9990. No es un modelo generativo: se trata de un cabezal de regresión construido sobre el backbone causal SentinelLooped-MoE-222M-A70M, al que se le ha eliminado el `lm_head`, se le ha preservado la atención causal y se le ha añadido un cabezal de regresión `concat[masked_mean, last_nonpad]`. Su función es puntuar cualquier documento en una escala de 0 a 10 sobre cinco ejes de calidad educativa y de razonamiento.

El modelo resuelve un problema concreto del pipeline de curación de corpus: decidir qué documentos aportan densidad de razonamiento y conocimiento frente a texto de baja utilidad, antes de entrenar un LM. Según la model card, alcanza un AUROC de 0,9786 en la detección fuera de distribución de documentos de alto valor intelectual y un Spearman de 0,9469 frente a ModernBERT-149M en 800 documentos no vistos, con un throughput de 63,5 documentos por segundo en una RTX 3060 con `bs=32`.

La arquitectura es un transformer MoE con bucles (looped transformer) de 222,5 millones de parámetros totales y 70 millones activos, distribuido con licencia Apache-2.0 y pesos en safetensors. Su ventana efectiva es de solo 768 tokens (3.200 caracteres), lo que condiciona fuertemente su ámbito de aplicación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con bucles (looped transformer), backbone causal con cabezal de regresión |
| Parametros totales | 222.568.389 |
| Parametros activos | 70M (aproximado, segun nomenclatura A70M) |
| Longitud de contexto | 768 tokens (3.200 caracteres) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (custom_code, requiere `trust_remote_code=True`) |

## Arquitectura y entrenamiento

El modelo parte del backbone preentrenado SentinelLooped-MoE-222M-A70M, un transformer de mezcla de expertos con mecanismo de bucles iterativos (looped transformer). Para esta variante de curador se elimina el `lm_head` generativo, se conserva la atención causal y se añade un cabezal de regresión que concatena el pooling enmascarado medio (`masked_mean`) con el último token no padding (`last_nonpad`). La inferencia admite un parámetro `num_loops` (K), evaluándose con K=1 y K=3; K=3 mejora la calidad de las puntuaciones a costa de throughput.

El entrenamiento se realizó sobre aproximadamente 13.000 documentos en inglés etiquetados por un profesor (teacher-labeled), con composición de STEM, matemáticas, código y web. El modelo puntúa cinco ejes: `reasoning_depth`, `knowledge_importance`, `procedural_transfer`, `signal_density` y `overall_iq_utility`. Requiere el formato `[TRACK]\n<texto>`, gestionado automáticamente por `score_texts()`, y dispone de la opción `strip_latex=True` para eliminar preámbulos LaTeX que deprimen las puntuaciones. No se detalla en la información disponible si hubo RLHF, DPO ni el número exacto de tokens de entrenamiento.

## Capacidades

- Puntuación de calidad de documentos en escala 0-10 sobre cinco ejes independientes.
- Clasificación de densidad de razonamiento y utilidad educativa para curación de corpus de preentrenamiento.
- Detección fuera de distribución de documentos de alto valor intelectual (AUROC 0,9786).
- Ranking y filtrado de corpus por eje o por puntuación global.
- Soporte de modo cascada junto al modelo rápido de etapa 1 `sentinel-curator-34m-a19m-c1`.
- Procesamiento por lotes con throughput medido de 155,5 docs/s (K=1) y 63,5 docs/s (K=3) en RTX 3060.
- No soporta tool calling, agentes, visión, audio ni generación de texto: es exclusivamente un regresor de calidad.
- Capacidad multilingüe limitada al inglés; texto en otros idiomas no está calibrado.

## Casos de uso

- Curación de corpus de preentrenamiento: puntuar millones de documentos web y filtrar por `overall_iq_utility` antes de entrenar un LM, reduciendo el ruido y el texto de baja densidad.
- Selección de datos STEM y matemáticos: usar el eje `reasoning_depth` para priorizar explicaciones paso a paso frente a enunciados sueltos o stubs de una línea.
- Cascada de filtrado a gran escala: ejecutar primero el modelo de 34M en etapa 1 y reservar el de 222M con K=3 para la reordenación final de los documentos más prometedores, optimizando coste por documento.
- Detección de boilerplate y cabeceras: aplicar `strip_latex=True` y descartar documentos cuyo contenido útil queda por debajo del umbral tras eliminar preámbulos y licencias.
- Construcción de datasets de instrucciones: puntuar candidatos por `procedural_transfer` para quedarse con documentos que enseñan procedimientos transferibles.
- Auditoría de mezclas de datos: comparar la distribución de puntuaciones entre fuentes (arXiv, código, web) para ajustar los pesos de mezcla antes del entrenamiento.
- Investigación sobre calidad de datos: usar el modelo como etiquetador automático en estudios de ablación sobre qué tipo de texto mejora el rendimiento downstream.

## Benchmarks y rendimiento

| Metrica | Sentinel-Curator-222M (K=3) | Sentinel-Curator-222M (K=1) | ModernBERT-base (149M) |
|---|---:|---:|---:|
| Val-1.473 Spearman rho (mayor mejor) | +0,8989 | +0,8828 | +0,9041 |
| Val-1.473 MAE (menor mejor) | 0,3721 | 0,4096 | 0,3776 |
| Val `reasoning_depth` rho (mayor mejor) | +0,9205 | no disponible | +0,9202 |
| External Pile-200 rho (mayor mejor) | +0,9066 | +0,8898 | +0,9133 |
| Blind Human-200 vs Human rho (mayor mejor) | +0,5803 | +0,5942 | +0,5667 |
| OOD High-IQ AUROC (s1K+LIMO vs pile-dedup) | 0,9786 | no disponible | 0,9638 |
| OOD Spearman rho vs ModernBERT (n=800) | +0,9469 | no disponible | +1,0000 |
| Throughput RTX 3060, `bs=32` | 63,5 docs/s | 155,5 docs/s | 101,7 docs/s |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 222,5M de parámetros en fp16 el peso ronda los 0,45 GB, por lo que en la práctica cabe en cualquier GPU consumer con 4 GB o más.
- GPU recomendadas: RTX 3060 (medido a 63,5 docs/s con K=3 y `bs=32`), RTX 4090, A100 y H100 para mayor throughput por lote.
- Cabe en GPU consumer: sí, incluidas RTX 3060, RTX 4060 y superiores.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` (requerido por el código personalizado); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 63,5 docs/s con K=3 y 155,5 docs/s con K=1 en RTX 3060 con `bs=32`; el coste escala con `num_loops`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Spearman val | OOD AUROC | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Sentinel-Curator-222M (K=3) | 222,5M (70M activos) | 768 tokens | +0,8989 | 0,9786 | Apache-2.0 | Hugging Face |
| Sentinel-Curator-34M-A19M-C1 | 34M (19M activos) | no disponible | no disponible | no disponible | Apache-2.0 | Hugging Face (etapa 1 de cascada) |
| ModernBERT-base | 149M | 8.192 tokens (referencia) | +0,9041 | 0,9638 | Apache-2.0 | Hugging Face |

Frente a ModernBERT-base, el curador de 222M pierde ligeramente en Spearman de validación (0,8989 frente a 0,9041) pero gana en AUROC fuera de distribución (0,9786 frente a 0,9638) y en MAE (0,3721 frente a 0,3776). Su ventaja práctica es el coste: 70M activos frente a 149M y una arquitectura pensada para cascada con el modelo de 34M.

## Limitaciones y advertencias

- Ventana capada a 3.200 caracteres (768 tokens): solo se puntúa el inicio de cada documento; el contenido posterior no influye en la puntuación.
- Los preámbulos y cabeceras de boilerplate (por ejemplo, preámbulos LaTeX de arXiv) deprimen las puntuaciones si no se eliminan con `strip_latex=True`.
- No es un filtro de seguridad, toxicidad, PII ni factualidad: mide únicamente densidad educativa y de razonamiento bajo la rúbrica C1; debe combinarse con filtros dedicados de deduplicación, canarios, PII y seguridad.
- Entrenado solo con documentos en inglés (STEM, matemáticas, código y web); las puntuaciones en otros idiomas no están calibradas.
- Los prompts ultracortos de una línea suelen puntuar por debajo de explicaciones completas, lo que puede sesgar el filtrado contra documentos breves pero válidos.
- Requiere el formato `[TRACK]\n<texto>`; llamar a `forward()` con tokens sin formato puede descalibrar las puntuaciones.
- Depende de `trust_remote_code=True`, lo que implica ejecutar código personalizado del repositorio; conviene auditar el código antes de usarlo en producción.
- Licencia Apache-2.0: permite uso comercial, pero el modelo no incluye garantías ni datos de entrenamiento publicados.
- Riesgo de alucinación no aplicable en el sentido generativo, pero sí de calibración errónea fuera de la distribución de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/calebt9990/sentinel-curator-222m-a70m-c1
- Modelo de etapa 1 en cascada: https://huggingface.co/calebt9990/sentinel-curator-34m-a19m-c1
- Repositorio de código y CLI: https://github.com/calebtt/sentinel-looped-moe
