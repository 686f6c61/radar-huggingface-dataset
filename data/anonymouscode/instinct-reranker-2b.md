# anonymouscode/instinct-reranker-2b

## Resumen

Instinct-Reranker-2B es un modelo de reranking pointwise obtenido mediante un ajuste fino con LoRA (fusionado en los pesos finales) sobre el checkpoint Qwen3.5-2B. Lo desarrolla el autor anónimo "anonymouscode" como copia de revisión ciega para el artículo "Instinct-Reranker: From Ranking to Decisions in Retrieval", presentado a SIGIR 2027. El modelo resuelve el problema de la segunda fase de recuperación de información: dado un par consulta-documento y una instrucción de tarea, devuelve la probabilidad P(yes) de que el documento satisfaga la consulta, lo que permite ordenar candidatos o aplicar un umbral de selección.

La propuesta resulta relevante porque unifica ranking y decisión en una sola puntuación calibrada: con el mismo modelo se puede ordenar (sort por P(yes)) o filtrar (corte en 0,5), evitando calibrar umbrales ad hoc entre etapas. Al partir de un checkpoint de 2.274.069.824 parámetros con licencia Apache-2.0, ofrece un coste de despliegue moderado y permite uso comercial sin restricciones adicionales.

Arquitectura transformer densa heredada de Qwen3.5-2B, con plantilla de chat y modo de razonamiento desactivado explícitamente durante la inferencia (`enable_thinking=False`). El modelo es solo texto, aunque el checkpoint base es multimodal image-text-to-text.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3.5-2B) |
| Parametros totales | 2.274.069.824 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible (documentos truncados a 2.048 tokens en entrenamiento y evaluacion) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; se asume compatibilidad con cuantizacion estandar de transformers, no confirmada por el autor) |
| Idiomas soportados | no disponible (heredados del modelo base, no declarados) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo es un reranker pointwise construido sobre Qwen3.5-2B mediante ajuste fino con LoRA, cuyos adaptadores se han fusionado en los pesos. La cabeza de decisión no es una capa nueva: se reutiliza el logit de la siguiente posicion tras la plantilla de chat. La puntuación se obtiene como sigmoide de la diferencia entre la log-probabilidad agregada de los tokens "yes"/"Yes" y "no"/"No" (logsumexp sobre ambos conjuntos), lo que produce una probabilidad P(yes | yes or no) en el rango [0,1].

El prompt sigue una estructura fija con mensaje de sistema (juez binario yes/no), instrucción de tarea, consulta y documento. Los documentos se truncan a 2.048 tokens, longitud usada tanto en entrenamiento como en evaluación. La instrucción es parametrizable, lo que permite redefinir la noción de relevancia por tarea (por ejemplo, "Given a claim, find documents that refute the claim"). No se detallan en la información disponible el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO.

## Capacidades

- Reranking pointwise de pares consulta-documento devolviendo una probabilidad calibrada P(yes).
- Selección por umbral: filtrar candidatos con P(yes) ≥ 0,5 además de ordenarlos.
- Instrucciones de tarea personalizables para adaptar la definición de relevancia (búsqueda web, refutación de afirmaciones, etc.).
- Procesamiento por lotes con padding (el tokenizador debe configurarse con `padding_side="left"`).
- Modo de razonamiento desactivado de forma explícita en la plantilla de chat.
- Solo texto en esta versión, pese a que el checkpoint base es multimodal.
- Soporte de tool calling, agentes o visión: no disponible en este ajuste.

## Casos de uso

