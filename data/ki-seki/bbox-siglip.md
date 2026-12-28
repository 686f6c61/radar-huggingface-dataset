# Ki-Seki/BBox-SigLIP

## Resumen

BBox-SigLIP es un modelo de recuperación de imágenes por texto que añade una noción explícita de ubicación espacial: la consulta no es solo una descripción textual, sino un texto acompañado de una caja delimitadora (bounding box) sobre el encuadre. Lo publica Ki-Seki como un ajuste fino de google/siglip2-base-patch16-naflex, manteniendo la arquitectura SigLIP2 base y añadiendo un pequeño codificador de cajas de 1,5 millones de parámetros (el 0,4 % del total) en el lado de la consulta.

El modelo resuelve el problema de la búsqueda de imágenes con intención espacial ("el perro tumbado en la hierba, en la esquina inferior derecha"), donde un SigLIP convencional no distingue bien qué parte de la imagen corresponde a la descripción. Crucado las métricas publicadas por el autor en WhatWhereBench, alcanza 0,597 nDCG@10 de media, frente a 0,299 de SigLIP2 base y 0,415 de una aproximación de búsqueda por sub-regiones que almacena nueve vectores por imagen.

Su relevancia práctica está en el coste de recuperación: la galería sigue almacenando un único vector por imagen, igual que con SigLIP, de modo que los índices de vecinos más cercanos existentes funcionan sin cambios. La ventana de contexto y el número de tokens no son parámetros aplicables a este tipo de modelo, ya que es un codificador bimodal de features, no un generador de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer bimodal (SigLIP2) con codificador de cajas en la rama de consulta |
| Parametros totales | 376.695.298 (metadatos del Hub); codificador de cajas: 1,5 M (0,4 %) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No aplica (no es un modelo generativo de texto) |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; no se documentan cuantizaciones oficiales) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors |
| Tamano del repositorio | 1,5 GB |
| Pipeline | image-feature-extraction |
| Modelo base | google/siglip2-base-patch16-naflex |
| Descargas / likes | 40 / 0 (a 28-12-2026) |

## Arquitectura y entrenamiento

El modelo parte de SigLIP2 base con patch de 16 y procesamiento naflex (max_num_patches configurable, 1024 en el ejemplo de la model card). Sobre esa base se fine-tunea la rama de consulta, que incorpora un codificador de cajas de 1,5 millones de parámetros: la caja se especifica como cuatro coordenadas x1, y1, x2, y2 en milésimas del ancho y alto de la imagen, lo que la hace independiente de la resolución. La rama de imágenes no recibe cajas: cada imagen se codifica completa en un único vector, por lo que la galería se indexa con un solo embedding por imagen.

El autor indica que ambos codificadores (imagen y consulta) fueron ajustados fino, y advierte explícitamente que la galería debe codificarse con este modelo y no con SigLIP2 original para obtener resultados comparables. La model card no detalla el número de tokens de entrenamiento ni la composición del dataset utilizado en el ajuste, y no se menciona RLHF, DPO ni otras etapas de alineación. La evaluación se realizó sobre WhatWhereBench, un dataset publicado por el mismo autor con galerías de prueba derivadas de Flickr30k, COCO y una galería mixta.

## Capacidades

- Recuperación texto-imagen con consciencia espacial: la consulta combina una descripción textual y una caja delimitadora.
- Recuperación imagen-imagen y extracción de features de imagen mediante el codificador visual heredado de SigLIP2.
- Consultas sin caja: una descripción textual a secas funciona como consulta estándar de texto-imagen.
- Codificación de la galería con un único vector por imagen, compatible con índices ANN habituales (FAISS, hnswlib, etc.).
- Soporte de lotes y paddings según el ejemplo de la model card (padding max_length en texto, max_num_patches en imagen).
- No es un modelo generativo: no produce texto ni razonamiento ni tool calling.
- No se documentan capacidades multilingües específicas.

## Casos de uso

- Búsqueda de producto en catálogo por posición: filtrar ecommerce donde el usuario pide "la chaqueta roja en la parte superior izquierda de la foto"; la caja permite ordenar resultados según la región correcta sin aumentar el número de vectores por imagen.
- Localización de componentes en fotografía técnica o industrial: recuperar fotos de maquinaria donde un componente concreto aparece en una zona determinada del encuadre (por ejemplo, el indicador luminoso en el panel superior).
- Búsqueda en archivos periodísticos y fototecas: localizar imágenes donde un determinado objeto o persona ocupa una posición concreta, útil cuando la misma escena aparece en múltiples encuadres y el criterio es compositivo.
- Sistemas de moderación de contenido con criterio espacial: detectar imágenes donde un elemento potencialmente sensible aparece en un área identificada previamente por un detector de objetos, combinando la propuesta del detector con la consulta de caja.
- Re-ranking sobre agentes de visión: un VLM que detecta objetos y emite cajas puede generar consultas a BBox-SigLIP para recuperar imágenes similares con el mismo objeto en la misma región, sin reindexar la galería.
- Prototipado con presupuesto de almacenamiento reducido: al mantener un vector por imagen frente a los nueve de la aproximación de sub-regiones descrita por el autor, es atractivo en galerías grandes donde el coste del índice domina.
- Búsqueda de imagen en aplicaciones de diseño y creatividad: localizar referencias donde el sujeto se sitúa en un cuadrante específico del lienzo para guiar composición.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card sobre WhatWhereBench (nDCG@10):

