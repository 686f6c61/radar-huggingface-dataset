# alphaedge-ai/siglip2-base-patch16-512-pol-16384

## Resumen

`siglip2-base-patch16-512-pol-16384` es una version recortada (trimmed) del codificador vision-lenguaje `google/siglip2-base-patch16-512` de Google, publicada por `alphaedge-ai` y optimizada para el idioma polaco mediante reduccion del vocabulario. El modelo conserva la arquitectura SigLIP 2 original (pares de codificadores de imagen y texto con atencion sigmoidea) pero reduce el vocabulario de 256.000 a 16.384 tokens, lo que se traduce en una disminucion del 93,60% en el tamano del vocabulario y del 48,97% en el numero total de parametros: pasa de 375.823.874 a 191.798.786.

El modelo esta pensado para tareas de clasificacion de imagenes zero-shot y calculo de similitud texto-imagen en polaco, con una huella de memoria sensiblemente menor que el original. Al eliminar los tokens poco frecuentes en polaco, el modelo pierde cobertura multilingue: la model card advierte explicitamente de que puede no funcionar bien en otros idiomas. Se distribuye bajo licencia Apache 2.0 y es compatible con las librerias `transformers` y `sentence-transformers`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SigLIP 2 (codificador dual vision-lenguaje con atencion sigmoidea) |
| Parametros totales | 191.798.786 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | polaco (pl) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura SigLIP 2 del modelo base `google/siglip2-base-patch16-512`, un codificador vision-lenguaje de tipo dual-encoder con atencion sigmoidea en lugar de softmax, disenado para alinear representaciones de imagen y texto. El parche de vision es de 16x16 y la resolucion de entrada es de 512 pixeles. La modificacion introducida por `alphaedge-ai` consiste en aplicar la tecnica de trimming descrita en el blog de Hugging Face: se reduce el vocabulario del tokenizador de 256.000 a 16.384 tokens, eliminando los tokens poco utilizados en polaco, y se recortan las filas correspondientes de la matriz de embeddings del codificador de texto.

El proceso de seleccion de tokens se realizo mediante mineria sobre 200.000 textos del dataset `lbourdois/fineweb-2-trimming`. No se especifica en la informacion disponible si hubo reentrenamiento adicional tras el recorte, ni datos sobre el numero de tokens de entrenamiento original del modelo base, ni si se aplicaron tecnicas de RLHF o DPO (en un codificador dual-encoder estas tecnicas no son habituales). La model card indica que el modelo recortado deberia rendir de forma similar al original en polaco, pero advierte de que puede degradarse en otros idiomas.

## Capacidades

- Clasificacion de imagenes zero-shot: permite asignar etiquetas candidatas en polaco a una imagen y obtener puntuaciones de pertenencia.
- Similitud texto-imagen: genera embeddings de imagen y de texto comparables para calcular similitudes coseno mediante `sentence-transformers`.
- Recuperacion multimodal: busqueda de imagenes por descripcion textual en polaco y viceversa.
- Codificacion de imagenes a resolucion 512x512 con parches de 16x16.
- Soporte de inferencia via pipeline `zero-shot-image-classification` de `transformers`.
- No dispone de generacion de texto, tool calling, razonamiento multi-paso ni modo thinking: es un codificador, no un modelo generativo.
- Cobertura linguistica limitada al polaco tras el recorte de vocabulario.

## Casos de uso

