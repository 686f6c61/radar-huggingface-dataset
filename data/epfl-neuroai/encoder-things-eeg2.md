# epfl-neuroai/encoder-things-eeg2

## Resumen

`encoder-things-eeg2` es un modelo de codificación cerebral (brain encoding) desarrollado por el laboratorio NeuroAI de la EPFL que predice la respuesta EEG humana ante una imagen tal y como se registró en el conjunto de datos THINGS-EEG2. Concretamente, genera una señal de 63 canales entre 0 y 0,79 segundos tras la aparición del estímulo, muestreada a 100 Hz y expresada en microvoltios. El modelo está pensado para investigación en neurociencia y visión computacional, no para generación de texto.

La predicción por defecto es el promedio sobre los diez participantes del dataset, lo que constituye la mejor estimación para una persona que no formó parte del estudio; también se puede solicitar la predicción individual de cada participante. La salida omite por defecto el potencial evocado (ERP), es decir, la componente de la señal común a todas las imágenes, y devuelve únicamente la desviación específica de cada imagen; el parámetro `erp=True` vuelve a incorporar el ERP.

El repositorio ofrece cuatro variantes que intercambian precisión por velocidad (`efficient`, `tiny`, `cnn` y `accurate`), todas entrenadas con las 16.540 imágenes de entrenamiento de THINGS-EEG2 y evaluadas sobre las 200 imágenes de test, cuyos conceptos nunca aparecen en entrenamiento. La variante `accurate` incorpora la torre de visión de Qwen3-Omni-30B-A3B-Thinking, lo que la convierte en la más precisa pero también la más pesada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ensemble de redes de visión (ResNet-50/18/152 y ViT-Small, y visión de Qwen3-Omni en `accurate`) seguido de readout lineal hacia EEG |
| Parametros totales | No disponible (no se publica el recuento; el tamano de repo es de 21,8 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica: la entrada es una imagen y la salida es una serie temporal fija de 80 puntos (0-0,79 s a 100 Hz) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; se menciona uso de `torch.autocast` en float16 para las variantes `efficient`, `tiny` y `cnn`) |
| Idiomas soportados | No disponible (modelo de imagen a EEG, no linguistico) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (carga via transformers con `trust_remote_code=True` o mediante `modeling.py` en PyTorch puro) |

## Arquitectura y entrenamiento

El modelo es un encoder de imagen a señal EEG. Cada variante combina una o dos redes de visión preentrenadas como extractor de características y un readout que proyecta esas características a la serie temporal de 63 canales x 80 instantes. Las variantes son: `efficient` (ResNet-50 + ViT-Small, 1,3 GB de descarga), `tiny` (ResNet-18 + ViT-Small, 0,25 GB), `cnn` (ResNet-152, 1,9 GB) y `accurate` (ResNet-152 + torre de visión de Qwen3-Omni-30B-A3B-Thinking, 7,5 GB más 4,0 GB descargados de Qwen). Los modelos base declarados son `timm/vit_small_patch16_224.augreg_in21k_ft_in1k` y `Qwen/Qwen3-Omni-30B-A3B-Thinking`.

El entrenamiento se realizó sobre las 16.540 imágenes de entrenamiento de THINGS-EEG2 y la evaluación sobre las 200 imágenes de test, cuyos conceptos no aparecen en entrenamiento. La métrica principal es la correlación de Pearson (r) entre respuesta predicha y registrada por canal e instante, promediada sobre los puntos cuyo techo de ruido supera 0,1 (techo medio 0,47, y 0,59 en canales occipitales y parietales), y luego sobre participantes. No se detalla en la información disponible el número de tokens, la composición exacta del dataset ni si se empleó RLHF o DPO (no aplica a esta tarea). La innovación destacable es el tratamiento explícito del ERP: la salida por defecto excluye la componente común a todas las imágenes (que en la predicción promediada es unas cinco veces mayor que la parte dependiente de la imagen: 2,3 frente a 0,4 µV RMS en test) y expone métodos `erp()` para recuperarla o añadirla con `erp=True`.

## Capacidades

