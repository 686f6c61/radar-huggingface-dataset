# Lucasgitguy-co/ClassyImg-MLX

## Resumen

ClassyImg-MLX es una conversión al formato MLX (Apple Silicon) del modelo ClassyImg, un clasificador de imágenes zero-shot basado en un backbone SigLIP y afinado sobre el conjunto de datos uoft-cs/cifar100. Lo desarrolla el usuario Lucasgitguy-co y se publica bajo licencia MIT. El repositorio no contiene un modelo completo, sino un pequeño adaptador en formato MLX (`adapter.safetensors`) junto con un script (`adapter_runtime.py`) que lo aplica sobre el modelo base fijado en `adapter.json`.

El modelo resuelve tareas de clasificación de imágenes zero-shot: dado un conjunto de etiquetas textuales, devuelve la más probable para una imagen. Es relevante para quienes trabajan en macOS o Apple Silicon y quieren ejecutar clasificación visual ligera sin depender de CUDA. La tarjeta del modelo indica que la arquitectura no se puede ejecutar directamente en llama.cpp ni mlx-lm, por lo que requiere el código de ClassyImg para funcionar.

Los pesos del adaptador son idénticos, valor por valor, al checkpoint original de ClassyImg en el commit `2fac160`, según la verificación del autor del 8 de diciembre de 2026. Por tanto, los resultados de benchmarks de la tarjeta original aplican sin cambios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SigLIP con adaptador de clasificación zero-shot (no ejecutable en llama.cpp ni mlx-lm) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, no de texto generativo) |
| Tipos de cuantizacion | no disponible (adaptador en safetensors; el repo pesa 0,0 GB según la API de Hugging Face) |
| Idiomas soportados | no disponible (etiquetas textuales; el backbone SigLIP soporta inglés de forma nativa) |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX), archivo `adapter.safetensors` |

## Arquitectura y entrenamiento

El modelo emplea un backbone SigLIP orientado a clasificación de imágenes, sobre el que se añade un pequeño adaptador entrenado. El pipeline declarado es `zero-shot-image-classification`: se comparan representaciones de la imagen con representaciones textuales de las etiquetas candidatas. La arquitectura es incompatible con los runners estándar de llama.cpp y mlx-lm, de modo que la inferencia se realiza exclusivamente a través de `adapter_runtime.py` del repositorio de ClassyImg.

El conjunto de datos declarado es uoft-cs/cifar100, un benchmark estándar de clasificación de imágenes de 100 clases. La tarjeta remite a `training/` y a `calibration/README.md` en el repositorio de GitHub para detalles de entrenamiento, calibración y fine-tuning, y a `lvw-calibrate` como herramienta de calibración. No se detallan en la información disponible el número de tokens, la composición del dataset ni el uso de RLHF o DPO; estos datos no están disponibles.

## Capacidades

- Clasificación de imágenes zero-shot: asigna a una imagen la etiqueta más probable de una lista de descripciones de texto arbitrarias (por ejemplo, `["invoice", "photo of a dog", "map"]`).
- Pipeline de Hugging Face `zero-shot-image-classification`.
- Compatible con etiquetas en lenguaje natural, no restringidas a un conjunto fijo de clases aparte de lo aprendido con CIFAR-100.
- Conversión nativa a MLX para ejecución en Apple Silicon.
- No es un modelo generativo: no tiene capacidad de texto, razonamiento, código, matemáticas ni tool calling.
- No se documenta soporte de agentes, modo de razonamiento ni capacidades de visión más allá de la clasificación.
- Multilingüismo: no disponible; las etiquetas en inglés son las esperadas por SigLIP, aunque no se documenta el soporte de otros idiomas.

## Casos de uso

