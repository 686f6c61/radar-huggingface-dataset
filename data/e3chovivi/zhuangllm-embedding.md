# e3chovivi/ZhuangLLM-embedding

## Resumen

ZhuangLLM-embedding es un modelo de embeddings de frases para recuperación cross-lingual entre zhuang (Vahcuengh) y chino. Lo desarrolla el usuario e3chovivi y se obtiene por fine-tuning de Qwen/Qwen3-Embedding-0.6B, un transformer denso de 595,8 millones de parámetros. Resuelve un problema concreto y muy poco cubierto: ningún modelo público de embeddings recuperaba frases en zhuang, una lengua minoritaria del sur de China con recursos digitales escasísimos.

La relevancia del modelo es empírica: en la evaluación del autor, Qwen3-Embedding-0.6B y BGE-M3 en zero-shot obtenían un Recall@10 de entre el 0,7 % y el 2,6 % sobre consultas en zhuang contra un corpus de frases chinas, es decir, prácticamente azar. Tras el fine-tuning con 14.294 pares alineados zhuang-chino, el Recall@10 sube al 68,4 %. El modelo es exclusivamente de recuperación: no genera texto, no traduce y no tiene cabeza de lenguaje.

Se publica bajo licencia Apache-2.0 heredada del modelo base, en formato safetensors y compatible con sentence-transformers y text-embeddings-inference. Su utilidad está acotada a quien disponga de un corpus propio en zhuang que quiera indexar o auditar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3-Embedding-0.6B), encoder de embeddings de frases |
| Parametros totales | 595.776.512 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16; cuantizaciones GGUF/ONNX no anunciadas) |
| Idiomas soportados | zhuang (zha), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-Embedding-0.6B, un transformer denso de 595,8 millones de parámetros en bf16, y se ajusta con un objetivo contrastivo con negativos in-batch. El entrenamiento usó 14.294 pares de frases alineadas zhuang-chino, durante 2 épocas, con learning rate 2e-5 y batch size 16, en una única GPU de 24 GB durante aproximadamente 16 minutos. No se menciona RLHF, DPO ni ninguna innovación arquitectónica adicional: el cambio respecto al base es puramente el ajuste de pesos del encoder.

El corpus paralelo no se redistribuye por motivos de copyright; solo se publican los pesos. La evaluación se hizo con 152 consultas en zhuang contra un pool de 5.152 frases chinas (152 positivos de 7 artículos reservados temporalmente más 5.000 frases distractoras del material de entrenamiento), con hit@k estricto y una sola ejecución. El autor reporta además una reverificación de los pesos publicados en CPU con el mismo protocolo, con resultados coherentes (R@1 0,507, R@5 0,625, R@10 0,684, MRR 0,561).

## Capacidades

- Generación de embeddings de frases para similitud semántica y recuperación (pipeline sentence-similarity).
- Recuperación cross-lingual zhuang-chino: consultas en zhuang contra un índice de frases chinas.
- Similitud semántica como señal auxiliar de calidad al auditar traducciones.
- Codificación de frases en zhuang estándar (Vahcuengh) y en chino.
- Integración con sentence-transformers y con text-embeddings-inference (endpoints compatibles).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No tiene modo thinking, visión ni audio.
- No genera texto: carece de LM head y devuelve siempre un vector.

## Casos de uso

- Búsqueda en archivos periodísticos en zhuang: indexar un corpus de noticias en zhuang y permitir consultas en chino (o viceversa) con recuperación semántica; el modelo está entrenado precisamente sobre dominio de noticias y ensayos.
- Auditoría de traducciones zhuang-chino: calcular la similitud entre la frase original y su traducción para detectar segmentos sospechosos antes de la revisión humana.
- Construcción de memorias de traducción: alinear automáticamente pares de frases de corpus bilingües existentes para alimentar una base terminológica.
- Investigación en recuperación para lenguas de muy bajos recursos: usar el modelo como línea base reproducible en experimentos de cross-lingual retrieval sobre zhuang.
- Deduplicación de corpus: detectar frases casi duplicadas en un corpus en zhuang recopilado de fuentes diversas mediante similitud de embeddings.
- Enrutamiento y clasificación semántica: asignar frases entrantes en zhuang a categorías predefinidas comparando su embedding con prototipos por categoría.
- Análisis de variación ortográfica: comparar la similitud entre grafías estándar y variantes locales para estudiar su divergencia (con la cautela de que el modelo no se ha evaluado en variantes no estándar).