| nDCG@10 | SigLIP2 base | Sub-region Search | BBox-SigLIP |
|---|---:|---:|---:|
| Media de las tres galerías de prueba | 0,299 | 0,415 | **0,597** |
| Flickr30k test | 0,272 | 0,398 | 0,601 |
| COCO test | 0,280 | 0,412 | 0,580 |
| Mix test | 0,344 | 0,436 | 0,608 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible; ninguno de estos es aplicable a un modelo de extracción de features.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: alrededor de 1,5 GB de pesos (376,7 M de parámetros); en fp16/bf16, aproximadamente 0,8 GB, más activaciones según el número de imágenes y max_num_patches (1024 patches por imagen es bastante más costoso que 256).
- GPU recomendadas: cualquier GPU con al menos 4-8 GB de VRAM en fp16 para inferencia en lotes moderados; A100/H100/L4/A10 para procesamiento masivo de galerías.
- Cabe en GPUs de consumo: sí, en tarjetas como RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090, y en Apple Silicon con MPS.
- Opciones de despliegue: transformers con `AutoModel.from_pretrained(..., trust_remote_code=True)` y `AutoProcessor`, según el ejemplo oficial. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no son aplicables a este tipo de modelo). Para indexación y búsqueda se usaría FAISS o hnswlib.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Enfoque de recuperación | nDCG@10 medio en WhatWhereBench | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SigLIP2 base (google/siglip2-base-patch16-naflex) | ~375 M (base) | Un vector por imagen, consulta solo textual | 0,299 | Apache-2.0 | Hugging Face |
| Sub-region Search (descrito en la ficha) | No disponible (9 vectores por imagen) | 9 vectores por imagen, consulta textual | 0,415 | No disponible | No disponible |
| BBox-SigLIP (Ki-Seki) | 376.695.298 (+1,5 M de codificador de cajas) | Un vector por imagen, consulta texto + caja | 0,597 | Apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- Sensibilidad a la especificación de cajas: las coordenadas deben darse en milésimas del ancho y alto de la imagen (x1, y1, x2, y2); no se documenta tolerancia a errores en la caja ni validación de cajas fuera de rango.
- Representatividad del benchmark: WhatWhereBench es un dataset creado por el mismo autor del modelo; conviene validar el comportamiento en datos propios antes de adoptarlo en producción.
- Encoders dependientes del fine-tuning: la model card indica explícitamente que la galería debe codificarse con este modelo y no con SigLIP2; mezclar embeddings de SigLIP2 original con consultas de BBox-SigLIP produce resultados no comparables.
- Idiomas: no se documenta qué idiomas maneja la rama textual; no se garantiza cobertura multilingüe.
- Sesgos: no se han publicado estudios de sesgo; hereda los posibles sesgos del dataset de entrenamiento de SigLIP2 y del dataset propio del autor, ambos no detallados en la información disponible.
- Restricciones de licencia: Apache-2.0, permite uso comercial con las obligaciones habituales de atribución y avisos; conviene revisar las obligaciones de la licencia de SigLIP2 como modelo base.
- Carga con código remoto: el ejemplo oficial usa `trust_remote_code=True`, lo que implica ejecutar código del repositorio del autor; auditar antes de desplegar en entornos productivos.
- Volumen de uso: 40 descargas y 0 likes en el momento de la consulta; es un modelo recién publicado (22-12-2026) con poca validación comunitaria.
- Limitaciones de tamaño de lote y resolución: el coste computacional crece con max_num_patches; documentos con muchas imágenes y 1024 patches por imagen pueden ser intensivos en memoria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Ki-Seki/BBox-SigLIP
- Modelo base: https://huggingface.co/google/siglip2-base-patch16-naflex
- Dataset de evaluación (WhatWhereBench): https://huggingface.co/datasets/Ki-Seki/WhatWhereBench
- Repositorio de código, entrenamiento y evaluación: https://github.com/Ki-Seki/bbox-siglip
