# Hyphonical/Mistral-Multimodal-Embed-1B-Burn

## Resumen

Mistral Multimodal Embed (nombre en clave Clipstral) es un codificador dual de 1,24B parámetros desarrollado por Mistral AI que proyecta imágenes, vídeos y texto multilingüe en un único espacio de embeddings compartido de 1.024 dimensiones. El modelo resuelve el problema de la búsqueda y clasificación multimodal unificada: permite recuperación texto-imagen, texto-vídeo, vídeo-texto e imagen-texto, además de clasificación zero-shot y curación de datasets, todo con un solo modelo y un mismo espacio vectorial.

La relevancia del modelo reside en su relación entre tamaño y rendimiento: con 1,24B parámetros supera a codificadores abiertos de hasta 4B en recuperación de imagen y vídeo bajo un protocolo zero-shot de 37 benchmarks. Incorpora procesamiento a resolución y relación de aspecto nativas (estable entre 224 y 1036 px), un codificador espaciotemporal ligero de 4 capas para vídeo (16 fotogramas por clip) y una torre de texto con tokenizador multilingüe de 131.000 entradas.

El paquete publicado en Hugging Face es autocontenido: incluye pesos, tokenizador, procesador de imagen y todo el código de inferencia personalizado. La arquitectura es un transformer de codificador dual con atención conjunta sobre los tokens de parche de todos los fotogramas en la rama de vídeo. La licencia es Apache 2.0, lo que permite uso comercial sin restricciones adicionales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Codificador dual (dual encoder) con vision transformer por fotograma y codificador espaciotemporal de 4 capas para vídeo |
| Parámetros totales | 1,24B |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | Sin límite fijo de contexto en la torre de texto; vídeo entrenado y evaluado con 16 fotogramas por clip |
| Tipos de cuantización | No disponible |
| Idiomas soportados | Multilingüe (tokenizador de 131.000 entradas); evaluación en 36 idiomas (XM3600) |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible (repo de 2,5 GB con pesos, tokenizador, procesador de imagen y código de inferencia) |
| Dimensión del embedding | 1.024 |
| Resolución de imagen | Nativa, estable entre 224 y 1036 px |
| Pipeline | feature-extraction |

## Arquitectura y entrenamiento

Clipstral es un codificador dual que mapea texto multilingüe, imágenes y vídeos a un espacio compartido de 1.024 dimensiones. La rama visual procesa cada imagen a su resolución y relación de aspecto nativas mediante un vision transformer, lo que mantiene la precisión estable entre 224 y 1036 px. Para vídeo, un codificador espaciotemporal ligero de 4 capas atiende conjuntamente a los tokens de parche de todos los fotogramas del clip (16 fotogramas en entrenamiento y evaluación). La torre de texto emplea un tokenizador multilingüe de 131.000 entradas y no impone un límite fijo de contexto.

El entrenamiento es de tipo contrastivo (etiqueta `mistral_contrastive` en el repo), optimizando la proximidad entre pares texto-visual correspondientes en el espacio compartido. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO; esos datos no están disponibles en la información proporcionada. La innovación destacable es la eficiencia: los vídeos solo añaden un codificador de 4 capas sobre el vision transformer por fotograma, lo que permite indexar colecciones grandes de imagen y vídeo en una única NVIDIA H100.

## Capacidades

- Generación de embeddings multimodales en un espacio compartido de 1.024 dimensiones para texto, imagen y vídeo.
- Recuperación texto-imagen y texto-vídeo (búsqueda directa).
- Recuperación imagen-texto y vídeo-texto (búsqueda inversa).
- Búsqueda visual usando una imagen o un vídeo como consulta.
- Clasificación zero-shot de imágenes y vídeos.
- Curación de datasets: deduplicación y filtrado de pares texto-visual mal emparejados.
- Soporte multilingüe: evaluación en 36 idiomas (XM3600) con rendimiento estable entre inglés y no inglés.
- Procesamiento a resolución y relación de aspecto nativas, con robustez entre 224 y 1036 px.
- Procesamiento de vídeo con atención conjunta sobre 16 fotogramas por clip.
- Capacidad de texto largo: recuperación sobre leyendas largas (DOCCI, ActivityNet Captions, PVD, DiDeMo).
- No se menciona soporte de tool calling, function calling ni razonamiento multi-paso; el modelo es un codificador, no un generador.

