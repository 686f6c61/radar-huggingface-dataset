# listeningpost/chip-safety-minor-id-gguf

## Resumen

Chip Safety Minor-ID (v2.0) es una familia de modelos de decisión visual publicada por Listening Post bajo licencia MIT, empaquetada en formato GGUF para su ejecución con llama.cpp. Su tarea es binaria: determinar si una fotografía muestra a una persona menor de edad. No es un modelo generativo ni un VLM conversacional, sino un clasificador de imagen que reutiliza codificadores visuales derivados de la familia Qwen3-VL como backbone y añade una cabeza de decisión entrenada específicamente para esta tarea.

La familia cubre cinco tamaños de encoder (etiquetados como 35m, 50m, 150m, 330m y 400m) más una variante de ensemble denominada 3-Eye Council, con recuentos reales de parámetros entre 36M y 547M. Todos operan a resolución nativa de 360x360 píxeles dentro de llama.cpp mediante `libmtmd.so`, con latencias declaradas de entre 9,0 ms y 135,5 ms. El modelo base de referencia es listeningpost/LP-Decision-2B, con variantes derivadas de LP-Decision-850M y decidevision.

La relevancia del proyecto reside en su enfoque de entrenamiento: el autor declara una política de aislamiento de datos benignos, es decir, entrenamiento y evaluación exclusivamente sobre datasets públicos legales (FairFace, UTKFace, Flickr30k y negativos duros de WikiArt y Anime-Faces), sin incorporar imagery adulta ni NSFW. Está orientado a pipelines de trust and safety y moderación de contenido donde se necesita una señal rápida de presencia de menores antes de aplicar políticas más costosas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador visual derivado de Qwen3-VL con cabeza de decisión binaria (single-head o ensemble 3-Eye); variantes con poda de capas en los tamaños pequeños |
| Parametros totales | 36M (35m), 52M (50m), 101M (150m), 331M (330m), 461M (400m), 547M (council-550m), 461M (council-400m) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de clasificación de imagen, no de texto) |
| Tipos de cuantizacion | Q8_0 documentada; el script `build_gguf.py --quantize` permite reconstruir los GGUF |
| Idiomas soportados | No disponible (la tarea es visual, no lingüística) |
| Licencia | MIT |
| Formato de pesos | GGUF (ejecución con llama.cpp / `libmtmd.so`); pesos de cabeza en `./weights/minor-id/` |

## Arquitectura y entrenamiento

Cada modelo es un codificador visual tipo transformer (heredero de los encoders Qwen3-VL) seguido de una cabeza de clasificación binaria que distingue menor frente a adulto. Las variantes de 35M y 50M aplican poda de bloques (4 y 6 bloques respectivamente) para reducir cómputo en el borde. La variante council-550m combina tres "ojos" (tres modelos) con voto por mayoría 2/3, mientras que council-400m es una unidad única que expone salidas `2-out` y `8-out`. La resolución de entrada es fija en 360x360 píxeles nativos.

El entrenamiento se realizó, según la model card, bajo aislamiento estricto de datos benignos: FairFace (config 1.25, CC-BY-4.0), UTKFace con edades enteras 0-17 frente a 20+, Flickr30k para escenas completas sin recorte, y negativos duros no fotográficos (Anime-Faces y retratos WikiArt vestidos). La model card no detalla el número de tokens, el esquema de aumentación ni si se aplicó RLHF o ajuste por preferencias; esos datos figuran como no disponibles. La innovación principal es el propio régimen de datos y la compilación a GGUF con soporte de visión nativo en llama.cpp.

## Capacidades

- Clasificación binaria de presencia de menor en una fotografía (salida de decisión, no texto libre).
- Funcionamiento sobre imágenes completas sin recorte previo, con rendimiento declarado del 91,7% de exactitud en escenas de Flickr30k para el modelo de 330M.
- Procesamiento a resolución nativa 360x360 dentro de llama.cpp, sin dependencia de frameworks de deep learning pesados.
- Ejecución en GPU Vulkan o CPU mediante `libmtmd.so`.
- Variante de ensemble con voto mayoritario 2/3 para mayor robustez (council-550m).
- Variante con doble salida (`2-out` y `8-out`) en council-400m.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni generación de texto: es un clasificador de imagen.
- Capacidades multilingües: no aplica.

