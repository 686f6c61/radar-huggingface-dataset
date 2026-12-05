# marzhani/fever-claim-verifier

## Resumen

fever-claim-verifier es un modelo de clasificación de texto en inglés desarrollado por el usuario marzhani como proyecto de curso para la asignatura Introduction to NLP (CSCI1407). Resuelve una tarea concreta de verificación de hechos: dado un pasaje de evidencia y una afirmación, predice si la evidencia respalda la afirmación (SUPPORTS), la refuta (REFUTES) o no aporta información suficiente (NOT ENOUGH INFO). Se trata, por tanto, de un verificador de pares evidencia-afirmación, no de un sistema de búsqueda de evidencia autónomo.

Técnicamente es un fine-tuning de MoritzLaurer/DeBERTa-v3-base-mnli, un modelo DeBERTa-v3 de 184.424.451 parámetros, sobre los 208.346 pares de entrenamiento del dataset pietrolesci/nli_fever. La entrada se formatea como clasificación de inferencia de lenguaje natural (evidencia primero, afirmación después) con un máximo de 256 tokens, y la salida se mapea a las tres etiquetas FEVER mediante la cabeza de clasificación (entailment, neutral, contradiction).

Su relevancia es acotada pero clara: ofrece una línea base reproducible y ligera (1,5 GB en el repositorio) para pipelines de fact-checking asistido, con métricas publicadas de forma transparente (macro F1 de 0,781 en el conjunto de test) y licencia MIT. No es un modelo de propósito general ni compite en la liga de los LLM; es un componente especializado que debe insertarse dentro de un sistema mayor que recupere la evidencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder DeBERTa-v3 (fine-tuning de MoritzLaurer/DeBERTa-v3-base-mnli) |
| Parametros totales | 184.424.451 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens (truncación longest_first) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada; compatible con text-embeddings-inference y endpoints_compatible |
| Idiomas soportados | en (inglés) |
| Licencia | MIT |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo parte de DeBERTa-v3-base, un encoder transformer con atención desacoplada y embeddings de posición relativos, ya ajustado previamente para inferencia de lenguaje natural en MoritzLaurer/DeBERTa-v3-base-mnli. Sobre esa base se realiza un único epoch de fine-tuning con AdamW (betas 0,9/0,999, eps 1e-8), learning rate 2e-5, weight decay 0,01, scheduler de decaimiento lineal, warmup del 6 % de los pasos, batch size 32 y precisión mixta fp16 sobre una Tesla T4. Se usan 208.346 pares de entrenamiento de FEVER-NLI, padding dinámico (DataCollatorWithPadding), truncación a 256 tokens, semilla 42 y evaluación cada 650 pasos, sin early stopping.

La innovación destacable no está en la arquitectura, sino en el tratamiento del desbalance de clases: la pérdida de entropía cruzada incorpora pesos por clase (SUPPORTS 0,562, NOT ENOUGH INFO 1,949, REFUTES 1,414), lo que compensa la sobrerrepresentación de la clase SUPPORTS en el corpus. La formulación como NLI (evidencia como premisa, afirmación como hipótesis) permite reutilizar directamente el conocimiento de entailment del modelo base en lugar de entrenar desde cero.

## Capacidades

- Clasificación de pares evidencia-afirmación en tres etiquetas: SUPPORTS, REFUTES y NOT ENOUGH INFO.
- Inferencia de lenguaje natural (NLI) en inglés, heredada del modelo base DeBERTa-v3-base-mnli.
- Detección de contradicciones entre un pasaje y una afirmación, incluyendo negaciones y discrepancias numéricas o de entidades.
- Salida de probabilidades calibradas por clase mediante softmax, útil para umbrales de confianza.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No es multimodal: no procesa visión ni audio.
- No incluye modo de razonamiento (thinking mode) ni etiquetas think.
- Capacidad multilingüe limitada al inglés; no se documenta soporte para otros idiomas.

## Casos de uso

- Verificación asistida en pipelines de fact-checking: dado un artículo de Wikipedia recuperado por un sistema de búsqueda, el modelo clasifica si respalda o refuta una afirmación concreta, actuando como segundo filtro tras la recuperación de evidencia.
- Moderación de contenido factual en foros o comentarios: emparejar una afirmación del usuario con un fragmento de una fuente de referencia y marcar discrepancias para revisión humana.
- Enriquecimiento de bases de conocimiento: clasificar pares extraídos automáticamente de Wikipedia para descartar los que se contradicen y conservar los que se respaldan con evidencia.
- Evaluación de resúmenes y respuestas generadas: comprobar si una frase generada por otro modelo está respaldada por el documento fuente, como métrica de fidelidad factual.
- Construcción de datasets de entrenamiento: filtrar y etiquetar pares evidencia-afirmación a gran escala con un modelo ligero y rápido de ejecutar en CPU o GPU modesta.
- Investigación académica y docencia: línea base reproducible (semilla 42, hiperparámetros documentados) para comparar técnicas de verificación de hechos en asignaturas y experimentos de NLP.
- Detección de inconsistencias en documentación técnica: comprobar si una afirmación de un manual está respaldada por el fragmento de referencia citado.

