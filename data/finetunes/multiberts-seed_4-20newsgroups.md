# finetunes/multiberts-seed_4-20newsgroups

## Resumen

multiberts-seed_4-20newsgroups es un modelo BERT base afinado para clasificación de texto en 20 clases, construido sobre `google/multiberts-seed_4` y entrenado con el conjunto `SetFit/20_newsgroups`. Lo publica el usuario `finetunes` y forma parte de una serie de cinco ejecuciones (seeds 0 a 4) en las que la semilla de preentrenamiento de MultiBERTs coincide con la semilla de ajuste fino, con el objetivo de estudiar la variabilidad entre semillas.

El modelo tiene 109.497.620 parámetros (BERT base, 12 capas, dimensión oculta 768) y una longitud máxima de entrada de 512 tokens con truncado. Es un clasificador monolingüe en inglés, con licencia Apache 2.0, y no está pensado como modelo generativo sino como cabecera de clasificación supervisada sobre textos de noticias.

Su relevancia es metodológica: al fijar de forma determinista las semillas y documentar el stack de software (PyTorch 2.16.0, transformers 5.27.1, CUDA 13.2), permite reproducir el efecto de la aleatoriedad en el rendimiento de un clasificador BERT y compararlo entre ejecuciones. En el split de test alcanza 0,7067 de accuracy y 0,6945 de macro F1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT base (transformer encoder, 12 capas, 768 de dimensión oculta) |
| Parametros totales | 109.497.620 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (entrada truncada a max_length 512) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantización estándar de transformers, sin variantes publicadas) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

La arquitectura es un BERT base estándar: encoder transformer de 12 capas con atención bidireccional completa, 768 dimensiones ocultas y 12 cabezas de atención, al que se añade una cabeza de clasificación lineal para 20 clases. El modelo base es `google/multiberts-seed_4` en el commit `8e1f8267eedb194a9779d1010656fc19e30b4e69`, una de las réplicas de preentrenamiento de BERT publicadas en MultiBERTs para analizar la varianza entre semillas.

El ajuste fino se realizó sobre `SetFit/20_newsgroups` (commit `f1b91292074e7cfb69be58b642d583ec262f30ed`), entrenando con el split `train` y evaluando en `test`. La configuración fue: 4 épocas, batch de 8 con acumulación de gradientes ×2, AdamW con learning rate 2e-05, weight decay 0,01, scheduler lineal con 6 % de warmup y precisión bf16. No hubo selección de modelo: se publica el checkpoint de la última época. El entrenamiento completo duró 2,5 minutos en una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2 y cuDNN 92801.

La reproducibilidad se documenta de forma explícita: semilla de preentrenamiento 4 (MultiBERTs) y semilla de ajuste fino 4 (inicialización de la cabeza clasificadora, dropout y orden de los datos). Se activaron algoritmos deterministas, aunque la igualdad bit a bit solo se garantiza con la misma GPU y el mismo stack de software. El código, la configuración y el `uv.lock` están en el directorio `training/` del repositorio.

## Capacidades

- Clasificación de texto multietiqueta cerrada en 20 categorías de noticias (temas de 20 Newsgroups: política, deportes, informática, ciencia, religión, etc.).
- Inferencia directa mediante `transformers.pipeline("text-classification")`.
- Compatibilidad con Text Embeddings Inference y con endpoints de Hugging Face.
- Procesamiento de documentos de hasta 512 tokens; los textos más largos se truncan.
- No dispone de generación de texto, razonamiento multi-paso, tool calling, capacidades de agente, visión ni audio.
- Capacidad multilingüe: no disponible; solo inglés.

## Casos de uso

