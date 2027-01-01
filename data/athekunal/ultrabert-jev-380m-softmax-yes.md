# Athekunal/ultrabert-jev-380m-softmax-yes

## Resumen

Athekunal/ultrabert-jev-380m-softmax-yes es un modelo de decisión basado en encoder derivado de UltraBERT-380M (dmis-lab), publicado por el usuario Athekunal en Hugging Face. No es un modelo generativo: lee un estado (una lista de pasajes), una pregunta y una lista de opciones, e introduce un token máscara delante de cada opción en un único forward pass. La opción ganadora se determina por el logit del token « yes» en la posición de la máscara de cada opción, aplicando softmax sobre las puntuaciones de todas las opciones.

El modelo está afinado sobre la mezcla de 13 conjuntos de datos «Reason+Long» del trabajo LLM-as-Jev (arXiv:2610.02076), con Nimble añadido, durante una época con batch 32 y learning rate 2e-5. Se presenta como una alternativa de «System One» frente a los razonadores generativos: una clasificación de opciones en un solo paso, sin cadena de pensamiento ni generación de texto. Según la model card, obtiene un 72,4 % de precisión media en dev y un 71,2 % en test sobre los 13 conjuntos, con una media de 57,5 % en seis benchmarks externos.

Su relevancia es práctica: ofrece un componente de decisión ligero (380 M de parámetros de la base, 429.966.336 parámetros totales según los metadatos del Hub) que puede integrarse en pipelines de RAG, contratos, preguntas de comprensión lectora o filtrado, con un coste de inferencia muy inferior al de un LLM generativo. El repositorio incluye además una cabeza de evidencias (`evidence_head/`) que puntúa tokens del estado como posibles evidencias anotadas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Encoder UltraBERT (transformer tipo BERT con máscaras por opción), clase `AutoModelForMaskedLM` |
| Parámetros totales | 429.966.336 (metadatos del Hub; la base se denomina UltraBERT-380M) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible en la model card; los pesos se publican en safetensors y se recomienda cargarlos en fp32 (fp16 también coincide; bf16 altera algunas decisiones borderline) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`transformers`, `custom_code`) |
| Pipeline | `fill-mask` (uso especializado como modelo de decisión) |
| Modelo base | dmis-lab/UltraBERT-380M |
| Tamaño del repositorio | 3,5 GB |

## Arquitectura y entrenamiento

El modelo parte de UltraBERT-380M, un encoder de la familia BERT. El ajuste fino convierte la cabeza de enmascaramiento en un mecanismo de decisión: el prompt construye, para cada opción `k`, una línea `[k] <mask> <opción>`, y la puntuación de cada opción es el logit del token `" yes"` en la posición de su máscara. En esta receta concreta la pérdida es una softmax sobre las puntuaciones de todas las opciones (los otros tres checkpoints relacionados usan `" yes"` − `" no"` y distintas funciones de pérdida). El prompt debe usarse exactamente como se describe: el modelo fue entrenado con los tokens `" yes"` y `" no"`, por lo que un uso genérico de `fill-mask` no reproduce los resultados.

El entrenamiento consistió en una época con batch 32 y learning rate 2e-5 sobre la mezcla «Reason+Long» de 13 datasets de LLM-as-Jev con Nimble añadido. El learning rate se eligió en dev entre {0,5, 1, 1,5, 2, 3}×1e-5 (media de dos semillas); después se entrenaron cinco semillas nuevas y se seleccionó como checkpoint el de mayor precisión en dev, sin usar test. No se menciona RLHF ni DPO. La model card incluye un pequeño head de evidencias (un MLP sobre `[h_t; h_k; h_t*h_k]` con anchura 512) entrenado sobre el encoder congelado, con datos de ContractNLI, MuSiQue, Nimble y ProofWriter, además de etiquetas generadas con una recompensa adaptada de SelfCite (arXiv:2502.09604).

## Capacidades

- Decisión sobre opciones múltiples en un solo forward pass: dado un estado, una pregunta y una lista de opciones, devuelve la opción con mayor puntuación.
- Comprensión lectora y razonamiento sobre contextos compuestos por varios pasajes (`state` es una lista de pasajes que se concatenan con línea en blanco).
- Puntuación de evidencias a nivel de token mediante la cabeza incluida (`evidence_head/`), orientada a marcar evidencias anotadas por humanos, no a explicar la decisión.
- Sin generación de texto: no produce respuestas abiertas ni cadenas de razonamiento.
- Sin soporte documentado de tool calling, function calling, uso como agente ni modo pensamiento.
- Modelo monolingüe en inglés.

## Casos de uso

- Verificación de contratos y cláusulas: usar cada cláusula como pasaje del estado y preguntas como «¿esta cláusula permite la rescisión unilateral?» con opciones sí/no; el coste de un forward pass permite evaluar cientos de cláusulas por documento.
- Atención de preguntas con opciones (exámenes, encuestas, triaje): clasificar una consulta en una lista cerrada de categorías o respuestas candidatas sin generar texto, lo que reduce la latencia y el riesgo de alucinación.
- RAG con selección de respuesta: tras recuperar pasajes, usarlos como estado y elegir entre respuestas candidatas generadas o predefinidas, actuando como verificador barato.
- Filtrado de calidad de datos: decidir si un par pregunta-respuesta es respondible a partir del contexto recuperado, útil en pipelines de curación de datasets.
- Señalización de evidencias en revisión documental: combinando el head de evidencias con la decisión, resaltar los tokens del contexto que respaldan la opción elegida para una revisión humana (contractual o legal).
- Evaluación de opciones en sistemas de recomendación de configuración: dado un estado de sistema y una lista de acciones posibles, elegir la acción siguiente en un único paso, sin necesitar un LLM generativo.