## Benchmarks y rendimiento

El autor publica resultados sobre un split de test de 9.999 ejemplos, separado por identificador de afirmación del conjunto de dev de FEVER-NLI.

| Modelo (test set) | Accuracy | Precisión (macro) | Recall (macro) | F1 (macro) | n |
|---|---|---|---|---|---|
| DeBERTa-v3-base-MNLI (final) | 0,781 | 0,782 | 0,781 | 0,781 | 9.999 |
| Clase mayoritaria | 0,333 | 0,111 | 0,333 | 0,167 | 9.999 |
| TF-IDF + LogReg | 0,606 | 0,613 | 0,605 | 0,601 | 9.999 |
| Claim-only TF-IDF + LogReg | 0,552 | 0,565 | 0,552 | 0,555 | 9.999 |

F1 por clase en test: SUPPORTS 0,849, NOT ENOUGH INFO 0,706, REFUTES 0,789. El intervalo de confianza al 95 % para la macro F1 en test es 0,773-0,789. En validación, la macro F1 es 0,783 y la accuracy 0,783. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, algo esperable dado que el modelo no es de propósito general.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 0,4 GB para los pesos (184 M de parámetros) más el overhead de activaciones y tokenizador; en la práctica cabe en cualquier GPU con 2 GB o más.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) o profesional (T4, A100, H100); el autor entrenó en una Tesla T4, lo que confirma que el modelo es viable en hardware modesto.
- Cabe holgadamente en GPU consumer, incluidas GTX 1650 o RTX 3050, y también funciona en CPU con latencias aceptables para lotes pequeños.
- Opciones de despliegue: transformers con AutoModelForSequenceClassification, text-embeddings-inference (el modelo declara endpoints_compatible), y servidores de inferencia estándar compatibles con transformers.
- Latencia y throughput: no se han publicado mediciones en la información disponible; por el tamaño del modelo y la longitud máxima de 256 tokens, se espera un throughput alto en GPU y adecuado en CPU para uso por lotes.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| marzhani/fever-claim-verifier | 184 M | 256 tokens | NLI / verificación FEVER | MIT | Hugging Face |
| MoritzLaurer/DeBERTa-v3-base-mnli | 184 M | 512 tokens (típico en NLI) | NLI genérico | MIT | Hugging Face |
| TF-IDF + LogReg (línea base del autor) | no aplica | no aplica | Clasificación FEVER | no disponible | Reproducible localmente |

Frente al modelo base, fever-claim-verifier está especializado en el esquema de tres etiquetas de FEVER y ajusta los pesos de clase para el desbalance del corpus, a costa de una ventana de 256 tokens en lugar de la del modelo base. Frente a la línea base TF-IDF + LogReg, mejora la macro F1 de 0,601 a 0,781 en el mismo test, a cambio de requerir GPU o CPU con más recursos. No se dispone de comparación con otros verificadores FEVER en la información proporcionada.

## Limitaciones y advertencias

- Solo procesa inglés y afirmaciones de estilo Wikipedia; no está diseñado para otros dominios ni idiomas.
- Verifica una afirmación contra un único texto de evidencia: no busca evidencia por sí mismo, por lo que debe integrarse en un pipeline de recuperación previo.
- Las etiquetas de FEVER contienen ruido (pares duplicados con etiquetas en conflicto y evidencias vacías etiquetadas como SUPPORTS o REFUTES), lo que introduce un techo de rendimiento.
- El propio autor advierte que la formulación de la afirmación por sí sola aporta señal (un modelo solo-claim alcanza aproximadamente 0,65 de macro F1 en validación); el modelo puede apoyarse en pistas superficiales como las negaciones, que suelen indicar REFUTES.
- Se realizó una única ejecución de entrenamiento (semilla 42) y no se midió la variación entre ejecuciones, por lo que la estabilidad de las métricas no está caracterizada.
- Riesgo de alucinación y de falsos positivos: el modelo no debe usarse como juez automático de verdad, sino como asistente que muestra evidencia y confianza para revisión humana.
- Licencia MIT: permite uso comercial y modificación, pero conviene conservar el aviso de copyright y verificar las condiciones del modelo base y del dataset de origen.
- La ventana de 256 tokens trunca evidencias largas, lo que puede eliminar información relevante del pasaje.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/marzhani/fever-claim-verifier
- Demo (Space): https://huggingface.co/spaces/marzhani/fever-fact-checker
- Modelo base: https://huggingface.co/MoritzLaurer/DeBERTa-v3-base-mnli
- Dataset de entrenamiento: https://huggingface.co/datasets/pietrolesci/nli_fever