## Casos de uso

- Motor de búsqueda visual empresarial: indexar un catálogo de imágenes o vídeos y permitir consultas en lenguaje natural multilingüe. El espacio compartido de 1.024 dimensiones y la resolución nativa permiten recuperar resultados precisos sin reescalar los activos.
- Moderación y curación de datasets: detectar pares texto-imagen o texto-vídeo mal emparejados y duplicados antes de entrenar otros modelos. La capacidad de clasificación zero-shot permite filtrar categorías no deseadas sin etiquetado previo.
- Búsqueda en archivos audiovisuales: recuperación texto-vídeo sobre clips de 16 fotogramas, adecuada para localizar escenas concretas en bibliotecas de vídeo mediante descripciones textuales.
- Clasificación zero-shot de contenido visual: etiquetar imágenes y vídeos en categorías definidas en tiempo de inferencia, útil en pipelines de ingestión de contenido donde las taxonomías cambian con frecuencia.
- Recomendación multimodal: usar embeddings compartidos para calcular similitud entre consultas de texto, imágenes de producto y vídeos promocionales en un mismo espacio vectorial.
- Búsqueda multilingüe transfronteriza: consultas en 36 idiomas contra un catálogo visual único, con rendimiento comparable entre inglés y otros idiomas (59,7 R@1 en no inglés frente a 57,8 en inglés en XM3600).
- Deduplicación a escala: indexar grandes colecciones en una sola NVIDIA H100 gracias al reducido tamaño del codificador de vídeo y a los 1,24B parámetros totales.

## Benchmarks y rendimiento

Protocolo zero-shot: 37 benchmarks (6 de recuperación de imagen, 18 de clasificación de imagen, 5 de recuperación de vídeo, 8 de clasificación de vídeo), evaluados a 224, 336, 672 y 1036 px con tres transformaciones de entrada, conservando la mejor puntuación por dataset. Recuperación medida como R@1 promediada en ambas direcciones; clasificación como top-1.

| Modelo | Parámetros | Recuperación imagen | Clasificación imagen | Recuperación vídeo | Clasificación vídeo |
|---|---|---|---|---|---|
| **Clipstral** | 1,24B | **80,2** | 79,2 | **64,0** | 57,0 |
| PE-Core-L | 0,67B | 67,9 | 78,8 | 55,4 | 52,5 |
| PE-Core-G | 2,42B | 71,0 | **81,6** | 60,9 | 55,1 |
| MetaCLIP 2-H | 1,86B | 74,0 | 76,2 | 46,0 | 48,1 |
| MetaCLIP 2-bigG | 3,63B | 75,5 | 79,1 | 46,6 | 49,7 |
| SigLIP2-So400m | 1,14B | 73,1 | 77,9 | 46,7 | 49,3 |
| SigLIP2-g | 1,87B | 73,4 | 78,4 | 47,4 | 50,0 |
| TIPSv2-L | 0,49B | 60,1 | 67,4 | 43,6 | 39,2 |
| TIPSv2-g | 1,53B | 62,3 | 69,7 | 47,4 | 41,2 |
| VideoPrism-LvT-L | 0,58B | – | – | 58,5 | 51,5 |
| EmbeddingGemma 2 | 0,44B | 75,8 | 69,0 | 61,0 | 49,9 |
| C-RADIOv4-So400m | 1,15B | 75,1 | 76,1 | 46,4 | 46,8 |
| C-RADIOv4-H | 1,37B | 75,6 | 77,3 | 47,5 | 47,6 |
| Qwen3-VL-Embedding-2B | 2,13B | 77,5 | 69,5 | 61,9 | **57,8** |
| Qwen3-VL-Embedding-8B (referencia) | 8,14B | 82,7 | 72,9 | 66,2 | 61,7 |

