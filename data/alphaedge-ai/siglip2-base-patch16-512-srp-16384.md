# alphaedge-ai/siglip2-base-patch16-512-srp-16384

## Resumen

`siglip2-base-patch16-512-srp-16384` es una version reducida mediante la tecnica de *trimming* del modelo vision-lenguaje `google/siglip2-base-patch16-512`, publicada por el usuario `alphaedge-ai`. El modelo conserva la arquitectura y los pesos del original, pero recorta el vocabulario del tokenizador de 256.000 a 16.384 tokens seleccionados especificamente para serbio (`sr`), eliminando los tokens poco frecuentes en ese idioma. El resultado es un modelo un 48,97% mas pequeno en numero de parametros (191,8 M frente a 375,8 M) y con una huella en disco de aproximadamente 0,8 GB.

La reduccion del vocabulario implica recortar tambien las filas correspondientes de la matriz de embeddings del codificador de texto, lo que disminuye el consumo de memoria y el tamano del checkpoint sin alterar el codificador de vision ni el resto de la arquitectura. Está pensado para tareas de clasificacion de imagenes *zero-shot* y similitud texto-imagen en serbio, con un pipeline de `sentence-transformers` y `zero-shot-image-classification`.

Su relevancia actual reside en que demuestra una via practica para desplegar modelos SigLIP 2 en entornos con recursos limitados y para un unico idioma, manteniendo la licencia Apache 2.0 del modelo base y un formato de pesos `safetensors` directamente compatible con `transformers` y `sentence-transformers`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SigLIP 2 (vision-language encoder, ViT-B con patch 16 y resolucion 512) |
| Parametros totales | 191.798.786 |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible (modelo de embeddings texto-imagen, no generativo) |
| Tipos de cuantizacion | no disponible (pesos en `safetensors`, sin variantes GGUF publicadas) |
| Idiomas soportados | serbio (`sr`) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura SigLIP 2 de `google/siglip2-base-patch16-512`: un codificador de vision tipo Vision Transformer con parches de 16x16 y resolucion de entrada de 512x512, acoplado a un codificador de texto, ambos proyectados a un espacio comun de embeddings. La innovacion principal de la familia SigLIP 2 es el uso de una funcion de perdida sigmoide en lugar de softmax contrastivo, junto con mejoras en comprension semantica, localizacion y caracteristicas densas descritas en el paper arXiv:2502.14786.

Sobre ese modelo base, `alphaedge-ai` aplica la tecnica de *trimming* documentada en el blog de Hugging Face: se minaron 200.000 textos del conjunto `lbourdois/fineweb-2-trimming` para identificar los 16.384 tokens mas relevantes en serbio, se recorto el vocabulario de 256.000 a 16.384 tokens (93,60% de reduccion) y se eliminaron las filas correspondientes de la matriz de embeddings del texto. No se ha realizado un reentrenamiento adicional ni un ajuste fino especifico para serbio; el modelo conserva los pesos del original en las dimensiones restantes.

## Capacidades

- Clasificacion de imagenes *zero-shot* mediante etiquetas candidatas en serbio.
- Calculo de similitud texto-imagen (embeddings conjuntos) con `sentence-transformers`.
- Recuperacion de imagenes a partir de consultas textuales en serbio y viceversa.
- Generacion de embeddings de imagen y de texto en un espacio compartido.
- Capacidades multilingues limitadas al serbio; el autor advierte que el rendimiento en otros idiomas puede degradarse al haberse eliminado tokens no serbios.
- No es un modelo generativo: no produce texto libre, no soporta tool calling ni razonamiento multi-paso.
- No dispone de modo de vision para descripcion de imagenes ni de capacidades de audio.

## Casos de uso

