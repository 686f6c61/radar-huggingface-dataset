# Kashif786/DistilmBERT-Base-Sindhi-Hate-Speech

## Resumen
DistilmBERT-Base-Sindhi-Hate-Speech es un modelo de clasificación de discurso de odio en sindhi (escritura perso-arábiga), desarrollado por Kashif786. Se trata de un ajuste fino del checkpoint `distilbert-base-multilingual-cased` (6 capas, 768 de dimensión oculta, 12 cabezas de atención, 134,7 millones de parámetros) sobre el corpus SiHSOLD-5K, un conjunto equilibrado de 5.000 muestras de redes sociales y comentarios en sindhi.

El modelo resuelve dos tareas de forma jerárquica: primero una detección binaria de toxicidad (normal frente a tóxico/odio) y, condicionalmente, la identificación de la entidad objetivo del mensaje entre seis categorías (individuo, organización, figura política, creador público, región de origen y sin objetivo). Esta arquitectura de dos cabezas con enmascaramiento de la segunda tarea cuando el texto es benigno permite un análisis más granular que un simple clasificador binario.

Su relevancia radica en ser una línea base controlada y reproducible (semilla 42) para el sindhi, un idioma de bajos recursos con escasa cobertura en herramientas de moderación. El modelo está pensado explícitamente como referencia sin adaptación de vocabulario, frente a variantes con continuación de preentrenamiento (CPT) que alcanzan rendimientos notablemente superiores.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | DistilBERT (transformer encoder de 6 capas, 768 oculto, 12 cabezas) con dos cabezas de clasificación jerárquicas |
| Parámetros totales | 134.740.232 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 128 tokens (longitud máxima de entrenamiento) |
| Tipos de cuantización | no disponible (pesos safetensors en fp32; admite cuantización dinámica estándar de PyTorch/ONNX, no documentada por el autor) |
| Idiomas soportados | sindhi (sd, perso-arábigo), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con `modeling_sihsold.py` para las cabezas personalizadas) |

## Arquitectura y entrenamiento
El modelo parte del vocabulario multilingüe estándar de 119.547 tokens WordPiece de DistilmBERT, sin adaptación al perso-arábigo sindhi, lo que produce aproximadamente un 34,7% de tokens desconocidos (UNK) y una fertilidad de 1,7726 tokens por palabra (46,14% de palabras divididas) en el conjunto de test. Sobre el encoder compartido se aplica un mean-pooling enmascarado y dos cabezas: `det_head` (2 clases) y `tgt_head` (6 clases), esta última entrenada con `ignore_index=-100` cuando la etiqueta de detección es 0, de modo que solo aprende de las filas tóxicas.

El ajuste fino se realizó sobre SiHSOLD-5K (3.500 entrenamiento, 750 validación, 750 test) con `max_length=128`, `batch_size=16`, `lr=2e-5`, optimizador AdamW, 5 épocas, `lambda_tgt=0.7` y semilla 42. En inferencia, si la cabeza de detección predice 0, el modelo devuelve determinísticamente `target_category = "NONE"`; si predice 1, se resuelve la entidad objetivo con la segunda cabeza.

## Capacidades
- Detección binaria de toxicidad y discurso de odio en sindhi (normal frente a tóxico/abusivo/odio).
- Identificación jerárquica de la entidad objetivo en mensajes tóxicos: individuo, organización o institución, figura política o partido, creador público o deportista, región de origen y toxicidad sin objetivo.
- Clasificación de subtipos tóxicos implícitos como sarcasmo, hostilidad política, burla regional, hostilidad institucional y toxicidad mediática (evaluados en el conjunto de test).
- Procesamiento de comentarios cortos de redes sociales y texto de opinión.
- Capacidad multilingüe limitada al vocabulario multilingüe heredado (sindhi e inglés).
- No soporta tool calling, function calling, razonamiento multi-paso ni modo thinking; es un clasificador, no un modelo generativo.
- No dispone de capacidades de visión ni audio.

