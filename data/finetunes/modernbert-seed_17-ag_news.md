# finetunes/modernbert-seed_17-ag_news

## Resumen

`finetunes/modernbert-seed_17-ag_news` es un modelo de clasificación de texto en inglés obtenido al ajustar `answerdotai/ModernBERT-base` sobre el conjunto de datos AG News, que contiene noticias divididas en cuatro categorías (World, Sports, Business y Sci/Tech). Lo publica la cuenta `finetunes` como parte de una serie de 20 ejecuciones idénticas en datos, hiperparámetros y modelo base que solo difieren en la semilla de ajuste fino (en este caso, `17`), con el objetivo explícito de estudiar la variación entre semillas.

El modelo emplea la arquitectura ModernBERT, un transformer encoder con 149,6 millones de parámetros totales y una ventana de contexto de 8.192 tokens en su configuración base; en este ajuste concreto el entrenamiento y la evaluación se hicieron con `max_length` de 128 tokens. La relevancia de esta ficha no reside en una mejora de estado del arte, sino en su carácter reproducible y en la publicación de artefactos auxiliares (`eval_logits.npy` y `eval_embeddings.npy`) que permiten analizar varianza entre semillas, calibración y separabilidad de representaciones.

Se distribuye bajo licencia Apache 2.0 con pesos en formato safetensors y está pensado para ser consumido mediante la librería `transformers` o Text Embeddings Inference. Su uso natural es la clasificación de titulares y textos breves de noticias en inglés, así como la investigación metodológica sobre estabilidad de ajustes finos.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (transformer encoder) |
| Parametros totales | 149.607.940 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | 8.192 tokens en el modelo base; 128 tokens en el ajuste fino (truncado) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; compatible con herramientas externas de cuantización, sin variantes publicadas) |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `answerdotai/ModernBERT-base` (commit `8949b909ec900327062f0ebf497f51aef5e6f0c8`), un transformer encoder de 149,6 millones de parámetros que incorpora las mejoras propias de la familia ModernBERT: RoPE para codificación posicional, atención con alternancia entre mecanismos globales y locales, y kernels optimizados para secuencias largas. Sobre esa base se añadió una cabeza de clasificación lineal de cuatro clases, entrenada con el conjunto `fancyzhx/ag_news` (commit `eb185aade064a813bc0b7f42de02595523103ca4`), usando el split `train` para ajuste y `test` para evaluación.

La configuración de entrenamiento fue: `max_length` de 128 con truncado, 2 épocas, batch de 32 sin acumulación de gradiente, AdamW con tasa de aprendizaje 5e-05, weight decay 0.01, scheduler lineal con 6 % de warmup y precisión bf16. No se realizó selección de modelo: se publica el checkpoint tras la última época. El ajuste completo tardó 5,4 minutos en una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2. La semilla de ajuste fino (que controla inicialización de la cabeza, dropout y orden de los datos) fue `17`, con algoritmos deterministas activados; la igualdad bit a bit solo se garantiza sobre el mismo modelo de GPU y la misma pila de software (Python 3.13.18, `transformers` 5.27.1, `torch` 2.16.0, `datasets` 5.2.0, `accelerate` 1.16.0, `scikit-learn` 1.10.0, `huggingface-hub` 2.8.0, `numpy` 2.5.5). No se documenta ningún tipo de RLHF, DPO ni ajuste por preferencias: es un ajuste fino supervisado estándar de clasificación.

Un detalle técnico relevante es que, al usar `train_sampling_strategy: group_by_length`, la versión 5 de `transformers` también agrupa por longitud los lotes de evaluación, de modo que los logits guardados durante el entrenamiento siguen el orden de ese sampler; el archivo publicado se reordenó al orden del split de test invirtiendo el `LengthGroupedSampler` con semilla, y su exactitud frente a las etiquetas del conjunto coincide con la de `metrics.json`.

## Capacidades

