# cdleong/signclip-multilingual

## Resumen

SignCLIP multilingual es un modelo de representación multimodal que proyecta poses de lengua de signos y texto en un espacio vectorial común de 768 dimensiones, entrenado de forma contrastiva al estilo de CLIP. Los pesos originales fueron entrenados por Zifan Jiang, Gerard Sant, Amit Moryossef, Mathias Müller, Rico Sennrich y Sarah Ebling (Universidad de Zúrich) sobre el corpus Spread the Sign, en el marco del experimento E7.2 del artículo SignCLIP (EMNLP 2024). Esta versión concreta, publicada por cdleong, es una conversión del checkpoint original de fairseq a `safetensors` para poder usarse sin dependencias de fairseq.

El modelo resuelve la tarea de alinear lengua de signos y texto: permite recuperación signo-a-texto, texto-a-signo y similitud signo-a-signo. Es relevante porque ofrece una alternativa ligera (194 millones de parámetros, 0,8 GB en el repositorio) para aplicaciones de accesibilidad, búsqueda de vídeos por signo y análisis de corpus de lenguas de signos, sin necesidad de infraestructura de entrenamiento. La arquitectura combina una torre de pose basada en un BERT de 12 capas sobre poses MediaPipe Holistic (hasta 256 fotogramas) y una torre de texto `bert-base-cased` ajustada, con prompts etiquetados por idioma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dos torres contrastivas: torre de pose (BERT de 12 capas sobre poses MediaPipe Holistic) y torre de texto (`bert-base-cased` ajustado) |
| Parametros totales | 194.232.576 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Hasta 256 fotogramas de pose (ampliable a 510 en `config.json`, fuera de distribución); texto limitado por la ventana de `bert-base-cased` |
| Tipos de cuantizacion | no disponible (pesos publicados en `safetensors`; no se documentan variantes GGUF ni cuantizadas) |
| Idiomas soportados | Multilingüe (prompts con etiquetas de idioma y de lengua de signos, p. ej. `<en> <ase>`, `<en> <gsg>`, `<de> <sgg>`) |
| Licencia | MIT |
| Formato de pesos | `safetensors` |

## Arquitectura y entrenamiento

El modelo sigue el esquema de aprendizaje contrastivo tipo CLIP aplicado a lengua de signos. La torre de pose es un BERT de 12 capas que consume poses MediaPipe Holistic: cuerpo, 128 puntos del contorno facial y ambas manos, con 609 características por fotograma y un máximo de 256 fotogramas. La torre de texto parte de `bert-base-cased` y se ajusta para recibir prompts con etiquetas de idioma y de lengua de signos. Los embeddings resultantes se obtienen por mean pooling y no están normalizados L2; la puntuación de pares se calcula con producto escalar, igual que en el código original.

El entrenamiento se realizó sobre datos de pose de Spread the Sign (signos aislados en múltiples lenguas de signos), según se describe en el artículo. La conversión desde el checkpoint de fairseq `baseline_temporal_checkpoint_best.pt` (2.612.374.849 bytes) eliminó el estado del optimizador y los pesos no usados del pooler de BERT, y conservó en la torre de pose solo las filas [CLS] y [SEP] de los embeddings de palabra. La verificación reportada reproduce los embeddings del código original (J22Melody/fairseq `a819944`) con una diferencia de hasta 3,2e-6 para poses y 1e-6 para texto. El SHA-256 del checkpoint fuente queda registrado en `config.json`.

## Capacidades

