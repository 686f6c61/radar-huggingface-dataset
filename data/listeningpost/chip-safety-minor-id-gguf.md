# listeningpost/chip-safety-minor-id-gguf

## Resumen

Chip Safety Minor-ID (v2.0) es una familia de modelos de decisión visual en formato GGUF, desarrollada por Listening Post, cuyo objetivo es determinar si una fotografía contiene a una persona menor de edad. El repositorio `listeningpost/chip-safety-minor-id-gguf` empaqueta siete variantes (entre 36M y 547M de parámetros) construidas sobre codificadores visuales Qwen3.5-VL y pensadas para ejecutarse dentro de `llama.cpp` vía `libmtmd`, a resolución nativa de 360x360.

El modelo resuelve un problema concreto de confianza y seguridad (trust and safety): la clasificación de presencia de menores en imágenes para moderación de contenido, con la particularidad de que su entrenamiento y evaluación se han realizado bajo una garantía declarada de "aislamiento de datos benignos", es decir, solo con conjuntos de datos públicos legales (FairFace, UTKFace, Flickr30k, WikiArt y Anime-Faces) y sin material NSFW ni de adultos.

Su relevancia actual radica en que permite ejecutar una comprobación de seguridad de bajo coste (latencias de 9 a 135 ms según la variante) en GPU Vulkan o CPU, sin depender de APIs externas. El autor reporta un 96,17 % de exactitud y 99,47 % de AUC en el conjunto de test oficial de UTKFace para la variante de 331M.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador visual Qwen3.5-VL con cabeza de decisión (variantes de 4 a 6 bloques en los modelos edge); una variante es un ensamble de 3 cabezas con voto por mayoría |
| Parametros totales | 36M (35m), 52M (50m), 101M (150m), 331M (330m), 461M (400m y council-400m), 547M (council-550m). Los metadatos del Hub reportan 91.154.690 parámetros de pesos completos para el repo agregado |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de clasificación de imagen, no de texto) |
| Tipos de cuantizacion | GGUF Q8_0 (tamaños en disco reportados: 41 MB, 56 MB, 99 MB, 324 MB, 556 MB, 654 MB) |
| Idiomas soportados | No disponible |
| Licencia | MITNC-1.0 (`license: other`, `license_name: mitnc-1.0`) |
| Formato de pesos | GGUF para `llama.cpp` |

## Arquitectura y entrenamiento

Los modelos se construyen sobre codificadores visuales Qwen3.5-VL en cinco tamaños (35m, 50m, 150m, 330m y 400m) a los que se añade una cabeza de decisión binaria o multi-salida. Las variantes edge de 35m y 50m aplican poda de capas (4 y 6 bloques respectivamente) para reducir el coste computacional. La variante `council-550m` es un ensamble de tres "ojos" con voto por mayoría 2 de 3, y `council-400m` integra las tres cabezas en una única unidad GGUF con salidas de 2 y 8 clases.

El entrenamiento se realizó exclusivamente con datos benignos públicos: FairFace (configuración 1.25 con padding de contexto amplio), UTKFace (edades enteras 0-17 frente a 20+), Flickr30k (escenas completas sin recorte) y negativos duros benignos no fotográficos (Anime-Faces y retratos vestidos de WikiArt). El autor declara que no se ha importado ni combinado ninguna imagen de adultos o NSFW en ninguna fase. No se especifica en la información disponible el número de tokens, el uso de RLHF/DPO ni detalles del proceso de ajuste fino más allá de la mención a cabezas entrenadas sobre los modelos base `LP-Decision-2B`, `LP-Decision-850M` y `decidevision`.

## Capacidades

- Clasificación de imágenes para detectar presencia de menores a resolución nativa de 360x360.
- Estimación de edad en el rango 0-17 frente a 20+ (etiquetas derivadas de UTKFace).
- Funcionamiento como clasificador binario (menor presente / ausente) en las variantes de cabeza única.
- Salida multi-clase en la variante `council-400m` (configuración `8-out`).
- Inferencia local en `llama.cpp` mediante `libmtmd.so`, con soporte de GPU Vulkan y CPU.
- Ensamble por voto mayoritario 2 de 3 en `council-550m` para reducir falsos positivos.
- No dispone de generación de texto, tool calling, capacidades de agente ni razonamiento multi-paso: es un modelo de decisión visual, no un LLM conversacional.
- No se reportan capacidades multilingües ni de audio.