- Clasificación de texto en inglés en cuatro categorías de noticias: World, Sports, Business y Sci/Tech.
- Generación de probabilidades por clase mediante la cabeza lineal (los logits de evaluación se publican en `eval_logits.npy` para el split de test).
- Extracción del vector de la capa previa a la proyección final, publicado en `eval_embeddings.npy` en float16 y utilizable como representación para análisis o clasificación posterior.
- Uso como extractor de características mediante la API estándar de `transformers`.
- Compatible con inferencia servida por Text Embeddings Inference (`text-embeddings-inference` en los tags) y con endpoints compatibles.
- No soporta tool calling, ni uso como agente, ni razonamiento multi-paso: es un modelo discriminativo de clasificación, no un modelo generativo.
- No dispone de capacidades multimodales, de visión ni de audio.
- No es un modelo multilingüe: está entrenado y evaluado únicamente en inglés.
- No se documenta modo de razonamiento ni etiquetas think.

## Casos de uso

- Clasificación de titulares de noticias en un agregador o lector RSS: el modelo asigna cada titular a una de las cuatro categorías con una ventana de 128 tokens, suficiente para titulares y entradillas; el modelo base permite ampliar a resúmenes largos sin cambiar de arquitectura.
- Enrutado de contenidos en un CMS: dado un fragmento de texto en inglés, se usa la clase predicha para decidir la sección o el flujo editorial al que va el artículo, aprovechando la baja latencia de un encoder de 149,6 millones de parámetros.
- Estudio de varianza entre semillas: por ser una de 20 ejecuciones idénticas salvo en la semilla, permite medir la desviación estándar de accuracy y macro F1 atribuible únicamente al azar del ajuste fino, algo útil para decidir cuántas semillas reportar en una publicación.
- Análisis de calibración y confianza: los logits del split de test publicados en `eval_logits.npy` permiten ajustar temperatura, comparar curvas de fiabilidad y estimar umbrales de abstención sin volver a ejecutar el modelo.
- Análisis de representaciones: los embeddings de la capa previa a la clasificación (`eval_embeddings.npy`, float16) permiten estudiar la separabilidad de las cuatro clases, aplicar sonda lineal o comparar la geometría del espacio latente entre semillas.
- Filtrado de ruido en corpus de investigación: para conjuntos en inglés que mezclen noticias con otro tipo de contenido, el modelo sirve como clasificador rápido y barato para retirar o etiquetar documentos antes de un procesamiento posterior.
- Referencia base en experimentos de ajuste fino: al ser un ajuste sobre AG News con hiperparámetros e infraestructura documentados (RTX 5070 Ti, 5,4 minutos), resulta útil como línea base reproducible con la que comparar variantes de datos, arquitecturas o estrategias de muestreo.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo en la model card (no verificados, `verified: false`), sobre el split `test` de `fancyzhx/ag_news`:

| Metrica | Valor |
|---|---|
| Accuracy | 0,948 |
| Macro F1 | 0,948 |

