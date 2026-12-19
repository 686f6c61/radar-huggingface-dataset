# BH-Language-AI/evidencegate-ce-v3

## Resumen

EvidenceGate CE v3 es un cross-encoder de 117,6 millones de parámetros desarrollado por BH-Language-AI para verificación de afirmaciones (claim verification) en bosnio. Recibe un par `(claim, evidence)` y devuelve una de tres etiquetas: `entailed`, `contradicted` o `abstain`. Está construido sobre el modelo base `BH-Language-AI/bh-embed-118m-bs` (118M parámetros, 12 capas, dimensión oculta 384), con pooling medio y una cabeza lineal de tres clases.

El modelo se entrena sobre el split de entrenamiento de `BH-Language-AI/evidencegate-bench-v3` (69.968 pares generados por 11 familias programáticas), durante 2 épocas con batch 16, learning rate 2e-5 y longitud máxima 512, en una GPU MI250X (1031 s). Su relevancia radica en que ofrece una señal de abstención explícita (`abstain`) orientada a sistemas de verificación con puerta determinista, aunque su rendimiento fuera de la distribución sintética de entrenamiento presenta limitaciones severas documentadas por el propio autor.

La ficha se basa exclusivamente en la información pública del repositorio de Hugging Face; el modelo tiene 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo BERT (cross-encoder), 12 capas, hidden 384, pooling medio + cabeza lineal de 3 clases |
| Parametros totales | 117.653.760 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (max_length de entrenamiento e inferencia) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; compatible con cuantización estándar de transformers, no documentada por el autor) |
| Idiomas soportados | Bosnio (bs) |
| Licencia | MIT |
| Formato de pesos | safetensors (repo de 1.0 GB; incluye `ce_head.pt` con cabeza y encoder) |

## Arquitectura y entrenamiento

El modelo es un cross-encoder basado en `BH-Language-AI/bh-embed-118m-bs`, un transformer tipo BERT de 118M parámetros con 12 capas y dimensión oculta 384. Sobre la representación del encoder se aplica pooling medio enmascarado por `attention_mask` y una cabeza lineal de tres clases con salida softmax en el orden `entailed`, `contradicted`, `abstain`. La entrada es un par `(claim, evidence)` tokenizado conjuntamente con truncación a 512 tokens.

El entrenamiento se realizó sobre el split de entrenamiento de `BH-Language-AI/evidencegate-bench-v3`: 69.968 pares distribuidos en 11 familias programáticas (`combine`, `date_reorder`, `negation_verb`, `negation_prefix`, `antonym`, `name_swap`, `subtle_num`, `cross_entity_sub`, `plausible_unmentioned`, `relation_unmentioned`, `wrong_evidence`). Se entrenó durante 2 épocas con batch 16, learning rate 2e-5, longitud máxima 512 y una sola GCD (MI250X, 1031 s). No se documenta uso de RLHF, DPO ni datos humanos anotados.

La innovación principal es el diseño de puerta (*gate*) con abstención explícita: el modelo puede rechazar la verificación cuando no hay evidencia suficiente, lo que permite integrarlo como una señal más dentro de un pipeline con comprobaciones deterministas. El autor advierte explícitamente de un problema de generalización estructural: en experimentos *leave-one-family-out* (LOFO), las familias estructurales no generalizan (aciertos de 0,0 % en `combine`, 14 % en `date_reorder`, 6,1 % en `wrong_evidence`), mientras que el resto se mantiene entre 93,9 % y 100 %.

## Capacidades

- Clasificación de pares `(claim, evidence)` en tres clases: `entailed`, `contradicted` y `abstain`.
- Verificación de afirmaciones con detección de evidencia insuficiente o incorrecta (abstención explícita).
- Detección de negaciones (verbal y por prefijo), antónimos, intercambio de nombres y errores numéricos sutiles.
- Detección de evidencia no mencionada o mal emparejada (`plausible_unmentioned`, `relation_unmentioned`, `wrong_evidence`).
- Reordenamiento de fechas y combinación de múltiples evidencias (`combine`, `date_reorder`).
- Salida probabilística calibrada (ECE 0,002 y NLL 0,024 en el split sellado v3, según el autor).
- No dispone de generación de texto, tool calling, capacidades de agente, visión ni audio.
- Soporte multilingüe limitado al bosnio; no se documentan otros idiomas.

## Casos de uso

- Verificación de afirmaciones en artículos de Wikipedia en bosnio: el modelo compara una frase candidata con el pasaje de evidencia recuperado y decide si está respaldada, contradicha o debe abstenerse, integrándose en un pipeline de control de calidad editorial.
- Puerta de abstención en sistemas RAG: tras la recuperación de documentos, el cross-encoder filtra las respuestas generadas por un LLM y bloquea aquellas cuya evidencia no respalde la afirmación (cobertura del 33 % con precisión del 100 % en el split v3, según el autor).
- Detección de contradicciones en bases de conocimiento: al ingerir hechos estructurados, el modelo señala pares `(hecho, fuente)` contradictorios, útil para auditoría de datos antes de publicarlos.
- Control de alucinaciones en asistentes conversacionales en bosnio: como señal adicional a comprobaciones deterministas (existencia de ficheros, rangos numéricos, checksums), el modelo aporta una capa semántica de verificación.
- Validación de resúmenes automáticos: comprobar que cada frase del resumen está respaldada por el texto original, descartando o marcando las no verificables.
- Filtrado de evidencia en pipelines de fact-checking periodístico: priorizar los pasajes que el modelo clasifica como `entailed` antes de la revisión humana.
- Análisis de afirmaciones numéricas y de fechas en documentos administrativos: las familias `subtle_num` y `date_reorder` permiten detectar discrepancias finas en cifras y cronologías.

