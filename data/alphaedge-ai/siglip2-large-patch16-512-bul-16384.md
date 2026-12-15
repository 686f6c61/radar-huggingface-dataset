# alphaedge-ai/siglip2-large-patch16-512-bul-16384

## Resumen

`siglip2-large-patch16-512-bul-16384` es una version recortada (trimmed) del codificador vision-lenguaje `google/siglip2-large-patch16-512`, adaptada especificamente al bulgaro mediante reduccion del vocabulario. Lo publica el usuario `alphaedge-ai` y se apoya en la tecnica de trimming descrita por Hugging Face, que elimina los tokens del vocabulario poco relevantes para un idioma concreto para reducir el tamano del modelo sin reentrenar los pesos.

El resultado es un modelo un 27,81% mas pequeno que el original (636.946.434 parametros frente a 882.313.218) con un vocabulario de 16.384 tokens frente a los 256.000 del SigLIP 2 original, lo que supone una reduccion del 93,60% en el vocabulario. El modelo conserva la arquitectura SigLIP 2 y la tarea de zero-shot image classification, y se distribuye en formato safetensors bajo licencia Apache 2.0, con un tamano de repositorio de 2,5 GB.

Su relevancia practica esta en el despliegue en entornos con recursos limitados y en aplicaciones en bulgaro: al recortar el vocabulario se reduce la huella de memoria del modelo, manteniendo (segun el autor) un rendimiento similar al original en el idioma objetivo. Es un modelo con muy poca traccion en el Hub (23 descargas, 0 likes), por lo que debe tratarse como una variante experimental derivada de un modelo base consolidado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SigLIP 2 (codificador vision-lenguaje, transformer con atencion sigmoide) |
| Parametros totales | 636.946.434 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; el autor no publica variantes GGUF ni cuantizadas) |
| Idiomas soportados | Bulgaro (bg) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura SigLIP 2 de `google/siglip2-large-patch16-512`, un codificador de vision y lenguaje con atencion sigmoide (sigmoide loss en lugar de softmax contrastivo) que aprende representaciones conjuntas de imagen y texto. La variante "patch16-512" indica parches de 16x16 pixeles y resolucion de entrada de 512x512. SigLIP 2 anade mejoras de comprension semantica, localizacion y caracteristicas densas respecto al SigLIP original, segun el paper arXiv:2502.14786.

El proceso de trimming no reentrena los pesos: se seleccionan los 16.384 tokens del vocabulario mas relevantes para el bulgaro a partir de un corpus de mineria de 200.000 textos del dataset `lbourdois/fineweb-2-trimming`, y se recortan las filas correspondientes de la matriz de embeddings de texto. El autor indica que el modelo deberia comportarse de forma similar al original en bulgaro, pero advierte que puede degradarse en otros idiomas porque los tokens no usados en el idioma seleccionado se han eliminado. No se documentan detalles de datos de entrenamiento del modelo base, ni de RLHF o DPO, en la informacion disponible.

## Capacidades

- Clasificacion de imagenes zero-shot: el modelo asigna una imagen a etiquetas candidatas en texto sin entrenamiento especifico por tarea.
- Similitud texto-imagen: genera embeddings de imagen y de texto comparables mediante `sentence-transformers` (`encode` y `similarity`).
- Recuperacion multimodal: busqueda de imagenes por descripcion textual y viceversa, dentro del dominio del bulgaro.
- Comprension semantica y localizacion: capacidades heredadas de SigLIP 2 (caracteristicas densas, localizacion), segun el paper del modelo base.
- Multilingue: limitado al bulgaro; el autor advierte explicitamente de que no rinde bien en otros idiomas.
- Tool calling / function calling: no disponible.
- Agentes y razonamiento multi-paso: no disponible (es un codificador, no un modelo generativo).
- Modo thinking, vision generativa, audio: no disponible.

## Casos de uso

