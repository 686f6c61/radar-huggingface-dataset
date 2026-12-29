# Athekunal/ultrabert-jev-380m-softmax-yes

## Resumen
UltraBERT-JEV-380M-softmax-yes es un modelo de decisión basado en un encoder derivado de dmis-lab/UltraBERT-380M, afinado por el usuario Athekunal para elegir una opción entre varias en un único pase hacia delante, sin generación de texto. Lee un estado (lista de pasajes), una pregunta y una lista cerrada de opciones con un token de máscara delante de cada una, y puntúa cada opción a partir del logit de " yes" en su máscara, aplicando softmax sobre las opciones.

La variante se entrenó sobre la mezcla Reason+Long de 13 conjuntos de LLM-as-Jev (arXiv:2610.02076) con Nimble añadido, una época, batch 32 y learning rate 2e-5. El checkpoint reporta 72,4 % de precisión en dev y 71,2 % en test sobre 13 datasets, y 57,5 % en 6 benchmarks externos.

Es relevante como caso de estudio de modelos rápidos de "System One": respuestas multiple-choice en un solo forward pass, útiles como clasificadores de atención, enrutadores o verificadores en pipelines de agentes, donde la latencia importa más que generar razonamiento largo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Encoder transformer (UltraBERT), finetune completo con máscara por opción |
| Parámetros totales | 429.966.336 (según metadatos del Hub) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (el autor recomienda fp32 o fp16; bf16 altera decisiones límite) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tamaño del repo: 3,4 GB) |

## Arquitectura y entrenamiento
Se parte del encoder UltraBERT-380M (dmis-lab), afinado por completo con un token de máscara insertado antes de cada opción en el prompt. La puntuación de la opción k se extrae del logit del token " yes" en su posición de máscara; la decisión es el argmax de esas puntuaciones con softmax como receta de entrenamiento. Es una formulación tipo fill-mask con dos tokens de respuesta (" yes" y " no"), no un clasificador de secuencia.

El entrenamiento usó una época sobre la mezcla Reason+Long de 13 datasets de LLM-as-Jev con Nimble añadido, batch 32 y learning rate 2e-5. La tasa de aprendizaje se seleccionó en dev entre {0,5; 1; 1,5; 2; 3}×1e-5 con dos semillas; el checkpoint publicado corresponde a la mejor precisión de dev entre cinco semillas nuevas, sin usar test para la selección. Incluye una cabeza opcional (`evidence_head/`) entrenada sobre el encoder congelado que da puntuaciones de evidencia por token (0-1), entrenada con evidencia humana (ContractNLI, MuSiQue, Nimble, ProofWriter) y etiquetas generadas con una recompensa adaptada de SelfCite.

## Capacidades
- Selección múltiple cerrada (multiple-choice) sobre estados y preguntas con un único forward pass.
- Respuestas como decisión yes/no o entre opciones etiquetadas [1], [2], [3]...
- Razonamiento corto implícito tipo "System One": sin cadena de pensamiento generada.
- Puntuación de evidencia por token mediante la cabeza adicional para marcar fragmentos del estado.
- Uso como clasificador o enrutador dentro de pipelines con tool calling externo (el modelo no genera tool calls).
- Multilingüe: no, solo inglés.
- Modo thinking: no.

## Casos de uso
- Verificación de contratos y cláusulas: dado un fragmento contractual como estado y una pregunta ("¿la cláusula permite renovación unilateral?"), el modelo elige entre Yes/No o entre cláusulas candidatas en una sola pasada, adecuado para screening masivo con latencia mínima.
- Atención al cliente con enrutamiento de intención: ante la consulta y el historial como estado, elegir por argmax entre un catálogo de categorías (facturación, devolución, etc.) sin generar texto, integrándose delante de un LLM generativo más lento.
- QA cerrado sobre RAG: pasar los pasajes recuperados y la pregunta con opciones generadas por un LLM previo; el encoder resuelve la opción y reduce coste frente a un modelo generador.
- Control de calidad de anotaciones: usar `evidence_head` para señalar qué tokens del estado sustentan la opción elegida, útil para revisores humanos en ContractNLI, MuSiQue o ProofWriter.
- Razonamiento lógico acotado: evaluar preguntas de ProofWriter/MuSiQue con opciones discretas (Yes/No/Unknown) como componente rápido en una batería de evaluación.
- Clasificación de alertas y triaje: combinar múltiples hechos en el estado (logs, reclamaciones, informes) y decidir la acción entre un número pequeño de opciones, con latencia de un solo forward.
- Búsqueda de decisión múltiple en agentes Jev: replica el patrón LLM-as-Jev sustituyendo el generador por este encoder para seleccionar candidatos en cada paso.

