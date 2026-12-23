# ChengyouXin/cacheverifier-lmarena

## Resumen

`ChengyouXin/cacheverifier-lmarena` es un cross-encoder de 22,7 millones de parámetros afinado a partir de `cross-encoder/ms-marco-MiniLM-L6-v2`. Su tarea es puntuar pares `(consulta nueva, respuesta en caché)` y decidir si la respuesta cacheada puede reutilizarse, lo que lo convierte en un verificador para cachés semánticas de LLM. Es el checkpoint de investigación asociado al artículo "Synchronous Online Verification Gating in Semantic Caches" y al servicio CacheVerifier.

El interés práctico está en la zona gris de la caché semántica: cuando la similitud de embeddings entre la consulta nueva y la original cae entre τ_low = 0,80 y τ_high = 0,97, un umbral de similitud no basta para decidir. Este modelo lee ambos textos conjuntamente y emite una única puntuación de reutilización. Fue entrenado sobre 11.271 pares de la zona gris del conjunto SemCacheLmArena, con partición por posición en el flujo (70 % entrenamiento, 30 % test), no aleatoria.

Su relevancia es doble: por un lado, mejora el AUC en held-out de 0,7212 (modelo base sin afinar) a 0,8789; por otro, es un ejemplo de checkpoint publicado únicamente para reproducibilidad, con licencia restrictiva y limitaciones documentadas de forma explícita por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cross-encoder basado en transformer BERT (sequence-classification, 1 etiqueta de salida) |
| Parametros totales | 22.713.601 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (longitud máxima de secuencia) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; admite cuantización estándar de sentence-transformers/ONNX no documentada por el autor) |
| Idiomas soportados | inglés únicamente |
| Licencia | all-rights-reserved (no cubierto por Apache-2.0 / CC BY 4.0 del repositorio de investigación) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Se trata de un cross-encoder: un transformer tipo BERT que recibe el par de textos concatenado y produce una puntuación escalar mediante una cabeza de clasificación binaria. El modelo base es `cross-encoder/ms-marco-MiniLM-L6-v2`, entrenado originalmente sobre MS MARCO para reranking. La función de pérdida del ajuste fino es `BinaryCrossEntropyLoss`.

El conjunto de entrenamiento es SemCacheLmArena (Hugging Face `vCache/SemBenchmarkLmArena`), con 11.271 pares de entrenamiento y 4.831 de test, todos ellos en la zona gris de similitud (0,80–0,97) y con prompts conversacionales. La partición se hizo por posición en el flujo, lo que evita fuga de información entre entrenamiento y evaluación. No se documentan en la información disponible detalles sobre número de tokens de entrenamiento, composición completa del dataset ni uso de RLHF o DPO.

## Capacidades

- Puntuación de pares de textos para decidir si una respuesta cacheada es reutilizable para una consulta nueva.
- Reranking de textos y búsqueda semántica, por herencia de su base cross-encoder.
- Salida de una única puntuación por par, con umbral a elegir por el usuario sobre sus propios datos de validación.
- Integración directa con la librería `sentence-transformers` mediante la clase `CrossEncoder`.
- Compatible con `text-embeddings-inference` y con endpoints de Hugging Face.
- Sin soporte de tool calling, agentes, visión, audio ni modo de razonamiento explícito.
- Capacidad multilingüe: no; solo inglés.

## Casos de uso

- Verificación de caché semántica en producción: antes de servir una respuesta cacheada, el modelo puntúa el par `(consulta nueva, respuesta cacheada)` y solo se reutiliza si supera un umbral calibrado con datos propios. Es el caso de uso para el que fue entrenado.
- Reproducción de resultados de investigación: permite replicar la sección 5.6 del artículo con el checkpoint exacto que generó las cifras publicadas.
- Reranking en pipelines de búsqueda: al ser un cross-encoder derivado de MS MARCO MiniLM, puede reordenar candidatos recuperados por un retriever bi-encoder en aplicaciones de búsqueda documental en inglés.
- Filtrado de respuestas en sistemas de FAQ conversacionales: en flujos de soporte con preguntas repetidas, reduce el coste de inferencia al evitar llamadas al LLM cuando la respuesta previa es válida.
- Evaluación comparativa de umbrales: sirve como referencia para medir cuánto aporta un verificador aprendido frente a un simple umbral de similitud coseno en un dominio concreto.
- Docencia y experimentación sobre cachés semánticas: su tamaño reducido (0,1 GB de repo) permite ejecutarlo en cualquier equipo y estudiar el comportamiento de la zona gris en condiciones controladas.

## Benchmarks y rendimiento

| Modelo | AUC en held-out |
|---|---|
| Modelo base sin afinar (`cross-encoder/ms-marco-MiniLM-L6-v2`) | 0,7212 |
| Este checkpoint | 0,8789 |

