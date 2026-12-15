# alphaedge-ai/siglip2-base-patch16-512-por-32768

## Resumen

`siglip2-base-patch16-512-por-32768` es una version recortada (trimmed) del encoder vision-lenguaje SigLIP 2 de Google, adaptada al portugues mediante reduccion de vocabulario. Lo publica el usuario `alphaedge-ai` y deriva de `google/siglip2-base-patch16-512`, un modelo de la familia SigLIP 2 presentada en el articulo arXiv 2502.14786.

La modificacion consiste en reducir el vocabulario del tokenizador de 256.000 a 32.768 tokens, lo que elimina el 87,20% de las entradas y reduce el numero de parametros de 375.823.874 a 204.381.698 (un 45,62% menos). El resultado es un checkpoint de 0,8 GB en el repositorio, con licencia Apache 2.0, pensado para tareas de clasificacion de imagenes zero-shot y similitud texto-imagen en portugues.

Su relevancia practica es de eficiencia: mantiene la arquitectura y el pipeline de SigLIP 2 (integracion directa con `transformers` y `sentence-transformers`) mientras recorta el coste de memoria y almacenamiento, a cambio de perder cobertura multilingue fuera del portugues.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SigLIP 2 (encoder vision-lenguaje, base, patch 16, resolucion 512) |
| Parametros totales | 204.381.698 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de embeddings, no generativo) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el modelo base aparece etiquetado como `quantized` en relacion con el original) |
| Idiomas soportados | portugues (pt) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

Datos adicionales del repositorio: tamano 0,8 GB, libreria `sentence-transformers`, pipeline `zero-shot-image-classification`, 20 descargas y 0 likes en el momento de la consulta.

## Arquitectura y entrenamiento

El modelo hereda la arquitectura SigLIP 2 de Google: un encoder de vision por parches de 16x16 a 512 pixeles y un encoder de texto acoplados mediante una funcion de perdida de tipo sigmoide (SigLIP), disenada para alinear representaciones imagen-texto sin necesidad de softmax global sobre el lote. SigLIP 2 anade a la version original mejoras de comprension semantica, localizacion y caracteristicas densas, segun el articulo arXiv 2502.14786.

El proceso de trimming aplicado aqui no reentrena el modelo desde cero: se seleccionan los 32.768 tokens mas relevantes para portugues a partir de 200.000 textos del dataset `lbourdois/fineweb-2-trimming`, se recorta la matriz de embeddings del tokenizador y se eliminan las filas y columnas correspondientes. No se dispone de informacion sobre el numero total de tokens de preentrenamiento, la composicion del dataset original ni si hubo etapas de RLHF o DPO; esos datos corresponden al modelo base de Google y no se detallan en la informacion proporcionada.

## Capacidades

- Clasificacion de imagenes zero-shot: asigna una imagen a un conjunto arbitrario de etiquetas textuales en portugues.
- Similitud texto-imagen: genera embeddings de imagen y de texto comparables mediante producto escalar o similitud coseno.
- Recuperacion multimodal: busqueda de imagenes por descripcion textual y viceversa, en portugues.
- Comprension semantica de escenas y objetos (heredada de SigLIP 2).
- Localizacion y caracteristicas densas (capacidades declaradas para la familia SigLIP 2 en el articulo; no se verifican especificamente en este checkpoint recortado).
- Soporte de tool calling / function calling: no disponible (no es un modelo generativo).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al portugues; el propio autor advierte que el rendimiento puede degradarse en otros idiomas.
- Capacidades especiales: no dispone de modo thinking, vision generativa, audio ni generacion de texto.

## Casos de uso

