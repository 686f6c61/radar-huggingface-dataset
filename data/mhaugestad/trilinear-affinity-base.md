# mhaugestad/trilinear-affinity-base

## Resumen
Trilinear Affinity Base es un checkpoint preentrenado de extracción de relaciones dirigidas, desarrollado por el usuario mhaugestad y publicado en Hugging Face el 28 de diciembre de 2026. El modelo recibe un fragmento de texto junto con descripciones de relaciones en lenguaje natural y produce matrices de afinidad entre pares de tokens, que después se decodifican en relaciones sujeto-objeto-relación.

Se construye sobre el codificador DistilBERT (`distilbert-base-uncased`) y añade tres proyecciones (sujeto, objeto y relación) de 128 dimensiones con una interacción trilineal. El checkpoint publicado suma 66.658.560 parámetros y ocupa 0,3 GB en el repositorio. Está preentrenado sobre datos sintéticos de relaciones generales y afinado en CoNLL-04, donde alcanza un F1 de relación estricto del 52,71 % y relajado del 71,83 %.

Es relevante para quien investiga extracción de relaciones con esquemas abiertos, porque permite especificar la relación en lenguaje natural en lugar de entrenar un clasificador distinto por tipo. No obstante, el propio autor advierte que no es un extractor zero-shot validado y que debe usarse como base para fine-tuning supervisado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder DistilBERT con proyecciones trilineales de 128 dimensiones para sujeto, objeto y relación |
| Parametros totales | 66.658.560 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada de `distilbert-base-uncased`, 512 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (codificador base `uncased` en inglés) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Libreria | custom (`trilinear_affinity`) |
| Tamaño del repositorio | 0,3 GB |
| Descargas | 38 |
| Likes | 1 |

## Arquitectura y entrenamiento
El modelo parte de `distilbert-base-uncased` como codificador y aplica tres proyecciones lineales de 128 dimensiones a las representaciones de los tokens. Los logits de afinidad se calculan como `A[r,i,j] = sum(subject[i,p] * object[j,p] * relation[r,p])`, es decir, una interacción trilineal entre las proyecciones de sujeto, objeto y relación. La salida es una matriz de afinidad por relación que un decodificador de componentes conectadas rectangulares convierte en tramos candidatos. La función de pérdida es entropía cruzada binaria enmascarada sobre pares válidos de texto/token.

El preentrenamiento se realizó sobre datos sintéticos de relaciones generales del dataset `synthetic_gpt54_mini_combined_with_negatives`. La configuración reportada incluye learning rate 5e-5, `positive_weight` 5.0, weight decay 0.01, batch size 16, 5 épocas, semilla 42 y umbral 0.50. El checkpoint corresponde a `epoch=4-step=13019`. En validación de preentrenamiento se reportan AP 86,78 % y F1 de par 77,04 %.

## Capacidades
- Extracción de relaciones dirigidas entre pares de tokens en un pasaje de texto.
- Consultas de relación en lenguaje natural: la relación se describe textualmente y se proyecta al espacio trilineal.
- Salida orientada a pares: matrices de afinidad sujeto-objeto por relación, con umbral configurable (0,50 por defecto).
- Decodificación de regiones de afinidad en tramos mediante componentes conectadas rectangulares.
- Interfaz de inferencia (`predict`) y de ajuste supervisado (`fit`) en la librería `trilinear_affinity`.
- No soporta tool calling, ni agentes, ni visión, ni audio según la información disponible.
- Capacidades multilingües no disponibles; el codificador base está entrenado en inglés sin distinción de mayúsculas.

