# Asher-1/sam3-gguf

## Resumen

Asher-1/sam3-gguf es un repositorio de pesos en formato GGUF para SAM 3 (Segment Anything Model 3) y la familia SAM 2, publicados por el desarrollador Asher-1 como parte del proyecto sam3.cpp/sam3-ggml. No se trata de un modelo de lenguaje, sino de un conjunto de modelos de segmentación y detección de imágenes y vídeo listos para ejecutar sin necesidad de pesos PyTorch ni pasos de conversión. El repositorio agrupa 40 ficheros GGUF (unos 14 GB según la model card, aunque la ficha de Hugging Face indica 29,2 GB de tamaño total del repo) que cubren dos arquitecturas: SAM 3 (ViT-32 como backbone, codificador de texto y detector DETR, 850M parámetros) y la familia SAM 2/SAM 2.1 con backbone Hiera en tamaños tiny, small, base_plus y large.

La relevancia de esta publicación radica en que SAM 3 incorpora detección guiada por texto (PCS, Promptable Concept Segmentation): el usuario escribe "cat" y el modelo devuelve todas las instancias de gatos en la imagen, además de segmentación por punto o caja (PVS) y seguimiento en vídeo. Todo ello empaquetado en GGUF con cuantizaciones f32, f16, q8_0, q4_1 y q4_0, lo que permite ejecutar el modelo en GPU de consumo e incluso en CPU mediante el runtime C++ del proyecto.

El repositorio incluye un parche de alineación de tokenizador y tracker (septiembre de 2026) que repara la tabla de merges BPE (48.894 filas oficiales, con 6 merges que empezaban por `#` que se perdían) y añade hiperparámetros de alineación del tracker de SAM 3. Los ficheros anteriores al 13 de septiembre de 2026 pueden repararse con el script `scripts/fix_gguf_merges.py`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SAM 3: ViT-32 (backbone visual) + codificador de texto + detector DETR. Familia SAM 2: backbone Hiera |
| Parametros totales | SAM 3: 850M (según model card); 80.833.922 en safetensors del repo. SAM 2: 39M (tiny), 46M (small), 81M (base_plus), 224M (large) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; modelo de visión) |
| Tipos de cuantizacion | f32, f16, q8_0, q4_1, q4_0 |
| Idiomas soportados | no disponible (prompts de texto en lenguaje natural, idioma no especificado) |
| Licencia | no disponible |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

SAM 3 combina un backbone ViT-32 para la extracción de características visuales, un codificador de texto para procesar prompts en lenguaje natural y un decodificador de tipo DETR que produce máscaras e identificadores de instancia. Esta combinación es la que habilita la segmentación guiada por concepto (PCS): a partir de una frase como "cat" el modelo detecta todas las instancias de esa categoría en la imagen. La ruta puramente visual (PVS, con puntos o cajas) y el seguimiento en vídeo comparten el mismo backbone, de modo que `sam3-visual` es funcionalmente idéntico a la ruta visual de SAM 3 completo pero sin codificador de texto, lo que reduce el tamaño a la mitad y acelera la inferencia en torno a un 40%.

La familia SAM 2/SAM 2.1 emplea un backbone Hiera y es exclusivamente visual (puntos, cajas y tracking), sin soporte de prompts de texto. El proyecto no incluye checkpoints de SAM 1, que constituye una arquitectura separada. En cuanto a datos de entrenamiento (número de tokens, composición del dataset, uso de RLHF/DPO), la información proporcionada no incluye detalles; la model card se centra en el empaquetado GGUF, los tiempos de inferencia y el parche de tokenizador. La innovación técnica destacable del repositorio es la reparación de la tabla de merges BPE del tokenizador (48.894 filas oficiales, con recuperación de los 6 merges que comenzaban por `#`) y la incorporación de hiperparámetros de alineación del tracker (`max_cond_frames_in_attn`, `use_memory_selection`, `mf_threshold_x100`).

## Capacidades

- Segmentación guiada por texto (PCS) en SAM 3 completo: introducir un concepto en lenguaje natural y obtener todas las instancias de ese concepto en la imagen.
- Segmentación por punto y por caja (PVS) en todos los modelos de la familia.
- Seguimiento de objetos en vídeo con alineación de tracker (SAM 3 y SAM 2).
- Detección de instancias con puntuación de confianza (IoU de máscara) por objeto.
- Ruta visual sin codificador de texto (`sam3-visual`), con las mismas capacidades PVS y tracking que SAM 3 completo.
- Ejecución en CPU y GPU mediante el runtime C++ del proyecto sam3-ggml.
- No dispone de generación de texto, razonamiento, código, matemáticas, tool calling ni capacidades de agente; es un modelo de visión.
- Capacidades multilingües de los prompts de texto: no especificadas en la información disponible.

