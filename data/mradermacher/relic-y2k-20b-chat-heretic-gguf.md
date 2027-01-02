# mradermacher/Relic-Y2K-20B-Chat-heretic-GGUF

## Resumen
Relic-Y2K-20B-Chat-heretic es un modelo de lenguaje de 20.356.438.400 parámetros (~20B) afinado para conversación y publicado en el Hub por cointeleporting. Su rasgo diferencial es que se presenta como un modelo "point-in-time" con orientación historical/y2k: según las etiquetas de la model card, se ha diseñado como un modelo reproducible y orientado a forecasting. Este repositorio concreto, mradermacher/Relic-Y2K-20B-Chat-heretic-GGUF, es una colección de cuantizaciones GGUF generadas por mradermacher a partir de los pesos originales en formato Hugging Face.

El modelo base deriva de una variante "heretic", etiquetada como uncensored, decensored y abliterated, lo que indica que ha recibido un procedimiento de abliteración (supresión de direcciones de rechazo en el espacio de activaciones) para reducir las negativas sistemáticas a peticiones sensibles. Además, la model card lista dos datasets de ajuste con postura de seguridad oppositoria (mlabonne/harmful_behaviors y mlabonne/harmless_alpaca), empleados habitualmente para medir o moldear la calibración del rechazo en modelos abliterados.

Su relevancia práctica radica en la disponibilidad de GGUF de 11,6 GB (Q2_K/Q3_K_S) a 21,7 GB (Q8_0), lo que permite ejecutar un modelo de 20B en GPUs de consumo de 16-24 GB y en CPU con llama.cpp, con licencia Apache 2.0 y pesos publicados en safetensors (original) y GGUF (este repo). No se dispone de información pública sobre arquitectura interna, longitud de contexto ni benchmarks.

