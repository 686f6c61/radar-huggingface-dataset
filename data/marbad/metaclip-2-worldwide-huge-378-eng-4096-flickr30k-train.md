# MarBad/metaclip-2-worldwide-huge-378-eng-4096-flickr30k-train

## Resumen

MarBad/metaclip-2-worldwide-huge-378-eng-4096-flickr30k-train es un ajuste fino derivado de facebook/metaclip-2-worldwide-huge-378, el modelo de vision-lenguaje contrastivo (CLIP) de Meta AI. La intervencion consiste en un recorte del vocabulario del tokenizador de texto: se conservan 4.096 tokens seleccionados a partir de su frecuencia en el split de entrenamiento de Flickr30k, descartando el resto del vocabulario original. El resto de los pesos y la arquitectura permanecen identicos al modelo base.

El objetivo es reducir el tamano de la matriz de embeddings de texto y, con ello, el numero de parametros y el coste de inferencia en tareas donde el dominio linguistico esta acotado, como la recuperacion imagen-texto sobre un corpus concreto. Segun la model card, los textos cuyos tokens estan completamente cubiertos por el vocabulario recortado producen exactamente los mismos vectores que el modelo base, lo que preserva el comportamiento en ese subconjunto.

Es un modelo de nicho, con cero descargas y cero likes en el momento de la consulta, publicado con fecha de creacion del 8 de diciembre de 2026. Su interes es practico para quien necesite una variante de MetaCLIP-2 mas ligera en la torre de texto para un corpus en ingles concreto, pero no debe considerarse un modelo de proposito general ni un sustituto del checkpoint original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CLIP contrastivo (torre de vision + torre de texto), base MetaCLIP-2 worldwide huge 378 |
| Parametros totales | 940.315.392 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF ni cuantizaciones) |
| Idiomas soportados | ingles (vocabulario recortado sobre Flickr30k en ingles); resto no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de MetaCLIP-2: dos codificadores independientes, una torre de vision con resolucion de entrada de 378 pixeles y una torre de texto tipo transformer, entrenados con un objetivo contrastivo que alinea pares imagen-texto en un espacio comun. La unica modificacion respecto al checkpoint base es el recorte del vocabulario del tokenizador de texto a 4.096 tokens, seleccionados por frecuencia de aparicion en el split de entrenamiento de Flickr30k. No se documenta reentrenamiento adicional ni ajuste de los pesos mas alla de la redefinicion del vocabulario y de la matriz de embeddings asociada.

No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo base, la composicion del dataset, ni si hubo fases de RLHF o DPO (poco habituales en modelos CLIP). La innovacion tecnica destacable es precisamente el vocabulary trimming: al reducir el vocabulario a los tokens realmente presentes en el corpus objetivo, se disminuye el coste de la torre de texto y se mantiene la equivalencia exacta de embeddings para textos completamente cubiertos por el nuevo vocabulario.

## Capacidades

- Recuperacion imagen-texto y text-imagen mediante similitud en el espacio contrastivo.
- Zero-shot classification de imagenes usando prompts textuales.
- Generacion de embeddings multimodales para indexacion y busqueda semantica.
- Extraccion de caracteristicas visuales y textuales por separado.
- Funcionamiento en ingles sobre el vocabulario recortado; textos con tokens fuera de los 4.096 conservados pierden la equivalencia con el modelo base.
- No se documenta soporte de tool calling, function calling, agentes, modo thinking, vision generativa ni audio.

## Casos de uso

- Busqueda de imagenes por descripcion textual en un corpus en ingles: se indexan las imagenes con la torre de vision y se consultan con la torre de texto recortada, con menor coste de inferencia en el codificador de texto.
- Etiquetado zero-shot de un catalogo de imagenes: se construyen prompts con las clases del dominio y se clasifica por similitud coseno, aprovechando que el vocabulario recortado cubre terminos frecuentes en ingles.
- Filtrado y deduplicacion de datasets multimodales: se calculan embeddings de pares imagen-texto para detectar duplicados o pares mal alineados antes de entrenar otros modelos.
- Moderacion o triaje de contenido visual: se compara la imagen con descripciones textuales de referencia para asignar una puntuacion de similitud y priorizar revision humana.
- Prototipado de sistemas de recomendacion visual: se usan los embeddings como caracteristicas de entrada en un modelo de ranking, con la ventaja de que la torre de texto recortada reduce el coste por consulta.
- Investigacion en eficiencia de tokenizadores: sirve como referencia para estudiar el impacto del recorte de vocabulario en la calidad de los embeddings contrastivos frente al modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): en torno a 3,8 GB solo para pesos, mas activaciones; con fp16/bf16 aproximadamente 1,9 GB para pesos.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para inferencia en media precision; A100 o H100 para procesamiento por lotes a gran escala.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060, RTX 4060, RTX 4070 o superiores, en fp16 o bf16.
- Opciones de despliegue: transformers con safetensors; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no son adecuadas para un modelo CLIP).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| MarBad/metaclip-2-worldwide-huge-378-eng-4096-flickr30k-train | 940.315.392 | no disponible | no disponible | Hugging Face, 0 descargas |
| facebook/metaclip-2-worldwide-huge-378 (base) | no disponible | no disponible | no disponible | Hugging Face |
| CLIP ViT-L/14 de OpenAI | no disponible | 77 tokens de texto (tipico) | no disponible en la informacion | Hugging Face |

La comparativa se limita a la relacion con el modelo base, del que este checkpoint es una variante con vocabulario recortado. No se dispone de datos de rendimiento de alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- El recorte de vocabulario a 4.096 tokens esta calibrado sobre Flickr30k; textos fuera de ese dominio pueden contener tokens no cubiertos y perder la equivalencia con el modelo base.
- Modelo orientado a ingles; no se documenta soporte multilingue.
- Riesgo de alucinacion en la descripcion de imagenes si se usa como generador; su naturaleza es contrastiva, no generativa.
- Sesgos heredados del modelo base MetaCLIP-2 y de los datos de entrenamiento originales, no documentados en esta ficha.
- Licencia no disponible: no debe asumirse uso comercial permitido sin verificar la licencia del checkpoint base.
- Cero descargas y cero likes: sin validacion externa ni evidencia de uso en produccion.
- Fecha de creacion futura respecto a la consulta (diciembre de 2026), lo que impide contrastar su comportamiento con reportes de terceros.

## Enlaces

- Hugging Face: https://huggingface.co/MarBad/metaclip-2-worldwide-huge-378-eng-4096-flickr30k-train
- Modelo base: https://huggingface.co/facebook/metaclip-2-worldwide-huge-378