- Moderacion y etiquetado de imagenes en plataformas en portugues: el modelo permite clasificar imagenes subidas por usuarios contra un conjunto de etiquetas de politica de contenido definidas en portugues, sin entrenamiento adicional, gracias a la clasificacion zero-shot.
- Busqueda visual en catalogos de comercio electronico: generando embeddings de imagen y de descripcion de producto en portugues, se puede implementar recuperacion texto-a-imagen y imagen-a-imagen con un indice vectorial, reduciendo el coste de almacenamiento frente al modelo original al ocupar 0,8 GB.
- Organizacion automatica de archivos fotograficos: clasificacion de lotes de imagenes en categorias como paisajes, retratos o documentos, usando etiquetas en portugues y el pipeline `zero-shot-image-classification` de `transformers`.
- Filtrado de datos para entrenamiento de otros modelos: el modelo puede puntuar pares imagen-texto en portugues para descartar ejemplos mal alineados antes de construir un dataset multimodal.
- Accesibilidad: generacion de etiquetas descriptivas para imagenes en aplicaciones dirigidas a usuarios lusoparlantes, combinando los embeddings del modelo con un diccionario de etiquetas controlado.
- Despliegue en entornos con memoria limitada: al requerir aproximadamente la mitad de parametros que el SigLIP 2 base original, es adecuado para servicios de inferencia en contenedores con GPU de gama media o incluso CPU para cargas por lotes.
- Investigacion sobre trimming de vocabulario: sirve como referencia reproducible para evaluar el impacto de reducir el vocabulario en un encoder vision-lenguaje, dado que el autor documenta el metodo y el dataset de mineria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta estadisticas de tamano (vocabulario 256.000 a 32.768 tokens, reduccion del 87,20%; parametros 375.823.874 a 204.381.698, reduccion del 45,62%) y afirma que el modelo recortado "deberia comportarse de forma similar al original", sin cifras que lo respalden.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,4 GB en fp16 para los 204 millones de parametros, mas el overhead de activaciones y del encoder de vision; en la practica, entre 1 y 2 GB para inferencia por lotes pequenos.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; tarjetas como RTX 3060, RTX 4060, RTX 4090, A100 o H100 funcionan sin problema, aunque el modelo es demasiado pequeno para aprovechar las GPU de datacenter en inferencia individual.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna e incluso en CPU para cargas por lotes.
- Opciones de despliegue: `transformers` (pipeline `zero-shot-image-classification`), `sentence-transformers`, y exportacion a ONNX u otros formatos compatibles con el ecosistema de `transformers`; no se mencionan integraciones especificas con vLLM, llama.cpp, Ollama o TGI (no aplicables a un encoder de este tipo).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Idiomas | Licencia | Contexto / uso |
|---|---|---|---|---|---|
| `alphaedge-ai/siglip2-base-patch16-512-por-32768` | 204.381.698 | 32.768 | pt | apache-2.0 | Clasificacion zero-shot y embeddings |
| `google/siglip2-base-patch16-512` | 375.823.874 | 256.000 | multilingue | apache-2.0 (modelo base) | Clasificacion zero-shot y embeddings |
| Otros recortes de SigLIP 2 con trimming | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa directa mas relevante es con el modelo original de Google: el recorte reduce parametros y vocabulario a cambio de cobertura linguistica. No se dispone de datos de rendimiento comparado ni de otros checkpoints recortados equivalentes en la informacion proporcionada.

## Limitaciones y advertencias

- El vocabulario reducido elimina tokens poco frecuentes en portugues; el autor advierte explicitamente de que el rendimiento puede degradarse en otros idiomas, por lo que no debe usarse como modelo multilingue general.
- No es un modelo generativo: no produce texto, no soporta razonamiento, tool calling ni agentes.
- Riesgo de alucinacion en el sentido de etiquetas mal asignadas: en clasificacion zero-shot, etiquetas mal formuladas o ambiguas pueden producir puntuaciones poco fiables; no hay benchmarks publicados que cuantifiquen esta degradacion tras el trimming.
- Sesgos: no se documentan sesgos especificos de este checkpoint; los sesgos del modelo base de Google no se detallan en la informacion disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y del dataset de mineria (`lbourdois/fineweb-2-trimming`) si se redistribuye.
- Caveat de produccion: el repositorio tiene muy poca traccion (20 descargas, 0 likes) y no hay evaluaciones independientes; para despliegues criticos se recomienda validar con un conjunto propio antes de sustituir al modelo original.
- El campo `quantized` en la relacion con el modelo base sugiere que los pesos pueden estar en una precision reducida respecto al original; no se especifica el tipo exacto de cuantizacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/siglip2-base-patch16-512-por-32768
- Modelo base: https://huggingface.co/google/siglip2-base-patch16-512
- Dataset de mineria: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Articulo SigLIP 2: https://arxiv.org/abs/2502.14786