## Especificaciones técnicas
| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer causal de 20,36B de parámetros; detalles internos (capas, cabezas, dimensiones) no disponibles |
| Parámetros totales | 20.356.438.400 (~20,36B) |
| Parámetros activos | no disponible (no indicado como MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q2_K, Q3_K_S, IQ4_XS, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 (más variantes weighted/imatrix en el repo i1-GGUF) |
| Idiomas soportados | inglés (etiqueta `language: en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (este repo); safetensors/HF Transformers en el modelo base |

## Arquitectura y entrenamiento
El repositorio es una cuantización GGUF del modelo base cointeleporting/Relic-Y2K-20B-Chat-heretic. La model card no detalla la arquitectura más allá de las etiquetas (relic, point-in-time, historical, y2k, forecasting, chat) y del tamaño de 20,36B de parámetros. Se trata, por tanto, de un transformer autoregresivo con ajuste conversacional, tratado con un procedimiento de abliteración ("heretic") que suprime direcciones de activación asociadas a la negativa de respuesta, manteniendo una función de chat estándar.

No se han publicado datos sobre número de tokens de entrenamiento, composición del corpus, mezcla de datos, ni sobre si hubo RLHF, DPO u otros métodos de alineación. Los datasets listados en la model card (mlabonne/harmful_behaviors y mlabonne/harmless_alpaca) son de referencia para la evaluación o el ajuste de la postura de seguridad, no evidencia de un corpus general de preentrenamiento. La generación de cuantizaciones GGUF sigue el procedimiento estándar de mradermacher: conversión a GGUF en tipo f16 con cuantización de tensores de salida, produciendo variantes Q2_K a Q8_0 e IQ4_XS, más una familia weighted/imatrix en el repo `-i1-GGUF`.

## Capacidades
- Generación de texto en inglés con formato de chat conversacional multi-turno.
- Modo conversacional sin censura sistemática (etiquetas uncensored, decensored, abliterated) para peticiones que un modelo alineado por defecto rechazaría.
- Orientación a tareas de forecasting y análisis de contexto "point-in-time" / historical (y2k), según las etiquetas de la model card.
- Reproducibilidad: la combinación de cuantizaciones estándar y etiqueta `reproducible` facilita ejecuciones deterministas en llama.cpp.
- No se ha documentado soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.
- Capacidad multilingüe: no disponible; la model card declara solo inglés.

## Casos de uso
- Análisis histórico y ejercicios de forecasting: el modelo está etiquetado como point-in-time / y2k, por lo que puede utilizarse en prototipos de simulación de escenarios y análisis de contexto histórico sin contaminación de información posterior, siempre que se valide su calidad de forma empírica.
- Investigación en seguridad y abliteración: útil para estudiar el efecto de la supresión de direcciones de rechazo y comparar su comportamiento frente a modelos alineados por defecto, empleando los datasets mlabonne/harmful_behaviors y mlabonne/harmless_alpaca como referencia.
- Prototipado de chat en local: con Q4_K_M (15,1 GB) puede desplegarse en una GPU de 24 GB con llama.cpp u Ollama para pruebas de conversación multi-turno en inglés.
- Evaluación comparativa de cuantizaciones: el repo ofrece 11 cuantizaciones distintas del mismo modelo; puede usarse para medir degradación de perplejidad y calidad percibida entre Q2_K, Q4_K_M y Q8_0 sobre el mismo checkpoint.
- Generación de contenido en pipelines editoriales experimentales: al no aplicar filtros de seguridad, requiere revisión humana obligatoria; útil solo en entornos controlados con un filtro posterior.
- Despliegue en CPU/edge: con Q3_K_S o Q2_K (11,6 GB) puede correr en CPU con cuantización GGUF, lo que permite pruebas en estaciones de trabajo sin GPU dedicada.
- Integración en endpoints compatibles: la etiqueta `endpoints_compatible` indica que puede servirse mediante runtimes tipo llama.cpp server o vLLM-gguf para pruebas de API.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- Inferencia en GPU con Q4_K_M (15,1 GB): requiere aproximadamente 16-18 GB de VRAM incluyendo KV cache; cabe en RTX 4090 (24 GB), A100 40/80 GB, H100 y en GPUs de 16 GB solo con contexto corto.
- Inferencia con Q8_0 (21,7 GB): requiere ~22-24 GB de VRAM; cabe en RTX 4090 con contexto reducido y en A100/H100 sin problemas.
- Cuantizaciones bajas (Q2_K / Q3_K_S, 11,6 GB): ejecutables en GPU de 12-16 GB y en CPU con llama.cpp; la calidad se degrada, según la model card para Q3_K_M ("lower quality").
- Recomendación del autor: Q4_K_S (14,1 GB) y Q4_K_M (15,1 GB) marcadas como "fast, recommended"; Q8_0 marcada como "fast, best quality".
- Opciones de despliegue: llama.cpp, Ollama, régimen GGUF compatible con endpoints; vLLM y TGI no tienen soporte GGUF estándar, requieren los pesos originales en safetensors del modelo base.
- Latencia y throughput: no disponible; no se han publicado mediciones.

## Comparativa con modelos similares
No se dispone de modelos comparables documentados en la información proporcionada. La categoría más próxima (LLM abliterados de ~20B en formato GGUF) no tiene referencias de rendimiento publicadas en este conjunto de datos, por lo que cualquier comparación numérica sería especulativa.

## Limitaciones y advertencias
- Modelo abliterado (uncensored/decensored): no aplica filtros de seguridad por defecto, por lo que puede producir contenido dañino, sesgado o inapropiado. Requiere moderación externa obligatoria en cualquier uso con usuarios finales.
- Sesgos conocidos: no disponibles; no se han publicado análisis de sesgo, pero un modelo entrenado principalmente en inglés y ajustado sin filtros de seguridad presenta riesgo elevado de contenido sesgado.
- Riesgo de alucinación: no cuantificado; no hay benchmarks de veracidad ni de seguimiento de instrucciones.
- Idioma: declarado solo inglés; el uso en otros idiomas (castellano incluido) no está respaldado por la documentación.
- Contexto: longitud de contexto no disponible; no se debe asumir una ventana amplia (por ejemplo, 128k) sin verificar el config del modelo base.
- Calidad de las cuantizaciones bajas: la propia card señala Q3_K_M como "lower quality"; Q2_K y Q3_K_S son opciones de compromiso para hardware limitado. Se recomienda Q4_K_M o superior para producción.
- Licencia Apache 2.0: permite uso comercial y modificación con atribución; no obstante, la responsabilidad por contenido generado con un modelo abliterado recae en el desplegador.
- Reproducibilidad: la etiqueta `reproducible` no va acompañada de metodología publicada en los datos disponibles.
- Estado del proyecto: el modelo base y las cuantizaciones se publicaron en diciembre de 2026; no hay historial de mantenimiento ni de versiones corregidas.

## Enlaces
- Repositorio GGUF: https://huggingface.co/mradermacher/Relic-Y2K-20B-Chat-heretic-GGUF
- Modelo base: https://huggingface.co/cointeleporting/Relic-Y2K-20B-Chat-heretic
- Cuantizaciones weighted/imatrix: https://huggingface.co/mradermacher/Relic-Y2K-20B-Chat-heretic-i1-GGUF
- Página de descargas de mradermacher: https://hf.tst.eu/model#Relic-Y2K-20B-Chat-heretic-GGUF
- Guía de uso de GGUF (README de referencia de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfica de perplejidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre tipos de cuantización (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y peticiones de cuantización de mradermacher: https://huggingface.co/mradermacher/model_requests
- Dataset de referencia: https://huggingface.co/datasets/mlabonne/harmful_behaviors
- Dataset de referencia: https://huggingface.co/datasets/mlabonne/harmless_alpaca
