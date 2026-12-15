# alphaedge-ai/siglip2-base-patch16-512-pan-32768

## Resumen

`siglip2-base-patch16-512-pan-32768` es una version recortada (trimmed) del codificador vision-lenguaje `google/siglip2-base-patch16-512`, publicada por el usuario `alphaedge-ai`. Mediante reduccion del vocabulario del tokenizador de texto de 256.000 a 32.768 tokens, el modelo pasa de 375.823.874 a 204.381.698 parametros, lo que supone una reduccion del 45,62% en tamano y del 87,20% en vocabulario. El recorte se ha optimizado para el idioma punyabi (codigo `pa`), usando 26.653 textos extraidos del dataset `lbourdois/fineweb-2-trimming`.

El modelo conserva la arquitectura SigLIP 2 de Google, un codificador multimodal de tipo transformer con atencion por parches (patch size 16) y resolucion de entrada de 512x512, disenado para tareas de clasificacion de imagenes zero-shot y similitud texto-imagen. Al mantener las capas del modelo original y solo eliminar filas de la matriz de embeddings de texto no relevantes para punyabi, se reduce la huella de memoria sin reentrenar el codificador visual.

Es relevante porque ejemplifica una tecnica de compresion ligera y reproducible (trimming de vocabulario) aplicada a un modelo multimodal, util para despliegues en entornos con recursos limitados y para idiomas de bajos recursos como el punyabi. La licencia Apache 2.0 permite uso comercial. El repositorio ocupa 0,8 GB en formato safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SigLIP 2 (transformer multimodal vision-lenguaje, patch size 16, resolucion 512) |
| Parametros totales | 204.381.698 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de embeddings, no generativo) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin variantes GGUF publicadas) |
| Idiomas soportados | punyabi (`pa`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura SigLIP 2 de `google/siglip2-base-patch16-512`: dos torres transformer, una visual que procesa la imagen en parches de 16x16 a 512x512 y otra de texto que codifica las etiquetas candidatas, entrenadas con la funcion de perdida sigmoidea de SigLIP 2 en lugar de softmax contrastivo. El modelo original fue entrenado por Google con datos multilingues y mejoras en comprension semantica, localizacion y caracteristicas densas, segun el paper arXiv:2502.14786.

Sobre esa base, `alphaedge-ai` aplica el metodo de trimming descrito en el blog de Hugging Face: se minan 26.653 textos en punyabi del dataset `lbourdois/fineweb-2-trimming`, se identifican los tokens del vocabulario original de 256.000 que aparecen en esos textos y se conservan solo 32.768, eliminando el resto de filas de la matriz de embeddings de texto. No se indica que se haya realizado reentrenamiento adicional, RLHF ni ajuste fino tras el recorte; el modelo resultante es una version cuantizada en el sentido de que el vocabulario ha sido reducido, no en el de precision numerica.

## Capacidades

- Clasificacion de imagenes zero-shot mediante etiquetas candidatas en punyabi.
- Calculo de embeddings de imagen y de texto para similitud texto-imagen.
- Recuperacion de imagenes por descripcion textual (image-text retrieval) en punyabi.
- Extraccion de caracteristicas visuales densas y localizacion (heredadas de SigLIP 2).
- Integracion con `transformers` (pipeline `zero-shot-image-classification`) y con `sentence-transformers`.
- Soporte multilingue limitado: el vocabulario recortado esta optimizado para punyabi, por lo que el rendimiento en otros idiomas puede degradarse.
- No es un modelo generativo: no produce texto libre, no soporta tool calling ni razonamiento multi-paso.

## Casos de uso

- Clasificacion automatica de imagenes en catalogos en punyabi: el modelo permite etiquetar imagenes con categorias escritas en punyabi sin entrenamiento especifico, usando el pipeline `zero-shot-image-classification` con listas de etiquetas candidatas.
- Moderacion de contenido visual con etiquetas en punyabi: se pueden definir categorias de contenido sensible en punyabi y puntuar imagenes entrantes por similitud, aprovechando la reduccion de memoria para desplegar en servidores modestos.
- Busqueda semantica de imagenes por texto en punyabi: generando embeddings de imagen y de consultas textuales con `sentence-transformers`, se construye un indice vectorial que permite recuperar imagenes a partir de descripciones en punyabi.
- Organizacion de archivos fotograficos y bibliotecas digitales: clasificacion por temas o escenas con etiquetas en punyabi para usuarios de habla punyabi, con inferencia en CPU o GPU de gama media gracias al tamano reducido (0,8 GB).
- Filtrado de datasets multimodales: uso como filtro previo para separar imagenes relevantes de un corpus en punyabi antes de procesos de anotacion humana o entrenamiento posterior.
- Sistemas de accesibilidad: generacion de descripciones o etiquetas de imagen en punyabi para aplicaciones de lectura de pantalla, combinando el modelo con un generador de texto que traduzca las etiquetas en frases.
- Prototipado rapido de aplicaciones vision-lenguaje en punyabi: al reducir el modelo a 204 millones de parametros, es viable ejecutarlo en portatiles con GPU consumer para demos y pruebas de concepto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta estadisticas de tamano (vocabulario 256.000 a 32.768 tokens, parametros 375.823.874 a 204.381.698, reduccion del 45,62%) y el numero de textos usados para el minado (26.653). No se incluyen metricas de precision en tareas como ImageNet zero-shot, retrieval o clasificacion en punyabi, ni comparaciones cuantitativas con el modelo original.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,8-1 GB en precision FP32 para los pesos (204 millones de parametros), y alrededor de 0,4-0,5 GB en FP16/BF16. La memoria adicional depende del tamano del lote y de la resolucion de imagen (512x512).
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM es suficiente; modelos como NVIDIA RTX 3060, RTX 4060, T4 o superiores funcionan sin problema. En A100 o H100 el modelo ocupa una fraccion minima de memoria y el cuello de botella sera el preprocesado de imagenes.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna (GTX 1650 en adelante) e incluso en CPU para inferencia por lotes pequenos.
- Opciones de despliegue: `transformers` (pipeline `zero-shot-image-classification`), `sentence-transformers`, y servidores de embeddings compatibles con la API de sentence-transformers. No se han publicado conversiones a GGUF, ONNX ni TensorRT en la informacion disponible.
- Latencia y throughput estimados: no disponibles. Al tratarse de un codificador de 204 millones de parametros, se espera una latencia por imagen del orden de decenas de milisegundos en GPU consumer, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| `alphaedge-ai/siglip2-base-patch16-512-pan-32768` | 204.381.698 | 32.768 | punyabi | Apache 2.0 | Version recortada para punyabi |
| `google/siglip2-base-patch16-512` | 375.823.874 | 256.000 | multilingue | Apache 2.0 | Modelo original completo |
| `google/siglip2-base-patch16-224` | no disponible en la informacion | no disponible | multilingue | Apache 2.0 | Variante de menor resolucion (224) del mismo family |

La comparativa se limita al modelo original y a la variante de 224 pixeles de la misma familia SigLIP 2, ya que la informacion proporcionada no incluye otros modelos comparables. Frente al original, la version recortada reduce parametros un 45,62% y vocabulario un 87,20%, a costa de perder cobertura linguistica fuera del punyabi. No hay datos de rendimiento comparativo publicados.

## Limitaciones y advertencias

- El vocabulario recortado a 32.768 tokens esta optimizado para punyabi; el rendimiento en otros idiomas puede degradarse notablemente, tal como advierte la propia model card.
- No es un modelo generativo: no puede producir texto, razonar ni mantener conversaciones; solo genera embeddings y puntuaciones de similitud.
- Riesgo de alucinacion no aplica en el sentido generativo, pero las puntuaciones de similitud pueden ser poco fiables si las etiquetas candidatas contienen tokens fuera del vocabulario recortado o si la imagen no corresponde a ninguna categoria conocida.
- No se han publicado benchmarks que validen que el rendimiento en punyabi sea equivalente al del modelo original; la model card solo afirma que "deberia" comportarse de forma similar.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar que el modelo base `google/siglip2-base-patch16-512` mantiene la misma licencia y que el dataset de minado `lbourdois/fineweb-2-trimming` no impone restricciones adicionales.
- El modelo tiene muy pocas descargas (29) y ningun like en el momento de la consulta, lo que indica que no ha sido ampliamente validado por la comunidad.
- No se han publicado conversiones a formatos de despliegue ligero (GGUF, ONNX) ni cuantizaciones de precision reducida, lo que limita su uso en entornos sin PyTorch.
- La fecha de creacion (2026-03-05) y actualizacion (2026-12-14) indican un modelo reciente; conviene revisar posibles actualizaciones del repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/siglip2-base-patch16-512-pan-32768
- Modelo base: https://huggingface.co/google/siglip2-base-patch16-512
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper SigLIP 2: https://arxiv.org/abs/2502.14786
