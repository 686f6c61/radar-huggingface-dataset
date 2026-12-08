# MarBad/metaclip-2-worldwide-b16-384-eng-16384-flickr30k-train

## Resumen

metaclip-2-worldwide-b16-384-eng-16384-flickr30k-train es un derivado del modelo de vision-lenguaje MetaCLIP 2 worldwide (variante ViT-B/16 con resolucion de 384 px) publicado por el usuario MarBad. Se trata de un ajuste fino del modelo base de Facebook en el que se ha aplicado una tecnica de poda de vocabulario: el tokenizador de texto se ha reducido a 16.384 tokens, seleccionados a partir de los que aparecen en el corpus flickr30k-train, y se han recortado en consecuencia las matrices de embedding y de salida del codificador de texto. El resto de pesos permanece identico al modelo original.

La relevancia de este tipo de derivados es practica: reducir el vocabulario disminuye el numero de parametros del cabezal de texto y, por tanto, el tamano del checkpoint y la memoria necesaria para el embedding lookup, manteniendo (segun el autor) exactamente los mismos vectores para cualquier texto cuyos tokens esten cubiertos por el vocabulario reducido. Esto lo hace interesante para pipelines de recuperacion o clasificacion imagen-texto en ingles sobre dominios acotados, donde el vocabulario completo resulta innecesario.

El checkpoint ocupa 0,5 GB y contiene 133.004.288 parametros segun los safetensors publicados. No se han publicado resultados de benchmarks, licencia explicita ni lista de idiomas en la informacion disponible, y el repositorio no registra descargas ni interacciones, por lo que debe tratarse como un experimento tecnico mas que como un artefacto listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje de tipo CLIP (torre de imagen ViT-B/16 a 384 px + torre de texto transformer), derivada de MetaCLIP 2 worldwide |
| Parametros totales | 133.004.288 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el modelo base emplea contexto corto de texto, tipico de CLIP; no se especifica en la informacion) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF, ONNX ni cuantizaciones) |
| Idiomas soportados | no disponible (el sufijo "eng" y el corpus flickr30k-train sugieren uso principal en ingles) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de MetaCLIP 2 worldwide en su variante B/16 a 384 px: una torre de vision basada en ViT-B/16 que procesa imagenes a 384x384 y una torre de texto transformer que produce embeddings alineados en un espacio comun mediante un objetivo contrastivo. El modelo base fue entrenado por Meta con pares imagen-texto a escala web y una estrategia de curado de datos (MetaCLIP) orientada a mejorar la cobertura y el equilibrio del vocabulario visual.

La modificacion introducida por MarBad es un *vocabulary trimming*: se calcula la frecuencia de tokens sobre el split flickr30k-train, se conservan los 16.384 tokens mas relevantes y se recortan las matrices de embedding y de proyeccion de salida del codificador de texto a ese subconjunto. Segun el autor, los textos cuyos tokens quedan cubiertos por el vocabulario reducido producen exactamente los mismos vectores que el modelo base, lo que implica que la poda es funcionalmente neutra dentro del dominio de flickr30k. No se documentan etapas adicionales de entrenamiento, RLHF ni DPO; el resto de pesos es identico al original.

## Capacidades

- Generacion de embeddings de imagen y de texto en un espacio compartido, aptos para recuperacion y similitud coseno.
- Busqueda imagen-a-texto y texto-a-imagen sobre corpus en ingles.
- Clasificacion zero-shot de imagenes mediante prompts textuales.
- Filtrado y curacion de datasets multimodales por similitud semantica.
- Extraccion de caracteristicas visuales para modelos posteriores (captioning, VQA) que consuman embeddings CLIP.
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso: no es un modelo generativo de instrucciones.
- No se documentan capacidades de thinking mode, audio ni vision de alta resolucion mas alla de la entrada de 384 px.

## Casos de uso