- Predicción de respuesta EEG de 63 canales a 100 Hz durante 0,8 segundos tras la aparición de una imagen, en microvoltios.
- Predicción promediada sobre los diez participantes del dataset o individualizada por sujeto (`subjects="all"` o `subjects=["sub-03"]`).
- Salida sin ERP por defecto (desviación específica de imagen) y con ERP mediante `erp=True`.
- Recuperación del ERP de entrenamiento o de test por participante con `model.erp()`.
- Exposición de metadatos: nombres de canales (`model.channels`), marcas temporales (`model.times`) y lista de sujetos (`model.subjects`).
- Cuatro variantes de compromiso precisión/velocidad/memoria.
- Procesamiento por lotes (`batch_size` configurable, 64 por defecto; 16 en `accurate`).
- Aceleración opcional con `torch.autocast("cuda", torch.float16)` para las variantes `efficient`, `tiny` y `cnn` (1,5 a 4 veces más rápida en GPU, con cambios de salida de como máximo el 0,3 % de la desviación estándar de la salida con ERP).
- No es un modelo generativo: no produce texto, no soporta tool calling ni agentes, y no tiene capacidades multilingües declaradas.

## Casos de uso

- Investigación en neurociencia cognitiva: usar la predicción promediada sobre participantes como línea base de la respuesta visual esperada ante estímulos nuevos, y comparar con registros reales para estudiar desviaciones individuales.
- Decodificación y análisis de visión: emplear la desviación específica de imagen (salida sin ERP) para aislar la componente neural dependiente del estímulo y entrenar modelos de decodificación de imagen a partir de EEG.
- Modelado de sujeto nuevo: para un participante que no estaba en el dataset, usar el promedio de los otros nueve (r de 0,168 en `efficient` y 0,184 en `accurate` en la métrica de sujeto nuevo) como estimación inicial de su respuesta.
- Selección de estímulos en experimentos: predecir la respuesta EEG de un corpus de imágenes candidatas antes de adquirir datos reales, para elegir imágenes con mayor separabilidad en canales occipitales y parietales (donde r llega a 0,345-0,373).
- Evaluación de modelos de visión: usar la correlación entre la predicción y el EEG registrado como proxy de la similitud entre la representación visual del modelo y la humana, comparando variantes o arquitecturas.
- Integración en pipelines de análisis offline: cargar el modelo sin `transformers` mediante `modeling.py` y `snapshot_download` para procesar lotes de imágenes en un servidor con GPU y generar series EEG sintéticas para pruebas de software de análisis.
- Generación de datos aumentados para desarrollo de métodos de decodificación: producir EEG sintético etiquetado por imagen para depurar y validar pipelines antes de disponer de registros humanos.

## Benchmarks y rendimiento

Resultados publicados en la model card (r de Pearson en el conjunto de test de THINGS-EEG2, 200 imágenes; intervalos del 95 % de aproximadamente ±0,03):

| Variante | Redes de imagen | r todos los canales | r occipital y parietal | r sujeto nuevo | Descarga | Imágenes/s | Memoria GPU |
|---|---|---|---|---|---|---|---|
| `efficient` (por defecto) | ResNet-50 + ViT-S | 0,241 | 0,345 | 0,168 | 1,3 GB | 68 | 2,0 GiB |
| `tiny` | ResNet-18 + ViT-S | 0,235 | 0,335 | 0,164 | 0,25 GB | 73 | 0,7 GiB |
| `cnn` | ResNet-152 | 0,245 | 0,350 | 0,171 | 1,9 GB | 63 | 2,7 GiB |
| `accurate` | ResNet-152 + visión de Qwen3-Omni | 0,261 | 0,373 | 0,184 | 7,5 GB + 4,0 GB de Qwen | 15 | 9,0 GiB |

Referencia de comparación: el mejor resultado del leaderboard del benchmark THINGS-EEG2 (arXiv:2611.36740) es 0,220 en todos los canales y 0,324 en occipital y parietal. Las velocidades son de extremo a extremo desde imágenes PIL en una NVIDIA A100 (lote 64, y 16 para `accurate`), con el redimensionado en CPU marcando el ritmo en las variantes pequeñas.

## Requisitos de hardware