- Clasificacion automatica de imagenes en catalogos serbios: el modelo permite asignar etiquetas definidas en serbio a imagenes sin entrenamiento especifico, usando el pipeline `zero-shot-image-classification` con listas de etiquetas candidatas.
- Busqueda semantica multimodal en serbio: generando embeddings de imagenes y de consultas textuales con `sentence-transformers`, se puede construir un indice vectorial para recuperar imagenes relevantes a partir de descripciones en serbio.
- Moderacion de contenido visual: clasificacion rapida de imagenes en categorias configurables por el operador, con etiquetas en serbio, aprovechando el reducido tamano del modelo para despliegues en CPU o GPU de gama baja.
- Etiquetado de conjuntos de datos en serbio: generacion de metadatos textuales para imagenes de archivos o colecciones locales mediante similitud con un vocabulario controlado.
- Filtrado de imagenes en pipelines de datos: descarte o seleccion de imagenes segun su similitud con descripciones textuales, usando el modelo como codificador ligero en un flujo de preprocesado.
- Sistemas de recomendacion visual: calculo de embeddings de imagenes de producto y comparacion con descripciones o preferencias textuales de usuarios en serbio.
- Clasificacion en dispositivos con recursos limitados: al ocupar aproximadamente 0,8 GB en disco y 191,8 M de parametros, es viable su despliegue en entornos con poca memoria comparado con el modelo original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica que el modelo "deberia rendir de forma similar al original" con 16.384 tokens, pero no aporta metricas numericas de evaluacion (por ejemplo, en tareas de recuperacion o clasificacion en serbio) que permitan verificar esa afirmacion.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,8-1,5 GB en precision fp32/fp16 para los 191,8 M de parametros, mas el coste de procesar imagenes de 512x512; el modelo base original requeria aproximadamente el doble.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente; tambien funciona en GPU de centro de datos (A100, H100) aunque resulta sobredimensionada para este tamano.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 2 GB de VRAM; tambien es viable en CPU para volumenes moderados.
- Opciones de despliegue: `transformers` (pipeline `zero-shot-image-classification`), `sentence-transformers`, y servidores de inferencia compatibles con modelos de embeddings; no se han publicado variantes GGUF para `llama.cpp` ni despliegues especificos en Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Idiomas | Licencia | Contexto / tarea |
|---|---|---|---|---|---|
| `alphaedge-ai/siglip2-base-patch16-512-srp-16384` | 191,8 M | 16.384 | serbio | apache-2.0 | Clasificacion zero-shot y similitud texto-imagen |
| `google/siglip2-base-patch16-512` | 375,8 M | 256.000 | multilingue | apache-2.0 | Clasificacion zero-shot y similitud texto-imagen |
| SigLIP 2 base (otras variantes recortadas por idioma) | variable | variable | idioma especifico | apache-2.0 | Clasificacion zero-shot y similitud texto-imagen |

La comparativa directa mas relevante es con el modelo base `google/siglip2-base-patch16-512`: el recortado reduce el tamano un 48,97% y el vocabulario un 93,60%, a costa de perder cobertura multilingue. Frente a otras variantes recortadas por idioma de la misma familia, las diferencias se limitan al idioma objetivo y al vocabulario resultante. No se dispone de datos de benchmarks comparativos publicados en la informacion proporcionada.

## Limitaciones y advertencias

- El rendimiento en idiomas distintos del serbio puede degradarse notablemente, ya que se eliminaron tokens no serbios del vocabulario.
- No se han publicado evaluaciones numericas que confirmen que el rendimiento en serbio iguala al del modelo original.
- Al ser un modelo de embeddings y no generativo, no puede producir texto libre ni razonamiento; su uso esta restringido a tareas de similitud y clasificacion.
- Riesgo de sesgos heredados del modelo base y de los datos de minado (`fineweb-2`), no evaluados por el autor.
- La licencia Apache 2.0 permite uso comercial, pero el usuario debe verificar el cumplimiento de las condiciones del modelo base y de los datos de minado.
- El modelo tiene muy pocas descargas (27) y ningun "like", lo que sugiere una validacion comunitaria limitada; conviene evaluarlo en el caso de uso concreto antes de llevarlo a produccion.
- No se han publicado variantes cuantizadas (GGUF, AWQ, GPTQ) ni guias de despliegue en servidores de inferencia, por lo que el soporte de produccion depende de `transformers` y `sentence-transformers`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/siglip2-base-patch16-512-srp-16384
- Modelo base: https://huggingface.co/google/siglip2-base-patch16-512
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper SigLIP 2: https://arxiv.org/abs/2502.14786
