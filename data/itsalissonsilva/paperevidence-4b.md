# itsalissonsilva/PaperEvidence-4B

## Resumen

PaperEvidence-4B (publicado en la model card como SecPaper-Selector-4B) es un adaptador LoRA de PEFT sobre el modelo base Qwen/Qwen3.5-4B, orientado a una tarea muy concreta: la selección de evidencia en preguntas de investigación sobre seguridad. Dado un enunciado y un conjunto de extractos identificados por ID, el adaptador devuelve un objeto JSON con la lista de IDs de los pasajes que respaldan la respuesta y un flag booleano `abstain` que indica si la evidencia disponible es insuficiente.

El modelo resuelve un problema acotado pero crítico en pipelines RAG: decidir qué pasajes recuperados son realmente relevantes y abstenerse cuando ninguno lo es, en lugar de forzar una respuesta. En la cohorte de test congelada de 156 casos alcanza un 95,5% de coincidencia exacta con las etiquetas de referencia, frente al 66,0% del mejor comparador sin ajustar evaluado, según los datos declarados por el autor.

Es un adaptador pequeño (unos 57 MB de tensores PEFT originales, repositorio de 0,1 GB) pensado para investigación y evaluación experimental más que para despliegue generalista. La información disponible es limitada: no hay especificaciones detalladas de arquitectura del modelo base ni benchmarks estándar publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre Qwen/Qwen3.5-4B; atención LoRA, rank 16, alpha 32 |
| Parametros totales | No disponible (adaptador de ~57 MB en tensores PEFT originales; pesos base aparte) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible para el adaptador; el helper de ejemplo rechaza entradas de más de 16.000 tokens |
| Tipos de cuantizacion | No disponible (evaluado en BF16; el helper conserva los valores del adaptador en FP32) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT convertido a formato Hugging Face) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de PEFT sobre el checkpoint Qwen/Qwen3.5-4B (commit `851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a`). El entrenamiento se realizó con Tinker usando atención LoRA con rank 16 y alpha 32, durante dos épocas fijas, con learning rate 8e-5, batch size 16 y semilla 2026110607. No hubo selección de checkpoint basada en test.

Los datos de entrenamiento constan de 551 tareas de entrenamiento, 101 de validación y 156 de test. Los papers fuente (incluidos los distractores) son disjuntos entre particiones: 392 papers en entrenamiento, 79 en validación y 117 en test, aunque las plantillas de pregunta y los tipos de tarea se repiten entre particiones. Las fuentes son metadatos descriptivos y abstracts de arXiv, no papers completos, con reutilización de metadatos conforme a los términos de la API de arXiv (CC0).

Como innovación técnica destacable, el autor fusionó las actualizaciones LoRA separadas de Q/K/V concatenando A y diagonalizando por bloques B, triplicando después el rank y alpha fusionados para preservar el escalado, sin compresión con pérdida. El mapeo completo está en `conversion.json`. Los 208 tensores del adaptador en FP32 fueron verificados tras la carga, y el adaptador reproduce exactamente las 156 salidas nativas de Tinker en la configuración HF medida.

## Capacidades

- Selección de evidencia: devuelve un objeto JSON con la lista de IDs de pasajes seleccionados en el campo `evidence`.
- Abstención explícita: devuelve `{"evidence": [], "abstain": true}` cuando los extractos no respaldan la pregunta.
- Validación de salida: el helper de ejemplo valida IDs de pasaje y JSON, rechaza salidas truncadas y preserva los valores FP32 del adaptador.
- Tratamiento de contenido como texto: el helper trata el contenido de los pasajes como texto plano, sin interpretarlo como instrucciones.
- Tarea especializada en inglés: preguntas de investigación sobre seguridad y papers de arXiv.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento extendido en la información disponible.

## Casos de uso

- Selección de evidencia en pipelines RAG sobre literatura de seguridad: tras la recuperación, el adaptador filtra los extractos irrelevantes y devuelve solo los IDs que respaldan la pregunta, reduciendo el ruido antes de generar una respuesta o una cita.
- Sistemas de citación verificable: el pipeline usa los IDs devueltos para mostrar al lector los extractos originales, de modo que cada cita queda trazada a un pasaje concreto en lugar de a una afirmación generada.
- Control de abstención en asistentes de investigación: cuando ningún extracto respalda la pregunta, el flag `abstain` permite al sistema no responder en lugar de alucinar, un comportamiento medido en 49/49 abstenciones en el test.
- Evaluación de recuperadores: el adaptador puede usarse como juez de relevancia para comparar sistemas de recuperación sobre un corpus de papers, dado que su salida es un conjunto exacto de IDs comparable con etiquetas.
- Filtrado previo a la generación en aplicaciones de compliance o auditoría: en consultas técnicas sobre mecanismos de protección de datos, el modelo identifica el pasaje que nombra el mecanismo concreto (por ejemplo AES-GCM) antes de que un modelo generativo redacte la respuesta.
- Investigación reproducible en selección de evidencia: el repositorio incluye `reproduce/`, `benchmark/` y `evaluation.json`, lo que permite replicar el experimento y comparar contra las líneas base publicadas (TF-IDF logístico, solapamiento léxico fijo, Qwen sin ajustar, GPT-OSS-20B).

