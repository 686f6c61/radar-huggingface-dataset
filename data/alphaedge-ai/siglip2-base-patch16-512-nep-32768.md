# alphaedge-ai/siglip2-base-patch16-512-nep-32768

## Resumen

`siglip2-base-patch16-512-nep-32768` es una version podada (trimmed) del codificador vision-lenguaje `google/siglip2-base-patch16-512`, desarrollada por el usuario `alphaedge-ai` y optimizada para el idioma nepalí. El modelo aplica la tecnica de trimming de vocabulario: reduce el tokenizador original de 256.000 tokens a 32.768, eliminando los tokens poco relevantes para el nepalí, lo que se traduce en una reduccion del 87,20 % en el tamano del vocabulario y del 45,62 % en el numero total de parametros (de 375.823.874 a 204.381.698).

La arquitectura subyacente es SigLIP 2, un codificador vision-lenguaje de tipo transformer con atencion sigmoidea, disenado para tareas de clasificacion de imagenes zero-shot y similitud texto-imagen. Al estar podado para nepalí, el modelo mantiene la funcionalidad del original pero con una huella de memoria mucho menor (repositorio de 0,8 GB), lo que facilita su despliegue en entornos con recursos limitados.

Su relevancia actual radica en que demuestra una via practica para adaptar modelos multimodales multilingues de gran vocabulario a idiomas de bajos recursos como el nepalí, reduciendo costes de almacenamiento e inferencia sin reentrenar desde cero. La licencia Apache 2.0 permite uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SigLIP 2 (transformer vision-lenguaje con atencion sigmoidea), patch 16, resolucion 512 |
| Parametros totales | 204.381.698 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el autor no documenta cuantizaciones GGUF/INT8) |
| Idiomas soportados | nepalí (ne) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de SigLIP 2, un codificador vision-lenguaje que combina un codificador de imagenes basado en Vision Transformer (ViT) con un codificador de texto transformer, entrenado con una funcion de perdida sigmoidea en lugar de softmax (de ahi el nombre SigLIP). El modelo base `google/siglip2-base-patch16-512` procesa imagenes de 512x512 con parches de 16x16 y fue entrenado por Google con un objetivo multilingue de alineacion imagen-texto.

La adaptacion realizada por `alphaedge-ai` no implica reentrenamiento completo: se aplica trimming de vocabulario, una tecnica que elimina del tokenizador los tokens no utilizados o poco frecuentes en el idioma objetivo. Segun la model card, se emplearon 29.721 textos del dataset `lbourdois/fineweb-2-trimming` para minar (identificar) los tokens relevantes en nepalí. El resultado es un vocabulario de 32.768 tokens frente a los 256.000 originales. No se documentan detalles sobre RLHF, DPO ni fases adicionales de ajuste.

## Capacidades

- Clasificacion de imagenes zero-shot: el modelo asigna probabilidades a etiquetas candidatas en nepalí para una imagen dada.
- Similitud texto-imagen: genera embeddings de imagen y de texto en un espacio compartido, permitiendo busqueda y recuperacion multimodal.
- Codificacion de imagenes y textos para tareas de retrieval y ranking.
- Capacidad multilingue limitada al nepalí tras el trimming; el rendimiento en otros idiomas puede degradarse.
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso ni modos de pensamiento (thinking).
- No es un modelo generativo de texto: es un codificador dual (vision-lenguaje).

## Casos de uso

- Clasificacion automatica de imagenes en nepalí: etiquetar fotos de productos, documentos o escenas con categorias escritas en nepalí, usando el pipeline de zero-shot-image-classification sin entrenamiento adicional.
- Busqueda multimodal en comercio electronico: indexar imagenes de productos y recuperarlas mediante consultas textuales en nepalí gracias a los embeddings compartidos.
- Moderacion de contenido visual: filtrar imagenes por categorias definidas en nepalí (por ejemplo, contenido sensible) con un modelo ligero de 0,8 GB desplegable en servidores modestos.
- Accesibilidad y organizacion de archivos: clasificar y etiquetar automaticamente bibliotecas de imagenes con descripciones en nepalí para usuarios locales.
- Sistemas de recomendacion visual: calcular similitud entre imagenes y descripciones textuales en nepalí para sugerir contenido relevante.
- Investigacion en vision-lenguaje para idiomas de bajos recursos: servir como punto de partida para experimentos de adaptacion de vocabulario y evaluacion de tecnicas de trimming.
- Clasificacion de imagenes medicas o agricolas en contextos nepaleses: etiquetar muestras visuales con categorias locales cuando no se dispone de modelos especificos entrenados para ese idioma.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,8-1,5 GB en precision completa (fp32/fp16) para los 204 millones de parametros, mas el overhead de procesamiento de imagenes de 512x512.
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM es suficiente (RTX 3060, RTX 4060, RTX 4090); tambien funciona en CPU para cargas ligeras.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna con 4 GB o mas.
- Opciones de despliegue: biblioteca `transformers` (pipeline de zero-shot-image-classification), `sentence-transformers` para embeddings; no se documentan formatos GGUF ni soporte en llama.cpp/Ollama por ser un modelo de vision.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| alphaedge-ai/siglip2-base-patch16-512-nep-32768 | 204.381.698 | no disponible | nepalí | Apache 2.0 | Version podada del SigLIP 2 base |
| google/siglip2-base-patch16-512 | 375.823.874 | no disponible | multilingue | Apache 2.0 | Modelo original, vocabulario de 256.000 tokens |
| SigLIP 2 base (otras variantes podadas) | variable | no disponible | segun idioma | Apache 2.0 | Misma tecnica de trimming aplicada a otros idiomas |

El modelo podado reduce un 45,62 % los parametros respecto al original de Google, a costa de perder cobertura multilingue fuera del nepalí. No se dispone de datos de rendimiento comparativo publicados.

## Limitaciones y advertencias

- El trimming elimina tokens no relevantes para el nepalí; el rendimiento en otros idiomas puede degradarse significativamente.
- Al ser un codificador y no un modelo generativo, no produce texto libre ni responde preguntas; solo genera embeddings y puntuaciones de similitud.
- No se han publicado benchmarks que validen la calidad tras el trimming; el rendimiento puede diferir del modelo original.
- Riesgo de sesgos heredados del modelo base y del dataset de minado (`lbourdois/fineweb-2-trimming`).
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y del dataset utilizado.
- No se documentan cuantizaciones ni formatos optimizados para despliegue en edge; el despliegue se limita a `transformers` y `sentence-transformers`.
- El numero de descargas (22) y likes (0) indica un modelo poco validado por la comunidad; usar con cautela en produccion sin evaluacion propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/siglip2-base-patch16-512-nep-32768
- Modelo base: https://huggingface.co/google/siglip2-base-patch16-512
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper SigLIP 2: https://arxiv.org/abs/2502.14786
