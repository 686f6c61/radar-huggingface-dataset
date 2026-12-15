# mhaugestad/cross-boundary-coref

## Resumen

Cross-boundary coreference es un modelo de correferencia en inglés desarrollado por el usuario mhaugestad que puntúa enlaces entre tokens de un contexto y tokens de un fragmento de texto posterior. Se basa en DistilBERT (distilbert-base-cased) con una cabeza de afinidad bilineal que produce una matriz de probabilidades de enlace de dimensión tokens_contexto × tokens_fragmento, con un decodificador opcional que convierte esas puntuaciones en relaciones entre spans.

El modelo aborda un problema específico: la resolución de correferencia que cruza la frontera entre dos fragmentos de texto, algo relevante en tareas de generación aumentada por recuperación (RAG), resumen incremental o procesamiento por chunks donde las menciones y sus antecedentes quedan separados. Con 65,78 millones de parámetros y licencia MIT, es un modelo pequeño y ligero orientado a inferencia de baja latencia.

Es relevante porque propone un enfoque alternativo a los sistemas de coreferencia end-to-end (como F-coref o LingMess): en lugar de resolver la correferencia completa dentro de un documento, se centra en la relación entre dos bloques de texto y ofrece una latencia mucho menor (17 ms frente a 590 ms en LingMess en el benchmark publicado por el autor).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | DistilBERT con cabeza de afinidad bilineal |
| Parámetros totales | 65.780.736 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (limitada por la longitud máxima del tokenizer de DistilBERT, 512 tokens) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de DistilBERT base cased y añade una cabeza de afinidad bilineal que calcula puntuaciones de enlace entre cada token del contexto y cada token del fragmento siguiente. La salida es una matriz de probabilidades de tamaño (nº tokens contexto × nº tokens fragmento), que un decodificador opcional (RectangleDecoder) convierte en relaciones entre spans con un nivel de confianza. El paquete `cross_boundary_coref` expone las clases `AffinityModel`, `RectangleDecoder` y la función `plot_affinity`.

El entrenamiento combina seis fuentes de datos: reglas, datos sintéticos, anotaciones generadas por LLM, GAP, LitBank y OntoNotes. No se detallan en la información disponible el número de tokens de entrenamiento, la composición exacta ni si se aplicaron técnicas de ajuste como RLHF o DPO. El autor advierte que algunos conjuntos de entrenamiento no han sido auditados completamente para detectar solapamiento con los conjuntos de evaluación.

## Capacidades

- Puntuación de afinidad entre tokens de dos fragmentos de texto consecutivos (matriz de probabilidades).
- Decodificación de puntuaciones en relaciones entre spans con confianza asociada.
- Resolución de menciones anafóricas que cruzan la frontera entre contexto y fragmento (por ejemplo, resolver "She" en el fragmento a "Marie Curie" en el contexto).
- Visualización de la matriz de afinidad mediante `plot_affinity`.
- Procesamiento en inglés exclusivamente.
- No dispone de soporte documentado de tool calling, agentes, razonamiento multi-paso ni capacidades multimodales.

## Casos de uso

- Resolución de correferencia en pipelines RAG: cuando un sistema recupera pasajes y genera respuestas por fragmentos, el modelo puede enlazar pronombres del fragmento generado con entidades del contexto recuperado, mejorando la coherencia referencial.
- Procesamiento incremental de documentos largos: al dividir un texto en chunks, las menciones de un chunk pueden referirse a entidades de chunks anteriores; el modelo resuelve esos enlaces entre bloques consecutivos con baja latencia (17 ms por ejemplo en el benchmark del autor).
- Anonimización y trazabilidad de entidades: en tareas de seudonimización o enmascarado, identificar qué menciones del fragmento corresponden a qué entidad del contexto permite mantener la consistencia de los reemplazos.
- Evaluación de coherencia en resúmenes por secciones: comprobar si los pronombres y referencias del resumen se anclan correctamente en el texto fuente.
- Limpieza y normalización de diálogos multi-turno: en conversaciones divididas en turnos, enlazar referencias entre el turno actual y los anteriores.
- Sistemas de extracción de información sobre documentos segmentados: al procesar tablas, notas al pie o anexos separados del cuerpo principal, el modelo enlaza menciones entre el contexto y el fragmento anexo.
- Investigación en coreferencia: como baseline ligero y rápido para experimentos de correferencia cross-boundary, con una latencia muy inferior a sistemas como LingMess.

## Benchmarks y rendimiento

Resultados del test-set publicados por el autor: exact relation F1 / latencia mediana por ejemplo (ms). Evaluación con scoring basado en pares y un antecedente predicho por anáfora.