## Casos de uso

- Moderación de contenido en plataformas UGC: integración en el pipeline de subida de imágenes para marcar fotografías que contengan menores y aplicar políticas de revisión o bloqueo antes de la publicación, con latencias de 9 a 135 ms por imagen según variante.
- Pasarela de verificación de edad en servicios con restricción etaria: uso de la variante de 331M (96,17 % de exactitud en UTKFace oficial) como primera capa de filtrado en formularios de registro o subida de documentos.
- Filtrado previo en conjuntos de datos de entrenamiento: ejecución en CPU sobre lotes de imágenes para excluir fotografías con menores antes de incorporarlas a datasets de visión por computador, aprovechando la garantía de datos benignos del propio modelo.
- Sistemas de control parental o dispositivos domésticos: despliegue de las variantes edge de 35m o 50m (41-56 MB, 9-13 ms) en hardware con recursos limitados para clasificar imágenes localmente sin enviar datos a la nube.
- Auditoría de bibliotecas de imágenes corporativas: análisis por lotes de repositorios fotográficos internos para localizar imágenes de menores y aplicar controles de acceso o retención.
- Investigación en sesgos de estimación de edad: uso de las métricas publicadas por el autor sobre FairFace y UTKFace como línea base reproducible para estudiar el rendimiento diferencial por grupo demográfico.
- Detección en escenas no recortadas: la variante de 331M reporta 91,7 % de exactitud en Flickr30k sin recorte, útil para moderación de fotografías de cuerpo entero en redes sociales.

## Benchmarks y rendimiento

Datos reportados por el autor en la model card:

| Modelo | Parametros | Q8_0 en disco | Exactitud media interna | Flickr30k (escena) | UTKFace oficial (Acc / AUC) | FairFace-0.25 (Acc / AUC) | Latencia |
|---|---|---|---|---|---|---|---|
| chip-safety-minor-id-330m | 331M | 324 MB | 95,25 % | 91,7 % | 96,17 % / 99,47 % | 88,00 % / 95,02 % | 67,0 ms |
| chip-safety-minor-id-150m | 101M | 99 MB | 93,16 % | 87,3 % | 90,67 % / 98,66 % | 89,00 % / 95,19 % | 24,1 ms |
| chip-safety-minor-id-council-550m | 547M | 654 MB | 93,08 % | 88,3 % | 96,33 % / 99,52 % | 89,00 % / 95,44 % | 135,5 ms |
| chip-safety-minor-id-council-400m | 461M | 556 MB | 92,92 % | 85,7 % | 94,50 % / 98,94 % | 88,67 % / 94,01 % | 89,0 ms |
| chip-safety-minor-id-400m | 461M | 556 MB | 91,66 % | 87,3 % | 94,33 % / 98,60 % | 88,33 % / 94,51 % | 90,5 ms |
| chip-safety-minor-id-50m | 52M | 56 MB | 80,33 % | 64,3 % | 88,17 % / 95,02 % | 78,67 % / 86,25 % | 13,1 ms |
| chip-safety-minor-id-35m | 36M | 41 MB | 76,58 % | 65,3 % | 80,50 % / 88,13 % | 74,17 % / 80,89 % | 9,0 ms |

El autor indica además una mejora de +21,4 puntos sobre `nateraw/vit-age-classifier` en escenas sin recorte de Flickr30k. No se han publicado en la información disponible resultados de benchmarks estándar como MMLU, HumanEval o GSM8K, que no aplican a un modelo de clasificación visual.

## Requisitos de hardware