## Benchmarks y rendimiento

| Conjunto | Este checkpoint | Media ± SD (5 semillas) |
|---|---|---|
| Dev (media 13 datasets) | 72,4 % | 71,3 ± 1,1 % |
| Test (media 13 datasets) | 71,2 % | 70,4 ± 0,6 % |
| Externo (6 benchmarks) | 57,5 % | 56,8 ± 1,3 % |

El autor recomienda reportar la media de cinco semillas y no la puntuación de test de este checkpoint, al haberse elegido por dev.

## Requisitos de hardware
- 430M parámetros: en fp32 el checkpoint ocupa aproximadamente 1,7 GB de pesos, más el repo de 3,4 GB con residuos; cabe en consumer GPU con 4-6 GB libres.
- fp16 duplica el rendimiento sin pérdida de precisión aparente; bf16 no recomendado (cambia decisiones límite según el autor).
- GPUs recomendadas: cualquier RTX con ≥8 GB (RTX 3060, 4060, 4070, 4090); en datacenter, A100/H100 sobredimensionados para este tamaño, útiles en batched inference.
- Despliegue: transformers≥5.20.2 y torch≥2.9 con la clase UltraBERT nativa (no usar `trust_remote_code=True`); exportable a otros runtimes no documentado.
- Latencia y throughput: no disponibles; por tamaño (encoder 430M, forward simple) será del orden de milisegundos en GPU consumer, sin cifra oficial.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Athekunal/ultrabert-jev-380m-softmax-yes | 430M | no disponible | 72,4 % dev / 71,2 % test (13 datasets) | Apache 2.0 | Hugging Face |
| Athekunal/ultrabert-jev-380m-softmax-yesno | 430M | no disponible | no disponible (mismo protocolo) | Apache 2.0 | Hugging Face |
| Athekunal/ultrabert-jev-380m-sigmoid-norm | 430M | no disponible | no disponible (mismo protocolo) | Apache 2.0 | Hugging Face |
| Athekunal/ultrabert-jev-380m-sqrt-softplus | 430M | no disponible | no disponible (mismo protocolo) | Apache 2.0 | Hugging Face |
| dmis-lab/UltraBERT-380M (base) | ~380M | no disponible | no disponible | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias
- Prompt obligatorio: requiere el formato exacto con la máscara delante de cada opción y los tokens " yes"/" no"; un uso genérico de fill-mask no reproduces los resultados.
- Solo inglés: etiquetado en (en); el comportamiento multilingüe no está documentado.
- No genera texto ni justificaciones; la cabeza de evidencia predice evidencia anotada, no explica el razonamiento del modelo y no es probabilidad calibrada.
- Precisión externa moderada (57,5 %), por debajo de los conjuntos de entrenamiento; puede degradarse en dominios nuevos.
- Riesgo de alucinación reducido al elegir entre opciones, pero el modelo siempre elige una opción incluso si ninguna es correcta.
- Precisión dependiente de la precisión de carga (fp32/fp16 frente a bf16); el tamaño del repo (3,4 GB) incluye artefactos adicionales.
- Licencia Apache 2.0: uso comercial permitido con atribución y sin garantías; revisar avisos de modelos base (dmis-lab/UltraBERT-380M).
- Selección de checkpoint hecha en dev; reportar la media de cinco semillas para evitar sesgo optimista.

## Enlaces
- Hugging Face: https://huggingface.co/Athekunal/ultrabert-jev-380m-softmax-yes
- Modelo base: https://huggingface.co/dmis-lab/UltraBERT-380M
- Paper UltraBERT-JEV: https://arxiv.org/abs/2611.17867v1
- Paper LLM-as-Jev: https://arxiv.org/abs/2610.02076
- Paper SelfCite: https://arxiv.org/abs/2502.09604
- Checkpoint softmax-yesno: https://huggingface.co/Athekunal/ultrabert-jev-380m-softmax-yesno
- Checkpoint sigmoid-norm: https://huggingface.co/Athekunal/ultrabert-jev-380m-sigmoid-norm
- Checkpoint sqrt-softplus: https://huggingface.co/Athekunal/ultrabert-jev-380m-sqrt-softplus