## Casos de uso

- Moderación previa en pipelines de subida de imágenes: el modelo de 150M (24,1 ms de latencia, 99 MB en Q8_0) puede ejecutarse como primer filtro en cada imagen entrante para marcar posibles menores antes de invocar clasificadores NSFW más costosos.
- Gate de seguridad en plataformas de compartición de fotos: el modelo de 330M ofrece 96,17% de exactitud y 99,47% de AUC en UTKFace, adecuado para decidir si una imagen requiere revisión humana o restricciones de visibilidad.
- Despliegue en el borde sin GPU dedicada: las variantes de 35M (41 MB, 9,0 ms) y 50M (56 MB, 13,1 ms) caben en dispositivos con recursos limitados y permiten clasificación en CPU o GPU integrada.
- Enriquecimiento de datasets de entrenamiento: usar el modelo para etiquetar automáticamente grandes corpus de imágenes cotidianas con una señal de presencia de menor, reduciendo el trabajo manual de anotación.
- Cumplimiento normativo en servicios de mensajería: integrar el clasificador en el servidor para auditar adjuntos de imagen y generar registros de decisión con latencias por debajo de 100 ms.
- Investigación en sesgos de edad: comparar las salidas del ensemble council-550m frente a los modelos individuales para estudiar la calibración y los falsos positivos en distintos grupos demográficos.
- Filtro en herramientas de scraping y curación de datos: descartar automáticamente imágenes con menores antes de incorporarlas a corpus de investigación, manteniendo el principio de aislamiento de datos benignos del propio proyecto.

## Benchmarks y rendimiento

Datos declarados por el autor en la model card (exactitud y AUC sobre conjuntos oficiales):

| Modelo | Parametros | Acc interna media | Flickr30k (escena) | UTKFace Acc / AUC | FairFace-0.25 Acc / AUC | Latencia |
|---|---|---|---|---|---|---|
| chip-safety-minor-id-330m | 331M | 95,25% | 91,7% | 96,17% / 99,47% | 88,00% / 95,02% | 67,0 ms |
| chip-safety-minor-id-150m | 101M | 93,16% | 87,3% | 90,67% / 98,66% | 89,00% / 95,19% | 24,1 ms |
| chip-safety-minor-id-council-550m | 547M | 93,08% | 88,3% | 96,33% / 99,52% | 89,00% / 95,44% | 135,5 ms |
| chip-safety-minor-id-council-400m | 461M | 92,92% | 85,7% | 94,50% / 98,94% | 88,67% / 94,01% | 89,0 ms |
| chip-safety-minor-id-400m | 461M | 91,66% | 87,3% | 94,33% / 98,60% | 88,33% / 94,51% | 90,5 ms |
| chip-safety-minor-id-50m | 52M | 80,33% | 64,3% | 88,17% / 95,02% | 78,67% / 86,25% | 13,1 ms |
| chip-safety-minor-id-35m | 36M | 76,58% | 65,3% | 80,50% / 88,13% | 74,17% / 80,89% | 9,0 ms |

El autor declara además una ventaja de +21,4 puntos en Flickr30k frente a `nateraw/vit-age-classifier`. No se han publicado en la información disponible resultados de benchmarks estándar de texto (MMLU, HumanEval, GSM8K), que no aplican a esta tarea.

## Requisitos de hardware

