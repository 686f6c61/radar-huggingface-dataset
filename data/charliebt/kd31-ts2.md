# CharlieBT/kd31-ts2

## Resumen

CharlieBT/kd31-ts2 es un modelo de la familia Gemma 4 (tag `gemma4` en Hugging Face), afinado a partir de `danyloooah/reax-g2-soup2`, que a su vez es un fine-tune derivado de un modelo base Gemma. El repositorio lo publica el usuario CharlieBT y esta etiquetado con el pipeline `text-classification`, aunque sus tags incluyen tambien `image-text-to-text`, lo que sugiere que el modelo conserva la torre de vision multimodal del Gemma original y que se ha especializado en una tarea de clasificacion de texto.

Con 31.273.088.876 parametros (aproximadamente 31,3 mil millones) y un peso de repositorio de 62,6 GB, se trata de un modelo de gran tamano, no apto para GPU de consumo en precision completa. La licencia es Apache 2.0, lo que permite uso comercial sin restricciones adicionales mas alla de las obligatorias de atribucion, aunque el acceso al repositorio esta restringido (gated) y requiere aceptar condiciones en Hugging Face.

La relevancia de esta ficha es limitada: el modelo tiene un uso muy bajo (19 descargas, 0 likes), no publica model card con detalles de entrenamiento, no declara idiomas soportados y no ofrece resultados de benchmarks. Se trata, por tanto, de un fine-tune de nicho sobre una base Gemma, y cualquier evaluacion en produccion deberia hacerse con cautela y validacion propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only multimodal (familia Gemma 4, segun tag `gemma4`) |
| Parametros totales | 31.273.088.876 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (repo en safetensors; no se publican GGUF ni cuantizaciones oficiales) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Acceso | restringido (gated), requiere aceptar condiciones |
| Libreria | transformers |
| Pipeline declarado | text-classification |
| Modelo base | danyloooah/reax-g2-soup2 |
| Tamano del repositorio | 62,6 GB |

## Arquitectura y entrenamiento

El tag `gemma4` y el tag `image-text-to-text` indican que el modelo parte de una arquitectura Gemma 4 con capacidad multimodal de entrada (imagen y texto), es decir, un transformer decoder-only con una torre de vision acoplada. El pipeline declarado es `text-classification`, lo que sugiere que la cabeza de generacion se ha sustituido o reutilizado para producir logits de clasificacion sobre secuencias de texto. No se dispone de informacion sobre la configuracion exacta de capas, dimensiones ocultas, cabezas de atencion ni ventana de contexto.

No hay informacion publica sobre el dataset de entrenamiento, el numero de tokens utilizados, la composicion del corpus, ni sobre si se aplicaron tecnicas de RLHF, DPO o SFT. El modelo base `danyloooah/reax-g2-soup2` sugiere un proceso de "model soup" (promediado de pesos de varios fine-tunes), pero no se detalla en la informacion disponible. Tampoco se documentan innovaciones tecnicas como decodificacion especulativa, atencion lineal o modos de razonamiento extendido.

## Capacidades

- Clasificacion de texto: el pipeline declarado es `text-classification`, por lo que la salida esperada son etiquetas o distribuciones de probabilidad sobre clases.
- Procesamiento multimodal de entrada: el tag `image-text-to-text` indica que el modelo puede recibir imagenes junto con texto, aunque la tarea afinada sea de clasificacion.
- Generacion de texto: al derivar de un modelo Gemma, conserva la capacidad generativa del backbone, aunque no se documenta su calidad tras el fine-tune.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles (no se declaran idiomas).
- Capacidades especiales (thinking mode, vision, audio): vision probable por el tag `image-text-to-text`; thinking mode y audio no disponibles.

## Casos de uso

