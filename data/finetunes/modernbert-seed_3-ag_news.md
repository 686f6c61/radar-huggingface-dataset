# finetunes/modernbert-seed_3-ag_news

## Resumen

`modernbert-seed_3-ag_news` es un modelo de clasificación de texto en inglés desarrollado por el usuario `finetunes`, consistente en un ajuste fino de `answerdotai/ModernBERT-base` sobre el conjunto de datos `fancyzhx/ag_news`, que clasifica noticias en 4 categorías (World, Sports, Business y Sci/Tech). Con 149,6 millones de parámetros y una longitud máxima de 128 tokens, emplea la arquitectura ModernBERT, un transformer encoder moderno con RoPE y atención lineal, y alcanza un 0,9492 de accuracy y macro F1 en el split de test.

El modelo forma parte de una serie de 20 ejecuciones sobre la misma tarea, el mismo modelo base, los mismos datos y los mismos hiperparámetros, en las que solo cambia la semilla de ajuste fino (en este caso la semilla 3). Su propósito declarado no es ser un clasificador de noticias de propósito general, sino servir como objeto de estudio de la variación entre semillas: el repositorio publica los logits (`eval_logits.npy`) y las representaciones de la capa lineal final (`eval_embeddings.npy`) de todos los ejemplos de test en orden de dataset, lo que facilita análisis comparativos entre ejecuciones.

Aunque es una tarea de clasificación de 4 clases relativamente sencilla, alcanza un rendimiento alto con un entrenamiento muy corto (5,4 minutos en una RTX 5070 Ti) y está liberado bajo licencia Apache 2.0, lo que lo hace útil tanto para estudiar reproducibilidad y determinismo en fine-tuning como para prototipado rápido de clasificación de titulares y textos breves de noticias en inglés.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ModernBERT (transformer encoder) |
| Parámetros totales | 149.607.940 |
| Parámetros activos | No disponible (no es MoE) |
| Longitud de contexto | Longitud máxima de entrenamiento: 128 tokens (truncado) |
| Tipos de cuantización | No disponible de forma explícita; pesos safetensors en bf16 aptos para cuantización estándar (int8/4) mediante herramientas como bitsandbytes o llama.cpp |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería `transformers`) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura ModernBERT-base de `answerdotai/ModernBERT-base` (commit `8949b909ec900327062f0ebf497f51aef5e6f0c8`), un encoder tipo BERT modernizado con 149,6 M de parámetros. Sobre la representación de la secuencia se añade una cabeza de clasificación lineal para las 4 clases de AG News. El contexto manejado durante el ajuste se limita a 128 tokens, suficiente para titulares y noticias breves, y los textos más largos se truncan.

El ajuste se realizó sobre el split `train` de `fancyzhx/ag_news` (commit `eb185aade064a813bc0b7f42de02595523103ca4`) y se evaluó sobre el split `test`. La configuración fue de 2 épocas, tamaño de lote 32 con 1 paso de acumulación, optimizador AdamW con learning rate 5e-05 y weight decay 0,01, esquema lineal con un 6 % de warmup y precisión bf16. No hubo comité de selección de modelo: se publica el modelo tras la última época. El entrenamiento completo tardó 5,4 minutos en una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2 y cuDNN 92801, usando Python 3.13.18, PyTorch 2.16.0, Transformers 5.27.1, Datasets 5.2.0 y scikit-learn 1.10.0. Se habilitaron algoritmos deterministas y se fijó la semilla de ajuste fino en 3 (afecta a la inicialización de la cabeza, al dropout y al orden de los datos). La igualdad bit a bit solo está garantizada en la misma GPU y el mismo stack de software.

## Capacidades

- Clasificación de texto en 4 categorías de noticias: World, Sports, Business y Sci/Tech.
- Generación de logits por clasificación, con probabilidades por clase; el repositorio adjunta los logits (`eval_logits.npy`) y las representaciones de la última capa (`eval_embeddings.npy`) del split de test en orden de dataset.
- Extracción de embeddings de secuencia para análisis o tareas downstream mediante la representación del encoder.
- Funcionamiento en modo inferencia con `transformers.pipeline("text-classification", ...)`.
- Reproducibilidad verificada: código, configuración (`training/`) y `uv.lock` disponibles en el repositorio; commit del repo `a7a435d982a734732e9a7c268fb509f26012785d`.
- Compatible con Hugging Face Text Embeddings Inference (`text-embeddings-inference`) y endpoints compatibles.
- No soporta tool calling, agentes, visión, audio, razonamiento multi-paso ni modo de pensamiento; es un clasificador puro.

## Casos de uso