- Extracción de características (`feature-extraction`) en un espacio compartido de 768 dimensiones para pose y texto.
- Recuperación signo-a-texto: dada una pose, encontrar el texto o la etiqueta correspondiente.
- Recuperación texto-a-signo: dado un texto, localizar poses o vídeos compatibles.
- Similitud signo-a-signo: comparar poses entre sí, por ejemplo para buscar vídeos que contengan un signo concreto.
- Soporte multilingüe mediante etiquetas de idioma y de lengua de signos en los prompts.
- No incluye generación de texto, tool calling, razonamiento multi-paso ni capacidades de agente; es un modelo de representación, no un modelo generativo.
- No soporta visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Búsqueda de vídeos por signo: indexar un archivo de vídeos de lengua de signos convirtiendo cada clip a pose MediaPipe y almacenando su embedding; una consulta en pose recupera los clips más similares mediante producto escalar.
- Diccionario inverso texto-a-signo: dado un término escrito con etiqueta de lengua de signos, recuperar las poses del corpus Spread the Sign que mejor coinciden, útil para herramientas de aprendizaje de vocabulario.
- Accesibilidad en interfaces: alinear entradas de lengua de signos con etiquetas de texto para construir sistemas de búsqueda o navegación accesible en aplicaciones web.
- Anotación y curación de corpus: agrupar poses por similitud para detectar duplicados, variantes o errores de etiquetado en conjuntos de datos de lenguas de signos.
- Investigación lingüística comparada: comparar signos entre lenguas de signos distintas proyectando poses y textos en el mismo espacio y midiendo distancias.
- Sistemas de recomendación de contenido en lengua de signos: ordenar vídeos o lecciones según la similitud de sus signos con los de un usuario o consulta.
- Prototipado de pipelines de traducción asistida: usar el modelo como recuperador previo que alimenta un traductor o un sistema de subtitulado, aprovechando su bajo coste de despliegue.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite al artículo SignCLIP (EMNLP 2024) para detalles de particiones y resultados de evaluación, pero no incluye cifras en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 0,8 GB en `safetensors`, por lo que la inferencia en precisión completa requiere aproximadamente 1-2 GB de VRAM, incluyendo overhead de activaciones.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM es suficiente; modelos como RTX 3060, RTX 4090, A100 o H100 funcionan sin problema, aunque el modelo es lo bastante pequeño para ejecutarse en CPU.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna e incluso en equipos sin GPU dedicada.
- Opciones de despliegue: la librería `signclip-inference` (instalable desde `git+https://github.com/cleong110/signclip-inference`) es la vía documentada; no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SignCLIP multilingual (este modelo) | 194.232.576 | 256 fotogramas de pose | Recuperación pose-texto contrastiva | MIT | Hugging Face (`cdleong/signclip-multilingual`) |
| SignCLIP original (fairseq) | no disponible en la información | 256 fotogramas (hasta 510 configurable) | Recuperación pose-texto contrastiva | MIT (según la model card) | Checkpoint en Google Drive y código en J22Melody/fairseq |
| Otros modelos comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

La única alternativa documentada es el checkpoint original de fairseq del que deriva esta conversión; no se dispone de información sobre otros modelos de la misma categoría en los datos proporcionados.

## Limitaciones y advertencias

- La entrada debe ser poses MediaPipe Holistic; otros estimadores de pose como OpenPose o DWPose no están soportados.
- El modelo se entrenó con entradas de hasta 256 fotogramas; vídeos más largos requieren ventanas (`embed_windows`) o truncamiento. Ampliar `max_pose_frames` hasta 510 es posible, pero el autor original indica que entradas más largas quedan fuera de distribución y no están probadas.
- Se entrenó con signos aislados: los embeddings de signado continuo están fuera de distribución y sus resultados deben verificarse.
- Los datos de pose identifican parcialmente al signante (proporciones corporales, estilo de movimiento); deben tratarse con la misma cautela que un vídeo.
- Los embeddings no están normalizados L2; usar producto escalar en lugar de similitud coseno para reproducir el comportamiento original.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí existe riesgo de falsos positivos en la recuperación cuando las poses quedan fuera de distribución.
- La licencia MIT exige acreditar a los autores originales y el artículo; la model card indica que los pesos se comparten con permiso de Zifan Jiang bajo esa condición.
- La conversión y la librería `signclip-inference` se atribuyen a Claude Opus 5.5 (Anthropic) junto con Colin Leong, según la model card.

## Enlaces

- Hugging Face: https://huggingface.co/cdleong/signclip-multilingual
- Repositorio de inferencia: https://github.com/cleong110/signclip-inference
- Código y checkpoints originales (fairseq, examples/MMPT): https://github.com/J22Melody/fairseq/tree/main/examples/MMPT
- Checkpoint original en Google Drive: https://drive.google.com/file/d/1_B_VZMaLqY1nV6z9AokWU_G6LvOQLZFu/view
- Artículo SignCLIP (EMNLP 2024): https://aclanthology.org/2024.emnlp-main.518/
- DOI del artículo: https://doi.org/10.18653/v1/2024.emnlp-main.518
