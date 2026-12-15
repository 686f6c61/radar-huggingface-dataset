# alphaedge-ai/siglip2-giant-opt-patch16-384-tam-32768

## Resumen

`siglip2-giant-opt-patch16-384-tam-32768` es una version recortada (trimmed) del encoder vision-lenguaje `google/siglip2-giant-opt-patch16-384` de Google, publicada por `alphaedge-ai` y optimizada para el idioma tamil. El recorte se ha realizado mediante reduccion del vocabulario: se pasa de 256.000 tokens a 32.768 tokens, lo que elimina el 87,20% de las entradas del vocabulario y reduce el numero de parametros un 13,74%, de 1.871.885.426 a 1.614.722.162.

El modelo conserva la arquitectura SigLIP 2 (encoder dual imagen-texto con atencion SigLIP y patch size de 16 a resolucion 384), pero con una huella de memoria menor, lo que facilita su despliegue en entornos con recursos limitados para tareas en tamil. Se distribuye en formato `safetensors` bajo licencia Apache 2.0 y se integra con las librerias `transformers` y `sentence-transformers` para clasificacion zero-shot de imagenes y similitud texto-imagen.

Su relevancia actual radica en que demuestra una tecnica practica de compresion de vocabulario multilingue: mantiene el rendimiento esperado en el idioma objetivo mientras reduce el tamano del checkpoint y los requisitos de memoria, a costa de degradar el comportamiento en otros idiomas cuyos tokens fueron eliminados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SigLIP 2 (encoder dual vision-lenguaje, patch size 16, resolucion 384) |
| Parametros totales | 1.614.722.162 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; el recorte es de vocabulario, no de precision) |
| Idiomas soportados | Tamil (ta) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tamano del repositorio | 6,5 GB |
| Vocabulario | 32.768 tokens (original: 256.000) |
| Modelo base | google/siglip2-giant-opt-patch16-384 |
| Libreria | sentence-transformers |
| Pipeline | zero-shot-image-classification |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura SigLIP 2 del checkpoint original de Google: un encoder dual que proyecta imagenes y textos a un espacio compartido, con atencion de tipo SigLIP (sigmoide en lugar de softmax) y patch size de 16 pixeles a 384 de resolucion. El checkpoint base fue entrenado por Google con objetivos de comprension semantica, localizacion y caracteristicas densas, segun el paper SigLIP 2 (arXiv:2502.14786).

Sobre ese checkpoint, `alphaedge-ai` aplica la tecnica de trimming descrita en el blog de Hugging Face: se minan 200.000 textos del dataset `lbourdois/fineweb-2-trimming` para identificar los tokens relevantes en tamil y se recorta el vocabulario a 32.768 entradas. No se especifica en la informacion disponible si hubo reentrenamiento posterior, ajuste fino o calibracion tras el recorte, ni el numero de tokens de entrenamiento del modelo original. Tampoco se detallan datos sobre RLHF, DPO u otras fases de alineacion, que en un encoder de este tipo no son habituales.

## Capacidades

- Clasificacion zero-shot de imagenes: asigna etiquetas candidatas en tamil a una imagen sin entrenamiento especifico.
- Similitud texto-imagen: genera embeddings de imagen y de texto comparables para busqueda y recuperacion multimodal.
- Comprension semantica de escenas y objetos en tamil.
- Localizacion y caracteristicas densas heredadas de SigLIP 2 (segun la arquitectura del modelo base).
- Integracion con `transformers` (pipeline `zero-shot-image-classification`) y `sentence-transformers` (`encode` y `similarity`).
- No soporta generacion de texto, tool calling, agentes ni razonamiento multi-paso: es un encoder, no un modelo generativo.
- Capacidad multilingue limitada al tamil; el resto de idiomas puede degradarse por el recorte de vocabulario.

## Casos de uso

