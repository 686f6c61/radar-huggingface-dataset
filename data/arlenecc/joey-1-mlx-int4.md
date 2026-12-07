# arlenecc/joey-1-mlx-int4

## Resumen

Joey-1-mlx-int4 es una cuantizacion de 4 bits en formato MLX de un modelo multimodal de tipo image-text-to-text, publicado por el usuario arlenecc en Hugging Face bajo licencia MIT. El modelo se apoya en la arquitectura Qwen3.5 (etiqueta `qwen3_5` en el repositorio) y cuenta con 2.213.241.664 parametros totales segun los pesos safetensors, lo que lo situa en la franja de los modelos pequenos capaces de ejecutarse en hardware de consumo. El repositorio ocupa 1,9 GB, coherente con una cuantizacion de 4 bits de ese numero de parametros.

La relevancia de esta publicacion es doble: por un lado, permite ejecutar un modelo multimodal (entrada de imagen y texto) en equipos Apple Silicon mediante el framework MLX, sin necesidad de GPU dedicada; por otro lado, su licencia MIT facilita el uso comercial y la modificacion. Se trata, sin embargo, de una publicacion con muy poca traccion (55 descargas y 0 likes en el momento de la consulta), sin model card sustantiva mas alla de los metadatos, y con informacion tecnica muy limitada.

La ficha que sigue recoge unicamente los datos disponibles en la informacion proporcionada. Cualquier especificacion no documentada se marca explicitamente como "no disponible" para no inducir a error en la evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal basada en Qwen3.5 (etiqueta `qwen3_5`); detalles no disponibles |
| Parametros totales | 2.213.241.664 (2,21 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits (int4) en formato MLX; otras cuantizaciones no disponibles |
| Idiomas soportados | en (ingles, segun metadatos); resto no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (cuantizacion MLX) |

## Arquitectura y entrenamiento

La informacion disponible solo permite afirmar que el modelo se basa en la familia Qwen3.5 y que es multimodal (pipeline `image-text-to-text`), con 2,21 mil millones de parametros. No se documentan en el repositorio el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF, DPO o similares. Tampoco se detalla si emplea atencion lineal, decodificacion especulativa u otras innovaciones de eficiencia.

Lo que si es seguro es que se trata de una conversion a MLX con cuantizacion de 4 bits: el autor empaqueta los pesos en safetensors optimizados para el framework MLX de Apple, lo que implica una transformacion respecto al modelo original (probablemente en precision completa o bf16) y una perdida de precision asociada a la cuantizacion. No se especifica el metodo exacto de cuantizacion (por ejemplo, group size o si se aplica a todas las capas), dato que seria necesario para reproducir el proceso.

## Capacidades

- Generacion de texto conversacional en ingles (tag `conversational`).
- Procesamiento conjunto de imagen y texto (image-text-to-text), lo que habilita tareas de descripcion de imagenes y respuesta a preguntas visuales.
- Ejecucion en Apple Silicon mediante MLX, con soporte nativo del formato de pesos safetensors cuantizados.
- Capacidades de tool calling, agentes, razonamiento multi-paso o modo thinking: no disponibles en la informacion proporcionada.
- Capacidades multilingues: solo se declara ingles; el resto no disponible.
- Capacidades de audio o video: no disponibles.

## Casos de uso

- Descripcion automatica de imagenes en local: el modelo puede recibir una imagen y generar una descripcion textual en ingles, ejecutandose en un Mac con chip Apple Silicon gracias a MLX y a sus 2,21 mil millones de parametros cuantizados a 4 bits.
- Respuesta a preguntas sobre documentos escaneados: integrado en un flujo que extraiga texto e imagenes de facturas o formularios, el modelo puede responder preguntas concretas sobre el contenido visual sin enviar datos a la nube.
- Prototipado de asistentes conversacionales multimodales: su licencia MIT y su tamano reducido permiten iterar rapidamente en entornos de desarrollo sobre macOS, validando prompts y flujos antes de migrar a un modelo mayor.
- Clasificacion y etiquetado de imagenes en pipelines de datos: el modelo puede generar etiquetas o descripciones cortas para catalogos de imagenes, aprovechando la inferencia local para evitar costes de API.
- Educacion y demos interactivas: al caber en un portatil Apple, sirve para demostraciones en vivo de modelos multimodales sin dependencia de red ni de GPU dedicada.
- Investigacion sobre cuantizacion: util como caso de estudio para medir la degradacion de calidad de un modelo multimodal Qwen3.5 al pasar a int4 en MLX, comparando salidas con el modelo original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio pesa 1,9 GB, por lo que la inferencia en 4 bits requiere del orden de 2 GB de memoria unificada, mas el overhead del runtime MLX y de las activaciones (no cuantificado en la informacion disponible).
- GPU recomendadas: al ser un formato MLX, el destino natural son los chips Apple Silicon (series M1, M2, M3, M4 y posteriores); no se documenta soporte para GPU NVIDIA o AMD.
- Cabe en GPU de consumo: si, en equipos Apple con memoria unificada de 8 GB o superior; no hay datos para GPUs discretas.
- Opciones de despliegue: MLX (libreria `mlx`); no se documenta soporte para vLLM, llama.cpp, Ollama o TGI, ya que el formato es especifico de MLX.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Formato |
|---|---|---|---|---|---|
| Joey-1-mlx-int4 | 2,21 mil millones | no disponible | imagen-texto | MIT | MLX safetensors int4 |
| Qwen2-VL-2B (referencia de la familia) | ~2 mil millones | no disponible en esta ficha | imagen-texto | Apache 2.0 (segun publicacion original) | safetensors, GGUF |
| SmolVLM-2B (referencia) | ~2 mil millones | no disponible en esta ficha | imagen-texto | Apache 2.0 (segun publicacion original) | safetensors |

La comparativa es orientativa: no se dispone de datos de benchmarks ni de contexto para Joey-1, y las cifras de los modelos alternativos corresponden a sus publicaciones originales, no verificadas en esta busqueda. La diferencia principal de Joey-1-mlx-int4 es su empaquetado especifico para MLX y su licencia MIT.

## Limitaciones y advertencias

- Model card practicamente vacia: no hay informacion sobre datos de entrenamiento, sesgos, contexto maximo ni evaluaciones, lo que impide una evaluacion rigurosa.
- Cuantizacion int4: cabe esperar degradacion de calidad respecto al modelo original, especialmente en tareas de razonamiento y en la fidelidad de las descripciones de imagenes; no se han publicado mediciones.
- Idioma: solo se declara ingles; el rendimiento en castellano es desconocido y probablemente limitado.
- Riesgo de alucinacion: inherente a los modelos generativos de este tamano, agravado por la falta de evaluaciones publicadas.
- Licencia MIT: permite uso comercial y modificacion, pero no exime de cumplir las obligaciones de la licencia del modelo base Qwen3.5 si esta impone condiciones adicionales; conviene verificar la procedencia exacta de los pesos originales.
- Soporte limitado a MLX: no es desplegable directamente en stacks habituales de servidor (vLLM, TGI) sin conversion previa.
- Madurez: 55 descargas y 0 likes indican un modelo sin validacion comunitaria; no se recomienda para produccion sin evaluacion propia.

## Enlaces

- Hugging Face: https://huggingface.co/arlenecc/joey-1-mlx-int4
- No se han encontrado en la busqueda web papers, blogs, repositorios ni demos adicionales asociados a este modelo.