- Clasificación de imágenes en aplicaciones de escritorio macOS: el adaptador se ejecuta en MLX sobre Apple Silicon, permitiendo clasificar fotos locales sin GPU NVIDIA mediante `adapter_runtime.py` y el modelo base de ClassyImg.
- Etiquetado automático de pequeñas bibliotecas de imágenes: permite asignar etiquetas arbitrarias en lenguaje natural con una única llamada `classify()` por imagen.
- Filtrado zero-shot en pipelines de contenido: dado un conjunto de etiquetas como `["invoice", "photo of a dog", "map"]`, se puede descartar o enrutar imágenes antes de un procesamiento posterior.
- Prototipado de investigación sobre clasificación visual: al ser un adaptador ligero sobre SigLIP y estar afinado con CIFAR-100, sirve como punto de partida para experimentos de fine-tuning con datos propios.
- Clasificación en entornos sin conexión o con privacidad estricta: el modelo base se descarga en el primer uso y el adaptador puede ejecutarse localmente, evitando enviar imágenes a servicios externos.
- Pruebas comparativas de formatos MLX frente a GGUF o al checkpoint original: el repositorio permite verificar que los pesos son equivalentes y comparar latencias entre formatos en el mismo flujo de trabajo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks numéricos en la información disponible. La tarjeta indica que, al ser los pesos idénticos al checkpoint original de ClassyImg (commit `2fac160`, verificado el 2026-12-08), los resultados publicados en la tarjeta de ClassyImg aplican sin cambios a esta versión MLX. No se reproducen cifras concretas en la información disponible.

## Requisitos de hardware

- Al ser un adaptador ligero sobre SigLIP y pesar 0,0 GB según la API de Hugging Face, el requisito de memoria está dominado por el modelo base, cuyo tamaño no está disponible.
- Compatible con Apple Silicon (MLX); no requiere GPU NVIDIA.
- GPUs recomendadas: no disponible; el formato MLX está diseñado para Apple Silicon y no para A100, H100 ni RTX 4090.
- Opciones de despliegue: únicamente mediante el script `adapter_runtime.py` del repositorio Gitguy268/classyimg con el modelo base descargado; no es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Backbone | Contexto | Licencia | Ejecución | Notas |
|---|---|---|---|---|---|
| ClassyImg-MLX | SigLIP + adaptador | no disponible | MIT | MLX (Apple Silicon) | Conversión MLX; pesos idénticos al original |
| ClassyImg | SigLIP + adaptador | no disponible | MIT | PyTorch (código de ClassyImg) | Checkpoint original; benchmarks publicados en su tarjeta |
| ClassyImg-GGUF | SigLIP + adaptador | no disponible | MIT | GGUF (runtime propio) | Formato GGUF del mismo adaptador |

No se dispone de otros modelos comparables con datos de parámetros, contexto o rendimiento en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo generativo; no admite texto, código ni razonamiento. Su único uso es la clasificación de imágenes zero-shot.
- Requiere el código de ClassyImg y `adapter_runtime.py`: no funciona en llama.cpp, mlx-lm, vLLM, Ollama, TGI ni en formatos de pesos estándar de LLM.
- El rendimiento está limitado por el conjunto de entrenamiento declarado (CIFAR-100); el comportamiento fuera de ese dominio no está documentado.
- Sesgos conocidos: no disponibles; como todo modelo de visión, hereda los sesgos de SigLIP y de CIFAR-100.
- Riesgo de alucinación: no aplica en sentido generativo, pero el modelo puede elegir con alta confianza una etiqueta del conjunto propuesto cuando ninguna es adecuada, dado que no documenta umbrales de confianza.
- Licencia MIT: permite uso comercial y modificación, pero conviene revisar las condiciones del modelo base SigLIP que el adaptador requiere.
- El número de descargas (43) y los likes (0) son muy bajos; no hay evidencia de uso en producción ni validación independiente.
- La API de Hugging Face reporta un tamaño de repo de 0,0 GB y el repositorio creado el 2026-12-06, por lo que el proyecto está en una fase muy temprana.
- No se documenta el soporte de idiomas para las etiquetas textuales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lucasgitguy-co/ClassyImg-MLX
- Modelo base original: https://huggingface.co/Lucasgitguy-co/ClassyImg
- Versión GGUF: https://huggingface.co/Lucasgitguy-co/ClassyImg-GGUF
- Repositorio de código, entrenamiento y evaluación: https://github.com/Gitguy268/classyimg
- Herramienta de calibración: https://github.com/Gitguy268/lvw-calibrate
- Scripts de verificación: https://github.com/Gitguy268/lvw-clone/tree/main/bench-sweep
- Dataset CIFAR-100: https://huggingface.co/datasets/uoft-cs/cifar100