- Clasificacion de documentos en pipelines de ingestion: el modelo puede etiquetar textos entrantes (por ejemplo, tipos de incidencia, categorias de soporte o clases de contenido) dentro de un sistema ETL, aprovechando su pipeline `text-classification`.
- Moderacion de contenido textual: uso como clasificador de politicas en plataformas, con validacion previa sobre un conjunto etiquetado propio, dado que no se publican metricas de rendimiento.
- Enrutamiento de tickets de soporte: clasificar consultas de clientes en categorias para derivarlas al equipo adecuado, con la ventaja de que el modelo base Gemma maneja contexto amplio (aunque la longitud exacta no esta documentada).
- Analisis de imagenes con texto asociado: al conservar la entrada `image-text-to-text`, puede clasificar pares imagen-texto (por ejemplo, publicaciones en redes sociales con caption) en categorias predefinidas.
- Etiquetado asistido para anotacion de datasets: usar el modelo como preanotador en un flujo de human-in-the-loop, revisando manualmente las predicciones antes de incorporarlas al corpus de entrenamiento.
- Investigacion academica sobre fine-tuning de Gemma: servir como punto de partida o referencia para estudiar el comportamiento de fine-tunes de clasificacion sobre bases multimodales de 31B.
- Clasificacion de imagenes medicas o tecnicas con contexto textual: en dominios donde la imagen y el texto deben evaluarse conjuntamente, siempre con validacion clinica o tecnica independiente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp16/bf16): aproximadamente 62,5 GB solo para pesos, mas overhead de activaciones y KV cache; en la practica se necesitan 70-80 GB o mas.
- VRAM estimada con cuantizacion de 8 bits: alrededor de 31-35 GB, viable en una A100 40 GB o H100 40 GB.
- VRAM estimada con cuantizacion de 4 bits: alrededor de 16-18 GB, podria caber en una RTX 4090 (24 GB) o RTX 3090 (24 GB), siempre que se genere una cuantizacion propia (no se publican GGUF oficiales).
- GPU recomendadas: A100 80 GB, H100 80 GB o multi-GPU para precision completa; A100 40 GB o H100 40 GB para 8 bits.
- GPU de consumo: posible en RTX 4090 o RTX 3090 solo con cuantizacion de 4 bits y sin garantias de latencia.
- Opciones de despliegue: transformers (libreria declarada); vLLM, TGI, llama.cpp u Ollama no estan confirmados para esta arquitectura concreta y requeririan conversion de pesos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Acceso | Notas |
|---|---|---|---|---|---|
| CharlieBT/kd31-ts2 | 31,3 B | no disponible | Apache 2.0 | gated | Fine-tune de clasificacion sobre base Gemma 4 |
| Gemma 2 27B (referencia de familia) | 27 B | 8 K tokens (segun version) | Gemma license | abierto | Modelo generativo de referencia de Google DeepMind |
| Qwen2.5 32B | 32,5 B | 128 K tokens | Apache 2.0 | abierto | Alternativa generativa de gran contexto |
| Llama 3.1 70B | 70 B | 128 K tokens | Llama license | abierto | Mayor escala, requiere mas VRAM |

La comparacion es orientativa: no se dispone de datos de rendimiento del modelo evaluado, y las alternativas son modelos generativos, no clasificadores especializados. Cualquier eleccion deberia basarse en una evaluacion propia sobre el conjunto de datos objetivo.

## Limitaciones y advertencias

- Ausencia de model card detallada: no se documentan datos de entrenamiento, hiperparametros, composicion del corpus ni proceso de alineacion.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad en clasificacion ni en generacion.
- Idiomas no declarados: no se puede asumir soporte multilingue sin validacion.
- Riesgo de alucinacion: aunque la tarea sea de clasificacion, el backbone generativo puede producir salidas inconsistentes si se usa fuera del pipeline previsto.
- Sesgos desconocidos: al no documentarse el dataset de fine-tune, no es posible evaluar sesgos de genero, raza, idioma o dominio.
- Acceso restringido: el repositorio es gated, lo que anade friccion a la reproducibilidad y a la integracion en CI/CD.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base `danyloooah/reax-g2-soup2` y de la familia Gemma original, que pueden imponer terminos adicionales.
- Tamano elevado: 62,6 GB de pesos y 31,3 B de parametros implican costes de inferencia significativos; no es adecuado para despliegues en edge.
- Falta de cuantizaciones oficiales: obliga a generar GGUF o AWQ propias, con el riesgo de degradacion no medida.
- Uso en produccion no recomendado sin validacion previa: la combinacion de acceso gated, ausencia de metricas y bajo numero de descargas desaconseja su adopcion directa sin una evaluacion exhaustiva.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/CharlieBT/kd31-ts2
- Modelo base: https://huggingface.co/danyloooah/reax-g2-soup2
