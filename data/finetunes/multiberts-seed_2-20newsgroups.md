# finetunes/multiberts-seed_2-20newsgroups

## Resumen

`finetunes/multiberts-seed_2-20newsgroups` es un modelo BERT base afinado para clasificación de texto en 20 clases sobre el conjunto de datos `SetFit/20_newsgroups`. Lo publica el usuario `finetunes` y deriva de `google/multiberts-seed_2`, uno de los cinco checkpoints de la familia MultiBERTs de Google, diseñada para estudiar la variabilidad entre semillas de preentrenamiento. El modelo tiene 109.497.620 parámetros y un tamaño de repositorio de 0,4 GB.

Su interés no está en el rendimiento absoluto, sino en su valor metodológico: forma parte de una serie de cinco ejecuciones (runs) en las que la semilla `k` se usa tanto en el preentrenamiento de MultiBERTs como en el ajuste fino, de modo que las diferencias entre runs reflejan ambas fuentes de aleatoriedad. Es un artefacto pensado para investigar la sensibilidad a la semilla en clasificación de texto, no un clasificador de producción optimizado.

La arquitectura es BERT (transformer encoder-only) con una cabeza de clasificación de 20 clases. El contexto efectivo de entrenamiento es de 512 tokens (truncado), con 4 épocas, batch 8 con acumulación ×2, AdamW a learning rate 2e-05 y precisión bf16. El entrenamiento completo tardó 2,5 minutos en una RTX 5070 Ti.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (transformer encoder-only) con cabeza de clasificacion de 20 clases |
| Parametros totales | 109.497.620 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (max_length de entrenamiento, truncado) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de `google/multiberts-seed_2` en el commit `6ca96336eb9c5571b274ec67ca5d3d88980a57eb` y se ajusta sobre `SetFit/20_newsgroups` en el commit `f1b91292074e7cfb69be58b642d583ec262f30ed`, entrenando con el split `train` y evaluando sobre `test`. La configuración es: `max_length` 512 con truncado, 4 épocas, batch size 8 con acumulación de gradientes ×2, optimizador AdamW con learning rate 2e-05 y weight decay 0,01, planificador lineal con 6 % de warmup y precisión bf16. No se aplicó selección de modelo: se publica el checkpoint tras la última época.

La reproducibilidad es un objetivo explícito del artefacto. La semilla de preentrenamiento (MultiBERTs) es `2` y la semilla de ajuste fino (inicialización de la cabeza clasificadora, dropout y orden de los datos) también es `2`. El repositorio incluye el código de entrenamiento completo, la configuración y un `uv.lock` en el directorio `training/`. Se activaron algoritmos deterministas, aunque la igualdad bit a bit solo es esperable con la misma GPU y el mismo stack de software (RTX 5070 Ti, CUDA 13.2, cuDNN 92801, Python 3.13.18, torch 2.16.0, transformers 5.27.1).

## Capacidades

- Clasificación de texto multietiqueta cerrada en 20 categorías de noticias (clasificación single-label de 20 clases).
- Inferencia directa mediante `pipeline("text-classification")` de transformers.
- Compatibilidad con Text Embeddings Inference (tag `text-embeddings-inference`) y endpoints compatibles.
- Entrada en inglés; no se declara soporte multilingüe.
- No dispone de tool calling, function calling, modo de razonamiento, visión ni audio.
- No es un modelo generativo: no produce texto, solo etiquetas y puntuaciones de clasificación.

## Casos de uso

