# longkuku/CFIR

## Resumen

CFIR es un codificador de texto para recuperación de imágenes (image retrieval) desarrollado por el usuario longkuku. Convierte un pasaje o consulta textual en un vector de 1.024 dimensiones que se compara, mediante similitud coseno, con embeddings de imagen normalizados generados por BEiT-3 Large ITC. No es un modelo generativo: es un componente de un sistema de búsqueda multimodal texto-a-imagen.

El modelo deriva del codificador de texto de BEiT-3 Large ITC de Microsoft y se ha ajustado sobre el conjunto AToMiC Base para la tarea de recuperación. Su relevancia es acotada: se trata de un artefacto de investigación con cero descargas y cero likes en el momento de la consulta, publicado con pesos en formato safetensors (1,5 GB) y asociado al artículo arXiv 2402.15276.

La información pública disponible es escasa: no se documentan parámetros totales, longitud de contexto, esquema de cuantización ni licencia explícita, más allá de la referencia a la licencia upstream de BEiT-3. Cualquier evaluación de producción debe partir de esa base y verificar la licencia heredada antes de su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (codificador de texto derivado de BEiT-3 Large ITC) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors, presumiblemente fp32/fp16) |
| Idiomas soportados | en (inglés) |
| Licencia | no disponible explícitamente; se remite a la licencia upstream de BEiT-3 (BEiT3-LICENSE.txt) |
| Formato de pesos | safetensors (cfir-m3.safetensors, 1.480.860.452 bytes) |
| Dimension del embedding | 1.024 |
| Modelo de imagen asociado | BEiT-3 Large ITC (embeddings normalizados) |
| Dataset de ajuste | longkuku/CFIR-AToMiC-Base |
| Paper | arXiv 2402.15276 (DOI 10.1145/3626772.3657741) |

## Arquitectura y entrenamiento

CFIR es un codificador de texto basado en la torre textual de BEiT-3 Large ITC, un transformer multimodal de Microsoft. El modelo proyecta cada pasaje a un espacio vectorial de 1.024 dimensiones alineado con el espacio de embeddings de imagen de BEiT-3 Large ITC, de modo que la recuperación se resuelve con similitud coseno sobre vectores normalizados. No se documentan en la información disponible el número de capas, la dimensión oculta ni el número de cabezas de atención.

El ajuste se realiza sobre AToMiC Base (9.873 consultas de test y 3.410.919 imágenes), un benchmark de recuperación texto-a-imagen con descripciones atómicas. La model card menciona una "calibración de galería" estimada a partir de las consultas de entrenamiento, un detalle relevante porque implica que el pipeline de evaluación no es puramente zero-shot: el umbral o la normalización de la galería se derivan de datos de entrenamiento. No se especifican el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO (poco probables en un modelo de recuperación).

## Capacidades

- Codificación de texto a vectores de 1.024 dimensiones para recuperación de imágenes.
- Búsqueda texto-a-imagen mediante similitud coseno contra embeddings de BEiT-3 Large ITC.
- Recuperación sobre galerías de gran escala (millones de imágenes).
- Soporte de calibración de galería a partir de consultas de entrenamiento.
- Idioma: únicamente inglés.
- No soporta generación de texto, tool calling, agentes, razonamiento multi-paso, visión ni audio.

## Casos de uso

- Búsqueda semántica en catálogos de producto: indexar las imágenes de un catálogo con BEiT-3 Large ITC y usar CFIR para convertir consultas en lenguaje natural en vectores consultables; adecuado por su embedding compacto de 1.024 dimensiones y su ajuste específico a descripciones atómicas.
- Recuperación en archivos fotográficos y bancos de imágenes: permite localizar imágenes por descripción textual sobre galerías de millones de elementos, el régimen para el que se evaluó (3,4 millones de imágenes en AToMiC Base).
- Moderación y triaje de contenido visual: generar embeddings de texto de políticas o descripciones y recuperar imágenes candidatas para revisión humana.
- Anotación asistida de datasets: dada una descripción, recuperar imágenes plausibles para preetiquetado, reduciendo el coste de curación manual.
- Investigación en recuperación multimodal: reproducción de resultados sobre AToMiC Base con los pesos publicados y la guía de reproducción del repositorio.
- Búsqueda dentro de aplicaciones de documentación técnica: descripciones textuales de diagramas o figuras que recuperan la imagen correspondiente de un repositorio.
- Sistemas de recomendación visuales: usar la consulta del usuario como texto para recuperar imágenes afines en un pipeline de dos torres.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado |
|---|---|---|
| AToMiC Base | MRR@10 | 0,082022 |
| AToMiC Base | Recall@1000 | 56,639 % |

