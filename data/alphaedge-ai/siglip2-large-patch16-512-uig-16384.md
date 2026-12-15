# alphaedge-ai/siglip2-large-patch16-512-uig-16384

## Resumen

`siglip2-large-patch16-512-uig-16384` es una version recortada (trimmed) del encoder vision-lenguaje `google/siglip2-large-patch16-512`, publicada por el usuario `alphaedge-ai`. Mediante reduccion del vocabulario de 256.000 a 16.384 tokens, el modelo pasa de 882.313.218 a 636.946.434 parametros (un 27,81% menos) y reduce su huella en disco a aproximadamente 2,5 GB, manteniendo el pipeline de clasificacion de imagenes zero-shot y la libreria `sentence-transformers`.

El recorte se ha optimizado para el idioma uigur (`ug`), usando 24.729 textos del dataset `lbourdois/fineweb-2-trimming` para identificar los tokens relevantes. La arquitectura subyacente es SigLIP 2, un encoder vision-lenguaje de tipo transformer con atencion sigmoidea y parches de 16x16 a resolucion 512, disenado para similitud imagen-texto y clasificacion zero-shot.

Es relevante porque demuestra una tecnica practica de compresion de vocabulario para lenguas de bajos recursos: se elimina el 93,60% del vocabulario con una perdida de rendimiento esperada baja en el idioma objetivo, a cambio de un modelo mucho mas ligero y desplegable en hardware modesto. La contrapartida es que el rendimiento en otros idiomas se degrada notablemente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SigLIP 2 (encoder vision-lenguaje transformer con atencion sigmoidea, patch 16x16, resolucion 512) |
| Parametros totales | 636.946.434 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de embeddings imagen-texto, no generativo) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion no documentada en la model card) |
| Idiomas soportados | uigur (`ug`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Vocabulario | 16.384 tokens (original: 256.000; reduccion del 93,60%) |
| Tamano del repositorio | 2,5 GB |
| Libreria | sentence-transformers |
| Pipeline | zero-shot-image-classification |
| Modelo base | google/siglip2-large-patch16-512 |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura SigLIP 2 de Google, presentada en el paper arXiv:2502.14786 ("SigLIP 2: Multilingual Vision-Language Encoders with Improved Semantic Understanding, Localization, and Dense Features"). Se trata de un encoder de doble torre (imagen y texto) entrenado con una funcion de perdida sigmoidea en lugar de softmax contrastivo, lo que permite escalar el entrenamiento y mejorar la representacion semantica multilingue. El modelo original tiene 882.313.218 parametros y un vocabulario de 256.000 tokens.

La variante aqui descrita no ha sido reentrenada desde cero: es un proceso de *trimming* de vocabulario documentado en el blog de Hugging Face "Introduction to Trimming" (lbourdois et al., 2026). Se minaron 24.729 textos del dataset `lbourdois/fineweb-2-trimming` en uigur para determinar que tokens del vocabulario original son relevantes para esa lengua, y se recorto el vocabulario a 16.384 tokens. Esto elimina el 93,60% de las entradas y reduce el numero de parametros en un 27,81%. La model card no documenta datos de RLHF, DPO ni un nuevo regimen de entrenamiento; el ajuste se limita a la poda del vocabulario y a la reindexacion de las matrices de embedding correspondientes.

## Capacidades

- Clasificacion de imagenes zero-shot mediante etiquetas candidatas en uigur.
- Similitud imagen-texto y generacion de embeddings multimodales (imagen y texto) con `sentence-transformers`.
- Recuperacion y ranking imagen-texto en el idioma objetivo (uigur).
- Representaciones densas de imagen y texto para tareas de vision-lenguaje.
- Soporte de `pipeline` de Transformers para `zero-shot-image-classification`.
- No es un modelo generativo: no produce texto libre, codigo ni razonamiento multi-paso.
- No dispone de tool calling, soporte de agentes ni modo de razonamiento explicito.
- Capacidad multilingue limitada: el recorte de vocabulario degrada el rendimiento fuera del uigur.

## Casos de uso

- Clasificacion automatica de imagenes en uigur: etiquetar fotos de productos, documentos o escenas con categorias descritas en uigur usando el pipeline zero-shot, sin necesidad de entrenar un clasificador especifico.
- Busqueda multimodal en uigur: indexar un corpus de imagenes con embeddings y recuperar las mas similares a una consulta textual en uigur, aprovechando el modelo reducido para despliegues con recursos limitados.
- Moderacion de contenido visual: filtrar imagenes contra una lista de etiquetas candidatas en uigur (por ejemplo, contenido sensible) en pipelines de bajo coste.
- Organizacion de archivos y bibliotecas digitales: agrupar automaticamente imagenes por tematica descrita en uigur en archivos personales o institucionales.
- Accesibilidad y catalogacion: generar metadatos descriptivos en uigur para imagenes en repositorios culturales o educativos, emparejando cada imagen con la etiqueta mas probable.
- Prototipado rapido en entornos con poca VRAM: al ocupar 2,5 GB en disco y ~637M de parametros, permite experimentar con modelos vision-lenguaje en GPU consumer sin infraestructura dedicada.
- Filtrado de datasets: usar la similitud imagen-texto para depurar pares imagen-descripcion en uigur dentro de pipelines de curacion de datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card solo reporta metricas de compresion (reduccion de vocabulario del 93,60% y de parametros del 27,81%) y afirma que el modelo "deberia rendir de forma similar al original" en el idioma objetivo, sin cifras concretas de exactitud, recall o mAP.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,5-3 GB en FP32 para los pesos (636,9M de parametros); en FP16/BF16 alrededor de 1,3 GB; en cuantizacion de 8 bits, por debajo de 1 GB.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente; tambien funciona en CPU para inferencia por lotes pequenos.
- Cabe en GPU consumer: si, con margen amplio, incluso en GPUs de 4 GB de VRAM.
- Opciones de despliegue: `transformers` (pipeline `zero-shot-image-classification`), `sentence-transformers`, y exportacion a ONNX o TorchScript si se requiere optimizacion; no se documentan recetas especificas para vLLM, llama.cpp, Ollama o TGI (no aplican a un encoder de este tipo).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Idiomas | Licencia | Contexto / tarea |
|---|---|---|---|---|---|
| alphaedge-ai/siglip2-large-patch16-512-uig-16384 | 636.946.434 | 16.384 | uigur | Apache 2.0 | Clasificacion zero-shot imagen-texto |
| google/siglip2-large-patch16-512 | 882.313.218 | 256.000 | multilingue | Apache 2.0 | Clasificacion zero-shot imagen-texto |
| google/siglip2-base-patch16-512 | no disponible en la informacion | no disponible | multilingue | Apache 2.0 | Clasificacion zero-shot imagen-texto |

La ventaja del modelo recortado es su menor huella (27,81% menos parametros, 2,5 GB en disco) y su especializacion en uigur; la desventaja es la perdida de cobertura multilingue frente al modelo original de Google. No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- El recorte de vocabulario elimina tokens no usados en uigur; el rendimiento en otros idiomas puede degradarse de forma significativa, segun advierte la propia model card.
- No es un modelo generativo: no sirve para tareas de generacion de texto, codigo o razonamiento.
- Riesgo de alucinacion en el sentido de etiquetas mal asignadas en clasificacion zero-shot, especialmente con etiquetas ambiguas o poco representadas en el corpus de minado.
- El minado de tokens se baso en 24.729 textos de `fineweb-2-trimming`; la cobertura del uigur puede ser limitada y sesgada hacia el dominio de ese dataset.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base `google/siglip2-large-patch16-512` y del dataset de minado.
- Sin benchmarks publicados: no hay evidencia cuantitativa de que el rendimiento en uigur iguale al del modelo original.
- Modelo con muy baja adopcion (23 descargas, 0 likes en el momento de la consulta): no hay validacion comunitaria ni soporte documentado.
- No se documentan tipos de cuantizacion ni recetas de despliegue optimizadas.

## Enlaces

- Hugging Face: https://huggingface.co/alphaedge-ai/siglip2-large-patch16-512-uig-16384
- Modelo base: https://huggingface.co/google/siglip2-large-patch16-512
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog de trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper SigLIP 2: https://arxiv.org/abs/2502.14786
