# alphaedge-ai/siglip2-so400m-patch16-512-kat-32768

## Resumen

`siglip2-so400m-patch16-512-kat-32768` es una version recortada (trimmed) del codificador vision-lenguaje `google/siglip2-so400m-patch16-512`, publicada por `alphaedge-ai`. El recorte consiste en reducir el vocabulario del tokenizador de 256.000 a 32.768 tokens, seleccionando los tokens mas frecuentes en georgiano (codigo de idioma `ka`) mediante un proceso de mineria sobre 200.000 textos del dataset `lbourdois/fineweb-2-trimming`. El resultado es un modelo un 22,63% mas pequeno en numero de parametros (879.392.434 frente a 1.136.555.698) y con una huella de memoria notablemente inferior, manteniendo la misma arquitectura SigLIP 2.

El modelo esta pensado para tareas de clasificacion de imagenes zero-shot y para calculo de similitud texto-imagen, con etiquetas o textos en georgiano. Al eliminar del vocabulario los tokens poco frecuentes en ese idioma, el rendimiento en georgiano deberia ser practicamente equivalente al del modelo original, mientras que el rendimiento en otros idiomas puede degradarse de forma apreciable. Es relevante para despliegues en entornos con recursos limitados que trabajen exclusivamente con contenido en georgiano, ya que reduce el tamano del repositorio a 3,5 GB y el numero de parametros en casi una cuarta parte.