- Moderacion de contenido visual en plataformas en tamil: clasificar imagenes subidas por usuarios contra etiquetas candidatas en tamil para detectar contenido no permitido, aprovechando la inferencia zero-shot sin necesidad de entrenar un clasificador.
- Busqueda multimodal en tamil: indexar un catalogo de imagenes con embeddings del modelo y recuperar resultados a partir de consultas textuales en tamil mediante similitud coseno.
- Etiquetado automatico de imagenes para datasets: generar etiquetas en tamil sobre grandes volumenes de imagenes para construir o ampliar datasets de entrenamiento.
- Organizacion de archivos fotograficos: clasificar automaticamente imagenes en categorias definidas por el usuario en tamil (por ejemplo, tipos de documento, escenas o productos).
- Accesibilidad y descripcion asistida: emparejar imagenes con descripciones o etiquetas en tamil en aplicaciones de apoyo a personas con discapacidad visual.
- Comercio electronico: clasificar fotos de producto contra categorias del catalogo en tamil y mejorar la experiencia de busqueda visual en mercados tamilhablantes.
- Verificacion de contenido en pipelines de datos: filtrar imagenes irrelevantes o fuera de dominio en procesos de curación de datasets en tamil.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de evaluacion (por ejemplo, precision zero-shot, Recall@K o comparativas frente al modelo original) para el checkpoint recortado.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): aproximadamente 6,5 GB solo para pesos, mas overhead de activaciones y procesamiento de imagenes a 384x384.
- En fp16/bf16: alrededor de 3,3 GB de pesos, con margen adicional para activaciones.
- GPU recomendadas: A100, H100 o L40S para cargas de alto throughput; RTX 4090 o RTX A6000 para despliegues de laboratorio o produccion moderada.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en fp16 (por ejemplo, RTX 3060 Ti, RTX 4070, RTX 4090), siempre que se gestione el batch y la resolucion de entrada.
- Opciones de despliegue: `transformers` (pipeline), `sentence-transformers`, servidores de inferencia compatibles con modelos de embeddings; no se documenta soporte especifico para vLLM, llama.cpp u Ollama en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| `alphaedge-ai/siglip2-giant-opt-patch16-384-tam-32768` | 1.614.722.162 | 32.768 | Tamil | Apache 2.0 | Version recortada del base, 13,74% menos de parametros |
| `google/siglip2-giant-opt-patch16-384` | 1.871.885.426 | 256.000 | Multilingue | Apache 2.0 | Modelo base original, mayor huella de memoria |
| SigLIP 2 (variantes menores, por ejemplo base/large) | No disponible en la informacion proporcionada | No disponible | Multilingue | Apache 2.0 | Alternativas de menor tamano de la misma familia |

La comparativa se limita a la familia SigLIP 2 porque la informacion proporcionada no incluye datos de otros encoders vision-lenguaje comparables (como CLIP o SigLIP original) con metricas que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- El recorte de vocabulario elimina tokens no frecuentes en tamil; el rendimiento en otros idiomas puede degradarse notablemente respecto al modelo base.
- No se han publicado benchmarks que verifiquen que el rendimiento en tamil se mantiene igual al del modelo original; la model card solo afirma que "deberia" comportarse de forma similar.
- Riesgo de alucinacion en la asignacion de etiquetas: al ser un modelo de similitud, puede asignar etiquetas plausibles pero incorrectas cuando las clases candidatas son ambiguas o la imagen es de baja calidad.
- Limitacion de idioma: solo se declara soporte para tamil (`language: ta`); no hay garantia de comportamiento en castellano ni en otros idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda revisar las obligaciones de atribucion y las condiciones del modelo base de Google.
- Es un encoder, no un modelo generativo: no debe usarse para tareas de generacion de texto, razonamiento o agentes.
- El modelo tiene 27 descargas y 0 likes en el Hub, lo que indica una validacion comunitaria muy limitada; conviene evaluarlo en el caso de uso concreto antes de llevarlo a produccion.
- No se documenta el proceso de calibracion tras el recorte ni si se ajustaron las capas de embedding/proyeccion, lo que introduce incertidumbre sobre la estabilidad numerica en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/siglip2-giant-opt-patch16-384-tam-32768
- Modelo base: https://huggingface.co/google/siglip2-giant-opt-patch16-384
- Paper SigLIP 2: https://arxiv.org/abs/2502.14786
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