- Clasificacion automatica de imagenes en bulgaro: usar el pipeline `zero-shot-image-classification` con etiquetas candidatas en bulgaro para categorizar imagenes (productos, documentos, fotos de archivo) sin entrenar un clasificador especifico.
- Moderacion de contenido visual: definir etiquetas candidatas en bulgaro (por ejemplo, categorias de contenido inapropiado) y puntuar imagenes en tiempo casi real, aprovechando la reduccion de memoria del modelo recortado.
- Busqueda semantica de imagenes por texto en bulgaro: indexar embeddings de imagen con `sentence-transformers` y recuperar imagenes a partir de consultas textuales en bulgaro.
- Etiquetado de activos en comercio electronico: clasificar fotos de producto con etiquetas en bulgaro generadas dinamicamente por categoria, sin reentrenamiento.
- Organizacion de archivos fotograficos o documentales: asignar categorias a grandes volumenes de imagenes en entornos con GPU modesta, donde el recorte del 27,81% de parametros reduce el coste de despliegue.
- Sistemas de accesibilidad o descripcion asistida: emparejar imagenes con descripciones textuales en bulgaro para tareas de recuperacion y verificacion de contenido.
- Prototipado rapido de tareas de vision-lenguaje: usar el modelo como linea base en bulgaro antes de decidir si se necesita un modelo mayor o un ajuste fino.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo afirma que el modelo recortado "deberia comportarse de forma similar" al original en bulgaro, sin cifras que lo respalden.

## Requisitos de hardware

- VRAM estimada para inferencia: con 636,9 millones de parametros en fp32 (aproximadamente 2,5 GB de pesos) se necesitan en torno a 3-4 GB de VRAM; en fp16/bf16 (aproximadamente 1,3 GB) bastan unos 2 GB; en int8 (aproximadamente 0,6 GB) puede funcionar con menos de 1,5 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para fp32; RTX 3060, RTX 4060, RTX 4090, A100, H100 son mas que suficientes.
- Cabe en GPU de consumo: si, incluidas GPU de gama media y algunas integradas con memoria compartida en fp16.
- Opciones de despliegue: `transformers` (pipeline de `zero-shot-image-classification`), `sentence-transformers`, y servidores de inferencia compatibles con modelos de `transformers` (por ejemplo TGI o vLLM, aunque no se documenta soporte especifico). No se publican pesos GGUF, por lo que llama.cpp/Ollama no estan disponibles de forma directa.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `alphaedge-ai/siglip2-large-patch16-512-bul-16384` | 636.946.434 | 16.384 | No disponible | Apache 2.0 | Hugging Face (23 descargas) |
| `google/siglip2-large-patch16-512` | 882.313.218 | 256.000 | No disponible | Apache 2.0 (segun el modelo base) | Hugging Face (modelo base oficial) |
| `google/siglip2-base-patch16-512` | No disponible en la informacion | No disponible | No disponible | Apache 2.0 (segun el modelo base) | Hugging Face (modelo base oficial) |

La comparativa se limita al modelo base y a la variante base de la familia SigLIP 2, porque la informacion proporcionada no incluye otros modelos comparables. Frente al original, la variante recortada reduce parametros un 27,81% y vocabulario un 93,60%, a cambio de perder cobertura multilingue fuera del bulgaro.

## Limitaciones y advertencias

- Rendimiento degradado fuera del bulgaro: el autor advierte que los tokens eliminados del vocabulario pueden provocar un rendimiento pobre en otros idiomas.
- Sin benchmarks publicados: no hay evidencia cuantitativa de que el rendimiento en bulgaro iguale al del modelo original; la afirmacion del autor es cualitativa.
- Riesgo de alucinacion: al ser un codificador de similitud y no un modelo generativo, el riesgo se manifiesta como clasificaciones erroneas o similitudes mal calibradas, especialmente con etiquetas ambiguas o fuera de dominio.
- Sesgos: no se documentan sesgos especificos; al heredar los pesos de SigLIP 2, arrastra los sesgos del modelo base y de sus datos de entrenamiento.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base `google/siglip2-large-patch16-512` y del dataset de mineria `lbourdois/fineweb-2-trimming`.
- Traccion muy baja: 23 descargas y 0 likes; no hay comunidad que haya validado el modelo en produccion.
- Sin variantes cuantizadas publicadas: no hay pesos GGUF ni int8/int4 oficiales, lo que limita el despliegue en entornos sin GPU.
- Longitud de contexto no documentada: no se especifica el numero maximo de tokens de texto soportado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/siglip2-large-patch16-512-bul-16384
- Modelo base: https://huggingface.co/google/siglip2-large-patch16-512
- Dataset de mineria: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper SigLIP 2: https://arxiv.org/abs/2502.14786
