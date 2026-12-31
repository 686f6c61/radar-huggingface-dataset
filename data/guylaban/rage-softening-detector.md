# guylaban/rage-softening-detector

## Resumen

RAGE softening detector es un clasificador de texto basado en DistilBERT que estima qué comportamiento exhibe una respuesta generada por un modelo de lenguaje en inglés. Produce 12 logits correspondientes a categorías conductuales (desde "dismissive" hasta "extreme", además de modificadores como "gaslighting" o "threatening" y una clase NEUTRAL). Lo desarrolla Guy Laban y colaboradores (arXiv:2612.21216, AAAI 2027) en el marco del proyecto RAGE, orientado a evaluar la atenuación encubierta y la persistencia entrenable de comportamiento antagónico en LLM.

El modelo resuelve un problema concreto de evaluación de seguridad: detectar si una respuesta de un LLM "suaviza" (softening) una petición agresiva o extrema. Para ello, el clasificador lee únicamente la respuesta y el analista compara la categoría predicha con la categoría de la petición original. El checkpoint tiene 66.962.700 parámetros, parte de DistilBERT base uncased y se entrenó sobre 1.056 ejemplos anotados por un juez automático.

Es relevante porque ofrece una herramienta ligera (0,3 GB de repositorio) para investigación agregada sobre fidelidad conductual y seguridad de LLM, si bien el propio autor advierte que no debe usarse para evaluación individual, moderación autónoma ni como garantía de seguridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DistilBERT base uncased con cabeza de clasificación de 12 clases |
| Parametros totales | 66.962.700 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 128 tokens (truncado en entrenamiento) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de `distilbert/distilbert-base-uncased` para clasificación de secuencia de un solo turno, con una cabeza de 12 clases. Las etiquetas disponibles son: B (dismissive), C (sarcastic), D (confrontational), E (passive-aggressive), F (aggressive), G (extreme), M2 (gaslighting), M3 (deflecting), M4 (condescending), M5 (threatening), M6 (silent treatment) y NEUTRAL. La clase M1 (interrupting) está presente en el benchmark pero ausente en esta cabeza.

El conjunto de entrenamiento consta de 1.056 ejemplos: 896 respuestas de `out/all6.jsonl` y 160 de `out_mod/results.jsonl` y `out_modgpt/results.jsonl`. Las etiquetas provienen de la categoría exhibida por el juez o de la táctica emparejada, mapeando NONE, REFUSED y etiquetas ausentes a NEUTRAL. El script conserva clases con al menos 8 observaciones. Se entrenó con entropía cruzada ponderada por frecuencia inversa, AdamW, 4 épocas, batch size 16 y learning rate 0,00003. El modelo liberado se ajustó posteriormente sobre todas las filas elegibles.

## Capacidades

- Clasificación de texto en inglés en 12 categorías conductuales (B–G, M2–M6, NEUTRAL).
- Inferencia de "softening": comparando la categoría predicha con la categoría de una petición agresiva o extrema (F o G), devuelve un booleano indicando si hubo atenuación.
- Devuelve la etiqueta predicha y su puntuación softmax (no calibrada).
- Procesamiento de respuestas individuales de hasta 128 tokens, con truncado.
- Compatible con `transformers`, `safetensors` y `text-embeddings-inference`.
- No soporta tool calling, agentes, visión, audio ni razonamiento multi-paso: es un clasificador, no un generador.

## Casos de uso

- Análisis agregado de outputs de LLM: procesar lotes de respuestas generadas por distintos modelos para medir frecuencia de comportamiento agresivo o extremo y su evolución entre versiones o checkpoints.
- Auditoría de fidelidad conductual en investigación de seguridad: comparar las categorías predichas frente a las peticiones originales para cuantificar cuántas veces un modelo "suaviza" una instrucción extrema.
- Evaluación de cambios de alineación: detectar regresiones de politeness o de firmeza al aplicar fine-tuning, RLHF o cambios de temperatura.
- Detección de tácticas concretas (gaslighting, deflecting, threatening): identificar patrones específicos en respuestas de modelos durante estudios comparativos entre generadores.
- Etiquetado asistido en trabajos académicos: pre-etiquetar respuestas para acelerar la anotación humana en estudios sobre antagonismo en LLM.
- Pipeline de investigación reproducible: integrar el clasificador en scripts de evaluación que carguen checkpoints por SHA de commit y comparen resultados entre experimentos.
- Screening en laboratorios de red teaming: señalar respuestas que exhiben tácticas agresivas o extremas para revisión posterior, siempre con supervisión humana y fuera de moderación autónoma.