En negrita: mejor entre modelos de hasta 4B; subrayado: segundo mejor. Qwen3-VL-Embedding y EmbeddingGemma 2 usan instrucciones ajustadas por tarea.

Evaluaciones específicas adicionales:

- Leyendas largas: mejor R@1 medio entre modelos de hasta 4B en el conjunto DOCCI, ActivityNet Captions, PVD y DiDeMo (71,2 frente a 69,8 de Qwen3-VL-Embedding-2B y 69,7 de EmbeddingGemma 2).
- Recuperación multilingüe: 59,7 R@1 global en XM3600 (36 idiomas), el mejor entre modelos de hasta 4B; 59,7 en los 35 idiomas no ingleses frente a 57,8 en inglés.
- Robustez de resolución: el rendimiento se mantiene estable entre 224 y 1036 px.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 1,24B parámetros, en precisión de 16 bits los pesos ocupan aproximadamente 2,5 GB, y el repo completo pesa 2,5 GB.
- GPU recomendadas: NVIDIA H100 para indexación de grandes colecciones de imagen y vídeo, según la model card; el tamaño reducido sugiere viabilidad en GPUs de gama alta con menos memoria, aunque no se proporcionan cifras concretas.
- GPU de consumo: no se especifica compatibilidad; el tamaño de 1,24B parámetros y 2,5 GB de repo hacen plausible su ejecución en GPUs de consumo con memoria suficiente, pero no hay confirmación en la información disponible.
- Opciones de despliegue: la librería es `transformers` con código personalizado (`custom_code`) y compatibilidad con `sentence-transformers`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: la model card remite al paper para las mediciones de throughput; no se ofrecen cifras en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Recuperación imagen | Recuperación vídeo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Clipstral | 1,24B | 80,2 | 64,0 | Apache 2.0 | Hugging Face |
| Qwen3-VL-Embedding-2B | 2,13B | 77,5 | 61,9 | No disponible | Hugging Face |
| SigLIP2-g | 1,87B | 73,4 | 47,4 | No disponible | Hugging Face |
| PE-Core-G | 2,42B | 71,0 | 60,9 | No disponible | Hugging Face |
| EmbeddingGemma 2 | 0,44B | 75,8 | 61,0 | No disponible | Hugging Face |

Clipstral lidera la recuperación de imagen y vídeo entre los modelos de hasta 4B comparados, con un tamaño intermedio (1,24B) frente a alternativas de 0,44B a 3,63B. En clasificación de imagen queda por detrás de PE-Core-G (81,6 frente a 79,2) y en clasificación de vídeo por detrás de Qwen3-VL-Embedding-2B (57,8 frente a 57,0). La licencia Apache 2.0 es una ventaja frente a alternativas cuya licencia no se detalla en la información disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la información proporcionada; al ser un modelo entrenado con datos web multimodales, es probable que herede sesgos de representación, pero no hay confirmación oficial.
- Riesgo de alucinación: al ser un codificador y no un generador, no produce texto; el riesgo se traslada a falsos positivos en recuperación y clasificación, especialmente en pares texto-visual ambiguos.
- Limitaciones de contexto o idioma: la torre de texto no tiene límite fijo declarado, pero el rendimiento multilingüe se evalúa en 36 idiomas; idiomas fuera de esa cobertura pueden degradarse.
- Vídeo: el modelo se entrena y evalúa con 16 fotogramas por clip; clips más largos requieren muestreo y pueden perder información temporal.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución; no se indican restricciones adicionales.
- Caveats para producción: el repo requiere código personalizado (`custom_code`) y no se documentan opciones de cuantización ni despliegue con servidores de inferencia estándar; el rendimiento de throughput debe consultarse en el paper antes de dimensionar infraestructura.
- El modelo tiene 0 descargas y 0 likes en el momento de la ficha, lo que indica una adopción aún nula y ausencia de validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/Hyphonical/Mistral-Multimodal-Embed-1B-Burn
- Paper: https://arxiv.org/abs/2611.40240
- Blog post: https://mistral.ai/news/mistral-multimodal-embed
- GitHub: https://github.com/mistralai/mistral-multimodal-embed