## Casos de uso

- Detección y segmentación de categorías en imágenes de inventario: con `sam3-f16.gguf` se puede escribir el nombre de una categoría de producto y obtener todas las instancias presentes en la fotografía, útil para conteo automático de stock o control de calidad visual.
- Anotación semiautomática de datasets: usar PVS con puntos o cajas para generar máscaras iniciales que un humano revisa después, reduciendo el coste de etiquetado en proyectos de visión por computador.
- Seguimiento de objetos en vídeo: el tracker de SAM 3 permite mantener la identidad de un objeto a lo largo de fotogramas, aplicable a análisis de tráfico, seguimiento de animales o monitorización de líneas de producción.
- Segmentación interactiva en aplicaciones de edición de imagen: con `sam2.1_hiera_tiny_q4_0.gguf` (23 MB) se puede ofrecer selección por clic en tiempo casi interactivo (1,4 s total en RTX 3060) incluso en dispositivos con recursos limitados.
- Procesamiento en el borde (edge computing): los ficheros cuantizados q4_0 de SAM 2 tiny (23 MB) y base_plus (51 MB) caben en dispositivos embebidos y permiten segmentación local sin conexión.
- Investigación en segmentación guiada por concepto: SAM 3 completo permite experimentar con PCS y comparar la ruta visual frente a la ruta texto+visual usando los mismos pesos GGUF.
- Depuración y referencia numérica: los ficheros f32 (por ejemplo `sam2.1_hiera_tiny_f32.gguf`) sirven como referencia de precisión para validar implementaciones, aunque la model card advierte explícitamente que no deben usarse en despliegue.

## Benchmarks y rendimiento

La model card proporciona latencias medidas en una RTX 3060 con CUDA sobre una imagen de 1008×1008 y el punto (315,250) de `tests/cat.jpg`. Para SAM 3 F16 se usó `sam3_encode_image_pvs()` con 2 calentamientos y 7 ejecuciones cronometradas (p50). El resto de filas corresponden a una instantánea anterior de todos los modelos. La columna `score` es la confianza IoU de la máscara.

| Fichero | Tamano | Carga | Encode | Segment | Total | score |
|---|---:|---:|---:|---:|---:|---:|
| sam3-f32.gguf | 3,3 GB | 3,3 s | 4,2 s | 0,21 s | 7,7 s | 0,953 |
| sam3-f16.gguf | 1,8 GB | 0,81 s | 0,566 s | 0,032 s | 1,41 s | 0,953 |
| sam3-q8_0.gguf | 1,1 GB | 1,4 s | 3,5 s | 0,20 s | 5,1 s | 0,953 |
| sam3-q4_1.gguf | 730 MB | 1,1 s | 3,6 s | 0,21 s | 4,9 s | 0,937 |
| sam3-q4_0.gguf | 707 MB | 1,5 s | 3,6 s | 0,25 s | 5,3 s | 0,915 |
| sam3-visual-f16.gguf | 902 MB | 1,5 s | 2,3 s | 0,22 s | 4,0 s | 0,952 |
| sam3-visual-q8_0.gguf | 494 MB | 0,7 s | 2,2 s | 0,22 s | 3,1 s | 0,953 |
| sam3-visual-q4_1.gguf | 303 MB | 0,7 s | 2,2 s | 0,21 s | 3,1 s | 0,937 |
| sam3-visual-q4_0.gguf | 276 MB | 0,6 s | 2,2 s | 0,23 s | 3,0 s | 0,915 |
| sam2_hiera_tiny_f16.gguf | 76 MB | 0,79 s | 1,43 s | 0,37 s | 2,6 s | 0,959 |
| sam2_hiera_tiny_f32.gguf | 149 MB | 0,90 s | 0,98 s | 0,20 s | 2,1 s | 0,959 |
| sam2_hiera_tiny_q8_0.gguf | 41 MB | 0,39 s | 0,82 s | 0,16 s | 1,4 s | 0,959 |
| sam2_hiera_tiny_q4_1.gguf | 25 MB | 0,35 s | 0,81 s | 0,16 s | 1,3 s | 0,930 |
| sam2_hiera_tiny_q4_0.gguf | 23 MB | 0,43 s | 0,83 s | 0,17 s | 1,4 s | 0,933 |
| sam2_hiera_base_plus_f16.gguf | 156 MB | 0,82 s | 1,22 s | 0,20 s | 2,2 s | 0,957 |
| sam2_hiera_base_plus_f32.gguf | 309 MB | 0,97 s | 1,22 s | 0,17 s | 2,4 s | 0,957 |
| sam2_hiera_base_plus_q8_0.gguf | 84 MB | 0,93 s | 1,57 s | 0,28 s | 2,8 s | 0,955 |
| sam2_hiera_base_plus_q4_1.gguf | 51 MB | 0,73 s | 1,16 s | (truncado) | (truncado) | (truncado) |