La ficha se basa unicamente en los metadatos del Hub y en la model card proporcionada; no se dispone de resultados de benchmarks ni de detalles adicionales de entrenamiento mas alla de los indicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SigLIP 2 (codificador vision-lenguaje basado en transformer, variante so400m con patch de 16 y resolucion 512) |
| Parametros totales | 879.392.434 (modelo recortado); 1.136.555.698 en el modelo original |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF ni cuantizaciones oficiales) |
| Idiomas soportados | georgiano (`ka`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Vocabulario | 32.768 tokens (frente a 256.000 del original; reduccion del 87,20%) |
| Tamano del repositorio | 3,5 GB |
| Libreria | sentence-transformers |
| Pipeline | zero-shot-image-classification |
| Modelo base | google/siglip2-so400m-patch16-512 |
| Relacion con el modelo base | quantized (recorte de vocabulario) |
| Dataset de mineria | lbourdois/fineweb-2-trimming (200.000 textos) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura SigLIP 2 del modelo base `google/siglip2-so400m-patch16-512`, un codificador vision-lenguaje disenado para comprension semantica, localizacion y caracteristicas densas, segun el paper de SigLIP 2 (arXiv:2502.14786). La variante `so400m` con `patch16` y resolucion 512 corresponde a un transformer de vision con parches de 16x16 sobre imagenes de 512 pixeles, emparejado con un codificador de texto, entrenado con la funcion de perdida sigmoidea caracteristica de SigLIP.

Sobre ese modelo base, `alphaedge-ai` aplica la tecnica de trimming descrita en el blog de Hugging Face "Introduction to Trimming": se minan 200.000 textos del dataset `lbourdois/fineweb-2-trimming` para identificar los tokens mas relevantes en georgiano y se recorta el vocabulario del tokenizador de 256.000 a 32.768 tokens. Esto elimina el 87,20% de las entradas del vocabulario y reduce el numero de parametros del modelo en un 22,63%, al descartar las filas de la matriz de embeddings correspondientes a tokens no seleccionados. No se documenta en la informacion disponible si hubo reentrenamiento posterior, ajuste fino o calibracion tras el recorte, ni el numero de tokens de entrenamiento del modelo base.

## Capacidades

- Clasificacion de imagenes zero-shot: permite asignar una imagen a un conjunto de etiquetas candidatas en georgiano sin entrenamiento adicional.
- Similitud texto-imagen: genera embeddings de imagenes y de textos en georgiano para calcular similitudes coseno mediante `sentence-transformers`.
- Recuperacion multimodal: util para busqueda de imagenes a partir de consultas textuales en georgiano y viceversa.
- Comprension semantica y caracteristicas densas heredadas de SigLIP 2 (segun la descripcion del paper del modelo base).
- Soporte multilingue limitado al georgiano: el recorte de vocabulario esta optimizado para `ka` y puede degradar el rendimiento en otros idiomas.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, tool calling, agentes, vision generativa, audio ni modo de razonamiento explicito (etiquetas think); el modelo es un codificador, no un modelo generativo.

## Casos de uso

- Clasificacion automatica de imagenes en georgiano: usar el pipeline `zero-shot-image-classification` con etiquetas candidatas en georgiano para categorizar fotos de producto, contenido editorial o archivos multimedia sin necesidad de entrenar un clasificador especifico.
- Busqueda multimodal en georgiano: indexar un catalogo de imagenes con embeddings del modelo y permitir consultas en texto georgiano para recuperar las imagenes mas similares por similitud coseno.
- Moderacion de contenido visual: clasificar imagenes frente a un conjunto de etiquetas de politicas en georgiano para filtrar contenido no deseado en plataformas locales.
- Organizacion de archivos fotograficos: etiquetar automaticamente colecciones de imagenes con categorias en georgiano para facilitar su gestion y recuperacion.
- Sistemas de recomendacion visual: calcular embeddings de imagenes y descripciones en georgiano para recomendar articulos similares en comercio electronico o medios.
- Accesibilidad y descripcion de imagenes: emparejar imagenes con descripciones textuales en georgiano para tareas de recuperacion o verificacion de contenido.
- Despliegue en entornos con recursos limitados: al ser un 22,63% mas pequeno que el modelo original, es adecuado para inferencia en maquinas con menos memoria y para servicios en la region europea (el modelo esta etiquetado con `region:eu`).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo indica que el modelo recortado "deberia rendir de forma similar al original" en georgiano, sin cifras concretas de MMLU, ImageNet, COCO u otras metricas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 879.392.434 parametros en precision completa (fp32) serian aproximadamente 3,5 GB de pesos, y en fp16/bf16 alrededor de 1,8 GB, mas el overhead de activaciones y del codificador de vision.
- GPU recomendadas: no se especifican en la informacion disponible; por tamano, el modelo es apto para GPU de consumo con al menos 4-6 GB de VRAM en fp16, y para GPU de datacenter como A100 o H100 en escenarios de mayor throughput.
- Cabe en GPU de consumo: si, previsiblemente en tarjetas con 6 GB o mas de VRAM en fp16 (no confirmado por el autor).
- Opciones de despliegue: `transformers` (pipeline `zero-shot-image-classification`) y `sentence-transformers`, segun la model card; no se documentan opciones como vLLM, llama.cpp, Ollama o TGI, que no son aplicables a un codificador de este tipo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Idiomas | Licencia | Contexto | Notas |
|---|---|---|---|---|---|---|
| alphaedge-ai/siglip2-so400m-patch16-512-kat-32768 | 879.392.434 | 32.768 | georgiano (`ka`) | Apache 2.0 | no disponible | Version recortada para georgiano |
| google/siglip2-so400m-patch16-512 | 1.136.555.698 | 256.000 | multilingue | Apache 2.0 | no disponible | Modelo base original, mayor huella de memoria |
| google/siglip2-base-patch16-512 | no disponible en la informacion | no disponible | multilingue | Apache 2.0 | no disponible | Variante base de SigLIP 2, menor tamano |
| google/siglip2-so400m-patch14-384 | no disponible en la informacion | no disponible | multilingue | Apache 2.0 | no disponible | Variante con patch 14 y resolucion 384 |

La comparativa se limita a variantes de la familia SigLIP 2, ya que no se dispone de datos de otros modelos comparables en la informacion proporcionada. La ventaja principal del modelo recortado es la reduccion de parametros y de tamano de repositorio (3,5 GB) frente al original, a cambio de perder cobertura multilingue.

## Limitaciones y advertencias

- Rendimiento degradado en idiomas distintos del georgiano: al eliminar tokens no frecuentes en `ka`, el modelo puede fallar en tareas con texto en otros idiomas.
- Sesgos: no se documentan sesgos especificos, pero al derivar de un modelo entrenado con datos web, es probable que herede sesgos del modelo base; no hay informacion disponible sobre evaluaciones de sesgo.
- Riesgo de alucinacion: al ser un codificador y no un modelo generativo, no produce texto; el riesgo se limita a clasificaciones o similitudes erroneas, especialmente con etiquetas ambiguas o fuera de dominio.
- Limitaciones de contexto: no se documenta la longitud de contexto del codificador de texto; no disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; no se indican restricciones adicionales en la informacion disponible.
- Caveat de produccion: el modelo tiene solo 29 descargas y 0 likes en el Hub, lo que sugiere poca validacion comunitaria; conviene evaluarlo en el dominio concreto antes de desplegarlo.
- El proceso de trimming no documenta si hubo recalibracion tras el recorte, por lo que el rendimiento real en georgiano debe verificarse empiricamente.
- El modelo esta etiquetado con `region:eu` y fue creado en 2026; la informacion sobre su mantenimiento futuro es limitada.

## Enlaces

- Hugging Face: https://huggingface.co/alphaedge-ai/siglip2-so400m-patch16-512-kat-32768
- Modelo base: https://huggingface.co/google/siglip2-so400m-patch16-512
- Dataset de mineria: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper SigLIP 2: https://arxiv.org/abs/2502.14786