- Memoria GPU: 0,7 GiB para `tiny`, 2,0 GiB para `efficient`, 2,7 GiB para `cnn` y 9,0 GiB para `accurate` (según la model card).
- GPU recomendadas: la model card reporta velocidad en una NVIDIA A100; cualquier GPU con al menos la memoria indicada por variante es suficiente. `tiny`, `efficient` y `cnn` caben holgadamente en GPUs de consumo (por ejemplo, RTX 4090 o similar con 16-24 GB); `accurate` requiere unos 9 GiB, por lo que también cabe en GPUs de consumo de 12 GB o más.
- Descarga de pesos: 0,25 GB (`tiny`), 1,3 GB (`efficient`), 1,9 GB (`cnn`) y 7,5 GB más 4,0 GB de Qwen3-Omni para `accurate`; el repositorio completo ocupa 21,8 GB.
- Despliegue: transformers con `trust_remote_code=True` y `revision` fijada, o PyTorch puro mediante `modeling.py` y `snapshot_download` (dependencias: torch, pillow, safetensors, huggingface-hub, numpy). No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplica a este tipo de modelo).
- Throughput: 68 imágenes/s (`efficient`), 73 (`tiny`), 63 (`cnn`) y 15 (`accurate`) en una A100; con `torch.autocast` en float16 se menciona una mejora de 1,5 a 4 veces en la parte de GPU para `efficient`, `tiny` y `cnn`.
- Latencia: no disponible de forma explícita; el redimensionado en CPU domina en las variantes pequeñas.

## Comparativa con modelos similares

| Modelo | Tipo | r todos los canales (THINGS-EEG2) | r occipital y parietal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `encoder-things-eeg2` (`efficient`) | Imagen a EEG | 0,241 | 0,345 | Apache-2.0 | Hugging Face, revisiones v1 y v1.1 |
| `encoder-things-eeg2` (`accurate`) | Imagen a EEG | 0,261 | 0,373 | Apache-2.0 | Hugging Face |
| Mejor resultado del leaderboard THINGS-EEG2 (arXiv:2611.36740) | Benchmark de codificación cerebral | 0,220 | 0,324 | No disponible | Leaderboard en multimodal-brain-scaling.epfl.ch |

No se dispone en la información proporcionada de otros modelos concretos comparables de imagen a EEG aparte de los resultados del leaderboard del propio benchmark.

## Limitaciones y advertencias

- Modelo especializado en una única tarea (imagen a EEG) y un único dataset (THINGS-EEG2); no es un modelo de propósito general ni generativo.
- Las predicciones por defecto son el promedio sobre diez participantes; la precisión para un sujeto nuevo es notablemente inferior (r de 0,168-0,184 frente a 0,235-0,261 en todos los canales), como indica la propia model card.
- La salida omite el ERP por defecto; si se necesita la respuesta tal y como se registra, hay que usar `erp=True` o añadir `model.erp()`. Cambio de comportamiento en v1.1 respecto a v1 (mismos pesos, distinta salida por defecto).
- La licencia Apache-2.0 permite uso comercial, pero el modelo se distribuye con código propio (`modeling.py` y wrappers de transformers) que requiere `trust_remote_code=True`; conviene revisar el código y fijar `revision` antes de ejecutarlo.
- La variante `accurate` descarga pesos de visión de Qwen3-Omni-30B-A3B-Thinking desde el repositorio de Qwen en una revisión fijada; su uso queda sujeto también a la licencia de esos pesos.
- Los intervalos de confianza de las métricas son de aproximadamente ±0,03, por lo que las diferencias pequeñas entre variantes quedan dentro del margen de error.
- No se han publicado datos sobre sesgos, comportamiento fuera de la distribución del dataset o generalización a otros equipos de registro EEG; no disponible.
- No se declaran idiomas soportados ni cuantizaciones; la precisión en float16 solo está documentada para las variantes `efficient`, `tiny` y `cnn`.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/epfl-neuroai/encoder-things-eeg2
- Leaderboard del benchmark THINGS-EEG2: https://multimodal-brain-scaling.epfl.ch
- Modelo base de visión: https://huggingface.co/timm/vit_small_patch16_224.augreg_in21k_ft_in1k
- Modelo base multimodal: https://huggingface.co/Qwen/Qwen3-Omni-30B-A3B-Thinking
- Artículos referenciados en las etiquetas: arXiv:2611.36740, arXiv:2411.05712, arXiv:2509.17765, arXiv:2508.18571, arXiv:2404.05553 (https://arxiv.org/abs/2611.36740, https://arxiv.org/abs/2411.05712, https://arxiv.org/abs/2509.17765, https://arxiv.org/abs/2508.18571, https://arxiv.org/abs/2404.05553)