- Clasificacion automatica de imagenes en catalogos en polaco: el modelo permite etiquetar productos, fotos o documentos escaneados con etiquetas candidatas definidas en polaco, sin necesidad de entrenar un clasificador especifico, gracias a su pipeline zero-shot.
- Moderacion de contenido visual en plataformas polacas: se pueden definir categorias candidatas (por ejemplo, contenido sensible) y puntuar imagenes entrantes mediante similitud texto-imagen, con una huella de memoria reducida que abarata el despliegue.
- Busqueda semantica de imagenes por texto en polaco: generando embeddings con `sentence-transformers`, se indexan imagenes y se recuperan mediante consultas textuales, aprovechando la alineacion multimodal del codificador.
- Organizacion automatica de archivos fotograficos: agrupacion y etiquetado de imagenes por similitud con descripciones en polaco, util en herramientas de gestion documental o fototecas.
- Sistemas de recomendacion visual: calculo de similitud entre imagenes de productos y descripciones textuales para sugerir articulos relacionados en comercio electronico polaco.
- Filtrado previo en pipelines de vision: el modelo puede actuar como primera etapa de criba (por ejemplo, detectar si una imagen contiene un objeto o escena concreta) antes de pasar a modelos mas costosos, aprovechando su menor tamano (191,8 M de parametros frente a 375,8 M del original).
- Evaluacion de accesibilidad: generacion de etiquetas alternativas en polaco para imagenes en sitios web, mediante clasificacion zero-shot con un conjunto predefinido de categorias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 191,8 M de parametros en safetensors, la inferencia en precision completa (fp32) requiere aproximadamente 0,8 GB de VRAM; en fp16/bf16, alrededor de 0,4 GB, mas el overhead de activaciones y el codificador de vision a 512x512.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el modelo cabe holgadamente en RTX 3060, RTX 4070, RTX 4090, asi como en A100 o H100 para despliegues por lotes.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 2 GB de VRAM.
- Opciones de despliegue: `transformers` (pipeline `zero-shot-image-classification`), `sentence-transformers`, y exportacion a ONNX si se requiere; no se mencionan integraciones especificas con vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| `alphaedge-ai/siglip2-base-patch16-512-pol-16384` | 191.798.786 | 16.384 | pl | Apache 2.0 | Version recortada para polaco |
| `google/siglip2-base-patch16-512` | 375.823.874 | 256.000 | Multilingue | Apache 2.0 (segun modelo base) | Modelo original de Google |
| Otros recortes de SigLIP 2 (no disponibles en la informacion) | no disponible | no disponible | no disponible | no disponible | No se dispone de datos |

La comparativa se limita al modelo base original, del que este es una version cuantizada por recorte de vocabulario: reduce el numero de parametros un 48,97% y el vocabulario un 93,60%, a cambio de perder cobertura multilingue y centrarse en polaco. No se dispone de informacion sobre otros modelos comparables de la misma categoria en la busqueda realizada.

## Limitaciones y advertencias

- El recorte de vocabulario elimina tokens no frecuentes en polaco, por lo que el rendimiento en otros idiomas puede degradarse significativamente; la model card lo advierte de forma explicita.
- Al ser un codificador dual-encoder, no genera texto ni mantiene conversaciones; no es apto para tareas generativas.
- Riesgo de alucinacion en el sentido de falsos positivos en clasificacion zero-shot: las etiquetas candidatas siempre reciben una puntuacion, aunque la imagen no corresponda a ninguna.
- No se han publicado benchmarks que cuantifiquen la perdida de rendimiento frente al modelo original; la afirmacion de que "deberia rendir de forma similar" no esta respaldada por datos en la informacion disponible.
- Licencia Apache 2.0: permite uso comercial con atribucion, pero conviene revisar las condiciones del modelo base y del dataset de mineria (`lbourdois/fineweb-2-trimming`).
- La longitud de contexto y los tipos de cuantizacion no estan documentados en la informacion disponible.
- El modelo tiene 27 descargas y 0 likes en el Hub, lo que sugiere una validacion comunitaria muy limitada; conviene evaluarlo en el caso de uso concreto antes de llevarlo a produccion.

## Enlaces

- Hugging Face: https://huggingface.co/alphaedge-ai/siglip2-base-patch16-512-pol-16384
- Modelo base: https://huggingface.co/google/siglip2-base-patch16-512
- Dataset de mineria: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper SigLIP 2: https://arxiv.org/abs/2502.14786
