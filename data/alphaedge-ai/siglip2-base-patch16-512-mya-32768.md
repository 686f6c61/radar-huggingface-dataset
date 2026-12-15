# alphaedge-ai/siglip2-base-patch16-512-mya-32768

## Resumen

`siglip2-base-patch16-512-mya-32768` es una version recortada (trimmed) del codificador vision-lenguaje `google/siglip2-base-patch16-512` de Google, publicada por `alphaedge-ai`. El modelo reduce el vocabulario original de 256.000 tokens a 32.768, lo que disminuye el numero de parametros de 375.823.874 a 204.381.698 (un 45,62% menos) y el tamano del repositorio a 0,8 GB. La reduccion se ha optimizado para el idioma birmano (codigo `my`), usando 200.000 textos del dataset `lbourdois/fineweb-2-trimming` para identificar los tokens relevantes.

El modelo mantiene la tarea de clasificacion de imagenes zero-shot y la generacion de embeddings texto-imagen, por lo que sirve como pieza de recuperacion multimodal o etiquetado automatico en aplicaciones birmanas. Su relevancia practica es la eficiencia: al eliminar el 87,20% del vocabulario, el coste de memoria y computo baja de forma notable sin cambiar la arquitectura SigLIP 2.

La ficha se basa en los metadatos del Hub y en la model card proporcionada; no se han publicado resultados de benchmarks propios del modelo recortado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SigLIP 2 (vision-language encoder, ViT con patch size 16 y resolucion 512) |
| Parametros totales | 204.381.698 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de embeddings, no generativo) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el autor no detalla cuantizaciones GGUF/AWQ) |
| Idiomas soportados | birmano (`my`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura SigLIP 2 del modelo base `google/siglip2-base-patch16-512`: un codificador de vision con parches de 16x16 a resolucion 512 y un codificador de texto acoplado mediante una funcion de perdida sigmoidea, disenado para alinear representaciones imagen-texto. No es un modelo generativo ni un LLM, sino un codificador que produce embeddings y puntuaciones de similitud.

El ajuste aplicado es un recorte de vocabulario (trimming): se seleccionaron 32.768 tokens a partir de 200.000 textos en birmano del dataset `lbourdois/fineweb-2-trimming`, eliminando el resto de los 256.000 tokens originales. Segun la model card, el modelo recortado deberia comportarse de forma similar al original en birmano, pero puede degradarse en otros idiomas. No se indica si hubo reentrenamiento adicional, fine-tuning o solo recorte de la matriz de embeddings; la model card lo describe como una version "quantized" del modelo base en los metadatos del Hub.

## Capacidades

- Clasificacion de imagenes zero-shot con etiquetas candidatas en birmano.
- Generacion de embeddings de imagen y de texto para similitud texto-imagen.
- Recuperacion multimodal (image-text retrieval) y busqueda semantica entre imagenes y descripciones.
- Integracion con `sentence-transformers` (`encode` y `similarity`) y con el pipeline `zero-shot-image-classification` de `transformers`.
- Capacidad multilingue limitada: el vocabulario recortado esta optimizado para birmano; el rendimiento en otros idiomas no esta garantizado.
- No soporta generacion de texto, tool calling, agentes, razonamiento multi-paso ni modo thinking.

## Casos de uso

- Etiquetado automatico de imagenes en birmano: usar el pipeline `zero-shot-image-classification` con etiquetas candidatas en birmano para clasificar fotos de producto, documentos escaneados o imagenes de redes sociales sin entrenamiento adicional.
- Busqueda semantica imagen-texto en birmano: generar embeddings con `sentence-transformers` y construir un indice vectorial para recuperar imagenes a partir de consultas escritas en birmano.
- Moderacion de contenido visual: comparar embeddings de imagenes subidas por usuarios contra un conjunto de descripciones de categorias prohibidas en birmano, aprovechando el menor coste de memoria del vocabulario recortado.
- Organizacion de archivos fotograficos: clasificar lotes de imagenes por categorias definidas por el usuario en birmano y agruparlas por similitud.
- Accesibilidad y descripcion asistida: emparejar imagenes con descripciones breves en birmano para sistemas de lectura asistida o catalogos.
- Despliegue en entornos con recursos limitados: al ocupar 0,8 GB en safetensors y 204M de parametros, es viable en GPUs de consumo o incluso CPU para inferencia por lotes, algo mas costoso con el modelo original de 375M.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,8-1,0 GB para los pesos, mas activaciones segun el tamano de lote y la resolucion de imagen (512x512).
- VRAM estimada en fp16/bf16: aproximadamente 0,4-0,6 GB para los pesos.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para inferencia por lotes pequenos; A100, H100 o RTX 4090 no son necesarias pero aceleran el procesamiento por lotes.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060, RTX 4060 o superiores; tambien es viable en CPU para cargas moderadas.
- Opciones de despliegue: `transformers` (pipeline `zero-shot-image-classification`), `sentence-transformers`, y servidores de embeddings compatibles con sentence-transformers; no se documentan despliegues con vLLM, llama.cpp, Ollama o TGI porque no es un modelo generativo.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Idiomas | Licencia | Tarea |
|---|---|---|---|---|---|
| `alphaedge-ai/siglip2-base-patch16-512-mya-32768` | 204.381.698 | 32.768 | birmano (`my`) | Apache 2.0 | zero-shot image classification / embeddings |
| `google/siglip2-base-patch16-512` | 375.823.874 | 256.000 | multilingue | Apache 2.0 | zero-shot image classification / embeddings |
| Otros modelos SigLIP 2 recortados | no disponible | no disponible | segun recorte | Apache 2.0 | zero-shot image classification / embeddings |

El modelo recortado reduce un 45,62% los parametros y un 87,20% el vocabulario respecto al original, a cambio de perder cobertura multilingue fuera del birmano.

## Limitaciones y advertencias

- El vocabulario recortado elimina tokens no frecuentes en birmano; el rendimiento en otros idiomas puede degradarse de forma significativa.
- No se han publicado benchmarks que confirmen que el rendimiento en birmano sea equivalente al del modelo original; la model card solo afirma que "deberia" comportarse de forma similar.
- Es un modelo de embeddings y clasificacion, no un generador: no produce texto ni responde preguntas.
- Riesgo de sesgo heredado del modelo base SigLIP 2 y de los datos de entrenamiento originales, no evaluado en esta version recortada.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base y del dataset de mineria (`lbourdois/fineweb-2-trimming`).
- El modelo tiene muy pocas descargas (28) y ningun "like" en el Hub, por lo que no hay validacion comunitaria extensa.
- La model card no detalla si hubo reentrenamiento tras el recorte; en la practica conviene validar el rendimiento en el dominio concreto antes de usarlo en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/siglip2-base-patch16-512-mya-32768
- Modelo base: https://huggingface.co/google/siglip2-base-patch16-512
- Dataset de mineria: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper SigLIP 2: https://arxiv.org/abs/2502.14786
