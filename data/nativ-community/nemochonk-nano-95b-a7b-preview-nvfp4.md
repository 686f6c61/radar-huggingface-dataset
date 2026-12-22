# nativ-community/NemoChonk-Nano-95B-A7B-Preview-nvfp4

## Resumen

NemoChonk-Nano-95B-A7B-Preview-nvfp4 es una conversión cuantizada en formato NVFP4 del modelo multimodal NemoChonk-Nano-95B-A7B-Preview de Mistral, publicada por la comunidad Nativ. El modelo acepta entradas de texto e imagen (pipeline image-text-to-text) y está empaquetado en la librería MLX, pensado para inferencia en Apple Silicon. La nomenclatura "95B-A7B" indica una arquitectura de mezcla de expertos (MoE) con unos 95.000 millones de parámetros totales y aproximadamente 7.000 millones activos por token, aunque estos datos no están verificados en la información disponible.

La relevancia de esta ficha radica en que la conversión aplica una cuantización mixta específica para reducir el peso en disco a 56,49 GB (más 1,88 GB del borrador MTP incluido), manteniendo en precisión nativa las partes sensibles del modelo (encoder de visión, embeddings, cabeza de salida, routers y normalizaciones). Además, incluye un drafter de predicción multi-token (MTP) que permite decodificación especulativa automática en MLX-VLM, lo que reduce la latencia en hardware de Apple.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos) multimodal, familia Mistral 5; no se detalla el número de capas ni de expertos |
| Parámetros totales | 95B (según nomenclatura; no verificado) |
| Parámetros activos | 7B (según nomenclatura; no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | NVFP4 (grupos de 16) en 248 proyecciones de lenguaje; MXFP4 (grupos de 32) en expertos enrutados; precisión nativa en visión, embeddings, cabeza de salida, routers y normalizaciones |
| Idiomas soportados | no disponible |
| Licencia | Mistral 5 Ecosystem Open-Weight License (licencia "other") |
| Formato de pesos | safetensors (MLX), 4 bits; incluye `mtp-native.safetensors` |

## Arquitectura y entrenamiento

La información disponible indica que el modelo base pertenece a la familia Mistral 5 y sigue una arquitectura MoE con activación dispersa (95B totales, 7B activos según la nomenclatura). La conversión de Nativ aplica cuantización NVFP4 a 248 proyecciones del bloque de lenguaje (atención y feed-forward), mientras que los expertos enrutados conservan su MXFP4 original con grupos de 32. Los componentes críticos para la estabilidad numérica —encoder de visión, embeddings, cabeza de salida, routers y capas de normalización— se mantienen en la precisión nativa del modelo original.

El checkpoint incluye un cabezal de predicción multi-token (MTP) con los tensores originales de Mistral, que actúa como modelo borrador para decodificación especulativa. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento multimodal: acepta prompts de texto e imagen (pipeline image-text-to-text).
- Modo de razonamiento configurable mediante el parámetro `--reasoning-effort` (por ejemplo, `low`), lo que sugiere soporte de etiquetas think y control del esfuerzo de razonamiento.
- Decodificación especulativa mediante el drafter MTP incluido, activada automáticamente en MLX-VLM.
- Procesamiento de imágenes para preguntas visuales (VQA) mediante `--image`.
- Soporte de tool calling y agentes: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.
- Capacidades de audio: no disponible.

## Casos de uso

- Asistente visual local en Mac: el modelo puede responder preguntas sobre imágenes (por ejemplo, describir capturas de pantalla o documentos escaneados) ejecutándose íntegramente en Apple Silicon gracias al formato MLX y a los 56,49 GB de pesos cuantizados.
- Análisis de documentos con imagen y texto: combinando entrada de imagen y prompt textual se pueden extraer datos de facturas, gráficos o formularios en flujos de trabajo locales sin enviar datos a la nube.
- Razonamiento con esfuerzo ajustable: el parámetro `--reasoning-effort` permite configurar respuestas rápidas (`low`) para tareas simples o mayor profundidad para problemas complejos, útil en pipelines donde la latencia importa.
- Generación de texto de baja latencia en estación de trabajo: el drafter MTP incluido acelera la decodificación especulativa, adecuado para aplicaciones interactivas en Mac con chip de gama alta.
- Prototipado de agentes multimodales: la combinación de visión y lenguaje permite construir prototipos de agentes que interpretan el estado de una interfaz gráfica o de un entorno visual.
- Evaluación comparativa de cuantizaciones: al existir una colección de formatos de cuantización del mismo modelo base, este checkpoint sirve para medir el impacto de NVFP4 frente a otras precisiones en calidad y velocidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Peso en disco: 56,49 GB para los tensores objetivo más 1,88 GB del archivo MTP (`mtp-native.safetensors`); el repositorio ocupa 58,4 GB.
- Memoria en tiempo de ejecución: depende de la longitud de contexto y de la configuración de caché; no se proporcionan cifras exactas.
- Hardware objetivo: Apple Silicon (formato MLX); no se indica compatibilidad con GPU NVIDIA ni AMD.
- GPU recomendadas: no disponible; el formato NVFP4 y la librería MLX apuntan a chips de Apple, pero no se especifican modelos concretos (M1/M2/M3/M4 y variantes Max/Ultra).
- Despliegue: MLX-VLM en una revisión concreta (`ff87dd13`) del repositorio de Neywa-Labs, con soporte automático de MTP; opción `--no-mtp` para decodificación autorregresiva estándar.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-nvfp4 (esta ficha) | 95B totales / 7B activos (no verificado) | no disponible | Mistral 5 Ecosystem Open-Weight License | MLX safetensors, NVFP4/MXFP4 | Hugging Face, 58 descargas |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (base) | 95B totales / 7B activos (no verificado) | no disponible | Mistral 5 Ecosystem Open-Weight License | safetensors originales | Hugging Face (modelo upstream) |
| Otras cuantizaciones de la colección nativ-community | mismo modelo base | no disponible | Mistral 5 Ecosystem Open-Weight License | otros formatos de cuantización | Hugging Face (colección enlazada) |

No se dispone de datos de rendimiento ni de especificaciones detalladas de los modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- La cuantización NVFP4/MXFP4 introduce pérdida de precisión respecto al modelo original; no se han publicado evaluaciones de la degradación de calidad.
- El recuento de parámetros (95B totales, 7B activos) procede de la nomenclatura y no está verificado, por lo que no debe usarse para inferir tamaño de pesos ni VRAM.
- La licencia Mistral 5 Ecosystem Open-Weight License puede imponer restricciones al uso comercial; es necesario revisar `LICENSE.md` antes de desplegar en producción.
- El modelo está empaquetado para MLX y Apple Silicon; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI en esta conversión.
- La versión de MLX-VLM requerida es una revisión concreta de un fork (`Neywa-Labs/mlx-vlm@ff87dd13`); versiones distintas pueden no activar el MTP o fallar al cargar el modelo.
- No se dispone de información sobre sesgos, idiomas soportados ni tasas de alucinación.
- El modelo puede generar contenido incorrecto o inventado; no se han publicado evaluaciones que cuantifiquen este riesgo.

## Enlaces

- Hugging Face: https://huggingface.co/nativ-community/NemoChonk-Nano-95B-A7B-Preview-nvfp4
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Revisión del modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview/tree/9cd610c3f4de49ebdaed5ca745acee74757713d6
- Colección de cuantizaciones: https://huggingface.co/collections/nativ-community/mistral-5-6b299961ca8bd1ae2182cdea
- MLX-VLM (fork con MTP): https://github.com/Neywa-Labs/mlx-vlm/tree/ff87dd133c86ba61475517a3ef0fd2fa4a0efe54
- Sitio de Nativ: https://runnativ.ai/
