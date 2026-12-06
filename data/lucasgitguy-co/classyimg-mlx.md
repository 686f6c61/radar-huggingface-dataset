# Lucasgitguy-co/ClassyImg-MLX

## Resumen

ClassyImg-MLX es la conversión al formato MLX de ClassyImg, un adaptador de clasificación de imágenes zero-shot construido sobre una arquitectura SigLIP. Lo desarrolla el autor independiente Lucasgitguy-co (Gitguy268) y se distribuye con licencia MIT. El modelo resuelve la tarea de clasificar imágenes contra etiquetas arbitrarias definidas en tiempo de inferencia, sin necesidad de reentrenar el clasificador para cada conjunto de categorías.

La particularidad técnica del proyecto es que no se trata de un modelo completo, sino de un adaptador pequeño entrenado que se aplica sobre un modelo base fijado (Lucasgitguy-co/ClassyImg) mediante un script propio, `adapter_runtime.py`. La model card advierte explícitamente de que ni llama.cpp ni mlx-lm pueden ejecutar esta arquitectura directamente, lo que implica un flujo de despliegue no estándar.

Es relevante para quienes trabajan en el ecosistema Apple Silicon con MLX y necesitan clasificación de imágenes flexible sin depender de servicios externos. El repositorio tiene un tamaño declarado de 0.0 GB, cero descargas y cero likes en el momento de la consulta, lo que indica un proyecto muy incipiente y sin validación comunitaria.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | SigLIP (adaptador sobre modelo base ClassyImg) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, no de texto) |
| Tipos de cuantización | no disponible (formato MLX y GGUF en repos separados) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | MLX (adaptador); existe variante GGUF en repositorio aparte |

## Arquitectura y entrenamiento

El modelo se basa en SigLIP, una familia de modelos de visión-lenguaje que emplea una función de pérdida sigmoidea en lugar del contraste softmax habitual en CLIP. Esta arquitectura permite alinear representaciones de imagen y texto para tareas de clasificación zero-shot: se codifican las etiquetas candidatas como texto y se compara su similitud con la representación de la imagen.

Según la model card, ClassyImg-MLX contiene únicamente el adaptador entrenado, no los pesos completos del modelo base. El adaptador se aplica en tiempo de ejecución mediante `adapter_runtime.py` sobre el modelo base fijado en `adapter.json`. El repositorio remite a documentación de calibración (`calibration/README.md`) y de entrenamiento (`training/`) para conocer detalles del proceso, así como a la herramienta `lvw-calibrate`. No se especifican en la información disponible el número de tokens, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Clasificación de imágenes zero-shot contra conjuntos de etiquetas definidos dinámicamente.
- Clasificación de imágenes estándar (tag `image-classification`).
- Alineación imagen-texto heredada de la arquitectura SigLIP subyacente.
- Ejecución en el ecosistema MLX, orientada a hardware Apple Silicon.
- Soporte de tool calling, agentes o razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Modo thinking, visión generativa o audio: no disponible (es un modelo discriminativo de clasificación, no generativo).

## Casos de uso

- Clasificación de imágenes en aplicaciones macOS o iOS: el formato MLX permite ejecutar el adaptador de forma nativa en Apple Silicon, integrándolo en apps que necesiten etiquetar imágenes localmente sin enviar datos a la nube.
- Etiquetado automático de bibliotecas fotográficas: al ser zero-shot, el usuario puede definir categorías arbitrarias (por ejemplo, "paisaje nocturno", "documento escaneado") sin reentrenar el modelo.
- Moderación de contenido visual: clasificación de imágenes entrantes contra etiquetas de política definidas por el operador, aprovechando la flexibilidad de las etiquetas en tiempo de inferencia.
- Filtrado y organización de datasets: clasificación previa de grandes colecciones de imágenes para separar categorías antes de un entrenamiento posterior.
- Prototipado rápido de clasificadores: sustituye la necesidad de entrenar un clasificador supervisado cuando se dispone de pocas imágenes y se quiere validar una taxonomía de etiquetas.
- Investigación en visión por computador sobre hardware de consumo: permite reproducir experimentos de clasificación zero-shot en un Mac sin GPU dedicada, usando el runtime MLX.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al ser un adaptador pequeño sobre un modelo base SigLIP, el consumo depende del modelo base, cuyo tamaño no se especifica.
- GPU recomendadas: no disponible. El formato MLX está orientado a chips Apple Silicon (series M1, M2, M3, M4).
- Compatibilidad con GPU de consumo: no confirmada; la model card indica que llama.cpp y mlx-lm no pueden ejecutar esta arquitectura directamente.
- Opciones de despliegue: runtime propio `adapter_runtime.py` sobre MLX; no compatible con vLLM, TGI, Ollama ni llama.cpp de forma directa según la model card.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Arquitectura | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|
| ClassyImg-MLX | SigLIP + adaptador | MLX | MIT | Hugging Face, 0 descargas |
| ClassyImg (original) | SigLIP + adaptador | Original | MIT | Hugging Face |
| ClassyImg-GGUF | SigLIP + adaptador | GGUF | MIT | Hugging Face |
| CLIP (OpenAI) | Transformer dual | safetensors, ONNX | MIT | Ampliamente disponible |

No se dispone de datos de rendimiento comparativo entre ClassyImg y alternativas como CLIP o SigLIP original, por lo que la comparación se limita a formato y disponibilidad.

## Limitaciones y advertencias

- Proyecto sin tracción: cero descargas y cero likes en el momento de la consulta, sin validación por parte de la comunidad.
- No es un modelo completo: requiere el modelo base ClassyImg y el script `adapter_runtime.py`; no funciona con los runtimes estándar de llama.cpp ni mlx-lm.
- Arquitectura no estándar: la model card advierte de que los runtimes convencionales no pueden ejecutarla, lo que complica el despliegue en producción.
- Sesgos conocidos: no documentados en la información disponible; al heredar SigLIP, es previsible que arrastre sesgos del corpus de entrenamiento del modelo base.
- Riesgo de alucinación: inherente a la clasificación zero-shot, donde etiquetas ambiguas o mal formuladas producen asignaciones incorrectas con alta confianza.
- Restricciones de licencia: licencia MIT, que permite uso comercial con atribución; conviene verificar las condiciones del modelo base.
- Idiomas soportados: no disponibles, lo que impide garantizar el rendimiento de las etiquetas de texto en castellano u otros idiomas.
- Fecha de creación declarada en 2026, lo que puede indicar metadatos inconsistentes o un repositorio de reciente publicación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lucasgitguy-co/ClassyImg-MLX
- Modelo base original: https://huggingface.co/Lucasgitguy-co/ClassyImg
- Variante GGUF: https://huggingface.co/Lucasgitguy-co/ClassyImg-GGUF
- Repositorio de código y entrenamiento: https://github.com/Gitguy268/classyimg
- Herramienta de calibración: https://github.com/Gitguy268/lvw-calibrate
