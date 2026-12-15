# alphaedge-ai/siglip2-so400m-patch16-512-sin-16384

## Resumen

`siglip2-so400m-patch16-512-sin-16384` es una version podada (trimmed) del codificador vision-lenguaje `google/siglip2-so400m-patch16-512`, publicada por `alphaedge-ai`. El modelo reduce el vocabulario original de 256.000 tokens a 16.384 (una reduccion del 93,60%) para optimizar su uso en sinhala, lo que se traduce en un modelo un 24,29% mas pequeno: pasa de 1.136.555.698 a 860.518.066 parametros. El repo ocupa 3,4 GB en formato safetensors y se distribuye bajo licencia Apache 2.0.

La poda se realizo mediante la tecnica de *trimming* documentada por Hugging Face, usando 200.000 textos del dataset `lbourdois/fineweb-2-trimming` para identificar los tokens relevantes del sinhala. Al eliminar del vocabulario los tokens poco frecuentes en ese idioma, el modelo mantiene el comportamiento del original para tareas de clasificacion de imagenes zero-shot y similitud texto-imagen en sinhala, pero pierde cobertura para otros idiomas.

Es relevante porque demuestra una via practica de reducir huella de memoria y tamano de pesos en codificadores multimodales sin reentrenar, algo util en despliegues con recursos limitados y en escenarios multilingues de nicho. El pipeline declarado es `zero-shot-image-classification` y la libreria es `sentence-transformers`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SigLIP 2 (codificador vision-lenguaje, ViT + encoder de texto) |
| Parametros totales | 860.518.066 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de embeddings, no generativo) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion no documentada) |
| Idiomas soportados | si (sinhala) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Tamano del repo | 3,4 GB |
| Vocabulario | 16.384 tokens (original: 256.000) |
| Modelo base | google/siglip2-so400m-patch16-512 |
| Libreria | sentence-transformers |
| Pipeline | zero-shot-image-classification |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura SigLIP 2 del checkpoint base `google/siglip2-so400m-patch16-512`, un codificador vision-lenguaje con backbone ViT de tamano "so400m" y patch de 16x16 a resolucion 512. SigLIP 2 introduce mejoras sobre SigLIP original en comprension semantica, localizacion y caracteristicas densas, segun el paper arXiv:2502.14786. No es un modelo generativo: produce embeddings de imagen y de texto en un espacio comun, aptos para clasificacion zero-shot y similitud texto-imagen.

El entrenamiento del modelo base no se detalla en la informacion disponible. La intervencion especifica de este checkpoint es el *trimming* del vocabulario: se usaron 200.000 textos del dataset `lbourdois/fineweb-2-trimming` para minar los tokens relevantes en sinhala y recortar el vocabulario de 256.000 a 16.384 tokens. Esto reduce el numero de parametros en un 24,29% y el tamano del repo a 3,4 GB. No se indica si hubo reentrenamiento posterior a la poda ni ajuste fino adicional.

## Capacidades

- Clasificacion de imagenes zero-shot con etiquetas candidatas en sinhala.
- Generacion de embeddings de imagen y de texto en un espacio compartido (similitud texto-imagen).
- Recuperacion y ranking texto-imagen mediante similitud coseno.
- Soporte de la API de `sentence-transformers` (`encode`, `similarity`).
- Uso via `transformers` con el pipeline `zero-shot-image-classification`.
- Capacidad multilingue limitada: el vocabulario recortado esta optimizado para sinhala; el rendimiento en otros idiomas puede degradarse.
- No dispone de generacion de texto, tool calling, agentes ni modo de razonamiento (es un codificador, no un LLM).

## Casos de uso

