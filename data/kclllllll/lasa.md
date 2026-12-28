# kclllllll/LaSA

## Resumen

LaSA (LLM-Anchored Semantic Alignment for Versatile Video-Text Retrieval) es un modelo de recuperacion video-texto que combina una torre de texto basada en Qwen3-Embedding con una torre de video basada en ViCLIP ViT-L/14. Lo publica el usuario kclllllll en Hugging Face y el codigo de entrenamiento y evaluacion esta disponible en el repositorio github.com/Lasa-project/LaSA.

El modelo resuelve la tarea de recuperacion cruzada entre video y texto: dada una consulta textual devolver el video mas relevante, o dada una descripcion de video recuperar textos asociados. Se entrena con objetivos contrastivos consulta-video y caption-video, ademas de un objetivo de consistencia KL destilado de un profesor ViCLIP congelado. La relevancia de este tipo de modelos radica en que permite anclar el espacio semantico del video al de un LLM de texto moderno, lo que mejora la alineacion semantica frente a enfoques puramente visuales.

El checkpoint principal pesa aproximadamente 3,4 GiB en fp32 (el repositorio completo ocupa 3,6 GB) y se distribuye en formato PyTorch (.pth). La model card no proporciona detalles sobre el numero de parametros totales del sistema ni sobre la longitud de contexto o el conjunto de idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Doble torre contrastiva: torre de texto Qwen3-Embedding y torre de video ViCLIP ViT-L/14 |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | research-use-only (license: other) |
| Formato de pesos | PyTorch (.pth), fp32, checkpoint principal en `weights/LaSA.pth` (~3,4 GiB) |

## Arquitectura y entrenamiento

LaSA adoptas una arquitectura de doble torre: una torre de texto que reutiliza Qwen3-Embedding (el modelo base de la torre de texto segun la licencia) y una torre de video que reutiliza ViCLIP ViT-L/14. El entrenamiento combina tres objetivos: un objetivo contrastivo consulta-video, un objetivo contrastivo caption-video y un objetivo de consistencia KL destilado desde un profesor ViCLIP congelado.

No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron etapas de RLHF o DPO. Tampoco se detallan innovaciones adicionales como decodificacion especulativa o mecanismos de atencion lineal. El repositorio 3,6 GB y el checkpoint ~3,4 GiB en fp32 indican parametros en el rango de cientos de millones a pocos miles de millones, pero el dato exacto no esta publicado.

## Capacidades

- Recuperacion video-a-texto y texto-a-video mediante alineamiento contrastivo.
- Calculo de similitud semantica entre embeddings de video y de texto.
- Destilacion de conocimiento desde ViCLIP para alinear el espacio de video con el de texto.
- Uso de consultas textuales y captions como entradas contrastivas.
- No se ha documentado soporte de tool calling, function calling ni razonamiento multi-paso.
- No se ha documentado soporte multilingue explicito.
- No se ha documentado capacidad de generacion de texto ni de vision generativa.

## Casos de uso

- Motores de busqueda de video: indexar un catalogo de videos con la torre ViCLIP y recuperar los videos mas relevantes para consultas escritas en lenguaje natural, gracias al anclaje al espacio de Qwen3-Embedding.
- Deteccion de reutilizacion de clips en archivos audiovisuales: generar embeddings de video con la torre ViCLIP y compararlos contra captions o consultas para localizar coincidencias.
- Organizacion automatica de archivos multimedia: asignar descripciones textuales a videos y usar el modelo para filtrar o agrupar esos videos por tematica.
- Generacion de descripciones de videos a partir de un vocabulario existente: usar la recuperacion texto-a-video para seleccionar la descripcion mas adecuada entre un conjunto de captions predefinidas.
- Anotacion asistida de datasets de video: recuperar captions candidatos para nuevos videos antes de revision manual.
- Punto de partida para investigacion en alineamiento video-texto: reutilizar el checkpoint para experimentos de destilacion contrastiva con otros LLM de texto.
- Clasificacion zero-shot de escenas mediante prompts textuales: dado un conjunto de etiquetas escritas, recuperar el video con mayor similitud semantica para cada etiqueta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio proporciona un script de evaluacion (`scripts/eval_msrvtt.sh` sobre el conjunto MSR-VTT), pero no se incluyen cifras concretas en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 4-6 GB solo para el checkpoint, mas memoria adicional para activaciones durante el procesamiento de video; no disponible como dato oficial.
- GPU recomendadas para inferencia: cualquier GPU con al menos 8-12 GB de VRAM (RTX 3060 12 GB, RTX 4080, RTX 4090, A100). El tamaño exacto no esta publicado.
- El modelo cabe en GPUs de consumo (RTX 30/40 series) si se dispone de al menos ~12 GB de VRAM o si se aplica cuantizacion, aunque la model card no especifica opciones de cuantizacion.
- Opciones de despliegue: PyTorch directo segun el repositorio; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Torres | Contexto del texto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LaSA (kclllllll/LaSA) | Recuperacion video-texto | Qwen3-Embedding + ViCLIP ViT-L/14 | No disponible | research-use-only | Hugging Face |
| ViCLIP ViT-L/14 | Recuperacion video-texto | Visual-language teacher | No disponible | Segun modelo base ViCLIP | Modelo base usado por LaSA |
| Qwen3-Embedding | Embeddings de texto | Torre de texto | No disponible | Segun modelo base Qwen3-Embedding | Modelo base usado por LaSA |

No se dispone de datos de rendimiento comparado entre LaSA y modelos similares en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia research-use-only: restringe el uso comercial. Ademas, el uso queda sujeto a los terminos de Qwen3-Embedding-0.6B, ViCLIP y los datasets de origen.
- No se documentan sesgos conocidos ni evaluaciones de sesgo.
- Riesgo de alucinacion no evaluado en la model card; el modelo no genera texto, pero puede devolver resultados erróneos en recuperacion.
- El contexto, los idiomas soportados y la cuantizacion no estan documentados, por lo que hay incertidumbre sobre su comportamiento en consultas largas o multilingues.
- Es un modelo de investigacion, con 0 descargas y 0 likes en el repositorio; no hay evidencia publica de uso en produccion.
- El checkpoint esta en fp32 (~3,4 GiB); no se incluye version cuantizada, lo que limita el despliegue en entornos con poca memoria.
- Se debe consultar el repositorio GitHub para confirmar la configuración de entrenamiento y evaluacion antes de reutilizarlo en nuevos datasets.

## Enlaces

- Hugging Face: https://huggingface.co/kclllllll/LaSA
- Repositorio de codigo: https://github.com/Lasa-project/LaSA
- Anotaciones auto-construidas: https://huggingface.co/datasets/LaSA-project/LaSA-annotations