## Casos de uso
- Moderación de comentarios en plataformas sindhi: el modelo clasifica cada comentario como benigno o tóxico y, en el segundo caso, indica la entidad atacada, lo que permite priorizar revisiones humanas por tipo de objetivo (por ejemplo, proteger a figuras políticas o regiones concretas).
- Filtrado previo en foros y secciones de noticias: con 128 tokens de contexto cubre comentarios cortos típicos de redes sociales, y su coste de inferencia es bajo al ser un encoder de 6 capas.
- Análisis de discurso de odio dirigido a instituciones: la categoría `ORGANIZATION_INSTITUTION` alcanza un F1 de 74,77%, adecuada para monitorizar hostilidad contra medios u organismos.
- Investigación sociolingüística en sindhi: la salida jerárquica permite estudiar la distribución de objetivos de toxicidad (regional, político, individual) en corpus anotados.
- Detección de burla regional y hostilidad política: con recall del 93,33% en `Regional_Mockery` y del 95,08% en `Political_Hostility`, sirve para alertas tempranas en contextos electorales o territoriales.
- Etiquetado asistido de datasets: el modelo puede preanotar grandes volúmenes de comentarios sindhi para revisión humana posterior, reduciendo el coste de anotación manual.
- Línea base en experimentos de adaptación de dominio: al ser un checkpoint sin CPT, es útil como referencia controlada al comparar variantes con vocabulario adaptado.

## Benchmarks y rendimiento

Resultados sobre el conjunto de test dorado de SiHSOLD-5K (750 muestras), semilla 42:

| Métrica | Valor |
|---|---|
| Exactitud de detección | 87,20% |
| Macro-F1 de detección | 87,20% |
| Macro-F1 de objetivo (filas tóxicas) | 68,58% |
| Exactitud conjunta (etiqueta + objetivo) | 72,93% |

Comparativa entre modelos sobre el mismo split de test:

| Modelo | Det Macro-F1 | Target Macro-F1 | Joint Exact-Match | Fertilidad |
|---|---|---|---|---|
| mBERT Base (12L, 119K) | 87,15 ± 0,60% | 70,57 ± 3,07% | 74,89 ± 1,59% | 1,77 |
| DistilmBERT Base (6L, 119K) | 87,20% | 68,58% | 72,93% | 1,77 |
| XLM-RoBERTa Base (12L, 250K) | 96,14 ± 0,38% | 88,37 ± 0,04% | 90,76 ± 0,52% | 1,49 |
| Mdistillbert-Sindhi-Hate-Speech (6L, 136K CPT) | 95,47 ± 0,57% | 87,81 ± 1,23% | 89,69 ± 0,60% | 1,25 |
| Sindhi-mBERT-136K-Sindhi-Hate-Speech (12L, 136K CPT) | 95,42 ± 0,27% | 90,06 ± 0,26% | 90,71 ± 0,23% | 1,25 |

Rendimiento por categoría objetivo (375 filas tóxicas de test):

| Categoría | Precisión | Recall | F1 | Soporte |
|---|---|---|---|---|
| INDIVIDUAL | 69,57% | 41,03% | 51,61% | 78 |
| ORGANIZATION_INSTITUTION | 85,11% | 66,67% | 74,77% | 60 |
| POLITICAL_FIGURE_PARTY | 66,67% | 73,33% | 69,84% | 60 |
| PUBLIC_CREATOR_ATHLETE | 51,72% | 75,00% | 61,22% | 60 |
| REGION_ORIGIN | 79,10% | 88,33% | 83,46% | 60 |
| UNTARGETED | 67,74% | 73,68% | 70,59% | 57 |