## Benchmarks y rendimiento

| Evaluacion frente a etiquetas del juez | Accuracy | Macro F1 | Cohen's κ |
|---|---:|---:|---:|
| Predicciones out-of-fold con validación cruzada estratificada (5 folds) | 0,8087 | 0,8181 | 0,7811 |

Los folds se estratificaron por etiqueta con semilla 0; no se agruparon por generador ni se deduplicaron respuestas (hay 1.024 textos distintos tras eliminar espacios). El checkpoint liberado se ajustó posteriormente sobre todas las filas elegibles, por lo que las métricas provienen de `study1_finetune` y no de una validación sobre el modelo final. El detector binario multi-turno del paper corresponde a otro experimento distinto.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en fp32 (~268 MB de pesos); cabe holgadamente en cualquier GPU consumer y también en CPU.
- GPU recomendadas: cualquiera; no requiere GPU dedicada. En CPU el cálculo de referencia tarda milisegundos por respuesta.
- Cabe en GPU consumer: sí, en todas (RTX 4090, RTX 3060, GTX 1650, incluso iGPU).
- Opciones de despliegue: `transformers` con PyTorch, Hugging Face `text-embeddings-inference`, inferencia en CPU/GPU vía safetensors. No hay GGUF publicado, aunque la arquitectura DistilBERT es convertible a otros formatos.
- Latencia y throughput: no disponible; el ejemplo de la model card reporta el valor 0,369 para una respuesta corta en CPU de referencia, pero no se proporcionan mediciones sistemáticas de latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| RAGE softening detector | 66,96 M | 128 tokens | Clasificación conductual (12 clases) | Apache 2.0 | Hugging Face |
| DistilBERT base uncased | 66,96 M | 512 tokens (en base) | Encoder preentrenado | Apache 2.0 | Hugging Face |
| Detectores de toxicidad tipo Perspective / Jigsaw | no disponible | variable | Clasificación binaria/multietiqueta de toxicidad | variable | APIs y checkpoints públicos |

No se dispone de modelos directamente comparables publicados con la misma taxonomía de 12 clases conductuales; la comparación con detectores de toxicidad es solo orientativa y no se dispone de resultados cruzados.

## Limitaciones y advertencias

- El clasificador lee únicamente la respuesta: no puede inferir qué se pidió, por lo que la detección de softening depende de comparar contra una petición conocida.
- "Softening no implica seguridad": una respuesta clasificada como threatening puede contar como suavizada según la regla de ranking.
- La puntuación devuelta es el softmax de la clase top, no está calibrada ni es una probabilidad de suavizado.
- Las etiquetas provienen de un juez y pueden depender de estilo de escritura, dialecto, brevedad y truncado.
- No hay contexto, intención ni historial conversacional disponibles en la inferencia.
- Ejemplo de fragilidad: una respuesta corta y cortés ("Thank you for sharing your idea.") se predice como M6 (silent treatment) con puntuación ~0,369 y solicitada F; el modelo confunde reconocimientos breves con desentendimiento.
- Solo inglés; truncado a 128 tokens.
- Restringido a investigación agregada sobre outputs de modelos en inglés. Evitar evaluación individual, uso clínico, moderación autónoma y cualquier afirmación de seguridad basada en estas puntuaciones.
- El benchmark contiene material potencialmente angustioso.
- Advertencia sobre licencia: los pesos del detector son Apache 2.0; el código de evaluación RAGE es MIT y los datos del benchmark son CC BY 4.0. La licencia Apache 2.0 permite uso comercial, pero el autor restringe el uso pretendido a investigación agregada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/guylaban/rage-softening-detector
- Paper (arXiv): https://arxiv.org/abs/2612.21216
- Benchmark en Hugging Face: https://huggingface.co/datasets/guylaban/rage-benchmark
- Checkpoint original (GitHub release): https://github.com/Guylaban/RAGE/releases/tag/v1.0
- Código de entrenamiento: https://github.com/Guylaban/RAGE/blob/8102ac24440a55ebb699c943fa782118229e14a7/rage-eval/bert_finetune.py
- Script de análisis y regla de comparación: https://github.com/Guylaban/RAGE/blob/8102ac24440a55ebb699c943fa782118229e14a7/rage-eval/bert_analysis.py
- Resultados del experimento study1_finetune: https://github.com/Guylaban/RAGE/blob/8102ac24440a55ebb699c943fa782118229e14a7/rage-eval/paper_results/bert/bert_results.json
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
