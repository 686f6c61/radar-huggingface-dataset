# MarBad/metaclip-2-worldwide-m16-384-eng-4096-fineweb-2

## Resumen

MarBad/metaclip-2-worldwide-m16-384-eng-4096-fineweb-2 es un derivado de facebook/metaclip-2-worldwide-m16-384, el modelo de vision-lenguaje de Meta basado en CLIP con entrenamiento a escala mundial. La modificacion consiste en un recorte de vocabulario (vocabulary trimming): se conservan unicamente 4.096 tokens del tokenizador original, seleccionados como los mas frecuentes en el corpus fineweb-2, y se eliminan las filas correspondientes de la matriz de embeddings de texto. El resto de pesos permanece identico al modelo base.

El modelo conserva la arquitectura y los pesos del CLIP original, con 79.010.304 parametros totales y un tamaño de repositorio de 0,3 GB. La reduccion del vocabulario disminuye el numero de parametros del embedding de texto y, con ello, el peso en disco y la memoria necesaria para la torre de texto, manteniendo la torre de vision intacta.

Es relevante para escenarios que solo necesitan un subconjunto de vocabulario (por ejemplo, pipelines en ingles sobre texto de web) y donde interesa reducir el coste de almacenamiento o de carga del modelo. La model card advierte de que los textos cubiertos integramente por el vocabulario recortado producen exactamente los mismos vectores que el modelo base; los tokens eliminados no pueden representarse.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CLIP (vision transformer + torre de texto transformer), base facebook/metaclip-2-worldwide-m16-384 |
| Parametros totales | 79.010.304 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles (el recorte se hizo sobre fineweb-2 en ingles, segun el nombre del repo) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de MetaCLIP 2: una torre de vision (ViT con patch de 16 y resolucion 384) y una torre de texto transformer que se proyectan a un espacio latente comun para el calculo de similitud imagen-texto. El modelo base se entreno con pares imagen-texto a escala mundial, segun la linea de trabajo de MetaCLIP. No se dispone de detalles sobre el numero de tokens de entrenamiento ni sobre el uso de RLHF o DPO en la informacion proporcionada.

La innovacion de este derivado es el recorte de vocabulario: se seleccionan 4.096 tokens como los mas frecuentes en fineweb-2 y se recortan las filas correspondientes de la matriz de embeddings de texto. El resto de pesos es identico al modelo base, por lo que los textos totalmente cubiertos por el vocabulario recortado generan exactamente los mismos embeddings que el original. No se documentan tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Representacion conjunta imagen-texto: genera embeddings de imagen y de texto en un espacio comun, aptos para busqueda y clasificacion.
- Recuperacion imagen-texto y texto-imagen (retrieval) mediante similitud coseno.
- Clasificacion zero-shot de imagenes usando prompts de texto.
- Procesamiento de texto limitado al vocabulario recortado de 4.096 tokens; los tokens fuera de ese conjunto no pueden tokenizarse correctamente.
- Capacidades multilingues: no disponibles; el recorte se realizo sobre fineweb-2 en ingles, lo que sugiere un sesgo hacia ese idioma.
- Tool calling, agentes y razonamiento multi-paso: no aplicable, es un modelo de embeddings, no generativo.

## Casos de uso

- Busqueda semantica de imagenes en catalogos: se indexan embeddings de imagen y se consultan con embeddings de texto en ingles, aprovechando que el recorte mantiene los vectores del modelo base para el vocabulario cubierto.
- Moderacion de contenido visual: clasificacion zero-shot de imagenes frente a etiquetas de texto predefinidas, con menor huella de memoria en la torre de texto.
- Filtrado de datasets multimodales: calculo de similitud imagen-texto para descartar pares mal alineados en pipelines de curacion de datos en ingles.
- Sistemas de recomendacion visual: generacion de embeddings de producto y de descripcion textual para busqueda y similitud en un mismo espacio.
- Prototipado en entornos con recursos limitados: el menor tamaño del embedding de texto reduce el peso en disco y la memoria de carga frente al modelo base, util para pruebas en maquinas de desarrollo.
- Deduplicacion de imagenes por similitud: uso de embeddings de imagen para agrupar elementos visualmente cercanos en grandes colecciones.
- Investigacion sobre recorte de vocabulario: comparacion de este derivado con el modelo base para estudiar el impacto del trimming en tareas de retrieval y clasificacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 79 millones de parametros en fp32 el modelo ocupa aproximadamente 0,3 GB, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; RTX 3060, RTX 4090, A100 o H100 son suficientes y sobredimensionadas para el tamaño del modelo.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna e incluso en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: carga directa con transformers y safetensors; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (orientados a modelos generativos).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| MarBad/metaclip-2-worldwide-m16-384-eng-4096-fineweb-2 | 79.010.304 | no disponible | no disponible | Derivado con vocabulario recortado a 4.096 tokens |
| facebook/metaclip-2-worldwide-m16-384 | no disponible en la informacion | no disponible | no disponible | Modelo base, vocabulario completo |
| CLIP ViT-L/14 (OpenAI) | no disponible en la informacion | no disponible | no disponible | Referencia de la familia CLIP |

No se dispone de datos de rendimiento comparado en la informacion proporcionada.

## Limitaciones y advertencias

- El vocabulario recortado a 4.096 tokens implica que cualquier texto con tokens fuera de ese conjunto no puede representarse correctamente; el comportamiento en esos casos no esta documentado.
- El recorte se baso en fineweb-2 en ingles, por lo que el rendimiento en otros idiomas puede degradarse de forma significativa.
- Es un modelo de embeddings, no generativo: no produce texto ni responde a instrucciones.
- Riesgo de sesgos heredados del modelo base y del corpus de entrenamiento de MetaCLIP 2; no se documentan evaluaciones de sesgo en este derivado.
- Licencia no disponible: debe verificarse la licencia del modelo base antes de cualquier uso comercial.
- El repositorio tiene 0 descargas y 0 likes, sin validacion externa de su calidad o fidelidad respecto al modelo base.
- La model card esta en frances y es muy breve; no hay documentacion sobre tokenizador, preprocesado ni evaluacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MarBad/metaclip-2-worldwide-m16-384-eng-4096-fineweb-2
- Modelo base: https://huggingface.co/facebook/metaclip-2-worldwide-m16-384