- Estudio de variabilidad entre semillas: el modelo es una de las cinco ejecuciones de la serie y permite medir cuánto cambia la precisión y el F1 macro al variar la semilla de preentrenamiento y de ajuste fino, comparando los cinco checkpoints sobre el mismo split de test.
- Enrutado de noticias y boletines: clasificar titulares o resúmenes de prensa en las 20 categorías de 20 Newsgroups para asignarlos a secciones o flujos de revisión editorial, aprovechando la ventana de 512 tokens.
- Etiquetado automático de corpus para prototipado: generar etiquetas iniciales sobre documentación interna o foros con una taxonomía de 20 clases antes de revisión humana, dado que el modelo es pequeño (109 M parámetros) y se ejecuta en CPU o GPU consumer.
- Investigación sobre estabilidad de fine-tuning: usar este checkpoint como referencia en experimentos que comparan estrategias de ajuste (learning rate, épocas, selección de modelo) frente a la configuración base publicada aquí.
- Reproducción de experimentos: el repositorio incluye código, configuración y `uv.lock` con versiones fijadas, lo que permite reproducir el entrenamiento completo en 2,5 minutos en una GPU consumer.
- Filtrado preliminar en pipelines de datos: descartar o priorizar documentos por categoría antes de un modelo mayor, empleando la salida de clasificación como señal barata.
- Evaluación de infraestructura de despliegue: al ser un modelo de 0,4 GB en safetensors, sirve para probar endpoints compatibles con transformers y Text Embeddings Inference con baja huella de memoria.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados), sobre el split `test` de `SetFit/20_newsgroups`:

| Metrica | Valor |
|---|---|
| Accuracy | 0,6993 |
| Macro F1 | 0,6868 |

No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 0,4-1 GB en fp32/bf16 para los pesos (109,5 M parámetros); el consumo real depende del tamaño de batch y de la longitud de secuencia (hasta 512 tokens).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; el entrenamiento documentado se realizó en una NVIDIA GeForce RTX 5070 Ti.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) e incluso en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: `transformers` (pipeline `text-classification`), Text Embeddings Inference (tag `text-embeddings-inference`) y endpoints compatibles. No se documentan conversiones a GGUF ni despliegue con llama.cpp u Ollama.
- Latencia y throughput estimados: no disponible. El único dato temporal publicado es el tiempo de entrenamiento (2,5 minutos para 4 épocas en una RTX 5070 Ti).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Accuracy en 20newsgroups (test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `finetunes/multiberts-seed_2-20newsgroups` | 109,5 M | 512 | 0,6993 (macro F1 0,6868) | apache-2.0 | Hugging Face |
| `google/multiberts-seed_2` (base, sin ajuste) | ~109 M | 512 | no disponible | apache-2.0 | Hugging Face |
| Otros runs de la serie `finetunes/multiberts-seed_*-20newsgroups` | ~109 M | 512 | no disponible | apache-2.0 | Hugging Face |

No se dispone de resultados publicados de los modelos comparables en la informacion proporcionada; las cifras de los otros runs y del modelo base no aparecen en los datos disponibles.

## Limitaciones y advertencias

- El modelo está entrenado exclusivamente en inglés; no se garantiza un comportamiento correcto con textos en otros idiomas.
- La longitud de entrada está truncada a 512 tokens, por lo que documentos más largos pierden información.
- El rendimiento es modesto (accuracy 0,6993 y macro F1 0,6868): no está optimizado para producción y no se aplicó selección de modelo (se publica el checkpoint de la última época).
- Los resultados de benchmarks están marcados como no verificados en el model-index.
- La reproducibilidad bit a bit solo está garantizada con la misma GPU y el mismo stack de software documentado.
- Al ser un modelo de clasificación, no genera texto ni razona; no debe usarse para tareas generativas.
- No se documentan análisis de sesgos ni evaluación de robustez frente a entradas adversariales.
- La licencia apache-2.0 permite uso comercial, pero el modelo se publica con fines de estudio de variabilidad entre semillas, no como clasificador listo para producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/multiberts-seed_2-20newsgroups
- Modelo base: https://huggingface.co/google/multiberts-seed_2
- Dataset: https://huggingface.co/datasets/SetFit/20_newsgroups
- Código de entrenamiento: directorio `training/` dentro del repositorio del modelo
