# MarBad/metaclip-2-worldwide-s16-384-eng-32768-fineweb-2

## Resumen

MarBad/metaclip-2-worldwide-s16-384-eng-32768-fineweb-2 es una variante con vocabulario reducido del modelo multimodal MetaCLIP 2 Worldwide de Meta (facebook/metaclip-2-worldwide-s16-384). El autor, MarBad, ha recortado el vocabulario del codificador de texto a 32.768 tokens, seleccionando aquellos que aparecen con mayor frecuencia en el corpus fineweb-2 para el idioma ingles. El resto de los pesos permanece identico al modelo base.

MetaCLIP 2 es un modelo de alineacion imagen-texto (vision-language contrastivo) de tipo CLIP, con un encoder de vision ViT-S/16 (patch de 16x16) y resolucion de entrada de 384x384. Con 56 millones de parametros totales, esta pensado para tareas de recuperacion multimodal, clasificacion zero-shot y generacion de embeddings conjuntos imagen-texto, no para generacion de lenguaje.

La relevancia de esta variante es practica: al reducir el vocabulario del tokenizer se disminuye el tamano de la matriz de embeddings de texto y se acelera la tokenizacion e inferencia del encoder textual, manteniendo exactamente los mismos vectores para aquellos textos cuyos tokens estan cubiertos por el vocabulario recortado. Es un experimento de eficiencia, no un modelo nuevo entrenado desde cero.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CLIP contrastivo imagen-texto (ViT-S/16 para vision y transformer para texto) |
| Parametros totales | 56.013.696 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el modelo base usa contexto de texto corto, tipicamente 77 tokens, no confirmado en la informacion) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF/ONNX) |
| Idiomas soportados | ingles (vocabulario construido sobre fineweb-2 en ingles); el modelo base es worldwide, pero esta variante solo cubre tokens ingleses |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de MetaCLIP 2: un par de encoders, uno visual basado en Vision Transformer con patch de 16x16 y resolucion 384, y otro textual transformer, entrenados con un objetivo contrastivo de similitud imagen-texto (estilo CLIP). El modelo base fue entrenado por Meta sobre datos a escala web con un proceso de curacion de datos, pero los detalles de composicion del dataset, numero de tokens de entrenamiento y uso de RLHF no estan disponibles en la informacion proporcionada.

Esta variante concreta no reentrena el modelo: toma los pesos de facebook/metaclip-2-worldwide-s16-384 y sustituye el vocabulario del tokenizer por uno de 32.768 tokens seleccionados por frecuencia en fineweb-2 (ingles). Como consecuencia, la matriz de embeddings de texto se recorta a las filas correspondientes a los tokens conservados, y el resto de pesos queda intacto. La model card afirma que los textos completamente cubiertos por el nuevo vocabulario producen exactamente los mismos vectores que el modelo base; los textos con tokens fuera del vocabulario recortado no pueden representarse de forma equivalente.

## Capacidades

- Generacion de embeddings conjuntos imagen-texto para busqueda y recuperacion multimodal.
- Clasificacion zero-shot de imagenes mediante prompts textuales.
- Similitud imagen-texto para filtrado, deduplicacion y curacion de datasets.
- Extraccion de caracteristicas visuales con ViT-S/16 a 384x384.
- Tokenizacion de texto en ingles con un vocabulario reducido de 32.768 tokens.
- No soporta generacion de texto, tool calling, agentes ni razonamiento multi-paso: es un modelo contrastivo, no un LLM.
- No se documentan capacidades de vision generativa, audio ni modo thinking.

## Casos de uso

- Busqueda de imagenes por texto en ingles: se generan embeddings de las imagenes con el encoder visual y del texto de consulta con el encoder textual recortado, y se ordenan por similitud coseno; el vocabulario ingles reducido es adecuado para consultas en ese idioma.
- Etiquetado zero-shot de catalogos de imagenes: se construyen prompts por clase y se asigna la clase con mayor similitud, util para triage rapido sin entrenamiento especifico.
- Curacion y deduplicacion de datasets multimodales: se calculan embeddings para detectar pares imagen-texto duplicados o mal alineados antes de entrenar otros modelos.
- Filtrado de contenido en pipelines de datos: se descartan imagenes cuyo texto asociado no supera un umbral de similitud, reduciendo ruido en corpus de entrenamiento.
- Prototipado de sistemas de recomendacion visual: se indexan embeddings de productos y se recuperan por descripcion textual en ingles.
- Despliegue ligero en entornos con recursos limitados: al tener 56 millones de parametros y un vocabulario de texto reducido, el modelo cabe en GPU de consumo y permite inferencia por lotes en CPU para tareas de embeddings.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en precision completa (56 millones de parametros en fp32 ocupan unos 224 MB); en fp16 alrededor de 112 MB, mas memoria para activaciones.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM, incluidas RTX 3060, RTX 4090, A100 o H100 para lotes grandes.
- Cabe en GPU de consumo y en CPU para inferencia por lotes pequenos.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp u Ollama; al ser un modelo CLIP, lo habitual es cargarlo con transformers o con librerias de embeddings multimodales.
- Latencia y throughput: no disponibles en la informacion proporcionada; la reduccion de vocabulario deberia disminuir ligeramente el coste del encoder textual, pero no se aportan mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| MarBad/metaclip-2-worldwide-s16-384-eng-32768-fineweb-2 | 56 M | no disponible | no disponible | Hugging Face (0 descargas) |
| facebook/metaclip-2-worldwide-s16-384 | no disponible en la informacion | no disponible | no disponible | Hugging Face (modelo base) |
| CLIP ViT-B/32 de OpenAI | no disponible en la informacion | no disponible | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- El vocabulario recortado solo cubre tokens frecuentes en ingles de fineweb-2; textos con tokens fuera de ese conjunto no se representan de forma equivalente al modelo base.
- No es un modelo generativo: no sirve para chat, codigo ni razonamiento.
- Riesgo de alucinacion en el sentido de asignaciones erroneas en clasificacion zero-shot cuando los prompts no se ajustan al vocabulario conservado.
- La licencia no esta disponible, por lo que no puede confirmarse el uso comercial; conviene verificar la licencia del modelo base de Meta antes de desplegarlo.
- Modelo con 0 descargas y 0 likes: no hay validacion comunitaria ni evidencia de calidad mas alla de la afirmacion del autor.
- La model card esta en frances y es muy escueta; no documenta el proceso exacto de seleccion de tokens ni los criterios de evaluacion.
- Al ser una modificacion no oficial del modelo base, no cuenta con el respaldo de Meta.

## Enlaces

- Hugging Face: https://huggingface.co/MarBad/metaclip-2-worldwide-s16-384-eng-32768-fineweb-2
- Modelo base: https://huggingface.co/facebook/metaclip-2-worldwide-s16-384
