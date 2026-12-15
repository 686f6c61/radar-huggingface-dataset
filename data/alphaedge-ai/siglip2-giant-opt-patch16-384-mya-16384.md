# alphaedge-ai/siglip2-giant-opt-patch16-384-mya-16384

## Resumen

`alphaedge-ai/siglip2-giant-opt-patch16-384-mya-16384` es una version recortada (trimmed) del encoder vision-lenguaje `google/siglip2-giant-opt-patch16-384`, especializada en el idioma birmano (codigo `my`). El autor, `alphaedge-ai`, ha aplicado la tecnica de trimming de vocabulario para reducir el tokenizador original de 256.000 tokens a solo 16.384, lo que elimina el 93,60% de las entradas del vocabulario y reduce el numero total de parametros un 14,75%, pasando de 1.871.885.426 a 1.595.847.794.

El modelo conserva la arquitectura SigLIP 2 (vision-language encoder con atencion por parches de 384x384) y esta pensado para tareas de clasificacion de imagenes zero-shot y similitud texto-imagen en birmano. Al estar construido sobre SigLIP 2, hereda la capacidad multimodal del modelo base, pero el recorte de vocabulario lo hace inutil para otros idiomas cuyos tokens hayan sido eliminados.

Es relevante porque demuestra una via practica de reducir el coste de memoria y almacenamiento de un encoder multimodal grande (repo de 6,4 GB en safetensors) manteniendo el rendimiento esperado en un unico idioma, algo util en despliegues en produccion con restricciones de VRAM o en entornos edge. La licencia es Apache 2.0 y el modelo se distribuye a traves de Hugging Face con la libreria `sentence-transformers`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SigLIP 2 (vision-language encoder, patch 16, resolucion 384) |
| Parametros totales | 1.595.847.794 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de embeddings, no generativo) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el modelo base aparece como `quantized` en metadatos) |
| Idiomas soportados | birmano (`my`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un encoder vision-lenguaje de la familia SigLIP 2, con atencion por parches de tamano 16 sobre imagenes de 384x384 pixeles. SigLIP 2 introduce mejoras sobre SigLIP original en comprension semantica, localizacion y caracteristicas densas, y soporta multiples idiomas en su version base. El modelo aqui presentado no se ha reentrenado desde cero: es un recorte del checkpoint `google/siglip2-giant-opt-patch16-384` en el que se ha reducido el vocabulario del tokenizador de 256.000 a 16.384 tokens mediante la tecnica de trimming documentada en el blog de Hugging Face.

El proceso de trimming selecciona los tokens mas frecuentes para el idioma objetivo (birmano) a partir de un corpus de mineria de 200.000 textos del dataset `lbourdois/fineweb-2-trimming`, y elimina del vocabulario los tokens no usados. Esto reduce el numero de parametros de la matriz de embeddings y, por tanto, el tamano total del modelo. No se indica en la informacion disponible si hubo ajuste fino posterior, RLHF, DPO ni datos adicionales de entrenamiento; el modelo base aparece etiquetado como `quantized` en los metadatos del Hub, lo que sugiere que el recorte se aplico sobre una version ya cuantizada o recortada del original.

## Capacidades

- Clasificacion de imagenes zero-shot: permite asignar etiquetas candidatas en birmano a una imagen sin entrenamiento previo.
- Similitud texto-imagen: genera embeddings de imagen y de texto en un espacio comun para calcular similitudes coseno.
- Recuperacion multimodal: busqueda de imagenes por descripcion textual en birmano y viceversa.
- Comprension semantica y localizacion: hereda de SigLIP 2 capacidades de caracteristicas densas y localizacion de objetos.
- Soporte multilingue limitado al birmano: el recorte de vocabulario elimina tokens de otros idiomas, por lo que no se recomienda su uso fuera de `my`.
- No es un modelo generativo: no produce texto libre ni soporta tool calling, function calling ni razonamiento multi-paso.
- Integracion con `sentence-transformers` y con el pipeline `zero-shot-image-classification` de Transformers.

## Casos de uso

- Clasificacion automatica de imagenes en birmano: en un sistema de moderacion o etiquetado de contenido, el modelo puede asignar etiquetas candidatas en birmano a imagenes entrantes sin necesidad de entrenar un clasificador especifico, gracias a su pipeline zero-shot.
- Busqueda visual en aplicaciones para usuarios birmanos: indexar un catalogo de imagenes (productos, documentos, fotos) y permitir consultas en birmano mediante similitud texto-imagen con embeddings de SigLIP 2.
- Organizacion de archivos y fotos personales: generar embeddings de imagenes y agruparlas o filtrarlas por descripciones textuales en birmano, aprovechando la reduccion de tamano para desplegar en equipos con poca VRAM.
- Deteccion de contenido no deseado: usar etiquetas candidatas en birmano para clasificar imagenes en categorias de riesgo en plataformas locales, con un modelo mas ligero que el original.
- Accesibilidad y descripcion de imagenes: combinar el encoder con un modelo generativo para producir descripciones en birmano a partir de los embeddings y etiquetas candidatas.
- Investigacion en vision-lenguaje de bajos recursos: servir como punto de partida para experimentos de trimming y evaluacion de encoders multimodales en birmano, con un coste de almacenamiento y memoria un 14,75% menor que el modelo base.
- Despliegue en entornos edge o con GPU consumer: al reducir el tamano del repo a 6,4 GB y los parametros a ~1,6B, es viable en GPUs de gama alta para consumidor y en servidores con VRAM limitada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Con ~1,6B parametros en safetensors (6,4 GB de repo), la inferencia en precision completa requiere del orden de 6-8 GB de VRAM; en cuantizacion de 8 bits o 4 bits el requisito baja proporcionalmente, aunque no se documentan cuantizaciones oficiales.
- GPU recomendadas: no disponible. Por tamano, cabria en GPUs consumer de gama alta (RTX 4090, RTX 3090) y en GPUs de datacenter (A100, H100) para lotes grandes.
- Cabe en GPU consumer: si, previsiblemente en RTX 4090/3090 con precision reducida; no se confirma en la informacion disponible.
- Opciones de despliegue: `sentence-transformers`, pipeline `zero-shot-image-classification` de Transformers; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (el modelo no es generativo).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `alphaedge-ai/siglip2-giant-opt-patch16-384-mya-16384` | 1.595.847.794 | no disponible | birmano (`my`) | Apache 2.0 | Hugging Face |
| `google/siglip2-giant-opt-patch16-384` (base) | 1.871.885.426 | no disponible | multilingue | Apache 2.0 | Hugging Face |
| Otros modelos SigLIP 2 trimmed | no disponible | no disponible | segun recorte | Apache 2.0 | Hugging Face |

El modelo trimmed reduce un 14,75% los parametros y un 93,60% el vocabulario respecto al base, a cambio de perder cobertura multilingue. No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; al derivar de SigLIP 2 y de un corpus de mineria en birmano, puede heredar sesgos del modelo base y del dataset `lbourdois/fineweb-2-trimming`.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero la clasificacion zero-shot puede asignar etiquetas incorrectas con alta confianza si las etiquetas candidatas no cubren bien el dominio.
- Limitaciones de contexto o idioma: el recorte de vocabulario elimina tokens de otros idiomas, por lo que el rendimiento fuera del birmano puede degradarse severamente; el autor lo advierte explicitamente.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y sin garantias; revisar obligaciones de la licencia del modelo base.
- Caveats para produccion: el modelo no es generativo y no soporta tool calling ni agentes; el numero de descargas (26) y likes (0) es muy bajo, por lo que no hay validacion comunitaria extensa; el modelo base aparece como `quantized`, lo que puede implicar precision reducida respecto al original.
- No se documentan cuantizaciones oficiales ni requisitos de hardware verificados.

## Enlaces

- Hugging Face: https://huggingface.co/alphaedge-ai/siglip2-giant-opt-patch16-384-mya-16384
- Modelo base: https://huggingface.co/google/siglip2-giant-opt-patch16-384
- Dataset de mineria: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog de trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper SigLIP 2: https://arxiv.org/abs/2502.14786