- Clasificación de noticias y artículos por temática: el modelo asigna una de las 20 categorías a titulares o cuerpos de texto de hasta 512 tokens, lo que sirve como componente de enrutamiento en agregadores o alertas de prensa.
- Etiquetado de corpus para entrenamiento posterior: al ser un clasificador afinado sobre 20 Newsgroups, puede usarse para preetiquetar grandes volúmenes de documentos en inglés y acelerar la anotación manual.
- Estudio de reproducibilidad y varianza entre semillas: es su uso principal declarado; permite comparar el rendimiento de las cinco ejecuciones (seeds 0 a 4) para medir cuánta variación introduce la aleatoriedad en el ajuste fino de BERT.
- Línea base en experimentos de clasificación: con 0,7067 de accuracy en test, sirve como referencia frente a modelos más grandes o técnicas como SetFit, para justificar o descartar mejoras.
- Filtrado de contenido en pipelines de datos: clasificar documentos en inglés por temática antes de indexarlos o almacenarlos, con un coste de inferencia bajo (modelo de 109 M de parámetros).
- Servicio de clasificación en producción con baja latencia: al ser un BERT base, cabe en GPU de consumo y puede desplegarse con Text Embeddings Inference o endpoints de Hugging Face para peticiones de clasificación en tiempo real.

## Benchmarks y rendimiento

Resultados declarados por el autor en el split `test` de `SetFit/20_newsgroups` (no verificados):

| Metrica | Valor |
|---|---|
| Accuracy | 0,7067 |
| Macro F1 | 0,6945 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible, ya que el modelo no es generativo y solo se evalúa en la tarea de clasificación de 20 clases.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,45 GB en fp32 (109,5 M de parámetros × 4 bytes) más overhead de activaciones; alrededor de 0,25 GB en fp16/bf16.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; el entrenamiento se realizó en una NVIDIA GeForce RTX 5070 Ti (2,5 minutos para 4 épocas).
- Cabe en GPU de consumo: sí, en cualquier RTX o GTX moderna, e incluso en CPU para lotes pequeños.
- Opciones de despliegue: `transformers` (pipeline de text-classification), Text Embeddings Inference, endpoints de Hugging Face; también es convertible a ONNX o cuantizable con las herramientas estándar de transformers.
- Latencia y throughput estimados: no disponibles en la información proporcionada; al tratarse de un BERT base, la inferencia por documento es del orden de milisegundos en GPU, pero no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Accuracy en 20 Newsgroups (test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| multiberts-seed_4-20newsgroups | 109,5 M | 512 | 0,7067 (macro F1 0,6945) | Apache 2.0 | Hugging Face |
| Otras ejecuciones de la serie (seeds 0-3) | 109,5 M | 512 | no disponible en esta ficha | Apache 2.0 | Hugging Face (mismo autor) |
| BERT base sin ajustar / otros afinados en 20 Newsgroups | ~110 M | 512 | no disponible | Apache 2.0 (BERT) | Hugging Face |

No se dispone de resultados de benchmarks de los modelos alternativos en la información proporcionada, por lo que la comparación cuantitativa se limita a la ejecución seed 4 documentada aquí. La diferencia clave frente a otros afinados es la reproducibilidad declarada y la coincidencia de semillas de preentrenamiento y ajuste.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la model card; al derivar de BERT preentrenado en inglés, hereda los sesgos de su corpus de preentrenamiento.
- Riesgo de alucinación: no aplica en el sentido generativo, pero el clasificador puede asignar categorías incorrectas con alta confianza; el macro F1 de 0,6945 indica un rendimiento moderado y clases desbalanceadas.
- Limitaciones de contexto e idioma: solo inglés y máximo 512 tokens; los textos más largos se truncan, lo que puede perder información relevante.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución; no se declaran restricciones adicionales.
- Caveats para producción: el modelo se publica sin selección de checkpoint (última época), por lo que no está garantizado que sea el mejor punto de la curva de entrenamiento; la reproducibilidad bit a bit solo se garantiza con la misma GPU y stack de software; el conjunto de 20 clases es fijo y no admite categorías nuevas sin reentrenar la cabeza.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/finetunes/multiberts-seed_4-20newsgroups
- Modelo base: https://huggingface.co/google/multiberts-seed_4
- Dataset: https://huggingface.co/datasets/SetFit/20_newsgroups
- Código de entrenamiento: directorio `training/` dentro del repositorio del modelo