## Casos de uso
- Investigación en extracción de relaciones con esquemas abiertos: usar el checkpoint como inicialización para entrenar sobre datasets anotados de dominios concretos, aprovechando que la relación se define con texto libre en lugar de un conjunto cerrado de etiquetas.
- Fine-tuning sobre datasets corporativos propios: ajustar `RelationExtractor.fit` con anotaciones de la organización para adaptar las proyecciones trilineales al dominio y a las relaciones de interés.
- Experimentalmente, extracción de relaciones fuera de dominio: permitir que el sistema deje al usuario describir la relación deseada y evaluar la calidad mediante umbrales y postproceso, siempre con validación humana.
- Componente en pipelines de anotación asistida: generar candidatos de pares sujeto-objeto para que un humano revise en una herramienta de anotación, reduciendo el coste de construir nuevos conjuntos de datos.
- Prototipos de análisis documental: extraer patrones de relación (empleo, pertenencia, organización) en informes internos, con umbrales ajustados y revisión posterior al no estar validado para producción.
- Benchmarking metodológico: comparar el decodificador trilineal con clasificadores multi-clase sobre CoNLL-04 u otros datasets anotados, dado que el propio autor reporta métricas de par y de relación.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto |
|---|---|---|
| AP de par (validacion de preentrenamiento) | 86,78 % | Datos sintéticos de relaciones generales |
| F1 de par (validacion de preentrenamiento) | 77,04 % | Datos sintéticos de relaciones generales |
| AP de par | 68,56 % | CoNLL-04, validación |
| F1 de par | 66,93 % | CoNLL-04, validación |
| F1 de relación estricto | 52,71 % | CoNLL-04, validación |
| F1 de relación relajado | 71,83 % | CoNLL-04, validación |

No se han publicado resultados comparativos con otros modelos en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia en fp32: alrededor de 270 MB para los 66,66 M de parámetros, más activaciones; es un modelo pequeño que cabe en cualquier GPU con 1-2 GB libres.
- GPU recomendadas: cualquier GPU consumer, desde una GTX con 4 GB hasta una RTX 4090; incluso funciona en CPU para lotes pequeños.
- Cabe en GPU consumer: sí, con amplio margen; también en entornos sin GPU.
- Opciones de despliegue: la librería custom `trilinear_affinity` es la única documentada. No se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI; al ser un pipeline custom no está claro que exporte a formatos estándar sin conversión.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Tarea |
|---|---|---|---|---|
| Trilinear Affinity Base | 66,66 M | no disponible | no disponible | Extracción de relaciones dirigidas |
| `distilbert-base-uncased` | 66 M | 512 tokens | Apache 2.0 | Clasificación de texto / codificador base |
| Modelos de relación multi-clase sobre BERT | 66-110 M | 512 tokens | habitualmente MIT/Apache 2.0 | Clasificación de pares |
| No disponible | - | - | - | - |

El checkpoint comparte tamaño y base con DistilBERT, y la principal diferencia es la cabeza trilineal con relación en lenguaje natural y el decodificador de componentes conectadas. Los modelos comparables de extracción de relaciones con esquemas abiertos no se han proporcionado en la información disponible.

## Limitaciones y advertencias
- Sesgos: el preentrenamiento usa datos sintéticos y basados en reglas, que contienen posibles errores de anotación y sesgos sistemáticos.
- Alucinación: el autor advierte explícitamente que no es un clasificador zero-shot validado; sin fine-tuning específico puede generar falsos positivos o regiones de afinidad incorrectas.
- Limitaciones de contexto o idioma: no se declaran idiomas soportados; el codificador base es `uncased` en inglés y tiene ventana de 512 tokens.
- Restricciones de licencia: no hay licencia del repositorio ni de los datos; el autor indica que deben revisarse las licencias upstream de DistilBERT y la procedencia del dataset sintético antes de publicar. No se asume permiso comercial.
- Evidencia insuficiente: la evaluación downstream se limita a una semilla y a la validación de CoNLL-04; no hay test externo ni validación humana de zero-shot.
- Fallos conocidos: relaciones espurias, errores de frontera y relaciones omitidas en métricas estrictas; el decodificador puede unir o partir regiones de afinidad.
- Producción: no apto para sistemas legales o médicos sin evaluación específica de la tarea.

## Enlaces
- Hugging Face: https://huggingface.co/mhaugestad/trilinear-affinity-base
- No se dispone de otros enlaces (papers, blogs, repos o demos) en la información proporcionada.