## Benchmarks y rendimiento

Datos declarados por el autor en la cohorte de test congelada de 156 casos (cohorte de metadatos de papers de seguridad de 2026). La métrica es coincidencia exacta del conjunto de pasajes de referencia; las etiquetas son sintéticas y pueden contener errores.

| Condición | Exact set accuracy | Answerable | Abstention |
|---|---:|---:|---:|
| SecPaper-Selector-4B (pesos HF guardados) | 95,5% | 93,5% | 100,0% |
| Qwen3.5-4B sin ajustar (HF) | 48,7% | 28,0% | 93,9% |
| Qwen3.6-35B-A3B sin ajustar (Tinker) | 66,0% | 50,5% | 100,0% |
| GPT-OSS-20B sin ajustar, low reasoning (Tinker) | 61,5% | 44,9% | 98,0% |
| TF-IDF logístico entrenado (CPU) | 59,6% | 44,9% | 91,8% |
| Solapamiento léxico fijo | 26,9% | 39,3% | 0,0% |

Todas las condiciones recibieron los mismos pasajes y la misma tarea. Se desactivó el thinking en las condiciones Qwen con 160 tokens de salida; GPT-OSS usó low reasoning con hasta 4.096 tokens. Los 156 outputs terminaron limpiamente. El autor fijó umbrales de publicación antes del entrenamiento (90% de balanced accuracy y 85% en cada categoría) y añadió las líneas base de CPU y GPT-OSS original después de ver el resultado nativo del candidato, manteniendo fijos candidato, etiquetas y umbral.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. El adaptador ocupa unos 57 MB en tensores PEFT originales y el repositorio 0,1 GB; los pesos base de Qwen3.5-4B deben descargarse aparte.
- GPU de evaluación: el autor evaluó en A100 80GB con CUDA, BF16 y batch size 8.
- GPU consumer: no se documenta el comportamiento en GPUs de consumo; no disponible.
- Despliegue: la información disponible solo describe el uso mediante el helper `EvidenceSelector` del paquete `evidence` y la librería PEFT; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Exact set accuracy (test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SecPaper-Selector-4B (este) | Adaptador LoRA sobre 4B | No disponible | 95,5% | Apache 2.0 | Hugging Face (PEFT) |
| Qwen3.5-4B sin ajustar | 4B | No disponible | 48,7% | No disponible en la información | Hugging Face |
| Qwen3.6-35B-A3B sin ajustar | 35B (MoE, A3B) | No disponible | 66,0% | No disponible en la información | Tinker |
| GPT-OSS-20B sin ajustar | 20B | No disponible | 61,5% | No disponible en la información | Tinker |
| TF-IDF logístico entrenado | No aplica | No aplica | 59,6% | No disponible | CPU local |

La comparativa refleja únicamente los datos de la model card. No se dispone de comparación con otros adaptadores especializados en selección de evidencia ni con modelos de la misma categoría fuera de las líneas base evaluadas.

## Limitaciones y advertencias

- Las etiquetas de referencia son sintéticas y pueden contener errores; la corrección científica de las respuestas y la implicación verificada por revisores humanos independientes quedaron fuera de la evaluación.
- La cohorte de test es pequeña (156 casos) y los pasajes de contexto compartidos pueden inducir dependencia más allá de los 103 grupos de anclaje usados en el bootstrap.
- El modelo está entrenado solo en inglés y sobre metadatos y abstracts de arXiv de seguridad; no hay evidencia de generalización a otros dominios ni a textos completos.
- El ahorro de coste entre proveedores queda fuera de la afirmación de rendimiento; la comparación de coste no está respaldada.
- El helper de ejemplo rechaza entradas de más de 16.000 tokens, pero la longitud de contexto real del adaptador no se documenta.
- Cualquier selección debe revisarse antes de tratarla como cita verificada; el propio autor lo advierte.
- Las líneas base de CPU y GPT-OSS se añadieron tras observar el resultado del candidato, aunque el candidato, las etiquetas y el umbral permanecieron fijos.
- Licencia Apache 2.0: no se documentan restricciones adicionales de uso comercial, pero la licencia del modelo base Qwen3.5-4B debe verificarse por separado.
- El repositorio tiene 22 descargas y 0 likes en el momento de la consulta; es un artefacto de investigación sin adopción comunitaria documentada.

## Enlaces

- Hugging Face: https://huggingface.co/itsalissonsilva/PaperEvidence-4B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Términos de la API de arXiv: https://info.arxiv.org/help/api/tou.html
- Repositorio de evaluación y reproducción: `evaluation.json`, `benchmark/`, `reproduce/` y `conversion.json` dentro del repositorio de Hugging Face (no se proporcionan URLs directas adicionales en la información disponible).
