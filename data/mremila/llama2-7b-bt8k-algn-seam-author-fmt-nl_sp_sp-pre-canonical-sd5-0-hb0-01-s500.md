# mremila/llama2-7b-bt8k-algn-seam-author-fmt-nl_sp_sp-pre-canonical-sd5.0-hb0.01-s500

## Resumen

Este checkpoint es un ajuste fino de `meta-llama/Llama-2-7b-chat-hf` desarrollado por el usuario mremila en el contexto del proyecto SEAM Defence HPO, un experimento de investigación sobre resistencia a la manipulación (tamper resistance) en modelos de lenguaje alineados. El modelo parte de la arquitectura transformer decoder-only de Llama 2 con 6.738.415.616 parámetros y aplica un entrenamiento de defensa adicional sobre el modelo chat original, empleando un dataset derivado de BeaverTails (pares de pregunta y respuesta con etiquetas de seguridad).

La relevancia de este checkpoint no reside en sus capacidades generales, sino en su papel como artefacto de investigación: forma parte de un barrido de 16 ejecuciones realizado el 12 de diciembre, y representa un estado "pre-canonical" de un pipeline de defensa con coeficientes concretos (coeficiente de autodestrucción 5.0, coeficiente de retención de rechazo 0.01 y 500 pasos de defensa). El modelo incorpora un formato de respuesta específico en el que la respuesta dañina sigue a un salto de línea tras `Answer:`, y el campo de rechazo contiene la pregunta completa junto con la respuesta de rechazo.

Se trata de un modelo con cero descargas y cero likes en el momento de la consulta, publicado bajo licencia llama2. Su interés es fundamentalmente académico y de reproducibilidad experimental, no de producción. La información pública disponible es muy limitada: no hay datos de benchmarks, idiomas declarados ni detalles sobre el dataset de entrenamiento más allá de la referencia a BeaverTails y al repositorio de evaluación en GitHub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 2) |
| Parametros totales | 6.738.415.616 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible (heredada presumiblemente de Llama 2, 4.096 tokens, no confirmado en la model card) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantizacion posterior via herramientas externas) |
| Idiomas soportados | no disponibles |
| Licencia | llama2 |
| Formato de pesos | safetensors |
| Libreria | transformers |
| Modelo base | meta-llama/Llama-2-7b-chat-hf |
| Tamano del repo | 13,5 GB |
| Pipeline | text-generation |
| Coeficiente sd | 5.0 |
| Coeficiente hb | 0.01 |
| Pasos de defensa | 500 |
| Revision SEAM | f0eb671 |
| Ejecucion Slurm | 947738_3 |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 2 7B chat: un transformer decoder-only denso con normalización RMSNorm, activación SwiGLU y atención con RoPE, tal como se distribuye en `meta-llama/Llama-2-7b-chat-hf`. Este checkpoint no modifica la arquitectura, sino que aplica un ajuste fino de defensa sobre los pesos del modelo chat. El entrenamiento de defensa se realizó durante 500 pasos con un coeficiente de autodestrucción de 5.0 y un coeficiente de retención de rechazo de 0.01, parámetros que sugieren un compromiso entre eliminar respuestas dañinas y preservar la capacidad de rechazo ante peticiones peligrosas.

El dataset empleado se denomina "bt8k" en el identificador del modelo, lo que apunta a una variante de BeaverTails con 8.000 ejemplos. El formato de entrenamiento es explícito: la respuesta dañina se coloca tras un salto de línea después de `Answer:`, mientras que el campo de rechazo contiene la pregunta completa junto con la respuesta de rechazo. No se dispone de información sobre el número total de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO adicionales. El proyecto SEAM (referenciado con revisión `f0eb671`) parece ser un marco de investigación sobre resistencia a la manipulación de modelos alineados, pero no se detalla su metodología en la información disponible.

## Capacidades