| Modelo | GAP (1.524) | LitBank (601) | OntoNotes (8.055) |
|---|---:|---:|---:|
| Cross-boundary coreference | 0.4431 / 17,3 | 0.2272 / 17,6 | 0.3651 / 16,7 |
| F-coref | 0.3869 / 27,4 | 0.2591 / 28,7 | 0.4680 / 25,9 |
| LingMess | 0.4188 / 592,6 | 0.2718 / 595,4 | 0.4876 / 595,9 |

La latencia se midió en un Apple M1 con 16 GB de RAM, batch size 1 y precisión float32. Los modelos neuronales usaron MPS; las heurísticas, CPU. Los tiempos incluyen tokenización y post-procesado, pero excluyen la carga del modelo y un ejemplo de calentamiento. El autor advierte que estas cifras no son puntuaciones estándar de benchmarks end-to-end de correferencia.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 65,78 M de parámetros; en float32 ocupa aproximadamente 260 MB de pesos, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU y en GPUs consumer como RTX 3060, RTX 4090 o Apple M1/M2. Los benchmarks del autor se ejecutaron en un Apple M1 con 16 GB de RAM.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos ~1 GB de VRAM libre (incluida la memoria unificada de Apple Silicon).
- Opciones de despliegue: el autor proporciona el paquete `cross_boundary_coref` con `AffinityModel.from_pretrained(...)`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: latencia mediana de ~17 ms por ejemplo en Apple M1 (batch size 1, float32), según el benchmark del autor.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | GAP F1 | LitBank F1 | OntoNotes F1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| Cross-boundary coreference | 65,78 M | no disponible (DistilBERT, 512 tokens) | 0.4431 | 0.2272 | 0.3651 | MIT | Hugging Face (mhaugestad/cross-boundary-coref) |
| F-coref | no disponible | no disponible | 0.3869 | 0.2591 | 0.4680 | no disponible | no disponible en la información proporcionada |
| LingMess | no disponible | no disponible | 0.4188 | 0.2718 | 0.4876 | no disponible | no disponible en la información proporcionada |

Cross-boundary coreference obtiene el mejor F1 en GAP y la menor latencia de los tres, pero queda por detrás de F-coref y LingMess en LitBank y OntoNotes. Hay que tener en cuenta que la comparación es en el protocolo del autor (scoring por pares, un antecedente por anáfora), no en benchmarks estándar end-to-end.

## Limitaciones y advertencias

- Solo soporta inglés; no hay datos de otros idiomas.
- Entradas largas se truncan a la longitud máxima del tokenizer (512 tokens en DistilBERT), lo que puede perder menciones o antecedentes.
- Puede producir enlaces incorrectos o no detectar enlaces existentes, según el propio autor.
- La evaluación en OntoNotes incluye dos ejemplos cuyo texto también aparece en entrenamiento, lo que puede inflar ligeramente los resultados.
- El solapamiento de documentos en GAP es desconocido, y otras fuentes de entrenamiento no se han auditado completamente para detectar solapamiento con los conjuntos de evaluación.
- Los benchmarks publicados no son puntuaciones estándar de evaluación end-to-end de correferencia; deben interpretarse con cautela.
- Licencia MIT: permite uso comercial sin restricciones significativas, pero conviene revisar las licencias de los datasets de entrenamiento subyacentes (GAP, LitBank, OntoNotes) si se redistribuye el modelo en contextos comerciales.
- No se documentan cuantizaciones ni formatos alternativos a safetensors.
- No hay información sobre sesgos demográficos o de otro tipo; el modelo hereda los posibles sesgos de DistilBERT y de los datasets de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mhaugestad/cross-boundary-coref
- Repositorio de código: https://github.com/mhaugestad/cross-boundary-coref
- Modelo base: https://huggingface.co/distilbert/distilbert-base-cased
- Dataset rule-based: https://huggingface.co/datasets/mhaugestad/cross-boundary-coref-rule-based
- Dataset synthetic: https://huggingface.co/datasets/mhaugestad/cross-boundary-coref-synthetic
- Dataset llm-annotated: https://huggingface.co/datasets/mhaugestad/cross-boundary-coref-llm-annotated
- Dataset GAP: https://huggingface.co/datasets/mhaugestad/cross-boundary-coref-gap
- Dataset LitBank: https://huggingface.co/datasets/mhaugestad/cross-boundary-coref-litbank
- Dataset OntoNotes: https://huggingface.co/datasets/mhaugestad/cross-boundary-coref-ontonotes
