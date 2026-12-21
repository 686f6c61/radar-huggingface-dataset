# JES0406/qwen3.5-35b-a3b-cifar100-linear-probe

## Resumen

`JES0406/qwen3.5-35b-a3b-cifar100-linear-probe` es un repositorio de cabezas lineales (linear probes) entrenadas sobre el modelo multimodal Qwen3.5-35B-A3B-FP8 congelado para clasificar imágenes del dataset CIFAR-100 en 100 clases. No es un modelo generativo: contiene únicamente los pesos de dos capas lineales de 100 salidas que se aplican sobre características extraídas del modelo base, que permanece sin ajustar (sin fine-tuning ni LoRA). Lo publica el usuario JES0406 y se distribuye con licencia Apache 2.0.

El experimento responde a la pregunta de si un LLM multimodal puede usarse como clasificador de imágenes. Los resultados muestran que la cabeza entrenada sobre el codificador visual alcanza un 90,52 % de top-1 y un 98,72 % de top-5 en el split de test de CIFAR-100, mientras que la cabeza sobre el modelo completo (último estado oculto del LLM) obtiene 88,62 % de top-1 y 98,10 % de top-5. Es decir, las capas de lenguaje no aportan mejora para esta tarea de clasificación.

El repositorio tiene relevancia como material de investigación para destilación de conocimiento (knowledge distillation), ya que estas cabezas actúan como profesor para destilar en ResNets pequeños entrenados sobre CIFAR. El tamaño del repositorio es de 0,0 GB, lo que confirma que solo contiene las cabezas lineales y no los pesos del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cabezas lineales (linear probe) sobre características de Qwen3.5-35B-A3B-FP8 congelado |
| Parametros totales | No disponible (solo se publican dos capas lineales de 100 salidas sobre características de dimensión 2048) |
| Parametros activos | No disponible (el modelo base es MoE, pero este repositorio no contiene sus pesos) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el modelo base usa FP8 en el LLM y bf16 en el codificador visual) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (carpetas `encoder/` y `full/` con `config.json`) |

## Arquitectura y entrenamiento

El repositorio no entrena el modelo base: Qwen3.5-35B-A3B-FP8 permanece congelado y solo se entrena una capa lineal de 100 salidas sobre las características extraídas. Hay dos variantes: `encoder/`, que usa únicamente el codificador visual (media de los tokens de salida del merger, dimensión d = 2048), y `full/`, que usa el último estado oculto del LLM en la última capa con el prompt "What object is in this image?" (d = 2048).

El entrenamiento de la sonda lineal usa AdamW con un ciclo one-cycle cosine y entropía cruzada sobre características estandarizadas (plegadas en los pesos guardados). La tasa de aprendizaje y el weight decay se seleccionaron sobre 5.000 imágenes reservadas del conjunto de entrenamiento y después se reentrenó sobre las 50.000 imágenes completas. Las características se extrajeron en una pasada congelada sobre CIFAR-100 train/test, con imágenes originales y volteadas horizontalmente. Las imágenes de CIFAR-100 (32×32) se reescalaron a 224×224 con interpolación bicúbica. El hardware usado fue una porción MIG de una H200 (71 GB): la extracción de características tardó unos 6 minutos para el codificador y unos 18 minutos para el modelo completo sobre 120.000 imágenes, y la sonda se entrenó en aproximadamente un minuto.

## Capacidades

- Clasificación de imágenes en 100 clases de CIFAR-100 mediante una capa lineal sobre características del modelo base.
- Extracción de características visuales con el codificador visual de Qwen3.5-35B-A3B (dimensión 2048).
- Extracción de características multimodales con el modelo completo usando un prompt de texto fijo.
- No realiza generación de texto, razonamiento, código ni matemáticas: es exclusivamente un clasificador.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües más allá de las del modelo base, que no están documentadas en este repositorio.
- Sirve como modelo profesor para destilación de conocimiento (KD clásica y TopKD) en ResNets pequeños de CIFAR.

## Casos de uso