Dato adicional del artículo (Paper C, DOI 10.5281/zenodo.22661311): en pares deliberadamente engañosos (negación, cambio de número, entidad o acción), este checkpoint acepta falsamente el 87,6 % frente al 84,0 % del modelo base sin afinar.

No se han publicado en la información disponible resultados de benchmarks generales como MMLU, HumanEval o GSM8K, que no aplican a un modelo de ranking.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en fp32 (22,7 M de parámetros, unos 91 MB de pesos) más el overhead de activaciones para secuencias de hasta 512 tokens; el repositorio ocupa 0,1 GB.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU con latencia de milisegundos por par. Cualquier GPU consumer (GTX 1060, RTX 3060, RTX 4090) es sobrada.
- Cabe en cualquier GPU consumer y en entornos sin GPU.
- Opciones de despliegue: `sentence-transformers` (CrossEncoder), `text-embeddings-inference`, endpoints de Hugging Face; también exportable a ONNX para inferencia en CPU.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño del modelo se espera del orden de pocos milisegundos por par en GPU y decenas de milisegundos en CPU, pero son estimaciones no verificadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Notas |
|---|---|---|---|---|---|
| `ChengyouXin/cacheverifier-lmarena` | 22,7 M | 512 tokens | Verificación de reutilización de caché (cross-encoder) | all-rights-reserved | AUC 0,8789 en su benchmark |
| `cross-encoder/ms-marco-MiniLM-L6-v2` | ~22,7 M | 512 tokens | Reranking MS MARCO | Apache-2.0 (según el modelo base) | AUC 0,7212 en el mismo benchmark; base de este checkpoint |
| `cross-encoder/nli-MiniLM2-L6-H768` | ~22,7 M | 512 tokens | NLI (SNLI + MultiNLI) | Apache-2.0 | Base por defecto del servicio comercial CacheVerifier, no de este checkpoint |

La comparativa se limita a modelos de la misma familia y tamaño; no se dispone de datos de otros verificadores de caché semántica en la información proporcionada.

## Limitaciones y advertencias

- Licencia all-rights-reserved: el checkpoint no está cubierto por las licencias Apache-2.0 ni CC BY 4.0 del repositorio de investigación, y se publica solo para reproducir los resultados del artículo. No es apto para uso comercial.
- El modelo base se entrenó sobre MS MARCO, cuyos términos restringen el uso a investigación no comercial.
- No es el modelo del servicio CacheVerifier: el servicio comercial afina un verificador distinto por cliente, por defecto desde `cross-encoder/nli-MiniLM2-L6-H768`.
- Entrenado sobre el tráfico de un único benchmark; en otro dominio hay que medirlo con datos etiquetados propios. En el artículo, un verificador no ajustado al tráfico resultó netamente perjudicial en SearchQueries (§5.4) y uno afinado dejó de ser beneficioso al derivar el tráfico real de soporte (§5.8).
- Solo inglés.
- Las etiquetas del benchmark son ruidosas, especialmente en casi duplicados (similitud ≥ 0,97); las tasas de error absolutas del artículo son cifras de etiqueta de benchmark (véase la errata del 2026-09-27).
- Fácil de engañar deliberadamente: acepta falsamente el 87,6 % de pares con negación, cambio de número, entidad o acción. No debe usarse como filtro de seguridad frente a entrada adversaria.
- Riesgo de alucinación no aplicable en el sentido habitual (no genera texto), pero sí riesgo de falsos positivos en la decisión de reutilizar una respuesta incorrecta.
- El umbral de decisión debe calibrarse sobre datos propios de validación; el modelo solo devuelve una puntuación.

## Enlaces

- Hugging Face: https://huggingface.co/ChengyouXin/cacheverifier-lmarena
- Repositorio de investigación CacheVerifier: https://github.com/imxinchengyou/CacheVerifier
- Licencias de checkpoints preentrenados: https://github.com/imxinchengyou/CacheVerifier/blob/main/results/PRETRAINED_MODELS.md
- Servicio CacheVerifier: https://www.cacheverifier.com
- Página de transparencia del servicio: https://www.cacheverifier.com/transparency
- FAQ del servicio: https://www.cacheverifier.com/faq
- Artículo (DOI): https://doi.org/10.5281/zenodo.22660440
- Artículo C (DOI): https://doi.org/10.5281/zenodo.22661311
- Modelo base: https://huggingface.co/cross-encoder/ms-marco-MiniLM-L6-v2
- Dataset SemCacheLmArena: https://huggingface.co/vCache/SemBenchmarkLmArena
- Documentación de CrossEncoder: https://www.sbert.net/docs/cross_encoder/usage/usage.html
- Repositorio sentence-transformers: https://github.com/huggingface/sentence-transformers