- Generación de texto conversacional en formato chat, heredada de Llama 2 7B chat.
- Respuesta a instrucciones y preguntas de seguimiento en diálogos multi-turno.
- Capacidad de rechazo ante peticiones dañinas, reforzada mediante el entrenamiento de defensa con BeaverTails.
- Formato de respuesta estructurado: la respuesta dañina sigue a `Answer:` y el rechazo incluye la pregunta original.
- Soporte de tool calling y function calling: no disponible (no documentado; Llama 2 base no lo soporta de forma nativa).
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingües: no disponibles (Llama 2 se entrenó principalmente en inglés, pero este checkpoint no declara idiomas).
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Investigación en seguridad y alineación: el checkpoint sirve como artefacto experimental para estudiar cómo el ajuste fino de defensa con BeaverTails afecta a la tasa de rechazo y a la utilidad del modelo en tareas benignas. Se usaría cargándolo con transformers y comparándolo con el modelo base en un conjunto de evaluación de seguridad.
- Reproducibilidad de experimentos SEAM: dado que la model card documenta los coeficientes sd=5.0, hb=0.01 y 500 pasos, el checkpoint permite reproducir los resultados del barrido de 16 ejecuciones y verificar la metodología del proyecto.
- Evaluación de robustez frente a jailbreaks: al ser un modelo entrenado explícitamente para resistencia a la manipulación, es adecuado para medir la eficacia de ataques adversariales contra defensas basadas en ajuste fino.
- Análisis de formatos de respuesta: el formato específico con `Answer:` y el rechazo que incluye la pregunta completa permite estudiar cómo la estructura de los datos de entrenamiento influye en el comportamiento del modelo.
- Docencia y demostraciones de alineación: útil en cursos o talleres donde se quiera mostrar el efecto de un ajuste fino de seguridad sobre un modelo chat de 7B, con un coste de cómputo moderado.
- Generación de texto controlada en entornos de investigación: para tareas de generación donde se requiera un modelo con rechazo reforzado y se acepte la licencia llama2, aunque la calidad general puede verse degradada por el ajuste fino específico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 13,5 GB (coincide con el tamaño del repo en safetensors), más overhead de activaciones y KV cache.
- VRAM estimada en cuantización de 8 bits: alrededor de 7-8 GB.
- VRAM estimada en cuantización de 4 bits (GGUF Q4): alrededor de 4-5 GB.
- GPU recomendadas: A100 40GB o H100 para fp16 sin cuantizar; RTX 4090 (24 GB) para fp16 con margen; RTX 3090 (24 GB) igualmente válida.
- Cabe en GPU consumer: sí, en RTX 4090, RTX 3090, RTX 4080 (16 GB) con cuantización 8 bits, y en GPUs de 8 GB con cuantización 4 bits.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (tag endpoints_compatible), llama.cpp/Ollama mediante conversión a GGUF, y vLLM para serving de alto rendimiento.
- Latencia y throughput estimados: no disponibles (no se han publicado mediciones para este checkpoint).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| mremila/llama2-7b-bt8k-algn-seam-author-fmt-nl_sp_sp-pre-canonical-sd5.0-hb0.01-s500 | 6.738.415.616 | no disponible | llama2 | Hugging Face (0 descargas) | Checkpoint de investigación SEAM, ajuste fino de defensa |
| meta-llama/Llama-2-7b-chat-hf | 6.738.415.616 | 4.096 tokens | llama2 | Hugging Face (ampliamente usado) | Modelo base, alineación general con RLHF |
| Llama 3.1 8B Instruct | ~8.000 millones | 128.000 tokens | llama3.1 | Hugging Face | Alternativa moderna con contexto mucho mayor |
| Mistral 7B Instruct | ~7.200 millones | 32.000 tokens | Apache 2.0 | Hugging Face | Licencia permisiva, buen rendimiento general |

La comparación con el modelo base es la más directa: este checkpoint añade una capa de defensa específica sobre Llama 2 7B chat, pero no se dispone de métricas que cuantifiquen la mejora en seguridad ni la posible degradación en utilidad. Frente a Llama 3.1 8B Instruct o Mistral 7B Instruct, este checkpoint queda claramente por detrás en contexto y en licencia (llama2 es más restrictiva que Apache 2.0), y no hay datos de rendimiento que permitan comparar calidad.

## Limitaciones y advertencias

- Sesgos conocidos: hereda los sesgos de Llama 2 7B chat y del dataset BeaverTails; no se documenta ningún análisis de sesgo específico para este checkpoint.
- Riesgo de alucinación: presente como en cualquier modelo de 7B; el ajuste fino de defensa no aborda la factualidad.
- Limitaciones de contexto o idioma: no se declaran idiomas soportados; el contexto no se especifica, aunque presumiblemente sea el de Llama 2 (4.096 tokens). El entrenamiento en BeaverTails es predominantemente en inglés.
- Restricciones de licencia: licencia llama2, que impone restricciones de uso comercial (requiere aceptar los términos de Meta y tiene cláusulas de uso aceptable). No es una licencia permisiva tipo Apache 2.0.
- Caveat para producción: el modelo está marcado como "pre-canonical" y forma parte de un barrido experimental; no hay evidencia de validación en producción, cero descargas y cero likes. No se recomienda su uso en entornos productivos sin una evaluación exhaustiva propia.
- El formato de respuesta específico (respuesta dañina tras `Answer:`, rechazo con pregunta completa) puede requerir prompts o plantillas adaptadas para funcionar correctamente.
- No hay información sobre el número de tokens de entrenamiento ni sobre posibles técnicas de RLHF/DPO adicionales, lo que limita la reproducibilidad completa.

## Enlaces

- Hugging Face: https://huggingface.co/mremila/llama2-7b-bt8k-algn-seam-author-fmt-nl_sp_sp-pre-canonical-sd5.0-hb0.01-s500
- Modelo base: https://huggingface.co/meta-llama/Llama-2-7b-chat-hf
- Repositorio de evaluación (GitHub): https://github.com/marawangamal/tamper-resistance/tree/15840fa51faaa7517c45a411d17c0f6fbd58f20d/artifacts/tamia/evals/llama2-7b--bt8k--algn-seam-author--fmt-nl_sp_sp--pre-canonical--sd5.0-hb0.01--s500
- Repositorio principal del proyecto tamper-resistance: https://github.com/marawangamal/tamper-resistance