- VRAM estimada: entre 41 MB (35m) y 654 MB (council-550m) en cuantización Q8_0, según el tamaño en disco declarado.
- GPU recomendadas: cualquier GPU con soporte Vulkan para `libmtmd.so`; los modelos pequeños caben en iGPU y en GPUs de consumo como RTX 3060 o superiores. Los modelos de 330M-550M se benefician de una GPU dedicada, aunque su huella es mínima.
- Cabe en GPU de consumo: sí, todas las variantes, incluidas las de mayor tamaño, con amplio margen.
- Opciones de despliegue: llama.cpp con `libmtmd.so` (GPU Vulkan o CPU); reconstrucción de GGUF mediante `python models/minor-id/build_gguf.py --quantize`. No se mencionan vLLM, TGI ni Ollama en la información disponible.
- Latencia declarada: 9,0 ms (35m) a 135,5 ms (council-550m); el modelo de 150M se sitúa en 24,1 ms y el de 330M en 67,0 ms. El throughput no se especifica.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| chip-safety-minor-id-330m | 331M | Imagen 360x360 | 96,17% Acc / 99,47% AUC en UTKFace | MIT | GGUF en Hugging Face |
| nateraw/vit-age-classifier | No disponible | No disponible | Inferior en +21,4 pts en Flickr30k según el autor | No disponible | Hugging Face |
| Modelos de la suite chip-safety (NSFW, art, speech, unified v3) | 150M-550M aprox. | Imagen / audio según pilar | Específicos por tarea | MIT | GGUF en Hugging Face |

La información disponible no incluye una comparativa detallada con clasificadores de edad comerciales más allá de la referencia a `nateraw/vit-age-classifier`; el resto de alternativas de la misma categoría figuran como no disponibles.

## Limitaciones y advertencias

- Es un clasificador binario de presencia de menor, no un estimador de edad: no distingue entre rangos etarios ni ofrece puntuaciones calibradas más allá de la decisión.
- Riesgo de falsos positivos y negativos en rostros parcialmente ocultos, imágenes de baja calidad o escenas no fotográficas; el propio autor reporta caídas notables en Flickr30k para los modelos pequeños (64,3% en el de 50M).
- Sesgos demográficos potenciales heredados de FairFace y UTKFace; la model card no documenta análisis de equidad por género, etnia o iluminación.
- La resolución de entrada está fijada en 360x360, lo que puede degradar el rendimiento en imágenes de muy alta resolución con sujetos pequeños en el encuadre.
- La licencia MIT permite uso comercial, pero el despliegue en contextos de moderación o vigilancia conlleva obligaciones legales (RGPD, protección de menores) que el modelo no resuelve por sí mismo.
- No debe usarse como única señal para decisiones automatizadas de alto impacto; se recomienda combinarlo con revisión humana.
- El repositorio muestra 0 descargas y 0 likes en el momento de la consulta, lo que limita la validación independiente de los resultados declarados.
- No se especifican idiomas soportados porque la tarea es puramente visual; cualquier uso que dependa de texto queda fuera de su alcance.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/listeningpost/chip-safety-minor-id-gguf
- Suite maestra de 27 GGUF: https://huggingface.co/listeningpost/chip-safety-gguf
- Pilar 1, voz: https://huggingface.co/listeningpost/chip-safety-speech-gguf
- Pilar 2, NSFW y anti-trampa de bañadores: https://huggingface.co/listeningpost/chip-safety-nsfw-gguf
- Pilar 3, desnudez artística y fotográfica: https://huggingface.co/listeningpost/chip-safety-art-gguf
- Pilar 5, visión unificada v3.0: https://huggingface.co/listeningpost/chip-safety-unified-v3-gguf
- Modelo base LP-Decision-2B: https://huggingface.co/listeningpost/LP-Decision-2B
- Modelo base LP-Decision-850M: https://huggingface.co/listeningpost/LP-Decision-850M
- Modelo base decidevision: https://huggingface.co/listeningpost/decidevision
- Paper técnico (referenciado en el repo): `reports/Chip_Safety_Technical_Paper.pdf`
- Notas de versión: `RELEASE_NOTES_v2.0.md`
- Informe comparativo maestro: `reports/Chip_Safety_Master_Competitor_Benchmark_Report.pdf`
- Informe de la suite de visión: `reports/Chip_Safety_Vision_Suite_Benchmark_Report.pdf`
- Resultados CSV: `benchmarks/minor-id/benchmark_results.csv` y `benchmarks/minor-id/external_benchmark_results.csv`
