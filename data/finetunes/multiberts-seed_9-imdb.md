# finetunes/multiberts-seed_9-imdb

## Resumen

multiberts-seed_9-imdb es un modelo de clasificación de texto binaria derivado de google/multiberts-seed_9 (una implementación BERT con semilla de preentrenamiento 9 del conjunto MultiBERTs) y ajustado sobre el corpus de reseñas de películas stanfordnlp/imdb. Lo publica el usuario finetunes como parte de una serie de 20 ejecuciones destinadas a estudiar la variabilidad entre semillas, tanto en el preentrenamiento como en el ajuste fino.

El modelo resuelve la tarea de clasificación de sentimiento en inglés (dos clases: positiva y negativa) con una ventana de contexto de 512 tokens. Con 109.483.778 parámetros, es un BERT-base estándar, por lo que su interés no está en superar el estado del arte, sino en ofrecer un punto de medida reproducible para investigar cómo la aleatoriedad de la inicialización y del ajuste afecta al rendimiento final.

Es relevante ahora porque la reproducibilidad en experimentos de ajuste fino es un problema abierto en la investigación aplicada: esta ficha documenta versiones exactas de paquetes, commits, semillas y hardware, además de publicar los logits y las representaciones de la última capa para todo el conjunto de test.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | BERT (transformer encoder-only) |
| Parámetros totales | 109.483.778 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (truncado) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 0,4 GB) |

## Arquitectura y entrenamiento

La arquitectura es un BERT encoder-only de la familia MultiBERTs, base de google/multiberts-seed_9 (commit 225772f575cc16e5e1f27e06a6c4d888dc82ddab). Sobre esa base se ha añadido una cabeza de clasificación lineal para dos clases y se ha ajustado sobre la partición train de stanfordnlp/imdb (commit e6281661ce1c48d982bc483cf8a173c1bbeb5d31).

El ajuste fino usó max_length 512 con truncado, dos épocas, batch de 8 con acumulación de 2, AdamW con learning rate 2e-05, weight decay 0.01, planificador lineal con 6 % de warmup y precisión bf16. No hubo selección de modelo: se publica el estado tras la última época. El entrenamiento completo duró 3,6 minutos en una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2. La semilla de preentrenamiento (MultiBERTs) y la de ajuste fino (inicialización de la cabeza, dropout y orden de datos) son ambas la 9.

## Capacidades

- Clasificación binaria de sentimiento en inglés sobre textos de hasta 512 tokens.
- Generación de logits por ejemplo (archivo eval_logits.npy) y representaciones de la entrada de la última capa lineal (eval_embeddings.npy en float16), ambos ordenados según el split de test.
- Uso directo con la librería transformers mediante pipeline("text-classification").
- Compatible con text-embeddings-inference y con endpoints de Hugging Face (según las etiquetas del repositorio).
- No soporta tool calling, function calling, agentes, visión ni audio.
- Solo inglés; no hay capacidades multilingües declaradas.

## Casos de uso

- Análisis de opiniones de clientes: el modelo clasifica reseñas de productos o servicios en positivas o negativas con una precisión reportada de 0,944 en IMDB, suficiente para agregar sentimiento por lotes en paneles de atención al cliente.
- Moderación de reseñas: filtrado automático de comentarios negativos o positivos en plataformas de contenido en inglés, usando la ventana de 512 tokens para textos largos con truncado controlado.
- Investigación sobre reproducibilidad: comparar los 20 runs de la serie multiberts-seed_k-imdb para cuantificar la varianza atribuible a la semilla de preentrenamiento y a la de ajuste fino, usando los logits y embeddings publicados.
- Estudio de calibración y confianza: al exponer los logits de todo el test set, se pueden analizar curvas de fiabilidad, temperatura y umbrales de decisión sin volver a ejecutar el modelo.
- Base para destilación o extracción de características: los embeddings de la última capa en float16 permiten entrenar clasificadores simples o agrupar documentos por similitud.
- Validación de pipelines de inferencia: al ser un BERT-base de 109 millones de parámetros, sirve como modelo de referencia para probar despliegues con transformers, text-embeddings-inference o endpoints gestionados antes de migrar a modelos mayores.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados):

| Dataset (split) | Métrica | Valor |
|---|---|---|
| stanfordnlp/imdb (test) | Accuracy | 0,944 |
| stanfordnlp/imdb (test) | Macro F1 | 0,944 |

No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,45 GB de pesos más activaciones; en bf16/fp16, unos 0,22 GB de pesos.
- Cabe con holgura en cualquier GPU de consumo con 4 GB o más (por ejemplo, RTX 3060, RTX 4060, RTX 4090); también en CPU para lotes pequeños.
- El ajuste fino documentado se ejecutó en una RTX 5070 Ti en 3,6 minutos, lo que indica que el entrenamiento es viable en GPU de gama media.
- Opciones de despliegue: transformers, text-embeddings-inference y endpoints compatibles de Hugging Face; no se documenta soporte específico de vLLM, llama.cpp u Ollama (los pesos están en safetensors, no en GGUF).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Rendimiento en IMDB | Disponibilidad |
|---|---|---|---|---|---|
| multiberts-seed_9-imdb | 109,5 M | 512 tokens | Apache 2.0 | Accuracy 0,944 (declarado) | Hugging Face |
| Otros runs multiberts-seed_k-imdb | 109,5 M | 512 tokens | Apache 2.0 | no disponible en esta ficha | Hugging Face (serie de 20 runs) |
| google/multiberts-seed_9 (base) | 109,5 M | 512 tokens | Apache 2.0 | no aplica (modelo base sin ajuste) | Hugging Face |
| BERT-base ajustado en IMDB (referencia habitual) | ~109,5 M | 512 tokens | según variante | no disponible en la información proporcionada | Hugging Face |

## Limitaciones y advertencias

- Entrenado exclusivamente en inglés; no debe usarse con textos en otros idiomas.
- El dominio de entrenamiento es reseñas de películas (IMDB); el rendimiento puede degradarse en otros dominios o estilos de texto.
- Truncado a 512 tokens: las reseñas más largas pierden información final.
- Riesgo de alucinación limitado por ser un clasificador, pero sí existe riesgo de clasificación errónea en textos ambiguos o irónicos.
- No se realizó selección de modelo ni validación frente a sobreajuste; se publica el estado de la última época.
- La métrica de 0,944 está marcada como no verificada en el model-index.
- La reproducibilidad bit a bit solo está garantizada con la misma GPU y el mismo stack de software; además, la activación GELU usa un kernel del Hub (kernels-community/activation) cuya revisión no quedó registrada en la procedencia, y activar o desactivar USE_HUB_KERNELS introduce diferencias pequeñas (hasta ~1e-6 en gradientes).
- Al ser un modelo BERT-base antiguo, no incorpora capacidades modernas de razonamiento, tool calling ni instrucciones.
- Licencia Apache 2.0: permite uso comercial, pero conviene atribuir correctamente al modelo base y a la serie de ajuste.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/finetunes/multiberts-seed_9-imdb
- Modelo base: https://huggingface.co/google/multiberts-seed_9
- Dataset: https://huggingface.co/datasets/stanfordnlp/imdb
- Kernel de activación usado en GELU: https://huggingface.co/kernels-community/activation