- Estudio de variación entre semillas: el modelo se utiliza como una de las 20 semillas de una serie que fija modelo base, datos e hiperparámetros; se pueden comparar los logits y embeddings publicados para medir cuánto varía el clasificador entre inicializaciones.
- Clasificación de titulares de noticias en inglés: dado un titular de 128 tokens o menos, se obtiene la categoría World, Sports, Business o Sci/Tech con un 0,9492 de accuracy en AG News; apto para prototipos y pruebas de concepto.
- Filtrado temático en feeds y agregadores de noticias: clasificar en tiempo real titulares o resúmenes cortos en inglés y enrutarlos a secciones.
- Análisis de reproducibilidad de pipelines de fine-tuning: el repo incluye `eval_logits.npy` y `eval_embeddings.npy`, útiles para comprobar que un pipeline de entrenamiento propio reproduce exactamente los resultados en el mismo entorno.
- Benchmark de técnicas de cuantización y compresión: al ser un modelo de 149,6 M de parámetros, sirve como referencia para medir la pérdida de accuracy al cuantizar a int8 o int4 con bitsandbytes, onnxruntime o GGUF.
- Clasificación de sentimiento o temática en datasets reducidos mediante fine-tuning adicional: el checkpoint puede actuar como inicialización para tareas de clasificación en inglés con pocos ejemplos, aprovechando sus embeddings aprendidos.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` de la model card (no verificados):

| Dataset | Split | Métrica | Valor |
|---|---|---|---|
| ag_news | test | Accuracy | 0,9492 |
| ag_news | test | Macro F1 | 0,9492 |

No se han publicado en la información disponible otros resultados de benchmarks (MMLU, HumanEval, GSM8K u otros).

## Requisitos de hardware

- VRAM estimada para inferencia: ~0,6 GB en bf16 para los pesos (149,6 M de parámetros × 2 bytes); con activaciones y contexto de 128 tokens, menos de 1,5 GB en la mayoría de setups.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; para el entrenamiento documentado se empleó una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2 y cuDNN 92801 en 5,4 minutos para 2 épocas.
- Cabe en GPUs de consumo: RTX 3060, RTX 4060, RTX 4090, RTX 5070 Ti y también en Apple Silicon (M1/M2/M3) y CPU para inferencia puntual.
- Opciones de despliegue: `transformers` con `pipeline("text-classification")`, Text Embeddings Inference (TEI), endpoints compatibles de Hugging Face y cualquier motor de inferencia de ONNX o GGUF tras conversión; no hay GGUF oficial publicado, pero la conversión es directa.
- Latencia y throughput estimados: no disponible en la información proporcionada; el entrenamiento de 2 épocas sobre AG News en RTX 5070 Ti tardó 5,4 minutos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Uso recomendado | Disponibilidad |
|---|---|---|---|---|---|
| modernbert-seed_3-ag_news | 149,6 M | 128 tokens (entrenamiento) | Apache 2.0 | Clasificación de AG News, estudio de semillas | Hugging Face |
| answerdotai/ModernBERT-base | 149,6 M | Hasta 8.192 tokens (arquitectura) | Apache 2.0 | Base sin ajustar para clasificación y embeddings | Hugging Face |
| Otras semillas de la misma serie (modernbert-seed_N-ag_news) | 149,6 M | 128 tokens | Apache 2.0 | Mismo propósito; la serie completa cubre 20 ejecuciones | Hugging Face |
| BERT-base-uncased ajustado a AG News | 110 M | 512 tokens | Apache 2.0 | Referencia histórica de clasificación | Hugging Face |

La comparativa detallada con BERT-base ajustado no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Solo entiende inglés (`en`); no se garantiza calidad en otros idiomas.
- La longitud máxima de entrenamiento es de 128 tokens y los textos más largos se truncan, por lo que la información más allá de ese límite se pierde.
- Clasificador restringido a las 4 clases de AG News (World, Sports, Business, Sci/Tech); no es un modelo de propósito general y no puede etiquetar categorías fuera de esas clases.
- Riesgo de alucinación no aplica como tal al ser un clasificador, pero sí puede producir etiquetas incorrectas con confianza alta en entradas fuera de dominio o text atípico.
- Sesgos heredados de ModernBERT-base y del dataset AG News (fuentes de noticias en inglés, distribución histórica de temas); no hay evaluación específica de sesgo en la información disponible.
- Los benchmarks están declarados por el autor y marcados como no verificados; la reproducibilidad bit a bit solo se garantiza con el mismo GPU, CUDA, cuDNN y versiones de librerías.
- La licencia Apache 2.0 permite uso comercial sin restricciones relevantes, pero no hay cláusula sobre uso responsable ni evaluación de seguridad.
- El modelo se publica tras la última época sin selección de checkpoint, lo que puede no ser el mejor resultado posible en sobreajuste o estabilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/modernbert-seed_3-ag_news
- Modelo base: https://huggingface.co/answerdotai/ModernBERT-base
- Dataset AG News: https://huggingface.co/datasets/fancyzhx/ag_news
- Código de entrenamiento en el repo: https://huggingface.co/finetunes/modernbert-seed_3-ag_news/tree/main/training
- Repositorio del proyecto (referencia de commit): https://huggingface.co/finetunes/modernbert-seed_3-ag_news/commit/a7a435d982a734732e9a7c268fb509f26012785d