No se han publicado resultados de benchmarks estándar (por ejemplo, COCO mAP o SA-V) en la información disponible; únicamente se ofrecen latencias y puntuaciones de confianza IoU de una prueba puntual.

## Requisitos de hardware

- SAM 3 completo F16 requiere 1,8 GB de pesos; en F32, 3,3 GB. Con q4_0 baja a 707 MB.
- SAM 3 visual F16: 902 MB; q4_0: 276 MB.
- SAM 2.1 tiny q4_0: 23 MB; base_plus q4_1: 51 MB; large F16: 431 MB, q8_0: 231 MB.
- GPU recomendada según la model card: RTX 3060 con CUDA (mediciones de referencia). Modelos mayores como A100 o H100 no se mencionan en la información disponible.
- Cabe en GPU de consumo: sí, todos los ficheros, incluido SAM 3 F32 (3,3 GB) en tarjetas con 4 GB o más de VRAM.
- Despliegue: runtime C++ del proyecto sam3-ggml (https://github.com/Asher-1/sam3-ggml); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia: SAM 3 F16 completa encode + segment en 1,41 s total (p50) en RTX 3060; SAM 2.1 tiny q4_0 en 1,4 s total. El throughput no se especifica.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Entrada de texto | Licencia | Formato |
|---|---|---|---|---|---|
| SAM 3 (este repo, sam3-f16) | 850M | no aplica | Sí (PCS) | no disponible | GGUF |
| SAM 3 visual (este repo, sam3-visual-f16) | no disponible | no aplica | No | no disponible | GGUF |
| SAM 2.1 Hiera large (este repo) | 224M | no aplica | No | no disponible | GGUF |
| SAM 2.1 Hiera tiny (este repo) | 39M | no aplica | No | no disponible | GGUF |

La información proporcionada no incluye comparaciones con implementaciones alternativas de SAM 3 fuera de este repositorio (por ejemplo, pesos originales en PyTorch o integraciones en otros runtimes), por lo que la comparativa se limita a las variantes internas del propio repositorio.

## Limitaciones y advertencias

- La licencia no está indicada en la información disponible; antes de un uso comercial es imprescindible verificar los términos del modelo original y del repositorio.
- SAM 3 y SAM 2 son modelos de visión: no generan texto ni razonan; no deben evaluarse como modelos de lenguaje.
- Los ficheros descargados antes del 13 de septiembre de 2026 pueden contener una tabla BPE incompleta (faltaban 6 merges que empezaban por `#`) y carecer de los hiperparámetros de alineación del tracker; deben repararse con `scripts/fix_gguf_merges.py`.
- Los ficheros f32 se indican explícitamente como referencia numérica y de depuración, nunca para despliegue.
- La cuantización q4_0 reduce la puntuación IoU de 0,953 a 0,915 en SAM 3, lo que puede afectar a aplicaciones que requieran máscaras de alta precisión.
- Las latencias publicadas corresponden a una única GPU (RTX 3060) y a una imagen de 1008×1008; no hay datos de escalado a otras resoluciones o hardware.
- No se dispone de información sobre sesgos, tasas de alucinación (entendida como detecciones falsas), cobertura idiomática de los prompts de texto ni límites de resolución de imagen.
- El tamaño del repositorio difiere entre la model card (unos 14 GB) y la ficha de Hugging Face (29,2 GB); conviene verificar el espacio en disco antes de la descarga completa.
- El número de parámetros también difiere: la model card indica 850M para SAM 3, mientras que el campo de safetensors del repo indica 80.833.922; esta discrepancia no se aclara en la información disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Asher-1/sam3-gguf
- Repositorio GitHub del runtime: https://github.com/Asher-1/sam3-ggml
- Descarga directa de un fichero (ejemplo): https://huggingface.co/Asher-1/sam3-gguf/resolve/main/sam3-f16.gguf
- Script de reparación de merges BPE: `scripts/fix_gguf_merges.py` (incluido en el repositorio GitHub)