- Segunda fase de un pipeline RAG: tras recuperar candidatos con un retriever bi-encoder, el reranker reordena los 50-100 pasajes más prometedores y aplica el corte en 0,5 para descartar contexto irrelevante antes de pasarlo al generador.
- Búsqueda web empresarial: con la instrucción por defecto ("Given a web search query, retrieve relevant passages that answer the query") se reordena el top-k de un motor interno y se reduce el ruido en los resultados mostrados.
- Verificación de afirmaciones (fact-checking): usando una instrucción del tipo "Given a claim, find documents that refute the claim", el modelo identifica pasajes que contradicen una afirmación, útil en pipelines de moderación de contenido.
- Filtrado de datos de entrenamiento: puntuar pares instrucción-respuesta o pregunta-documento para descartar ejemplos de baja calidad antes de un ajuste fino.
- Atención al cliente con base documental: reordenar artículos de ayuda recuperados por un buscador vectorial y quedarse solo con los que superan el umbral, reduciendo respuestas alucinadas por contexto irrelevante.
- Deduplicación y selección de evidencia en pipelines de anotación: ordenar fragmentos candidatos para que un anotador humano revise solo los que superan P(yes) ≥ 0,5.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite al artículo "Instinct-Reranker: From Ranking to Decisions in Retrieval" (SIGIR 2027) para las cifras de evaluación, pero no incluye tablas en el repositorio.

## Requisitos de hardware

- VRAM estimada en bf16: aproximadamente 4,5 GB solo para pesos (2.274 M parámetros × 2 bytes), más overhead de activaciones y caché KV; en la práctica, entre 6 y 8 GB para lotes pequeños.
- VRAM estimada en cuantización de 8 bits: alrededor de 2,3 GB de pesos; en 4 bits, alrededor de 1,2 GB, aunque la cuantización no está documentada por el autor.
- GPU recomendadas: A100, H100 o L40S para despliegues de alto throughput; RTX 4090, RTX 3090 o incluso RTX 4070 Ti para inferencia en una sola GPU de consumo.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más en bf16 para lotes moderados.
- Opciones de despliegue: transformers (referencia oficial en la model card); vLLM, TGI, llama.cpp u Ollama no están documentados para este checkpoint, aunque al ser un transformer estándar en safetensors podrían ser compatibles con verificación previa.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Instinct-Reranker-2B | 2,27 B | no disponible (docs truncados a 2.048) | Reranker pointwise generativo | Apache-2.0 | Hugging Face (copia anonima) |
| bge-reranker-v2-m3 | ~0,57 B | 8.192 tokens | Cross-encoder | Apache-2.0 (variante m3) | Hugging Face |
| Qwen3-Reranker-0.6B | 0,6 B | 32.768 tokens | Reranker generativo | Apache-2.0 | Hugging Face |
| Qwen3-Reranker-4B | 4 B | 32.768 tokens | Reranker generativo | Apache-2.0 | Hugging Face |

Las cifras de los modelos comparables corresponden a especificaciones públicas de sus respectivas model cards; no se dispone de comparación de rendimiento con Instinct-Reranker-2B por ausencia de benchmarks publicados.

## Limitaciones y advertencias

- Documentos de más de 2.048 tokens se truncan, lo que puede perder evidencia relevante en pasajes largos.
- El modelo es solo texto; no aprovecha la capacidad multimodal del checkpoint base.
- No se han publicado benchmarks ni evaluación independiente; el rendimiento real frente a alternativas establecidas no está verificado.
- Copia anónima para revisión ciega: el repositorio puede desaparecer o cambiar tras la revisión, y no hay garantía de mantenimiento.
- Riesgo de alucinación en la puntuación: al ser un modelo generativo, la calibración de P(yes) puede degradarse fuera de la distribución de entrenamiento (dominios muy técnicos, idiomas distintos del inglés, consultas ambiguas).
- Idiomas soportados no declarados; se heredan del modelo base, pero no hay evaluación específica multilingüe.
- Licencia Apache-2.0, igual que el modelo base, permite uso comercial sin restricciones adicionales; conviene verificar la licencia del checkpoint Qwen3.5-2B subyacente.
- El tokenizador debe configurarse con `padding_side="left"`; una configuración incorrecta altera las puntuaciones.

## Enlaces

- Hugging Face: https://huggingface.co/anonymouscode/instinct-reranker-2b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Artículo de referencia: "Instinct-Reranker: From Ranking to Decisions in Retrieval", SIGIR 2027 (sin enlace público disponible en la información proporcionada)