- Recuperacion multimodal en ingles sobre dominios acotados: indexar un catalogo de imagenes con la torre visual y consultar con texto; la poda de vocabulario reduce el coste del codificador de texto sin afectar a los tokens frecuentes del dominio.
- Filtrado de datasets de imagenes: puntuar pares imagen-texto por similitud para descartar muestras mal alineadas antes del entrenamiento de un modelo mayor.
- Busqueda interna en plataformas de contenido: dado un texto de consulta en ingles, devolver las imagenes mas cercanas del indice vectorial.
- Clasificacion zero-shot de imagenes por categorias: construir prompts del tipo "a photo of a {clase}" y asignar la clase con mayor similitud.
- Moderacion y etiquetado asistido: preetiquetar imagenes con vocabulario controlado y revision humana posterior.
- Baseline de investigacion en eficiencia: comparar el checkpoint podado contra el modelo base para medir la perdida (o ausencia de ella) en tareas de recuperacion en ingles.
- Experimentos de destilacion o adaptacion: usar los embeddings como entrada de un cabezal ligero entrenado sobre flickr30k u otro corpus similar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo afirma la equivalencia de vectores para textos cubiertos por el vocabulario reducido, sin cifras de Recall@K, MMLU, HumanEval ni metricas equivalentes.

## Requisitos de hardware

- VRAM estimada: el checkpoint completo ocupa 0,5 GB, por lo que la inferencia en fp32 requiere del orden de 1 GB contando activaciones; en fp16 o bf16 baja a menos de 1 GB.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente; tambien funciona en CPU para lotes pequenos.
- Cabe holgadamente en GPU consumer, incluida una GTX 1650 de 4 GB.
- Opciones de despliegue: transformers con safetensors, ONNX Runtime tras exportacion, o integracion en pipelines de recuperacion vectorial (FAISS, Qdrant, Milvus). No se documentan variantes GGUF ni soporte en llama.cpp u Ollama, que no aplican a un modelo CLIP.
- Latencia y throughput: no disponibles en la informacion proporcionada; por tamano, se espera del orden de milisegundos por lote pequeno en GPU consumer.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| metaclip-2-worldwide-b16-384-eng-16384-flickr30k-train | 133 M | no disponible | no disponible | Hugging Face (0 descargas) |
| facebook/metaclip-2-worldwide-b16-384 (base) | no disponible en la informacion | no disponible | no disponible | Hugging Face (modelo oficial de Meta) |
| openai/clip-vit-base-patch16 | no disponible en la informacion | no disponible | no disponible | Hugging Face |
| laion/CLIP-ViT-B-16-laion2B-s34B-b88K | no disponible en la informacion | no disponible | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada; la unica diferencia documentada frente al modelo base es la reduccion del vocabulario de texto.

## Limitaciones y advertencias

- La poda de vocabulario puede degradar el rendimiento en textos con tokens fuera de los 16.384 conservados; el autor solo garantiza equivalencia para textos totalmente cubiertos.
- El vocabulario se selecciono sobre flickr30k-train, un corpus de descripciones de imagenes en ingles; el sesgo hacia ese dominio puede penalizar otros registros o idiomas.
- No hay licencia declarada en el repositorio, lo que impide asumir permisos de uso comercial; debe consultarse la licencia del modelo base de Meta antes de cualquier despliegue.
- Riesgo de alucinacion no aplica en el sentido generativo, pero si de falsos positivos en recuperacion o clasificacion zero-shot por prompts mal formulados.
- No se documentan evaluaciones de sesgo; los modelos CLIP entrenados con datos web heredan sesgos de representacion de genero, etnia y cultura.
- El repositorio no registra descargas ni validacion externa; conviene tratarlo como un experimento reproducible antes de integrarlo en produccion.
- No se especifica la longitud maxima de texto soportada ni el numero de idiomas; asumir contexto corto y uso principal en ingles.

## Enlaces

- Hugging Face: https://huggingface.co/MarBad/metaclip-2-worldwide-b16-384-eng-16384-flickr30k-train
- Modelo base: https://huggingface.co/facebook/metaclip-2-worldwide-b16-384
- No se han encontrado en la busqueda web papers, blogs, repositorios ni demos adicionales asociados a este checkpoint.