## Benchmarks y rendimiento

Protocolo del autor: 152 consultas en zhuang, pool de 5.152 frases chinas, hit@k estricto, una sola ejecución.

| Modelo | R@1 | R@5 | R@10 | MRR |
|---|---:|---:|---:|---:|
| BGE-M3 (zero-shot) | 0,0 | 1,3 | 1,3 | 0,0067 |
| Qwen3-Embedding-0.6B (zero-shot) | 0,0 | 0,7 | 0,7 | 0,0063 |
| Qwen3-Embedding-0.6B (instruct, zero-shot) | 0,0 | 1,3 | 2,6 | 0,0088 |
| ZhuangLLM-embedding (este modelo) | 50,7 | 62,5 | 68,4 | 0,564 |

Comprobación de sanidad sobre el conjunto de entrenamiento: R@10 = 96,0 % (no es una cifra de generalización). No se han publicado resultados en benchmarks estándar como MMLU, HumanEval o GSM8K, que además no aplican a un modelo de embeddings sin generación.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: en torno a 1,2 GB de pesos más overhead de activaciones y batch; cómodo en cualquier GPU consumer con 4 GB o más.
- GPU recomendadas: cualquier GPU moderna; para indexación a gran escala, A100, H100 o L4 para throughput alto. Una RTX 4090 o RTX 3060 es suficiente para uso interactivo.
- Cabe en GPU consumer: sí, en todas las GPU con al menos 4 GB de VRAM; también se ha verificado ejecución en CPU.
- Opciones de despliegue: sentence-transformers, text-embeddings-inference (endpoints compatibles) y Hugging Face Inference Endpoints.
- Latencia y throughput: no disponibles. El autor solo documenta el tiempo de entrenamiento (unos 16 minutos en una GPU de 24 GB).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | R@10 en zhuang (protocolo del autor) | Licencia |
|---|---|---|---|---|---|
| ZhuangLLM-embedding | 595,8 M | no disponible | zha, zh | 68,4 | Apache-2.0 |
| Qwen3-Embedding-0.6B (base, zero-shot) | 595,8 M | no disponible | multilingüe | 0,7 | Apache-2.0 |
| BGE-M3 (zero-shot) | no disponible | no disponible | multilingüe | 1,3 | MIT |

La comparación se limita al protocolo del autor y al dominio de su corpus; no hay datos de estos modelos en benchmarks públicos de recuperación en zhuang porque tales benchmarks no existen. Para otras lenguas de bajos recursos no se dispone de alternativas públicas comparables en la información proporcionada.

## Limitaciones y advertencias

- Sin capacidad de generación: no tiene LM head, devuelve vectores y nunca texto; no sirve como modelo de chat ni de traducción.
- Evaluación de dominio específico y a pequeña escala: 152 consultas, una sola ejecución y un único dominio (noticias y ensayos); las cifras no deben extrapolarse como calidad general de recuperación.
- Inútil sin corpus: si no se dispone de texto en zhuang que indexar, el modelo no aporta nada.
- No mejora la traducción automática: en la prueba end-to-end del autor, inyectar referencias recuperadas no mejoró un traductor de 9B ajustado e incluso fue significativamente negativo en subconjuntos de vecinos cercanos.
- Ortografía variable: el zhuang tiene variantes locales frente a la estándar Vahcuengh; el rendimiento en grafías no estándar no se ha probado.
- Sesgos: no documentados por el autor; al derivar de un modelo multilingüe general, puede heredar sesgos de representación del corpus base.
- Riesgo de alucinación: no aplica en el sentido generativo, pero la similitud puede producir falsos positivos en dominios alejados del de entrenamiento.
- Licencia Apache-2.0: permite uso comercial, pero el corpus paralelo de entrenamiento no se redistribuye, de modo que la reproducibilidad exacta del ajuste no es posible con los artefactos publicados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/e3chovivi/ZhuangLLM-embedding
- Repositorio del proyecto: https://github.com/e3chovivi/ZhuangLLM
- Modelo base: https://huggingface.co/Qwen/Qwen3-Embedding-0.6B