Evaluado sobre 9.873 consultas de test y 3.410.919 imágenes, con los pesos publicados y una calibración de galería estimada a partir de las consultas de entrenamiento. No se han publicado en la información disponible resultados comparativos con otros modelos en la misma tabla.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; el checkpoint ocupa 1,5 GB en safetensors, por lo que la inferencia en fp16 requiere del orden de 1,5-2 GB más overhead de activaciones y tokenizador.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para el codificador de texto; para el pipeline completo hay que sumar el codificador de imagen BEiT-3 Large ITC, que es el componente más pesado.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3060, RTX 4060, RTX 4090 y similares, siempre que se despliegue el codificador de texto por separado del de imagen.
- Opciones de despliegue: al no ser un modelo generativo, no aplica vLLM, TGI ni llama.cpp; el despliegue típico es carga directa de safetensors con PyTorch y un índice vectorial (FAISS, hnswlib) para la galería.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Dimension embedding | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CFIR | Codificador de texto para image retrieval | 1.024 | no disponible | no disponible (upstream BEiT-3) | Hugging Face, 0 descargas |
| BEiT-3 Large ITC (upstream) | Modelo multimodal completo | no disponible | no disponible | licencia Microsoft (ver BEiT3-LICENSE.txt) | GitHub microsoft/unilm |
| CLIP (OpenAI) | Dos torres texto-imagen | 512-768 según variante | 77 tokens | MIT (variantes abiertas) | Amplia disponibilidad |
| SigLIP | Dos torres texto-imagen | 768-1152 según variante | 64 tokens | Apache 2.0 en variantes abiertas | Amplia disponibilidad |

La comparación con CLIP y SigLIP es orientativa: CFIR solo cubre la torre de texto y depende de BEiT-3 para la de imagen, mientras que CLIP y SigLIP son pipelines completos. No hay datos de benchmarks cruzados en la información disponible.

## Limitaciones y advertencias

- Solo inglés: no hay soporte documentado para castellano ni otros idiomas.
- No es un modelo generativo: no produce texto, código ni respuestas; su uso está restringido a recuperación.
- Dependencia de BEiT-3 Large ITC: los embeddings de imagen deben generarse con ese modelo concreto y normalizarse; otra torre de imagen invalida el espacio vectorial.
- Calibración de galería derivada de consultas de entrenamiento: los resultados de AToMiC Base no son estrictamente zero-shot y pueden no transferirse a otras galerías sin recalibración.
- Licencia no declarada de forma explícita: debe revisarse BEiT3-LICENSE.txt antes de cualquier uso comercial.
- Riesgo de sesgo: heredado de los datos de entrenamiento de BEiT-3 y AToMiC; no se documentan análisis de sesgo.
- Riesgo de falsos positivos en recuperación: un MRR@10 de 0,082 indica que la primera posición rara vez es correcta, por lo que el sistema debe integrarse con re-ranking o revisión humana.
- Madurez: cero descargas y cero likes en el momento de la consulta; sin validación independiente conocida.
- Sin datos de contexto máximo: no se puede garantizar el comportamiento con pasajes largos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/longkuku/CFIR
- Pesos: https://huggingface.co/longkuku/CFIR/resolve/main/cfir-m3.safetensors?download=true
- Dataset de evaluación: https://huggingface.co/datasets/longkuku/CFIR-AToMiC-Base
- Repositorio y quick start: https://github.com/longkukuhi/CFIR#quick-start
- Código de entrenamiento: https://github.com/longkukuhi/CFIR#training-code
- Guía de reproducción en AToMiC: https://github.com/longkukuhi/CFIR/blob/main/reproduction/RUN_ATOMIC.md
- Aviso de licencia BEiT-3: https://huggingface.co/longkuku/CFIR/blob/main/BEiT3-LICENSE.txt
- Paper CFIR (DOI): https://doi.org/10.1145/3626772.3657741
- Paper en arXiv: https://arxiv.org/abs/2402.15276
- Modelo y tokenizador upstream BEiT-3: https://github.com/microsoft/unilm/tree/master/beit3#pretrained-models