- Clasificacion automatica de imagenes en sinhala: etiquetar fotos de producto, documentos escaneados o contenido de redes con etiquetas candidatas escritas en sinhala, usando el pipeline zero-shot sin entrenar un clasificador especifico.
- Busqueda multimodal en sinhala: indexar un catalogo de imagenes con embeddings y recuperar por consultas de texto en sinhala gracias al espacio compartido de embeddings.
- Moderacion de contenido visual: comparar imagenes contra un conjunto de etiquetas de categorias sensibles en sinhala para filtrar contenido en plataformas locales.
- Organizacion de archivos y bibliotecas de imagenes: agrupar y etiquetar automaticamente imagenes por similitud texto-imagen en aplicaciones de gestion documental orientadas a usuarios de sinhala.
- Sistemas de recomendacion visual: calcular similitud entre imagenes y descripciones textuales en sinhala para sugerir productos o contenidos relacionados.
- Despliegue en entornos con recursos limitados: al ser un 24,29% mas pequeno que el original (860,5 M de parametros, repo de 3,4 GB), es adecuado para servir en infraestructura modesta o en el borde cuando solo se necesita sinhala.
- Investigacion en vision-lenguaje de bajos recursos: servir como punto de partida para experimentos de poda de vocabulario y evaluacion de impacto en idiomas de nicho.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta metricas de reduccion de tamano y vocabulario (vocabulario de 256.000 a 16.384 tokens, reduccion del 93,60%; parametros de 1.136.555.698 a 860.518.066, reduccion del 24,29%) y afirma que el modelo podado "deberia rendir de forma similar al original" en sinhala, sin cifras de evaluacion.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 860,5 M de parametros en safetensors (repo de 3,4 GB), la inferencia en fp32 rondaria los 3,4 GB de pesos mas overhead, y en fp16/bf16 aproximadamente 1,7 GB mas overhead.
- GPU recomendadas: no disponible en la informacion; por tamano, cabe en GPUs consumer de gama media-alta (por ejemplo, RTX 3060 12 GB o superiores) y en GPUs de datacenter (A100, H100) sin problema.
- Cabe en GPU consumer: si, previsiblemente en cualquier GPU con al menos 4-6 GB de VRAM en fp16, aunque no se documenta oficialmente.
- Opciones de despliegue: `transformers` (pipeline `zero-shot-image-classification`) y `sentence-transformers`. No se documentan opciones como vLLM, llama.cpp, Ollama o TGI (no aplican a un codificador de este tipo).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| alphaedge-ai/siglip2-so400m-patch16-512-sin-16384 | 860.518.066 | 16.384 | sinhala | apache-2.0 | Version podada para sinhala, 24,29% mas pequena |
| google/siglip2-so400m-patch16-512 | 1.136.555.698 | 256.000 | multilingue | no disponible en la informacion | Modelo base original, mayor cobertura idiomatica |
| Otros SigLIP 2 de menor tamano | no disponible | no disponible | multilingue | no disponible | No hay datos en la informacion proporcionada |

La comparativa detallada con alternativas de la misma categoria no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- El vocabulario recortado a 16.384 tokens esta optimizado para sinhala; el rendimiento en otros idiomas puede degradarse notablemente, segun advierte la propia model card.
- Al ser un codificador y no un modelo generativo, no produce texto ni razonamiento; solo embeddings y puntuaciones de similitud.
- Riesgo de alucinacion no aplica en el sentido clasico, pero la clasificacion zero-shot puede asignar etiquetas erroneas cuando las categorias candidatas no estan bien representadas en el vocabulario podado.
- No se han publicado benchmarks que validen la afirmacion de rendimiento similar al original en sinhala.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin restricciones copyleft, pero conviene revisar las obligaciones de la licencia del modelo base.
- No se documentan sesgos conocidos ni limitaciones de contexto (no aplica contexto en un codificador).
- Para produccion, verificar empiricamente el rendimiento en sinhala frente al modelo base antes de sustituirlo.

## Enlaces

- Hugging Face: https://huggingface.co/alphaedge-ai/siglip2-so400m-patch16-512-sin-16384
- Modelo base: https://huggingface.co/google/siglip2-so400m-patch16-512
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog de trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper SigLIP 2: https://arxiv.org/abs/2502.14786
