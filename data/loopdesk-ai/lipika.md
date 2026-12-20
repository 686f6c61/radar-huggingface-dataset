# loopdesk-ai/lipika

## Resumen

Lipika es un modelo de clasificación de imágenes desarrollado por Loopdesk que identifica la fuente tipográfica (familia, peso y estilo) de textos escritos en escrituras índicas. Está construido sobre una arquitectura ConvNeXt con 28,3 millones de parámetros y se distribuye bajo licencia Apache 2.0. El modelo cubre 16 idiomas y escrituras del subcontinente indio (devanagari, tamil, bengalí, telugu, urdu, entre otras), además de inglés, y se entrenó sobre 595 familias tipográficas libres.

El problema que resuelve es concreto: las herramientas comerciales de identificación de fuentes (WhatTheFont, Fontspring Matcherator, Adobe Match Font) y la investigación académica previa (DeepFont, 2015) están entrenadas casi exclusivamente con catálogos latinos, por lo que fallan ante tipografía índica. Lipika cubre ese hueco y además reconoce fuentes de codificación heredada como Kruti Dev y DevLys, cuyos glifos se mapean sobre puntos de código ASCII y resultan ilegibles sin conocer la fuente.

El modelo se publica como pesos PyTorch en safetensors (0,4 GB de repositorio), con pipeline de `image-classification`, y se acompaña de un paquete en PyPI (`pip install lipika`), una demo en Hugging Face Spaces y un generador de fuentes derivado (Srijika) que usa Lipika como backbone de estilo congelado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ConvNeXt (red convolucional para clasificación de imágenes) |
| Parametros totales | 28.336.355 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (modelo de visión, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | hi, mr, ne, sa, bn, as, pa, gu, or, ta, te, kn, ml, ur, sat, mni, en |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch / safetensors |
| Pipeline | image-classification |
| Tamano del repositorio | 0,4 GB |
| Libreria | pytorch |

## Arquitectura y entrenamiento

Lipika emplea una columna vertebral ConvNeXt, una familia de redes convolucionales puras que incorporan decisiones de diseño propias de los transformers (convoluciones depthwise de kernel grande, normalización LayerNorm, GELU y menos etapas de activación). El modelo tiene 28,3 millones de parámetros y se enmarca en la tarea de identificación de fuentes: a partir de una imagen con texto en escritura índica, predice la familia tipográfica, el peso y el estilo.

El entrenamiento se realizó sobre un corpus de 595 familias tipográficas libres de escrituras índicas, según indica la model card. La información disponible no detalla el número de tokens, la composición exacta del dataset, ni si se aplicaron técnicas de ajuste fino como RLHF o DPO (no aplicables de forma directa a un clasificador de imágenes). Tampoco se especifican detalles sobre el preprocesado de las imágenes, el tamaño de entrada o el esquema de aumentación de datos.

Un aspecto técnico destacable del dominio es que la tipografía índica introduce problemas que las herramientas latinas no afrontan: ligaduras conjuntas y matras que remodelan los glifos según el contexto (shaping con HarfBuzz), familias hermanas casi idénticas (la superfamilia Baloo, por ejemplo, ofrece 10 variantes de escritura) y estilos de titular que apilan contornos, degradados y extrusión 3D. Además, el ecosistema de codificación heredada (Kruti Dev, DevLys) hace que los bytes subyacentes de ciertos documentos sean ininterpretables sin conocer la fuente, lo que convierte el reconocimiento visual en el punto de entrada para leerlos. La model card no detalla cómo se abordan estas particularidades en la arquitectura ni en los datos.

## Capacidades

- Identificación de familia tipográfica, peso y estilo a partir de una imagen de texto en escritura índica.
- Reconocimiento de fuentes de codificación heredada (Kruti Dev, DevLys) a partir de píxeles.
- Cobertura de 16 idiomas y escrituras: devanagari, tamil, bengalí, telugu, urdu y otras, más inglés.
- Devuelve una URL hospedada en formato WOFF2 de la fuente identificada, para uso inmediato.
- Espacio de embeddings de recuperación que permite búsquedas de "fuentes que se parecen a esta".
- Integración con un conversor incluido de Kruti Dev a Unicode para recuperar texto de documentos heredados.
- Inferencia en CPU en cuestión de segundos, según la model card.
- No dispone de soporte de tool calling, agentes ni razonamiento multi-paso: es un clasificador de imágenes, no un modelo generativo de texto.

## Casos de uso

- Extensión de navegador tipo "WhatTheFont para índico": el usuario hace clic derecho sobre un póster, meme o gráfico de noticias y obtiene la familia tipográfica más una URL WOFF2 para previsualizarla en la página. La inferencia en CPU en segundos hace viable el despliegue en cliente.
- Análisis de carteles de cine y rótulos de títulos: catalogar la tipografía de las 1.700 a 2.400 películas índicas que se estrenan cada año, o emparejar el lettering de un póster clásico con una fuente libre utilizable.
- OCR consciente de la fuente y digitalización de archivos: detectar la familia antes de ejecutar OCR sobre periódicos y revistas; en páginas con codificación heredada (Kruti Dev/DevLys), identificar la codificación y aplicar el conversor incluido a Unicode para recuperar el texto.
- Herramientas de diseño y localización: recrear un aspecto a partir de una captura de pantalla o encontrar la alternativa libre visualmente más cercana a una fuente propietaria mediante los embeddings de recuperación.
- Auditorías de marca y tipografía: señalar fuentes fuera de marca o sin licencia en miles de creativos de mercados índicos, usando la clasificación por familia y estilo.
- Forense documental: detectar fuentes anacrónicas o incoherentes en documentos escaneados en hindi, tamil o bengalí.
- Motores de búsqueda y emparejamiento de fuentes: el espacio de embeddings proporciona búsqueda por similitud visual sin coste adicional.
- Generación de fuentes: Srijika usa Lipika como backbone de estilo congelado para redibujar plantillas OFL en TTF funcionales para nueve escrituras.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona la existencia de un dataset de evaluación (`loopdesk-ai/lipika-eval`), pero no incluye métricas numéricas en el material proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con 28,3 millones de parámetros en precisión completa (FP32), el modelo ocupa aproximadamente 113 MB de pesos; en FP16, unos 57 MB. La memoria total dependerá del tamaño de lote y de la resolución de entrada.
- GPU recomendadas: no disponible. La model card indica que la inferencia se ejecuta en CPU en segundos, por lo que no se requiere GPU.
- Cabe en cualquier GPU consumer: sí, por el tamaño reducido del modelo (28,3 M de parámetros), aunque no se especifican modelos concretos.
- Opciones de despliegue: paquete PyPI `lipika` (`pip install lipika`), pesos PyTorch/safetensors en el Hub y demo en Hugging Face Spaces. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un clasificador de imágenes de este tipo.
- Latencia y throughput estimados: la model card afirma inferencia en CPU en segundos; no se proporcionan cifras más detalladas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Lipika (Loopdesk) | 28,3 M | no aplica (visión) | sin benchmarks publicados | Apache 2.0 | Hugging Face, PyPI |
| DeepFont (Adobe, 2015) | no disponible | no aplica (visión) | no disponible | no disponible | paper académico |
| mixfont | no disponible | no aplica (visión) | no disponible | no disponible | 983 clases, 0 familias índicas |
| WhatTheFont / Fontspring Matcherator / Adobe Match Font | no disponible | no aplica (visión) | no disponible | propietaria | servicios comerciales |

La comparativa se limita a señalar que las alternativas comerciales y académicas citadas en la model card están entrenadas predominantemente con catálogos latinos y no cubren familias índicas, mientras que Lipika se entrenó sobre 595 familias índicas libres. No se dispone de cifras de rendimiento comparativas en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la información disponible. El entrenamiento se limitó a 595 familias tipográficas libres, por lo que las fuentes propietarias o no incluidas en ese corpus quedan fuera del espacio de clases.
- Riesgo de alucinación: al ser un clasificador, el riesgo se traduce en predicciones incorrectas de familia, peso o estilo, especialmente ante estilos de titular con contornos, degradados y extrusión 3D, o ante familias hermanas casi idénticas.
- Limitaciones de contexto o idioma: cubre 16 idiomas y escrituras índicas más inglés; no se especifica cobertura de otras escrituras. No se detalla el rendimiento por escritura ni por idioma.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución y sin garantías; no se indican restricciones adicionales.
- Caveats para producción: no hay benchmarks publicados que permitan estimar la precisión esperada; la resolución de entrada, el preprocesado y el esquema de aumentación no están documentados; el modelo devuelve URLs WOFF2 hospedadas, cuya disponibilidad y licencia de las fuentes subyacentes conviene verificar antes de usarlas en producción.

## Enlaces

- Hugging Face: https://huggingface.co/loopdesk-ai/lipika
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/anilpai/lipika-demo
- PyPI: https://pypi.org/project/lipika/
- Dataset de evaluación: https://huggingface.co/datasets/loopdesk-ai/lipika-eval
- Código en GitHub: https://github.com/Loopdesk-AI/lipika
- Generador de fuentes Srijika: https://huggingface.co/loopdesk-ai/srijika
- Space de Srijika: https://huggingface.co/spaces/anilpai/srijika
- Loopdesk: https://loopdesk.ai
- Paper DeepFont (referencia citada): https://arxiv.org/abs/1507.03196
- IAMAI–Kantar 2024 (usuarios de internet en India): https://www.ibef.org/news/india-s-internet-users-to-exceed-900-million-in-2025-driven-by-indic-languages
- Cine de India (Wikipedia): https://en.wikipedia.org/wiki/Cinema_of_India
- Lista de periódicos de India (Wikipedia): https://en.wikipedia.org/wiki/List_of_newspapers_in_India
- Kruti Dev (Wikipedia): https://en.wikipedia.org/wiki/Kruti_Dev