Diagnósticos por subtipo (semilla 42): tasa de falsos positivos del 14,29% en `Benign_General`, 25,71% en `Counter_Speech`, 10,87% en `Hard_Negative_Critique` y 10,00% en `Short_Benign_Reply`; recall del 90,91% en `Direct_Abuse`, 84,21% en `Direct_Insult`, 83,33% en `Demotivation_Bullying`, 87,50% en `Implicit_Sarcasm` y 92,98% en `Untargeted_Toxicity`.

## Requisitos de hardware
- VRAM estimada para inferencia en fp32: aproximadamente 0,5 GB de pesos (134,7 millones de parámetros), más overhead de activaciones; cabe holgadamente en cualquier GPU consumer con 4 GB o más.
- GPU recomendadas: cualquier GPU moderna es suficiente; una RTX 3060, RTX 4090, T4, A100 o H100 pueden ejecutar el modelo sin problemas. Para lotes grandes, una GPU con 8-16 GB permite throughput alto.
- Cabe en GPU consumer: sí, en cualquier tarjeta con al menos 4 GB de VRAM, e incluso en CPU para volúmenes moderados.
- Opciones de despliegue: PyTorch con `transformers` y el helper `modeling_sihsold.py` incluido en el repositorio; exportación a ONNX o TorchScript posible para serving; no se documenta integración directa con vLLM, llama.cpp, Ollama ni TGI (son herramientas orientadas a modelos generativos).
- Latencia y throughput estimados: no disponible en la información proporcionada; al ser un encoder de 6 capas con contexto de 128 tokens, la latencia por muestra es del orden de milisegundos en GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Det Macro-F1 | Target Macro-F1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| DistilmBERT-Base-Sindhi-Hate-Speech | 134,7M | 128 | 87,20% | 68,58% | Apache 2.0 | Hugging Face |
| Mdistillbert-Sindhi-Hate-Speech | 6L, vocab 136K CPT | 128 | 95,47% | 87,81% | no disponible | Hugging Face |
| Sindhi-mBERT-136K-Sindhi-Hate-Speech | 12L, vocab 136K CPT | 128 | 95,42% | 90,06% | no disponible | Hugging Face |
| XLM-RoBERTa Base | 12L, vocab 250K | 128 | 96,14% | 88,37% | no disponible | Hugging Face |

La comparativa muestra que este checkpoint sin adaptación de vocabulario queda por debajo de las variantes con CPT y de XLM-RoBERTa Base en las tres métricas, con una diferencia de aproximadamente 8 puntos en detección y 20 puntos en resolución de objetivo frente a las mejores variantes.

## Limitaciones y advertencias
- Vocabulario no adaptado: el 34,7% de tokens UNK en perso-arábigo sindhi degrada la representación y explica en parte su rendimiento inferior frente a modelos con CPT.
- Ventana de contexto de solo 128 tokens: los comentarios largos se truncan, lo que puede perder información relevante para la clasificación.
- Tasa de falsos positivos del 25,71% en `Counter_Speech`: el modelo confunde con frecuencia discurso de contranarrativa con toxicidad, un riesgo importante en moderación automática.
- Bajo recall en la categoría `INDIVIDUAL` (41,03%): muchos ataques dirigidos a personas concretas no se identifican correctamente.
- Entrenado sobre un corpus de 5.000 muestras: el dominio y la distribución de test pueden no generalizar a otras plataformas, dialectos o registros del sindhi.
- Riesgo de sesgo hacia los subtipos sobrerrepresentados en el corpus (por ejemplo, `Hard_Negative_Critique` con 138 muestras frente a `Implicit_Sarcasm` con 8).
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el rendimiento en producción ni sobre el tratamiento de datos personales en los comentarios analizados.
- No es un modelo generativo: no debe usarse para tareas de resumen, traducción o diálogo.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Kashif786/DistilmBERT-Base-Sindhi-Hate-Speech
- Repositorio GitHub (dataset, pipeline y código de entrenamiento): https://github.com/kashifaliturk/SiHSOLD-3K-Sindhi-Hate-Speech
- Modelo base: https://huggingface.co/distilbert/distilbert-base-multilingual-cased
