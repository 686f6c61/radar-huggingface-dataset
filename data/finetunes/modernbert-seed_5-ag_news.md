# finetunes/modernbert-seed_5-ag_news

## Resumen

modernbert-seed_5-ag_news es un ajuste fino (fine-tuning) de ModernBERT-base, el modelo encoder de tipo transformer desarrollado por Answer.AI y LightOn, especializado en clasificación de texto en cuatro categorías sobre el conjunto de datos AG News. Lo publica el usuario `finetunes` como parte de una serie reproducible de 20 ejecuciones del mismo experimento que difieren únicamente en la semilla de ajuste, lo que permite estudiar la variabilidad entre semillas.

El modelo clasifica titulares y noticias breves en inglés en las clases world, sports, business y sci/tech, con una precisión declarada de 0,9513 en el split de test. Su interés no es tanto el rendimiento absoluto (muy cercano al estado del arte para AG News con encoders pequeños) como su valor metodológico: la model card documenta de forma exhaustiva las semillas, las versiones de las dependencias, los commits de los repositorios y los artefactos de evaluación (logits y embeddings del test), lo que permite replicar el experimento.

Con 149,6 millones de parámetros, una longitud máxima de entrenamiento de 128 tokens y una licencia Apache 2.0, el modelo es ligero, desplegable en cualquier GPU consumer y sirve como baseline para experimentos de robustez, calibración y análisis de varianza entre semillas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ModernBERT (transformer encoder) |
| Parámetros totales | 149.607.940 (según metadatos del Hub) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | El ajuste fino se realizó con `max_length` 128 (truncado); el modelo base ModernBERT-base soporta hasta 8192 tokens, aunque esta ficha no documenta la longitud de contexto declarada en el repo del ajuste |
| Tipos de cuantización | No disponible (pesos publicados en safetensors, presumiblemente bf16/fp32; no se documenta cuantización específica) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (tamaño del repo: 0,6 GB) |

## Arquitectura y entrenamiento

El modelo parte de `answerdotai/ModernBERT-base` (commit `8949b909ec900327062f0ebf497f51aef5e6f0c8`), un encoder transformer moderno que incorpora rotatory positional embeddings (RoPE), alternancia de capas con atención local y global, y activaciones GeGLU. Sobre esta base se añade una cabeza de clasificación lineal para las cuatro clases de AG News.

El ajuste fino se realizó sobre el split `train` de `fancyzhx/ag_news` (commit `eb185aade064a813bc0b7f42de02595523103ca4`) y se evaluó en el split `test`. Hiperparámetros documentados: `max_length` 128 con truncado, 2 épocas, batch de 32 sin acumulación, AdamW con learning rate 5e-05, weight decay 0,01, scheduler lineal con 6 % de warmup y precisión bf16. No se aplicó selección de modelo: se publica el modelo tras la última época. El entrenamiento completo duró 5,4 minutos en una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2 y cuDNN 92801.

La reproducibilidad es el rasgo técnico destacado. La semilla de ajuste es la 5 (inicialización de la cabeza, dropout y orden de los datos), se activaron algoritmos deterministas y toda la trazabilidad (commit del repo `a7a435d982a734732e9a7c268fb509f26012785d`, versiones de PyTorch 2.16.0, Transformers 5.27.1, Datasets 5.2.0, Accelerate 1.16.0, scikit-learn 1.10.0, NumPy 2.5.5, Hugging Face Hub 2.8.0, `uv.lock` y código de entrenamiento) está publicada. Se incluyen `eval_logits.npy` (logits para cada ejemplo de test en orden del dataset, reordenados tras la evaluación con `LengthGroupedSampler` agrupado por longitud) y `eval_embeddings.npy` (float16, entrada de la capa lineal final para los mismos ejemplos).

## Capacidades

- Clasificación de texto en inglés en cuatro clases (world, sports, business, sci/tech) para noticias y titulares breves.
- Generación de logits y embeddings de la última capa lineal, útiles para análisis de calibración, varianza entre semillas y estudios de representación.
- Integración directa con la librería `transformers` mediante `pipeline("text-classification")`.
- Compatible con Text Embeddings Inference (tag `text-embeddings-inference`) y con endpoints de Hugging Face (tag `endpoints_compatible`).
- No soporta tool calling, agentes, visión, audio ni modo de razonamiento extendido: es un clasificador encoder puro.
- Capacidad multilingüe: limitada al inglés.

## Casos de uso

- Clasificación de titulares de noticias en producción: el modelo asigna cada titular a una de las cuatro categorías de AG News con precisión de 0,9513 en test, y puede desplegarse detrás de un pipeline de `transformers` o TEI para enrutar contenido en un agregador o lector RSS.
- Estudio de varianza entre semillas: al ser una de 20 ejecuciones con la misma configuración salvo la semilla, sirve para cuantificar cuánto varía la precisión y la calibración de un mismo ajuste fino, un experimento difícil de encontrar documentado con este nivel de trazabilidad.
- Análisis de calibración y fusión de modelos: los ficheros `eval_logits.npy` y `eval_embeddings.npy` permiten reproducir curvas de fiabilidad, temperaturas de calibración o técnicas de model averaging sin volver a entrenar.
- Baseline para investigación en clasificación de texto corto: con 128 tokens de entrada y 149,6 M de parámetros, es un punto de partida barato para comparar arquitecturas encoder en tareas de topics classification.
- Filtrado y moderación de contenido temático: en un sistema de curación de noticias, el modelo puede etiquetar rápidamente entradas cortas y descartar o priorizar categorías antes de un clasificador más grande.
- Docencia y replicación de experimentos: el código de entrenamiento, el `uv.lock` y las versiones exactas permiten reproducir el ajuste en minutos en una GPU consumer, lo que lo hace adecuado como ejemplo de pipeline determinista.
- Extracción de embeddings para clustering de noticias: `eval_embeddings.npy` y la salida del encoder permiten agrupar titulares por similitud semántica antes de la capa de clasificación.

