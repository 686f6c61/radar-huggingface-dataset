# alphaedge-ai/siglip2-base-patch16-512-ell-16384

## Resumen

`alphaedge-ai/siglip2-base-patch16-512-ell-16384` es una version podada (trimmed) del codificador vision-lenguaje `google/siglip2-base-patch16-512`, especializada en griego moderno mediante reduccion del vocabulario. El autor, alphaedge-ai, aplica la tecnica de trimming descrita por Hugging Face para recortar el vocabulario de 256.000 a 16.384 tokens, lo que reduce el numero de parametros de 375,8 M a 191,8 M (un 48,97% menos) y el tamano del repositorio a unos 0,8 GB.

El modelo conserva la arquitectura SigLIP 2 (pares de codificadores de imagen y texto con atencion por parches de 16x16 a 512x512 pixeles) y se distribuye en formato safetensors bajo licencia Apache 2.0, con soporte para `sentence-transformers` y para la tarea `zero-shot-image-classification`. Su relevancia practica radica en que permite desplegar un codificador multimodal en entornos con memoria limitada o para procesar corpus en griego, manteniendo un comportamiento cercano al modelo original en ese idioma.

Es importante senalar que el recorte del vocabulario elimina tokens poco frecuentes en griego, por lo que el rendimiento fuera de ese idioma puede degradarse de forma notable. El modelo no genera texto: produce embeddings conjuntos de imagen y texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SigLIP 2 (codificador dual vision-lenguaje, transformer con atencion por parches 16x16) |
| Parametros totales | 191.798.786 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de texto no especificada; resolucion de imagen 512x512 con parches de 16) |
| Tipos de cuantizacion | no disponible (pesos safetensors en el repo; el modelo base aparece etiquetado como quantized) |
| Idiomas soportados | griego (el) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura SigLIP 2 del modelo base `google/siglip2-base-patch16-512`: dos torres transformer independientes, una para imagen (procesa la imagen dividida en parches de 16x16 a resolucion 512x512) y otra para texto, entrenadas con una funcion de perdida sigmoidea sobre pares imagen-texto en lugar de softmax contrastivo. SigLIP 2 incorpora mejoras de comprension semantica, localizacion y caracteristicas densas respecto a SigLIP original, segun el paper arXiv:2502.14786.

Sobre ese modelo base, alphaedge-ai aplica trimming: se minan 200.000 textos en griego del dataset `lbourdois/fineweb-2-trimming`, se identifican los tokens del vocabulario realmente utilizados en ese idioma y se recorta el vocabulario de 256.000 a 16.384 tokens (93,60% de reduccion). Las filas de la matriz de embeddings correspondientes a tokens eliminados se descartan, lo que reduce el conteo de parametros en un 48,97%. No se especifica en la informacion disponible si hubo reentrenamiento posterior al recorte ni que datos adicionales se usaron.

## Capacidades

- Clasificacion de imagenes zero-shot: el modelo puntua etiquetas candidatas en texto griego para una imagen dada.
- Similitud imagen-texto: genera embeddings de imagen y de texto en un espacio comun, aptos para recuperacion y ranking.
- Busqueda multimodal texto-a-imagen y imagen-a-texto en griego.
- Extraccion de caracteristicas visuales densas (herencia de SigLIP 2).
- Soporte de `pipeline` de Transformers para `zero-shot-image-classification`.
- Soporte de `sentence-transformers` para calcular similitudes entre lotes de imagenes y textos.
- No es un modelo generativo: no produce texto ni responde instrucciones.
- No dispone de tool calling, agentes ni modo de razonamiento.

## Casos de uso

- Clasificacion automatica de imagenes en griego: etiquetar fotos de producto, documentos escaneados o imagenes de redes sociales con categorias definidas en griego, usando el pipeline de zero-shot sin entrenamiento adicional.
- Moderacion de contenido visual: puntuar imagenes frente a etiquetas de contenido no deseado en griego, aprovechando el reducido tamano del modelo para desplegarlo en servidores modestos.
- Busqueda semantica de imagenes en corpus griegos: indexar embeddings de imagen y recuperar las mas similares a una consulta textual en griego mediante similitud coseno.
- Organizacion de archivos fotograficos: agrupar y etiquetar automaticamente imagenes por temas descritos en griego, con un coste de memoria inferior al del modelo original.
- Filtrado de datasets multimodales: prefiltrar pares imagen-texto en griego por similitud antes de entrenar otros modelos, usando los embeddings conjuntos.
- Sistemas de recomendacion visual: calcular la afinidad entre imagenes de catalogo y descripciones textuales en griego para ordenar resultados.
- Clasificacion en dispositivos con recursos limitados: al ocupar unos 0,8 GB en safetensors, es viable en GPUs de gama media o en CPU para lotes pequenos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo indica que el modelo podado "deberia comportarse de forma similar al original" en griego, sin cifras concretas.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,8-1,5 GB en precision completa (fp32/fp16) para los 191,8 M de parametros, mas el coste de procesar imagenes a 512x512.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es suficiente; tambien cabe en GPUs de datacenter como A100 o H100 sin aprovechar su capacidad.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con 2 GB o mas de VRAM; tambien es viable en CPU para cargas por lotes pequenas.
- Opciones de despliegue: `transformers` (pipeline), `sentence-transformers`; no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| alphaedge-ai/siglip2-base-patch16-512-ell-16384 | 191,8 M | 512x512, parches 16 | griego | Apache 2.0 | Version podada del base |
| google/siglip2-base-patch16-512 | 375,8 M | 512x512, parches 16 | multilingue | Apache 2.0 | Modelo original, vocabulario de 256.000 tokens |
| SigLIP original (base-patch16-512) | no disponible en la informacion | 512x512 | multilingue | Apache 2.0 | Generacion anterior a SigLIP 2 |

La comparativa se limita a la familia SigLIP 2; no se dispone de datos de rendimiento comparado en la informacion proporcionada.

## Limitaciones y advertencias

- El recorte del vocabulario elimina tokens poco frecuentes en griego, por lo que el rendimiento en otros idiomas puede degradarse notablemente.
- El modelo no genera texto ni sigue instrucciones; solo produce embeddings y puntuaciones de similitud.
- Riesgo de alucinacion no aplica en el sentido generativo, pero las etiquetas zero-shot pueden asignarse con confianza erronea si las categorias no estan bien formuladas en griego.
- Sesgos heredados del modelo base y de los datos de minado (200.000 textos de fineweb-2 en griego), no evaluados en la informacion disponible.
- No se han publicado benchmarks que verifiquen la equivalencia de rendimiento con el modelo original.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base y del dataset de minado.
- El modelo esta etiquetado como `quantized` respecto al base; no se detalla el esquema de cuantizacion ni su impacto en precision.

## Enlaces

- Hugging Face: https://huggingface.co/alphaedge-ai/siglip2-base-patch16-512-ell-16384
- Modelo base: https://huggingface.co/google/siglip2-base-patch16-512
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog de trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper SigLIP 2: https://arxiv.org/abs/2502.14786