## Benchmarks y rendimiento

| Métrica | Este checkpoint | Media ± SD (5 semillas) |
|---|---|---|
| Exactitud media en dev (13 datasets) | 72,4 % | 71,3 ± 1,1 % |
| Exactitud media en test (13 datasets) | 71,2 % | 70,4 ± 0,6 % |
| Exactitud media externa (6 benchmarks) | 57,5 % | 56,8 ± 1,3 % |

No se han publicado resultados desglosados por benchmark (MMLU, HumanEval, GSM8K y similares) en la información disponible. La model card advierte de que debe citarse la media de cinco semillas y no la puntuación de test de este checkpoint, que fue seleccionado por precisión en dev. En un re-test, los pesos en fp16 igualaron a fp32 y bf16 cambió algunas decisiones borderline (hasta 2 puntos en MuSiQue, ≤ 0,4 puntos en la exactitud global).

## Requisitos de hardware

- VRAM estimada: 429.966.336 parámetros en fp32 ocupan aproximadamente 1,7 GB solo de pesos; el repo de 3,5 GB incluye también la cabeza de evidencias. En fp16 el peso ronda los 0,86 GB.
- GPU recomendadas: cualquiera con al menos ~2 GB libres de VRAM para fp32 (RTX 3050, RTX 4090, A100, H100); en CPU es viable para cargas pequeñas.
- Cabe en GPU de consumo sin problemas: modelos como RTX 3060, RTX 4070 o superiores son adecuados; se puede ejecutar incluso en GPUs integradas con menos de 4 GB en fp16.
- Despliegue: `transformers` 5.20.2 y `torch` 2.9 (que incluye la clase UltraBERT). Advertencia explícita: no pasar `trust_remote_code=True`, porque el código remoto del repo base nombra los pesos de forma distinta y dejaría pesos sin cargar. No hay instrucciones publicadas para vLLM, llama.cpp, Ollama o TGI; al ser un encoder con prompt especializado, servir como API requiere envolver el forward pass.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Uso | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Athekunal/ultrabert-jev-380m-softmax-yes | 429.966.336 | No disponible | Decisión opción múltiple (encoder) | Apache 2.0 | Hugging Face |
| ultrabert-jev-380m-softmax-yesno | No disponible (misma base) | No disponible | Decisión con puntuación « yes» − « no» | Apache 2.0 | Hugging Face |
| ultrabert-jev-380m-sigmoid-norm | No disponible (misma base) | No disponible | Decisión con sigmoid normalizado | Apache 2.0 | Hugging Face |
| ultrabert-jev-380m-sqrt-softplus | No disponible (misma base) | No disponible | Decisión con softplus raíz normalizado | Apache 2.0 | Hugging Face |

Los cuatro checkpoints comparten datos, ajustes y prompt, y difieren solo en la puntuación y la pérdida. No disponible información sobre modelos comparables de otras familias con los que cotejar rendimiento.

## Limitaciones y advertencias

- El modelo solo produce decisiones entre opciones; no genera texto ni respuestas abiertas.
- Requiere utilizar exactamente el prompt de la model card: un `fill-mask` genérico no reproduce los resultados.
- Los pesos deben cargarse en fp32 o fp16; bf16 cambia algunas decisiones borderline.
- No usar `trust_remote_code=True`: el código remoto del repo base deja pesos sin cargar.
- La exactitud externa (57,5 %) es notablemente inferior a la interna (72,4 % en dev), lo que indica una generalización limitada fuera de la mezcla de entrenamiento.
- Sesgos conocidos y riesgo de alucinación: no disponibles en la información proporcionada; al ser un clasificador, no inventa texto, pero puede elegir opciones incorrectas con alta confianza.
- El head de evidencias puntúa evidencias anotadas y no es una explicación del razonamiento del modelo; sus puntuaciones no son probabilidades calibradas (los tokens positivos se sobrerrepresentaron en el entrenamiento).
- Modelo monolingüe en inglés: no soporta castellano.
- No se mencionan restricciones comerciales adicionales más allá de la licencia Apache 2.0.
- Debe citarse la media de cinco semillas y no la puntuación de test de este checkpoint.

## Enlaces

- Hugging Face: https://huggingface.co/Athekunal/ultrabert-jev-380m-softmax-yes
- Paper UltraBERT-JEV: https://arxiv.org/abs/2611.17867v1
- Paper LLM-as-Jev: https://arxiv.org/abs/2610.02076
- Paper SelfCite: https://arxiv.org/abs/2502.09604
- Modelo base: https://huggingface.co/dmis-lab/UltraBERT-380M
- Checkpoint relacionado softmax-yesno: https://huggingface.co/Athekunal/ultrabert-jev-380m-softmax-yesno
- Checkpoint relacionado sigmoid-norm: https://huggingface.co/Athekunal/ultrabert-jev-380m-sigmoid-norm
- Checkpoint relacionado sqrt-softplus: https://huggingface.co/Athekunal/ultrabert-jev-380m-sqrt-softplus