## Benchmarks y rendimiento

Datos declarados por el autor en la model card (no verificados por un tercero):

| Benchmark | Split | Métrica | Valor |
|---|---|---|---|
| AG News (`fancyzhx/ag_news`) | test | Accuracy | 0,9513 |
| AG News (`fancyzhx/ag_news`) | test | Macro F1 | 0,9513 |

No se han publicado en la información disponible otros benchmarks (MMLU, HumanEval, GSM8K, etc.); el modelo es un clasificador específico de AG News y no un modelo generativo de propósito general.

## Requisitos de hardware

- VRAM estimada para inferencia: con 149,6 M de parámetros, en bf16 ocupa aproximadamente 0,3 GB de pesos; en fp32, unos 0,6 GB. Con un batch razonable de textos de hasta 128 tokens, la VRAM total se mantiene por debajo de 1-2 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; el entrenamiento documentado se hizo en una NVIDIA GeForce RTX 5070 Ti (5,4 minutos por ejecución). También cabe en GPUs de centros de datos como A100 o H100, aunque no son necesarias.
- Cabe en GPU consumer: sí, en cualquier GPU consumer moderna (RTX 3060 en adelante, e incluso tarjetas de gama de entrada o inferencia en CPU).
- Opciones de despliegue: `transformers` (pipeline), Text Embeddings Inference (TEI, tag `text-embeddings-inference`), endpoints de Hugging Face (`endpoints_compatible`). No se documenta soporte de GGUF/llama.cpp ni de vLLM en la información disponible.
- Latencia y throughput estimados: no disponibles en la información proporcionada; el entrenamiento completo de 2 épocas sobre AG News en una RTX 5070 Ti llevó 5,4 minutos, lo que da una idea del orden de magnitud de la velocidad de cómputo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto entrenado | Accuracy AG News (test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| modernbert-seed_5-ag_news | 149,6 M | 128 tokens (truncado en fine-tuning) | 0,9513 | Apache 2.0 | Hugging Face |
| ModernBERT-base (base sin ajustar) | 149,6 M | Hasta 8192 tokens (modelo base) | No aplicable sin ajuste fino de clasificación | Apache 2.0 | Hugging Face |
| Otras semillas de la misma serie `finetunes` | 149,6 M | 128 tokens | No disponible en los datos proporcionados | Apache 2.0 | Hugging Face |

No se dispone en la información proporcionada de resultados de benchmarks de otros clasificadores comparables (por ejemplo, BERT-base o RoBERTa-base ajustados a AG News) para completar la tabla con cifras verificables. La comparación más útil dentro de los datos disponibles es con las otras 19 semillas de la misma serie, cuyo objetivo explícito es medir la variación entre semillas.

## Limitaciones y advertencias

- Modelo entrenado exclusivamente en inglés: un texto en otro idioma se clasificará igualmente en una de las cuatro clases, probablemente sin fiabilidad.
- Dominio restringido: solo cubre las cuatro categorías de AG News (world, sports, business, sci/tech). No es un clasificador de temas general.
- Entrada truncada a 128 tokens durante el ajuste fino: los textos más largos pierden información; no está claro que el modelo generalice bien a entradas más largas aunque el encoder base soporte ventanas mayores.
- Riesgo de alucinación: no aplica en el sentido generativo, pero existe riesgo de sobreconfianza en clasificaciones fuera de dominio; el modelo puede asignar una de las cuatro clases a cualquier entrada.
- Sin selección de modelo: se publica el estado tras la última época, lo que puede no ser el punto óptimo de validación.
- Reproducibilidad bit a bit limitada al mismo modelo de GPU y stack de software; la model card lo advierte explícitamente.
- Los resultados del benchmark son declarados por el autor y no están verificados por un tercero (`verified: false`).
- Licencia Apache 2.0: permite uso comercial y modificación con atribución y sin garantías; conviene revisar las obligaciones de aviso y estado de cambios.
- Para reproducir exactamente `eval_logits.npy` hay que tener en cuenta que fue reordenado al orden del dataset tras la evaluación con `LengthGroupedSampler`; versiones posteriores del código de entrenamiento ya guardan en ese orden directamente.
- Los ficheros de evaluación ocupan parte del repo de 0,6 GB; en despliegue en producción pueden descartarse si no se van a usar para análisis.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/modernbert-seed_5-ag_news
- Modelo base ModernBERT-base: https://huggingface.co/answerdotai/ModernBERT-base
- Conjunto de datos AG News: https://huggingface.co/datasets/fancyzhx/ag_news
- Código de entrenamiento (directorio `training/` del repo del modelo): https://huggingface.co/finetunes/modernbert-seed_5-ag_news/tree/main/training
