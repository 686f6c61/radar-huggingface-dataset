# Kashif786/XLM-RoBERTa-Base-Sindhi-Hate-Speech

## Resumen

XLM-RoBERTa-Base-Sindhi-Hate-Speech es un modelo de clasificación de discurso de odio en sindhi (escritura perso-arábiga) desarrollado por el usuario Kashif786. Se trata de un ajuste fino (fine-tuning) del backbone multilingüe FacebookAI/xlm-roberta-base sobre el corpus SiHSOLD-5K, un conjunto equilibrado de 5.000 muestras de redes sociales y comentarios en sindhi. El modelo resuelve dos tareas de forma jerárquica: detección binaria de toxicidad y, condicionalmente, identificación de la entidad objetivo del mensaje tóxico en seis categorías.

La relevancia del modelo radica en su enfoque multi-tarea con enmascaramiento condicional: la segunda cabeza solo se entrena y evalúa sobre filas tóxicas, lo que evita el ruido de etiquetas en mensajes benignos. Con 278 millones de parámetros y una arquitectura transformer de 12 capas, ofrece un equilibrio entre coste computacional y rendimiento, alcanzando un Macro-F1 de detección del 96,14% y un Macro-F1 de objetivo del 88,37% en el conjunto de test.

El modelo está pensado para moderación de contenido en sindhi, un idioma de bajos recursos con escasa cobertura en herramientas de seguridad. Su licencia Apache 2.0 y su compatibilidad con la librería transformers facilitan su integración en pipelines de moderación existentes.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder (RoBERTa, 12 capas, 768 hidden, 12 cabezas de atención) con dos cabezas de clasificación multi-tarea |
| Parámetros totales | 278.049.800 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 128 tokens (max_length de entrenamiento) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | sindhi (sd), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (model.safetensors) + modeling_sihsold.py |

## Arquitectura y entrenamiento

El modelo parte del backbone XLM-RoBERTa-Base, un transformer encoder de 12 capas con 768 dimensiones ocultas, 12 cabezas de atención y un vocabulario SentencePiece de 250.002 tokens. Sobre la representación pooled (mean-pooling enmascarado) se añaden dos cabezas: `det_head`, que resuelve una clasificación binaria (0: normal/benigno, 1: tóxico/odio), y `tgt_head`, que resuelve una clasificación condicional de 6 clases de objetivo (INDIVIDUAL, ORGANIZATION_INSTITUTION, POLITICAL_FIGURE_PARTY, PUBLIC_CREATOR_ATHLETE, REGION_ORIGIN, UNTARGETED). La segunda cabeza se entrena con `ignore_index=-100` cuando la etiqueta de detección es 0, de modo que solo aprende de ejemplos tóxicos.

El entrenamiento se realizó sobre SiHSOLD-5K (3.500 train / 750 val / 750 test) con `max_length=128`, `batch_size=16`, `lr=2e-5`, optimizador AdamW, 5 épocas, `lambda_tgt=0.7` y semilla 42. La fertilidad de tokens en test es de 1,4946 tokens por palabra (36,66% de palabras divididas), un valor inferior al de mBERT (1,77) que indica mejor cobertura del vocabulario para sindhi. En inferencia, si `det_head` predice 0, el modelo emite determinísticamente `target_category = "NONE"`; si predice 1, se consulta `tgt_head`.

## Capacidades

- Detección binaria de toxicidad y discurso de odio en sindhi (perso-arábigo).
- Identificación jerárquica de la entidad objetivo del mensaje tóxico en 6 categorías.
- Clasificación multi-tarea con enmascaramiento condicional de la cabeza de objetivo.
- Manejo de texto de redes sociales y comentarios, incluyendo sarcasmo, crítica dura y contra-discurso.
- Soporte de inglés como idioma secundario por herencia del backbone multilingüe.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No dispone de modo thinking, visión ni audio.
- Capacidad de fill-mask heredada del backbone (pipeline declarado), aunque el uso previsto es clasificación.

## Casos de uso

- Moderación de comentarios en plataformas de redes sociales en sindhi: el modelo clasifica cada comentario como benigno o tóxico y, en caso de toxicidad, identifica si el objetivo es una persona, institución, figura política, creador público, región o no dirigido, permitiendo políticas de escalado diferenciadas.
- Filtrado previo en foros y secciones de comentarios de medios digitales sindhis: con 278M de parámetros y contexto de 128 tokens, puede desplegarse en CPU o GPU modesta para prefiltrar grandes volúmenes antes de revisión humana.
- Monitorización de hostilidad política y regional: las clases POLITICAL_FIGURE_PARTY y REGION_ORIGIN permiten agregar métricas de toxicidad dirigida a actores concretos y detectar campañas de acoso coordinado.
- Investigación sociolingüística: el etiquetado fino por subtipo (sarcasmo, insulto directo, hostilidad institucional, burla regional) facilita estudios cuantitativos sobre discurso de odio en sindhi.
- Sistemas de contra-discurso y apoyo comunitario: la baja tasa de falsos positivos en Counter_Speech (0,00%) y Sincere_Praise_Proverb (0,00%) permite distinguir contenido positivo y no penalizarlo en sistemas de recompensa o visibilidad.
- Detección de ciberacoso a menores y bullying: la clase Demotivation_Bullying alcanza un recall del 96,67%, útil en herramientas de protección en comunidades escolares digitales.
- Enrutamiento de casos a revisores humanos: la salida conjunta (etiqueta + objetivo) con un exact-match del 91,47% permite priorizar la cola de moderación por categoría de objetivo.

## Benchmarks y rendimiento

