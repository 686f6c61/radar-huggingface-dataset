# alphaedge-ai/siglip2-base-patch16-512-spa-32768

## Resumen

`siglip2-base-patch16-512-spa-32768` es una version recortada (trimmed) del codificador vision-lenguaje `google/siglip2-base-patch16-512`, publicada por `alphaedge-ai` y optimizada para espanol mediante reduccion del vocabulario. El modelo conserva la arquitectura SigLIP 2 original (pares de torres de vision y texto con atencion por parches de 16x16 y resolucion de 512x512), pero reduce el vocabulario de 256.000 a 32.768 tokens, lo que supone un 87,20% menos de entradas en el embedding de texto y un 45,62% menos de parametros totales (de 375.823.874 a 204.381.698).

La relevancia practica esta en el ahorro de memoria y almacenamiento: el repositorio ocupa 0,8 GB y el modelo puede ejecutarse en GPU de consumo para tareas de clasificacion de imagenes zero-shot y similitud texto-imagen. La contrapartida es que solo se garantiza un rendimiento razonable en espanol, ya que los tokens poco frecuentes en ese idioma fueron eliminados del vocabulario durante el procedimiento de trimming.

El modelo se distribuye bajo licencia Apache 2.0, en formato safetensors, con integracion directa en `sentence-transformers` y en el pipeline `zero-shot-image-classification` de Transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SigLIP 2 (par de torres vision-lenguaje, transformer con atencion por parches patch16) |
| Parametros totales | 204.381.698 (original: 375.823.874) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de embeddings, no generativo) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion no especificada por el autor) |
| Idiomas soportados | es (espanol) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Tamano del vocabulario | 32.768 tokens (original: 256.000) |
| Resolucion de imagen | 512 x 512 (patch 16) |
| Pipeline | zero-shot-image-classification |
| Libreria | sentence-transformers |
| Tamano del repositorio | 0,8 GB |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura SigLIP 2 de Google, un codificador vision-lenguaje de dos torres con atencion por parches de 16x16 sobre imagenes de 512x512. SigLIP 2 introduce mejoras sobre SigLIP original en comprension semantica, localizacion y caracteristicas densas, segun el paper arXiv:2502.14786. No es un modelo generativo: produce embeddings conjuntos de imagen y texto que permiten calcular similitudes y realizar clasificacion zero-shot.

El procedimiento de trimming, descrito en el blog de Hugging Face "Introduction to Trimming", reduce el vocabulario del tokenizador y de la matriz de embeddings de texto. Para seleccionar los 32.768 tokens finales se utilizaron 200.000 textos en espanol del dataset `lbourdois/fineweb-2-trimming`. El autor indica que el modelo recortado deberia comportarse de forma similar al original en espanol, con una huella de memoria mucho menor, pero que puede degradarse en otros idiomas. No se detallan en la informacion disponible datos sobre reentrenamiento posterior, ajuste fino, RLHF ni composicion completa del dataset de entrenamiento original de SigLIP 2.

## Capacidades

- Clasificacion de imagenes zero-shot mediante etiquetas candidatas en espanol.
- Calculo de similitud texto-imagen (embeddings conjuntos) con `sentence-transformers`.
- Recuperacion multimodal imagen-texto (image retrieval y text retrieval) en espanol.
- Generacion de embeddings de imagen y de texto para busqueda semantica.
- Soporte de inferencia por lotes a traves de los metodos `encode` y `similarity`.
- Capacidad multilingue limitada: el autor advierte que el rendimiento puede no ser bueno fuera del espanol.
- No dispone de generacion de texto, razonamiento, codigo, tool calling ni modo de pensamiento (es un codificador, no un modelo generativo).

## Casos de uso

- Clasificacion automatica de imagenes en catalogos en espanol: usar el pipeline `zero-shot-image-classification` con etiquetas candidatas en castellano para etiquetar productos, fotos o contenidos sin entrenamiento adicional.
- Moderacion de contenido visual: comparar imagenes entrantes con descripciones textuales de categorias prohibidas en espanol y puntuar la similitud para activar revisiones.
- Busqueda semantica multimodal en espanol: indexar embeddings de imagen y texto con `sentence-transformers` y recuperar imagenes relevantes a partir de consultas en castellano.
- Organizacion de archivos fotograficos: generar embeddings de imagenes y agruparlas por similitud con descripciones textuales en espanol para etiquetado automatico.
- Filtrado de datasets de vision: puntuar pares imagen-texto en espanol para detectar ejemplos mal etiquetados o fuera de dominio antes de entrenar otros modelos.
- Sistemas de recomendacion visual: calcular similitud entre imagenes de productos y descripciones textuales en espanol para sugerir articulos relacionados.
- Deteccion de duplicados y near-duplicates: usar los embeddings de imagen para identificar imagenes casi identicas en bases de datos grandes con un modelo de 0,8 GB.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo aporta estadisticas de reduccion de vocabulario y de parametros (87,20% y 45,62% respectivamente) y afirma que el rendimiento deberia ser similar al original en espanol, sin cifras concretas.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,8-1,6 GB en precision completa (fp32) para los 204 millones de parametros; en fp16/bf16 alrededor de 0,4-0,8 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona en RTX 3060, RTX 4090, A100, H100 y similares.
- Cabe en GPU de consumo: si, incluidas GTX 1650, RTX 3050 y superiores.
- Opciones de despliegue: `sentence-transformers`, pipeline de Transformers, y exportacion a ONNX o cuantizacion posterior con herramientas estandar (no especificadas por el autor).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Contexto / resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `alphaedge-ai/siglip2-base-patch16-512-spa-32768` | 204.381.698 | 32.768 | 512x512 | apache-2.0 | Hugging Face |
| `google/siglip2-base-patch16-512` | 375.823.874 | 256.000 | 512x512 | apache-2.0 | Hugging Face |
| Otros modelos SigLIP 2 recortados para espanol | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa directa disponible es con el modelo base original: el recortado reduce un 45,62% los parametros y un 87,20% el vocabulario, a cambio de perder cobertura multilingue. No se han encontrado en la informacion proporcionada otros modelos comparables de la misma categoria con datos verificables.

## Limitaciones y advertencias

- El recorte de vocabulario elimina tokens poco frecuentes en espanol, por lo que el rendimiento en otros idiomas puede degradarse notablemente.
- No es un modelo generativo: no produce texto, codigo ni razonamiento; solo embeddings y puntuaciones de similitud.
- Riesgo de alucinacion no aplica en el sentido generativo, pero si existe riesgo de clasificaciones erroneas en zero-shot cuando las etiquetas candidatas son ambiguas o el dominio de imagen esta poco representado.
- No se han publicado benchmarks que verifiquen la afirmacion del autor de que el rendimiento es similar al modelo original en espanol.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base `google/siglip2-base-patch16-512` y del dataset `lbourdois/fineweb-2-trimming`.
- El modelo se creo en marzo de 2026 y se actualizo en diciembre de 2026; no hay historial de versiones detallado en la informacion disponible.
- Para produccion, conviene validar el rendimiento en el dominio concreto antes de sustituir al modelo original, especialmente si se manejan textos con terminologia tecnica o extranjerismos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/siglip2-base-patch16-512-spa-32768
- Modelo base: https://huggingface.co/google/siglip2-base-patch16-512
- Dataset de trimming: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog "Introduction to Trimming": https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper SigLIP 2: https://arxiv.org/abs/2502.14786