| Modelo | Tarea | Dataset | Accuracy | Macro F1 |
|---|---|---|---|---|
| modernbert-seed_17-ag_news | Clasificación de texto | ag_news (test) | 0,948 | 0,948 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible; el modelo es un clasificador discriminativo y no genera texto, por lo que esos benchmarks no son aplicables.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: unos 0,6 GB solo de pesos (149,6 millones de parámetros × 4 bytes), más el estado de activaciones para lotes pequeños; en fp16 o bf16 se reduce a unos 0,3 GB de pesos. El tamaño del repositorio en el Hub es de 0,6 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente en fp16 para lotes pequeños; una RTX 4090, A100 o H100 permiten lotes grandes y throughput muy alto, aunque el modelo está claramente sobredimensionado para ellas.
- Cabe holgadamente en GPU de consumo: RTX 3060, RTX 4060, RTX 4090, e incluso en iGPU o CPU con `transformers` o `llama.cpp` no aplica (no hay GGUF publicado).
- Opciones de despliegue: `transformers` (pipeline `text-classification`, tal como indica la model card), Text Embeddings Inference (aparece en los tags y permite levantar un servidor HTTP compatible con endpoints), así como exportación a ONNX o TorchScript mediante herramientas estándar; llama.cpp y Ollama no son las vías naturales al no haber conversiones GGUF publicadas.
- Latencia y throughput: no se han publicado mediciones de latencia o throughput. Como referencia indirecta, el ajuste fino de 2 épocas sobre AG News con batch 32 terminó en 5,4 minutos en una RTX 5070 Ti, lo que indica un coste de cómputo bajo por ejemplo en entrenamiento e inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en ag_news | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| finetunes/modernbert-seed_17-ag_news | 149,6 M | 8.192 en base; 128 en ajuste | Accuracy 0,948 / macro F1 0,948 (test) | Apache 2.0 | Hub de Hugging Face, 0 descargas |
| answerdotai/ModernBERT-base | 149,6 M | 8.192 | No disponible (es el modelo base sin ajuste de clasificación) | Apache 2.0 | Hub de Hugging Face |
| Otras ejecuciones de la serie `finetunes` sobre AG News | 149,6 M | 128 en ajuste | No disponible en la información proporcionada | Apache 2.0 | Hub de Hugging Face |

No se dispone en la información proporcionada de resultados de otros modelos ajustados sobre AG News (por ejemplo, derivados de BERT o RoBERTa) que permitan una comparación numérica fiable, por lo que no se incluyen cifras que no estén publicadas en la model card. La comparación más pertinente es con el propio modelo base y con el resto de semillas de la serie, que comparten arquitectura, datos e hiperparámetros y solo difieren en la semilla (`17` en este caso).

## Limitaciones y advertencias

- Sesgos conocidos: no se documenta un análisis de sesgos. Al entrenarse sobre AG News, el modelo hereda la distribución y los sesgos temáticos y geográficos del corpus de noticias original, que no está equilibrado geográficamente ni en temáticas.
- Riesgo de alucinación: no aplica en sentido generativo, pero sí existe riesgo de clasificación errónea y de falsa confianza cuando el texto no pertenece a ninguna de las cuatro categorías o cuando el dominio difiere del de noticias de AG News.
- Limitaciones de contexto e idioma: el ajuste usa `max_length` de 128 tokens con truncado, de modo que cualquier texto más largo pierde información; el modelo solo está entrenado para inglés y su rendimiento en otros idiomas no está medido y previsiblemente será pobre.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución y mantenimiento de avisos; conviene conservar la nota de licencia y el aviso de cambios.
- Reproducibilidad: la igualdad bit a bit con la ejecución del autor solo se garantiza sobre el mismo modelo de GPU (RTX 5070 Ti) y la misma pila de software; en otro hardware los resultados serán muy próximos pero no idénticos.
- Ausencia de selección de modelo: se publica el checkpoint tras la última época, sin validación intermedia, por lo que no hay evidencia de que sea el mejor punto de la trayectoria de entrenamiento.
- Trazabilidad del artefacto de logits: `eval_logits.npy` se reordenó al orden del split de test invirtiendo el `LengthGroupedSampler` con semilla; quien lo consuma debe asumir ese orden de filas y comprobarlo contra el accuracy declarado (0,948) si quiere validar la integridad.
- Estado del arte limitado frente a enfoques más recientes de clasificación con modelos encoder grandes, aunque no hay datos comparativos en la información disponible para cuantificarlo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/finetunes/modernbert-seed_17-ag_news
- Modelo base: https://huggingface.co/answerdotai/ModernBERT-base
- Conjunto de datos: https://huggingface.co/datasets/fancyzhx/ag_news
- Código de entrenamiento: carpeta `training/` dentro del repositorio del modelo (config, código y `uv.lock`)
- Artefactos auxiliares: `eval_logits.npy` y `eval_embeddings.npy` en el repositorio del modelo
