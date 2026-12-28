# fastforks/florence2

## Resumen

Florence-2 (fastforks) es un paquete de inferencia para los modelos Florence-2, una familia de modelos de visión y lenguaje de tipo encoder-decoder con un codificador visual DaViT y un decodificador de lenguaje, pensada para comprensión de imágenes guiada por instrucciones. El desarrollo del modelo original corresponde a Microsoft y a la comunidad de Hugging Face, mientras que el repositorio `fastforks/florence2` es una tarjeta de modelo sin pesos: la herramienta fastforks descarga los pesos de los autores y los verifica contra hashes SHA-256.

El modelo resuelve tareas de visión como generación de descripciones (captioning), OCR, detección de objetos, grounding de frases, descripción de regiones y predicción de polígonos mediante prompts de tarea como `<CAPTION>`, `<OCR>` o `<OPEN_VOCABULARY_DETECTION>`. La arquitectura permite codificar una imagen una vez con `encode_image` y reutilizar esa representación para varias consultas.

Es relevante porque ofrece capacidades de visión-lenguaje muy variadas con un único modelo y licencia MIT, lo que facilita su integración en pipelines de análisis de imágenes. El paquete se clasifica como tier experimental y tiene backends `portable` y `kernels`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador visual DaViT + modelo de lenguaje encoder-decoder |
| Parametros totales | No disponible en la información proporcionada (variantes base y large sin cifras exactas) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | MIT (pesos de los autores; uso comercial permitido según la tarjeta) |
| Formato de pesos | Safetensors (`model.safetensors`), más config/tokenizer JSON |
| Variantes | `florence-2-base`, `florence-2-base-ft`, `florence-2-large`, `florence-2-large-ft` |
| Backends | `portable`, `kernels` |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo combina un codificador visual DaViT con un modelo de lenguaje encoder-decoder. La entrada es una imagen RGB acompañada de un prompt de tarea; la salida incluye `token_ids`, texto plano y una respuesta estructurada en `parsed`. Las coordenadas de detección y grounding se expresan en el tamaño original de la imagen.

No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se empleó RLHF o DPO. Las variantes `-ft` están ajustadas finamente en más tareas (mejor captioning y grounding) que las variantes base, y los modelos `large` son más precisos pero más lentos. El repositorio no contiene pesos: apunta a los repositorios de `florence-community` y valida los archivos descargados mediante SHA-256.

## Capacidades

- Generación de descripciones de imagen (captioning) mediante el prompt `<CAPTION>`.
- Reconocimiento óptico de caracteres (OCR) mediante `<OCR>`.
- Detección de objetos y detección de vocabulario abierto (`<OPEN_VOCABULARY_DETECTION>`).
- Grounding de frases: localización de objetos descritos por texto.
- Descripción de regiones de la imagen.
- Predicción de polígonos.
- Reutilización de la representación de imagen con `encode_image` para múltiples preguntas.
- Funcionamiento guiado por prompts de tarea con salida parseada por tarea.
- Soporte de CUDA sobre PyTorch.

## Casos de uso

- Digitalización de documentos: usar `<OCR>` sobre escaneos e imágenes para extraer texto y luego procesarlo en un pipeline de gestión documental.
- Auditoría de inventario: detección de objetos y grounding de frases para localizar productos concretos en fotografías de estanterías o almacenes.
- Accesibilidad: generación automática de descripciones de imagen para contenidos web y plataformas de imágenes.
- Análisis de imágenes de satélite o aéreas: detección y segmentación por polígonos de elementos relevantes mediante prompts de vocabulario abierto.
- Moderación y catalogación de contenido: descripción de regiones y objetos para etiquetado automático de grandes volúmenes de imágenes.
- Sistemas de búsqueda visual: combinar captions y grounding para enlazar consultas textuales con regiones de imagen.
- Automatización de QA sobre imágenes: codificar una imagen una vez y lanzar varias tareas (caption, OCR, detección) sin recodificar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. Las variantes base y large y sus versiones `-ft` tienen requisitos distintos no cuantificados en la información.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: paquete fastforks con backends `portable` y `kernels`; kernels adicionales en `fastforks/kernel-libs`; soporte CUDA con PyTorch.
- Latencia y throughput: no disponibles. La tarjeta indica que se mide el tiempo de una caption completa con tres beams, incluyendo el codificador de imagen, y que el tiempo depende de la longitud de la respuesta.

## Comparativa con modelos similares

No disponible. No se incluyen en la información proporcionada comparativas con modelos alternativos de la misma categoría.

## Limitaciones y advertencias

- El repositorio es solo una tarjeta de modelo y no aloja pesos; requiere descargar los pesos de los repositorios de `florence-community` y verificar su SHA-256.
- Clasificado como tier experimental.
- Los modelos `large` son más precisos pero más lentos que los `base`; las variantes `-ft` mejoran captioning y grounding respecto a las base.
- No se especifican idiomas soportados, lo que dificulta asumir cobertura multilingüe más allá del inglés.
- No hay datos de benchmarks ni de requisitos de hardware, por lo que la evaluación de rendimiento en producción queda pendiente.
- Riesgo de alucinación y sesgos: no documentado en la información disponible.
- Licencia MIT en la tarjeta; el uso comercial se indica como permitido para las variantes listadas.

## Enlaces

- Repositorio fastforks: https://huggingface.co/fastforks/florence2
- Código fastforks: https://github.com/kleinicke/fastforks
- Kernels: https://huggingface.co/fastforks/kernel-libs
- Código original: https://github.com/huggingface/transformers (commit `c4c4605f9618`)
- Pesos Florence-2-base: https://huggingface.co/florence-community/Florence-2-base
- Pesos Florence-2-base-ft: https://huggingface.co/florence-community/Florence-2-base-ft
- Pesos Florence-2-large: https://huggingface.co/florence-community/Florence-2-large
- Pesos Florence-2-large-ft: https://huggingface.co/florence-community/Florence-2-large-ft
- Card TOML con hashes: https://github.com/kleinicke/fastforks/blob/main/src/fastforks/vision_language/models/florence2/card.toml