Resultados sobre el conjunto de test gold de SiHSOLD-5K (750 muestras), semilla 42:

| Métrica | Valor |
|---|---|
| Detection Accuracy | 96,67% |
| Detection Macro-F1 | 96,67% |
| Target Macro-F1 (filas tóxicas) | 88,40% |
| Joint Exact-Match (etiqueta + objetivo) | 91,47% |
| Multi-seed Detection F1 | 96,14 ± 0,38% |
| Multi-seed Target F1 | 88,37 ± 0,04% |
| Multi-seed Joint Exact | 90,76 ± 0,52% |

Comparativa entre modelos sobre el mismo test split:

| Modelo | Det Macro-F1 | Target Macro-F1 | Joint Exact-Match | Fertilidad |
|---|---|---|---|---|
| mBERT Base (12L, 119K) | 87,15 ± 0,60% | 70,57 ± 3,07% | 74,89 ± 1,59% | 1,77 |
| DistilmBERT Base (6L, 119K) | 87,20% | 68,58% | 72,93% | 1,77 |
| XLM-RoBERTa Base (12L, 250K) | 96,14 ± 0,38% | 88,37 ± 0,04% | 90,76 ± 0,52% | 1,49 |
| Mdistillbert-Sindhi-Hate-Speech (6L, 136K CPT) | 95,47 ± 0,57% | 87,81 ± 1,23% | 89,69 ± 0,60% | 1,25 |
| Sindhi-mBERT-136K-Sindhi-Hate-Speech (12L, 136K CPT) | 95,42 ± 0,27% | 90,06 ± 0,26% | 90,71 ± 0,23% | 1,25 |

Rendimiento por categoría de objetivo (semilla 42, 375 filas tóxicas de test):

| Categoría | Precision | Recall | F1 | Soporte |
|---|---|---|---|---|
| INDIVIDUAL | 80,00% | 82,05% | 81,01% | 78 |
| ORGANIZATION_INSTITUTION | 90,16% | 91,67% | 90,91% | 60 |
| POLITICAL_FIGURE_PARTY | 88,14% | 86,67% | 87,39% | 60 |
| PUBLIC_CREATOR_ATHLETE | 82,26% | 85,00% | 83,61% | 60 |
| REGION_ORIGIN | 100,00% | 98,33% | 99,16% | 60 |
| UNTARGETED | 90,74% | 85,96% | 88,29% | 57 |

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 1,1 GB de pesos más activaciones; en la práctica, menos de 2 GB para batch pequeño.
- VRAM estimada en FP16: alrededor de 0,6 GB de pesos.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente; también A100/H100 para despliegues de alto throughput.
- Cabe en GPU consumer y en CPU: con 278M de parámetros es viable en CPU para inferencia por lotes con latencia aceptable.
- Opciones de despliegue: transformers con el helper `modeling_sihsold.py` incluido; requiere cargar la clase personalizada `HierarchicalSindhiClassifier`. No se documenta soporte directo en vLLM, llama.cpp, Ollama ni TGI, dado que las cabezas son personalizadas.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Det Macro-F1 | Target Macro-F1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| XLM-RoBERTa-Base-Sindhi-Hate-Speech | 278M | 128 | 96,14% | 88,37% | Apache 2.0 | Hugging Face |
| Sindhi-mBERT-136K-Sindhi-Hate-Speech | no disponible | no disponible | 95,42% | 90,06% | no disponible | Hugging Face |
| Mdistillbert-Sindhi-Hate-Speech | no disponible | no disponible | 95,47% | 87,81% | no disponible | Hugging Face |
| mBERT Base | 178M aprox. | 512 | 87,15% | 70,57% | Apache 2.0 | Hugging Face |

El modelo destaca en detección y exact-match conjunto frente a mBERT y DistilmBERT, mientras que Sindhi-mBERT-136K obtiene un Target F1 ligeramente superior (90,06% frente a 88,37%) a costa de un rendimiento inferior en detección y en exact-match conjunto.

## Limitaciones y advertencias

- El contexto máximo es de 128 tokens, insuficiente para comentarios largos o hilos completos; los textos más largos se truncan.
- El modelo se entrenó exclusivamente sobre SiHSOLD-5K (5.000 muestras), un corpus pequeño; puede generalizar mal a dominios, dialectos o registros no representados.
- Riesgo de alucinación y falsos positivos en textos benignos con carga emocional: la tasa de falsos positivos en Encouragement_Support es del 5,71% y en Short_Benign_Reply del 3,33%.
- El rendimiento en INDIVIDUAL es el más bajo (F1 81,01%), por lo que la identificación de personas concretas como objetivo es menos fiable.
- El modelo solo cubre sindhi e inglés; no debe usarse con otros idiomas sin validación previa.
- La licencia Apache 2.0 permite uso comercial, pero no se documentan evaluaciones de sesgo ni auditorías de equidad.
- Requiere cargar código personalizado (`modeling_sihsold.py`) con `trust_remote_code` implícito, lo que introduce un riesgo de seguridad en entornos no controlados.
- No se documentan datos sobre sesgos de género, religión o etnia; se recomienda validación específica antes de producción.
- El pipeline declarado es `fill-mask` por herencia del backbone, pero el uso previsto es clasificación; no debe interpretarse como modelo generativo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Kashif786/XLM-RoBERTa-Base-Sindhi-Hate-Speech
- Repositorio GitHub (dataset, pipeline y código de entrenamiento): https://github.com/kashifaliturk/SiHSOLD-3K-Sindhi-Hate-Speech
- Modelo base: https://huggingface.co/FacebookAI/xlm-roberta-base