- Destilación de conocimiento hacia ResNets pequeños: las cabezas `encoder/` y `full/` actúan como profesor para entrenar modelos compactos de CIFAR con KD clásica y TopKD (referencia al paper ICML 2024), permitiendo transferir el rendimiento del VLM a arquitecturas ligeras.
- Investigación sobre representaciones de VLMs: permite medir cuánta información visual útil contiene el codificador frente a las capas de lenguaje, comparando los dos conjuntos de cabezas (90,52 % frente a 88,62 % de top-1).
- Evaluación rápida de modelos base multimodales: la sonda lineal sirve como benchmark ligero para comparar la calidad de las características de distintos checkpoints de Qwen3.5 sin necesidad de fine-tuning completo.
- Prototipado de clasificadores de imágenes de bajo coste: con una sola capa lineal entrenada en aproximadamente un minuto, se puede obtener un clasificador de 100 clases sobre características precomputadas.
- Reproducción de experimentos de linear probing: el repositorio incluye `config.json` con la revisión del modelo base, la capa exacta, el pooling, el prompt, los nombres de clase y los hiperparámetros de la sonda, lo que facilita la reproducibilidad.
- Pipeline de inferencia con el código asociado: mediante `uv run python -m src.predict --head encoder path/to/image.png` se obtienen las 5 clases más probables de CIFAR-100 para una imagen dada.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (dataset CIFAR-100, split test, no verificados):

| Cabeza | Características | Top-1 | Top-5 |
|---|---|---|---|
| `encoder/` | Codificador visual (media de tokens del merger, d = 2048) | 90,52 ± 0,09 | 98,72 ± 0,04 |
| `full/` | Modelo completo (último estado oculto del LLM, d = 2048) | 88,62 ± 0,03 | 98,10 ± 0,01 |

Las cifras son la media ± desviación estándar sobre 3 semillas de la sonda. El autor señala que el modelo completo no supera a su propio codificador visual: para clasificación, las capas de lenguaje no aportan nada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en el repositorio; depende del modelo base Qwen3.5-35B-A3B-FP8, cuyos pesos no se incluyen aquí.
- GPU recomendadas: el autor usó una porción MIG de una H200 (71 GB) para la extracción de características y el entrenamiento de la sonda.
- Cabe en GPU de consumo: no disponible; el modelo base de 35B en FP8 requiere memoria muy superior a la de una GPU de consumo típica.
- Opciones de despliegue: PyTorch con el código del repositorio `JES0406/vlm-teacher`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: extracción de características en aproximadamente 6 minutos (codificador) o 18 minutos (modelo completo) para 120.000 imágenes; entrenamiento de la sonda en aproximadamente 1 minuto.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Este repositorio es una sonda lineal específica sobre un modelo base concreto y no se ofrecen alternativas ni comparativas con otras sondas o clasificadores.

## Limitaciones y advertencias

- El repositorio no contiene los pesos del modelo base: es necesario descargar `Qwen/Qwen3.5-35B-A3B-FP8` por separado para usar las cabezas.
- Las cabezas están entrenadas exclusivamente para CIFAR-100 (100 clases, imágenes de 32×32 reescaladas a 224×224); no generalizan a otras tareas de clasificación sin reentrenamiento.
- Los resultados de benchmarks están marcados como no verificados (`verified: false`) en el model-index.
- El modelo completo no mejora al codificador visual en clasificación, por lo que la variante `full/` no aporta ventaja práctica en esta tarea.
- No se documentan sesgos, riesgos de alucinación ni limitaciones de idioma más allá de las inherentes al modelo base, que no se detallan.
- La licencia Apache 2.0 permite uso comercial, pero el uso de las cabezas depende de las condiciones del modelo base Qwen3.5-35B-A3B-FP8.
- El repositorio tiene 0 descargas y 0 likes, y fue creado y actualizado el 2026-12-21, por lo que no hay evidencia de uso en producción ni validación externa.
- No se especifica la longitud de contexto ni los idiomas soportados del modelo base en esta ficha.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/JES0406/qwen3.5-35b-a3b-cifar100-linear-probe
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-35B-A3B-FP8
- Código de extracción de características e inferencia: https://github.com/JES0406/vlm-teacher
- Dataset CIFAR-100: https://huggingface.co/datasets/uoft-cs/cifar100
- Paper de TopKD (ICML 2024): *Do Topological Characteristics Help in Knowledge Distillation?* (referenciado en la model card, sin URL directa proporcionada)