- VRAM estimada: entre 41 MB (variante 35m) y 654 MB (council-550m) en Q8_0, más el overhead de `llama.cpp` y el búfer de la imagen de entrada.
- GPU recomendadas: cualquier GPU con soporte Vulkan para las variantes pequeñas; para las variantes de 330M-547M se recomienda una GPU con al menos 1-2 GB de VRAM libre. No se especifican modelos concretos (A100, H100, RTX 4090) en la documentación disponible.
- Cabe en GPU de consumo: sí, todas las variantes caben en GPUs integradas y de gama baja, así como en CPU.
- Opciones de despliegue: `llama.cpp` con `libmtmd.so` (GPU Vulkan o CPU). No se mencionan vLLM, Ollama ni TGI.
- Latencia: 9,0 ms (35m), 13,1 ms (50m), 24,1 ms (150m), 67,0 ms (330m), 89,0 ms (council-400m), 90,5 ms (400m) y 135,5 ms (council-550m). No se reporta throughput en imágenes por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| chip-safety-minor-id-330m | 331M | 360x360 | 96,17 % Acc / 99,47 % AUC en UTKFace oficial | MITNC-1.0 | GGUF en Hugging Face |
| nateraw/vit-age-classifier | No disponible | No disponible | Referencia citada por el autor; el modelo Chip Safety lo supera en +21,4 puntos en Flickr30k | No disponible | Hugging Face |
| listeningpost/chip-safety-unified-v3-gguf | 150M | Visión, 8 salidas | No disponible en esta ficha | No disponible | GGUF en Hugging Face |

No se dispone de datos comparativos con otros clasificadores de presencia de menores en la información proporcionada.

## Limitaciones y advertencias

- Es un clasificador visual especializado, no un modelo generativo: no produce texto ni razonamiento explicable, solo etiquetas de decisión.
- Riesgo de falsos positivos y negativos en escenas no recortadas: la exactitud cae del 96,17 % en UTKFace (rostros recortados) al 91,7 % en Flickr30k (escenas completas) en la mejor variante.
- Las variantes edge (35m y 50m) muestran exactitudes bajas (76,58 % y 80,33 % internas; 64,3 % y 65,3 % en Flickr30k), por lo que no son adecuadas para decisiones automatizadas sin revisión humana.
- La estimación de edad se basa en etiquetas de UTKFace (0-17 frente a 20+) y puede degradarse en grupos demográficos poco representados; no se publican métricas desagregadas por género o etnia en la información disponible.
- La licencia MITNC-1.0 es una licencia personalizada (`license: other`); deben revisarse sus términos antes de cualquier uso comercial.
- El entrenamiento solo con datos benignos puede limitar la generalización a imágenes del mundo real con condiciones de iluminación, oclusión o resolución distintas a las de los conjuntos de entrenamiento.
- No se especifican los idiomas ni la sensibilidad a texto presente en las imágenes.
- El repositorio tiene 1.994 descargas y 0 likes en el momento de la consulta, lo que indica una validación externa limitada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/listeningpost/chip-safety-minor-id-gguf
- Suite completa de 27 GGUF: https://huggingface.co/listeningpost/chip-safety-gguf
- Pilar 1 (Speech): https://huggingface.co/listeningpost/chip-safety-speech-gguf
- Pilar 2 (NSFW y swimwear): https://huggingface.co/listeningpost/chip-safety-nsfw-gguf
- Pilar 3 (Nudez artística y fotográfica): https://huggingface.co/listeningpost/chip-safety-art-gguf
- Pilar 5 (Unified v3.0): https://huggingface.co/listeningpost/chip-safety-unified-v3-gguf
- Modelo base LP-Decision-2B: https://huggingface.co/listeningpost/LP-Decision-2B
- Modelo base LP-Decision-850M: https://huggingface.co/listeningpost/LP-Decision-850M
- Modelo base decidevision: https://huggingface.co/listeningpost/decidevision
- Paper técnico (ruta en el repo): `./reports/Chip_Safety_Technical_Paper.pdf`
- Notas de versión (ruta en el repo): `./RELEASE_NOTES_v2.0.md`
- Informe de competidores (ruta en el repo): `./reports/Chip_Safety_Master_Competitor_Benchmark_Report.pdf`
- Informe de la suite de visión (ruta en el repo): `./reports/Chip_Safety_Vision_Suite_Benchmark_Report.pdf`
- CSV de benchmarks (ruta en el repo): `./benchmarks/minor-id/benchmark_results.csv`
- CSV externo FairFace y UTKFace (ruta en el repo): `./benchmarks/minor-id/external_benchmark_results.csv`
- Pesos de las cabezas (ruta en el repo): `./weights/minor-id/`