## Benchmarks y rendimiento

Resultados publicados por el autor en splits sellados de 600 ítems:

| Modelo | v1 sealed acc | v2 sealed acc | v3 sealed acc / macro-F1 | ECE (v3) | NLL (v3) |
|---|---:|---:|---:|---:|---:|
| CE v1 | 99,67 % | 56,67 % | 64,75 % / 63,3 | 0,342 | 1,886 |
| CE v2 | 33,3 % | 100 % | 68,33 % / 67,6 | 0,310 | 2,066 |
| CE v3 (este modelo) | 67,5 % | 95,0 % | 99,5 % / 99,5 | 0,002 | 0,024 |

Precisión por familia en v3 sealed: 0,985–1,000 en las 11 familias.

Perfil de puerta (umbral 0,5 sobre p(entailed), aceptar si pred=entailed):

| Datos | Cobertura | Precisión aceptada | Falso soporte | Recall de abstención | Recall de contradicción |
|---|---:|---:|---:|---:|---:|
| v3 sealed | 33,0 % | 100 % | 0 % | 100 % | 100 % |
| v2 sealed (transferencia) | 31,5 % | 97,4 % | 2,65 % | 100 % | 98,5 % |
| v1 sealed (transferencia) | 2,3 % | 64,3 % | 35,7 % | 100 % | 97,5 % |

Advertencia LOFO (leave-one-family-out) publicada por el autor: al excluir una familia del entrenamiento, la precisión en las filas selladas de esa familia cae a 0,0 % (`combine`), 14 % (`date_reorder`), 6,1 % (`wrong_evidence`) y 82,1 % (`relation_unmentioned`); el resto se mantiene entre 93,9 % y 100 %. El 99,5 % in-distribution no debe interpretarse como calidad de entailment en dominio abierto.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5 GB en fp32 (117,6M parámetros × 4 bytes) más el overhead de activaciones; en fp16/bf16 alrededor de 0,25 GB; en cuantización de 8 bits unos 0,12 GB.
- GPU recomendadas: cualquier GPU con al menos 1–2 GB de VRAM libre; el autor entrenó en una MI250X, pero la inferencia cabe holgadamente en GPUs consumer.
- Cabe en GPU consumer: sí, en cualquier RTX (incluso modelos de gama baja como RTX 3050 o GTX 1650) y en CPU.
- Opciones de despliegue: `transformers` (con `use_kernels=False` según el ejemplo del autor), `text-embeddings-inference` (tag incluido en el repo), endpoints compatibles de Hugging Face. No se documenta soporte de llama.cpp, Ollama ni vLLM.
- Latencia y throughput estimados: no disponibles; el autor solo reporta 1031 s de entrenamiento en una GCD MI250X para 2 épocas con 69.968 pares.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EvidenceGate CE v3 | 117,6M | 512 tokens | Cross-encoder de verificación en bosnio | MIT | Hugging Face (0 descargas) |
| BH-Language-AI/bh-embed-118m-bs | 118M | No disponible | Embeddings bi-encoder en bosnio (modelo base) | No disponible | Hugging Face |
| CE v1 | No disponible | 512 tokens (inferido del benchmark) | Cross-encoder de verificación en bosnio | No disponible | No disponible |
| CE v2 | No disponible | 512 tokens (inferido del benchmark) | Cross-encoder de verificación en bosnio | No disponible | No disponible |

No se dispone de información sobre modelos comparables de otros autores para verificación de afirmaciones en bosnio. Los datos de CE v1 y CE v2 provienen de la tabla comparativa del propio autor.

## Limitaciones y advertencias

- El benchmark de entrenamiento y evaluación es sintético y basado en plantillas; el rendimiento de 99,5 % refleja la distribución programática, no la calidad de entailment en dominio abierto.
- Los experimentos LOFO muestran que las familias estructurales (`combine`, `date_reorder`, `wrong_evidence`) no generalizan cuando se excluyen del entrenamiento; el modelo no debe usarse como único juez en producción.
- Dominio limitado a Wikipedia en bosnio; la transferencia a otros dominios requiere calibración.
- La cobertura de la puerta es baja (33,0 % en v3 sealed): el modelo se abstiene en dos tercios de los casos, lo que puede ser conservador en exceso para algunas aplicaciones.
- En transferencia a v1 sealed, la precisión aceptada cae al 64,3 % con un 35,7 % de falso soporte; no se recomienda su uso sin recalibración en distribuciones alejadas del entrenamiento.
- Soporte exclusivo de bosnio; no se documentan capacidades multilingües.
- Riesgo de alucinación no aplica en sentido generativo (es un clasificador), pero sí existe riesgo de clasificaciones incorrectas por sobreajuste a plantillas.
- Licencia MIT: permite uso comercial sin restricciones documentadas, aunque el autor recomienda usarlo como una señal más detrás de comprobaciones deterministas.
- El modelo tiene 0 descargas y 0 likes en el Hub; no hay evidencia de uso en producción por terceros.

## Enlaces

- Hugging Face: https://huggingface.co/BH-Language-AI/evidencegate-ce-v3
- Modelo base: https://huggingface.co/BH-Language-AI/bh-embed-118m-bs
- Dataset de entrenamiento: `BH-Language-AI/evidencegate-bench-v3` (referenciado en la model card; URL no proporcionada explícitamente)
- Paper, blog, repositorio o demo: no disponible en la información proporcionada.
