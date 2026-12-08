# MarBad/siglip2-so400m-patch16-512-eng-4096-fineweb-2

## Resumen

`siglip2-so400m-patch16-512-eng-4096-fineweb-2` es un derivado de `google/siglip2-so400m-patch16-512`, el modelo de vision-lenguaje contrastivo SigLIP 2 de Google. Lo desarrolla el usuario MarBad y su unica modificacion respecto a la base es la reduccion del vocabulario del tokenizer de texto a 4096 tokens, seleccionados por frecuencia de aparicion en el corpus fineweb-2 en ingles. El resto de pesos del modelo se mantiene identico al original.

La motivacion es de eficiencia: al recortar el vocabulario del componente de texto se reduce el tamano de la matriz de embeddings y de la cabeza de proyeccion, lo que disminuye ligeramente el numero de parametros y el coste de memoria en inferencia. El modelo conserva la arquitectura y el comportamiento de SigLIP 2, con 846 millones de parametros totales y un encoder de vision con parches de 16x16 a resolucion 512x512.

Es relevante para quienes despliegan SigLIP 2 en tareas de recuperacion imagen-texto o clasificacion zero-shot en ingles y quieren recortar el footprint del tokenizer. No obstante, el recorte de vocabulario limita la cobertura lexica y degrada el comportamiento en textos fuera del dominio de fineweb-2 o en idiomas distintos del ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SigLIP 2 (transformer dual vision-lenguaje, contrastivo) |
| Parametros totales | 846.362.290 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin variantes GGUF publicadas) |
| Idiomas soportados | ingles (vocabulario recortado sobre fineweb-2 en ingles) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Tamano del repo | 3.4 GB |
| Resolucion de vision | 512x512, parches 16x16 |
| Vocabulario de texto | 4096 tokens (recortado) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de `google/siglip2-so400m-patch16-512`: un par de encoders transformer, uno de vision con parches de 16x16 sobre imagenes de 512x512 y otro de texto, entrenados con un objetivo contrastivo tipo SigLIP (sigmoide en lugar de softmax sobre la matriz de similitudes). No se ha reentrenado el modelo; la model card indica explicitamente que "el resto del modelo es identico a la base".

La unica intervencion es el recorte del vocabulario de texto a 4096 tokens elegidos por frecuencia en fineweb-2 en ingles. El tokenizer pasa el texto a minusculas, igual que en el entrenamiento original de SigLIP 2. Segun el autor, los textos cuyos tokens quedan enteramente cubiertos por el vocabulario recortado producen exactamente los mismos vectores que el modelo base; los tokens eliminados se mapean presumiblemente a un token de reserva, aunque la model card no detalla ese mecanismo. No se documentan datos de entrenamiento adicionales, RLHF ni procesos de alineacion.

## Capacidades

- Recuperacion imagen-texto (image-text retrieval) mediante embeddings contrastivos.
- Clasificacion zero-shot de imagenes usando prompts de texto en ingles.
- Generacion de embeddings multimodales para busqueda semantica y deduplicacion.
- Emparejamiento imagen-caption en pipelines de curacion de datos.
- Capacidades multilingues: limitadas al ingles por el recorte de vocabulario.
- Tool calling / function calling: no disponible (no es un modelo generativo de instrucciones).
- Razonamiento multi-paso o agentes: no disponible.
- Modo thinking, vision generativa o audio: no disponible.

## Casos de uso

- Busqueda visual en ingles: indexar un catalogo de imagenes con el encoder de vision y consultar con texto en ingles; el vocabulario recortado cubre el lexico comun de fineweb-2.
- Clasificacion zero-shot de imagenes en produccion: definir categorias con prompts cortos en ingles y puntuar cada imagen por similitud, sin necesidad de entrenamiento adicional.
- Filtrado y curacion de datasets: puntuar pares imagen-texto para descartar captions mal alineados antes de entrenar otros modelos.
- Deduplicacion semantica de imagenes: comparar embeddings de vision para detectar duplicados o near-duplicates en repositorios grandes.
- Moderacion de contenido asistida: combinar similitud imagen-texto con listas de prompts para marcar contenido potencialmente sensible.
- Prototipado de sistemas multimodal RAG: usar los embeddings como recuperador de imagenes que alimenten a un modelo generativo aparte.
- Despliegue con restricciones de memoria: el recorte de vocabulario reduce el tamano de la matriz de embeddings de texto, util en entornos con VRAM ajustada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de recuperacion, zero-shot ni comparaciones numericas con el modelo base.

## Requisitos de hardware

- VRAM estimada: en fp16, unos 1.7 GB para los 846 M de parametros mas overhead de activaciones; en fp32, unos 3.4 GB.
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM (RTX 3060, RTX 4060, RTX 4090); A100/H100 no son necesarias para inferencia.
- Cabe en GPU consumer: si, en la mayoria de tarjetas modernas con 4-8 GB.
- Opciones de despliegue: transformers con safetensors; no hay variantes GGUF ni soporte documentado en llama.cpp u Ollama (no es un modelo de lenguaje generativo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| siglip2-so400m-patch16-512-eng-4096-fineweb-2 | 846 M | no disponible | ingles | no disponible | Hugging Face |
| google/siglip2-so400m-patch16-512 | ~878 M (vocabulario completo) | no disponible | multilingue | no disponible | Hugging Face |
| SigLIP (v1) so400m-patch14-384 | ~877 M | no disponible | multilingue | Apache 2.0 (segun version) | Hugging Face |
| CLIP ViT-L/14 | ~428 M | 77 tokens | multilingue | MIT (segun version) | Hugging Face |

La comparativa con SigLIP 2 base es la mas directa: mismo encoder, vocabulario de texto reducido de aproximadamente 250 000 tokens a 4096, con la consiguiente perdida de cobertura lexica y de capacidades multilingues.

## Limitaciones y advertencias

- El recorte de vocabulario degrada el rendimiento en textos con palabras poco frecuentes en fineweb-2 y en cualquier idioma distinto del ingles.
- Los textos que contienen tokens eliminados no producen los mismos embeddings que el modelo base, lo que puede introducir sesgos silenciosos en recuperacion.
- Riesgo de alucinacion: no aplica en sentido generativo, pero la similitud contrastiva puede asignar puntuaciones altas a pares mal alineados.
- Licencia no declarada: verificar los terminos de `google/siglip2-so400m-patch16-512` antes de uso comercial.
- Modelo con 0 descargas y 0 likes: sin validacion de la comunidad ni evidencia de robustez en produccion.
- Sin benchmarks publicados: no hay garantia cuantitativa de que el recorte preserve la calidad del modelo base.
- No es un modelo generativo: no soporta instrucciones, tool calling ni agentes.

## Enlaces

- Hugging Face: https://huggingface.co/MarBad/siglip2-so400m-patch16-512-eng-4096-fineweb-2
- Modelo base: https://huggingface.co/google/siglip2-so400m-patch16-512
