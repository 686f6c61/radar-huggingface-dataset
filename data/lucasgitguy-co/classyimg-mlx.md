# Lucasgitguy-co/ClassyImg-MLX

## Resumen

ClassyImg-MLX es la conversión al formato MLX del modelo ClassyImg, un clasificador de imágenes zero-shot basado en la arquitectura SigLIP. Lo desarrolla el usuario Lucasgitguy-co y se distribuye bajo licencia MIT. El modelo resuelve el problema de clasificar imágenes en categorías arbitrarias definidas en tiempo de inferencia mediante prompts de texto, sin necesidad de reentrenar el clasificador para cada nuevo conjunto de etiquetas.

La relevancia de esta variante concreta es de infraestructura: empaqueta el adaptador entrenado en formato MLX para su ejecución nativa en hardware Apple Silicon, algo que ni llama.cpp ni mlx-lm pueden hacer directamente con esta arquitectura, según indica la model card. Incluye un script (`adapter_runtime.py`) que aplica el adaptador sobre el modelo base fijado en `adapter.json`.

El repositorio es de tamaño mínimo (0,0 GB) y contiene un único tensor, lo que confirma que se trata de un adaptador ligero más que de un modelo completo. La información pública disponible sobre arquitectura interna, datos de entrenamiento y rendimiento es muy limitada; los datos técnicos detallados remiten al repositorio original ClassyImg.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SigLIP (clasificación de imágenes zero-shot) con adaptador ligero |
| Parametros totales | no disponible (el repo contiene 1 tensor de adaptador) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, no de texto) |
| Tipos de cuantizacion | no disponible (formato MLX nativo) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | MLX (adaptador + `adapter_runtime.py`); existe variante GGUF en ClassyImg-GGUF |

## Arquitectura y entrenamiento

El modelo se basa en SigLIP, un codificador visión-lenguaje que aprende representaciones alineadas entre imágenes y texto mediante una función de pérdida sigmoidea sobre pares imagen-texto. Esta alineación permite la clasificación zero-shot: se calcula la similitud entre el embedding de la imagen y los embeddings de las etiquetas candidatas expresadas como texto, y se selecciona la más probable.

La model card indica que este repositorio contiene el adaptador entrenado en formato MLX junto con `adapter_runtime.py`, que lo aplica al modelo base fijado en `adapter.json`. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de ajuste fino supervisado o preferencias. El autor remite a la carpeta `training/` del repositorio de GitHub para los detalles de entrenamiento y ajuste fino, y a `calibration/README.md` para la calibración aplicable.

## Capacidades

- Clasificación de imágenes zero-shot: asigna una imagen a etiquetas arbitrarias definidas por el usuario en tiempo de inferencia, sin reentrenamiento.
- Clasificación de imágenes convencional: la etiqueta `image-classification` sugiere uso también con clases predefinidas.
- Alineación visión-lenguaje: permite construir prompts de texto para definir categorías.
- Ejecución nativa en Apple Silicon mediante MLX.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no aplica (modelo de clasificación, no generativo).
- Capacidades multilingües: no disponibles.
- Capacidades especiales (thinking mode, visión generativa, audio): no disponibles.

## Casos de uso

- Moderación de contenido visual: clasificar imágenes entrantes en categorías como "contenido sensible", "paisaje" o "captura de pantalla" definidas como texto, ajustando las etiquetas sin reentrenar el modelo.
- Organización automática de fototecas en macOS: al ejecutarse sobre MLX en Apple Silicon, permite etiquetar imágenes localmente en un Mac sin enviar datos a la nube, clasificando por escena, objeto o tipo de documento.
- Enrutamiento de documentos escaneados: clasificar imágenes de documentos en tipos (factura, DNI, recibo, formulario) para dirigirlos al pipeline de OCR correspondiente.
- Control de calidad en catálogos de e-commerce: verificar que las imágenes de producto corresponden a la categoría declarada, usando las etiquetas del catálogo como prompts.
- Filtrado previo en datasets de investigación: separar imágenes relevantes de ruido en grandes colecciones antes de un etiquetado manual costoso, aprovechando la flexibilidad de las etiquetas zero-shot.
- Prototipado rápido en aplicaciones de visión: sustituir un clasificador entrenado ad hoc por consultas de texto durante la fase de exploración, gracias a la licencia MIT y a la ejecución local.
- Aplicaciones de accesibilidad: describir el tipo de escena de una imagen capturada por la cámara para asistencia a personas con discapacidad visual, con etiquetas adaptadas al contexto de uso.

## Benchmarks y rendimiento

La model card indica que el único tensor de este repositorio es idéntico, valor por valor, al checkpoint original de ClassyImg en el commit `2fac160`, por lo que los resultados publicados en la ficha de ClassyImg se aplican sin cambios a esta copia MLX. Sin embargo, en la información proporcionada no se incluyen las cifras concretas de esos benchmarks.

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. Al tratarse de un adaptador ligero sobre un modelo SigLIP, el consumo vendrá determinado por el modelo base y no por este repositorio.
- GPU recomendadas: el formato MLX está orientado a Apple Silicon (chips M1, M2, M3, M4 y posteriores); no está pensado para GPU NVIDIA.
- Compatibilidad con GPU de consumo: ejecutable en Macs con Apple Silicon; no aplica a tarjetas gráficas dedicadas convencionales.
- Opciones de despliegue: MLX con `adapter_runtime.py`; no compatible con llama.cpp ni mlx-lm según la model card. Existe una variante GGUF en ClassyImg-GGUF para otros entornos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parámetros | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| ClassyImg-MLX | SigLIP + adaptador | no disponible | no aplica | MIT | MLX |
| ClassyImg (original) | SigLIP + adaptador | no disponible | no aplica | MIT | original |
| ClassyImg-GGUF | SigLIP + adaptador | no disponible | no aplica | MIT | GGUF |

No se dispone de información sobre modelos comparables de terceros en la documentación proporcionada.

## Limitaciones y advertencias

- Información técnica muy escasa: no se publican parámetros, datos de entrenamiento ni cifras de rendimiento en esta ficha.
- Dependencia del modelo base: el adaptador solo funciona aplicado al modelo base fijado en `adapter.json`; no es autónomo.
- Incompatibilidad de herramientas: llama.cpp y mlx-lm no pueden ejecutar esta arquitectura directamente, lo que limita las opciones de despliegue estándar.
- Riesgo de clasificación errónea: como todo clasificador zero-shot, la calidad depende de cómo se formulen las etiquetas de texto y puede degradarse con categorías ambiguas o imágenes fuera de distribución.
- Sesgos: no se documentan sesgos conocidos; al heredar el comportamiento del modelo base SigLIP, es previsible que arrastre sesgos de sus datos de preentrenamiento.
- Idiomas: no se especifican los idiomas soportados en las etiquetas de texto.
- Licencia MIT: permite uso comercial, pero conviene verificar las condiciones del modelo base subyacente antes de desplegarlo en producción.
- Madurez: 12 descargas y 0 likes en el momento de la consulta; proyecto de autor individual sin validación comunitaria amplia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lucasgitguy-co/ClassyImg-MLX
- Modelo original: https://huggingface.co/Lucasgitguy-co/ClassyImg
- Variante GGUF: https://huggingface.co/Lucasgitguy-co/ClassyImg-GGUF
- Repositorio de código y entrenamiento: https://github.com/Gitguy268/classyimg
- Scripts de verificación: https://github.com/Gitguy268/lvw-clone/tree/main/bench-sweep
- Herramientas de calibración: https://github.com/Gitguy268/lvw-calibrate
