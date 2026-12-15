# alphaedge-ai/siglip2-large-patch16-512-kur-16384

## Resumen

`alphaedge-ai/siglip2-large-patch16-512-kur-16384` es una version podada (trimmed) del codificador vision-lenguaje SigLIP 2 Large de Google, optimizada para el idioma kurdo (codigo `ku`). El autor, alphaedge-ai, ha reducido el vocabulario original de 256.000 tokens a 16.384, lo que recorta el numero total de parametros un 27,81% (de 882.313.218 a 636.946.434), manteniendo la arquitectura y los pesos del modelo base `google/siglip2-large-patch16-512`.

El modelo no es un generador de texto, sino un codificador de doble torre (imagen y texto) pensado para tareas de clasificacion de imagenes zero-shot y similitud texto-imagen. Al eliminar los tokens poco frecuentes en kurdo, se obtiene un checkpoint mas ligero y con menor huella de memoria, adecuado para despliegues en entornos con recursos limitados o para aplicaciones centradas en contenido en kurdo.

Es relevante porque demuestra una tecnica practica de compresion de vocabulario (trimming) aplicada a un modelo multimodal moderno, publicada bajo licencia Apache 2.0 y con soporte directo en `sentence-transformers` y `transformers`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SigLIP 2 (codificador vision-lenguaje de doble torre, ViT con patch 16 y resolucion 512) |
| Parametros totales | 636.946.434 (frente a 882.313.218 del modelo original) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de embeddings, no generativo) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el tag `base_model:quantized` indica que es una version podada respecto al base) |
| Idiomas soportados | kurdo (`ku`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura SigLIP 2 Large con patch 16 y resolucion de entrada 512, un codificador de doble torre que proyecta imagenes y textos a un espacio de embeddings compartido. La innovacion principal de esta variante no es arquitectonica, sino de vocabulario: se ha aplicado la tecnica de trimming descrita en el blog de Hugging Face, que consiste en reducir el tamano del vocabulario del tokenizador eliminando los tokens menos relevantes para el idioma objetivo.

Para seleccionar los tokens se minaron 200.000 textos del conjunto `lbourdois/fineweb-2-trimming` en kurdo. El vocabulario resultante es de 16.384 tokens, un 93,60% menor que el original de 256.000. Los pesos del modelo se recortan en consecuencia, lo que reduce el numero de parametros y el tamano del repositorio (2,5 GB). No se informa de un reentrenamiento completo tras el recorte, por lo que el rendimiento depende de que los tokens eliminados fueran realmente poco usados en kurdo.

## Capacidades

- Clasificacion de imagenes zero-shot: permite asignar etiquetas candidatas en kurdo a una imagen sin entrenamiento adicional.
- Similitud texto-imagen: genera embeddings de imagen y de texto comparables en el mismo espacio.
- Recuperacion multimodal: busqueda de imagenes a partir de descripciones textuales en kurdo y viceversa.
- Codificacion de imagenes a resolucion 512 con patch 16.
- Soporte de `pipeline` de `transformers` para `zero-shot-image-classification`.
- Soporte de `SentenceTransformer` para calcular embeddings y similitudes.
- Capacidades multilingues limitadas: solo se garantiza el kurdo; el rendimiento en otros idiomas puede degradarse.
- No dispone de generacion de texto, tool calling, agentes ni modo de razonamiento (es un codificador, no un LLM).

## Casos de uso

- Clasificacion automatica de imagenes en kurdo: usar el pipeline de zero-shot para etiquetar fotos con categorias definidas por el usuario en kurdo, sin necesidad de entrenar un clasificador especifico.
- Busqueda visual en aplicaciones en kurdo: indexar un catalogo de imagenes con embeddings y recuperar resultados a partir de consultas textuales en kurdo.
- Moderacion de contenido: clasificar imagenes en categorias predefinidas (por ejemplo, contenido sensible) con etiquetas en kurdo, aprovechando la reduccion de memoria para desplegar en servidores modestos.
- Organizacion de archivos multimedia: etiquetar automaticamente bibliotecas de imagenes con descripciones en kurdo para facilitar su catalogacion.
- Sistemas de recomendacion visual: calcular similitud entre imagenes y descripciones textuales para sugerir contenido relevante en kurdo.
- Accesibilidad: generar descripciones o etiquetas en kurdo para imagenes en aplicaciones que asistan a usuarios con discapacidad visual.
- Investigacion en vision-lenguaje de bajos recursos: servir como punto de partida para experimentos con kurdo, aprovechando que el modelo es un 27,81% mas ligero que el original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 636.946.434 parametros, en precision completa (fp32) requeriria aproximadamente 2,5 GB de VRAM; en fp16/bf16, alrededor de 1,3 GB; en int8, en torno a 0,7 GB. Estas cifras son estimaciones basadas en el numero de parametros, no datos publicados por el autor.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para fp16; GPU de consumo como RTX 3060, RTX 4060 o superiores son suficientes. Para lotes grandes o mayor throughput, se recomiendan A100, H100 o L40S.
- Cabe en GPU de consumo: si, en la mayoria de GPU con 4 GB o mas de VRAM en fp16.
- Opciones de despliegue: `transformers` (pipeline), `sentence-transformers`, y potencialmente `vLLM` o `TGI` no estan documentados para este modelo; `llama.cpp` no aplica (no es un modelo GGUF de LLM).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alphaedge-ai/siglip2-large-patch16-512-kur-16384 | 636.946.434 | 16.384 | no disponible | Apache 2.0 | Hugging Face |
| google/siglip2-large-patch16-512 | 882.313.218 | 256.000 | no disponible | Apache 2.0 | Hugging Face |
| google/siglip2-base-patch16-512 | no disponible en la informacion | no disponible | no disponible | Apache 2.0 | Hugging Face |

El modelo comparado mas directo es el original de Google, del cual deriva: es un 27,81% mas pequeno y con un vocabulario un 93,60% menor, pero pierde cobertura multilingue fuera del kurdo. Frente a variantes base de SigLIP 2, este modelo large podado conserva la capacidad del large original para kurdo con un coste de parametros mas cercano al de un base.

## Limitaciones y advertencias

- El recorte de vocabulario elimina tokens poco frecuentes en kurdo; el rendimiento en otros idiomas puede degradarse notablemente.
- No se han publicado benchmarks que validen que el rendimiento en kurdo sea equivalente al del modelo original.
- Riesgo de alucinacion en las etiquetas: al ser un clasificador zero-shot, las etiquetas candidatas deben ser representativas; etiquetas mal formuladas pueden producir resultados erroneos.
- No es un modelo generativo: no produce texto ni respuestas, solo embeddings y puntuaciones de similitud.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base de Google tambien debe cumplir su propia licencia (Apache 2.0).
- El modelo fue creado y actualizado en fechas futuras segun los metadatos (2026), lo que puede indicar que es un artefacto experimental o de investigacion.
- Solo se garantiza el idioma kurdo; no hay soporte documentado para castellano ni para otros idiomas.
- El despliegue en produccion debe validar la calidad de los embeddings con datos reales del dominio objetivo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/siglip2-large-patch16-512-kur-16384
- Modelo base: https://huggingface.co/google/siglip2-large-patch16-512
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper SigLIP 2: https://arxiv.org/abs/2502.14786
