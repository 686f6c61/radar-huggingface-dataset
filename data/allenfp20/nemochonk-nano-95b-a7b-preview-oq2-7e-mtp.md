# allenfp20/NemoChonk-Nano-95B-A7B-Preview-oQ2.7e-mtp

## Resumen

NemoChonk-Nano-95B-A7B-Preview-oQ2.7e-mtp es un checkpoint cuantizado del modelo Mistral Large 5 (etiqueta `mistral_large5`), publicado por el usuario allenfp20 en Hugging Face. Se trata de una versión de precisión mixta generada con la herramienta oQ (oMLX v0.8.6rc2) para su uso con la librería MLX de Apple, con un peso efectivo medio de 3,510 bits por parámetro y un total de 100,162 mil millones de parámetros lógicos.

El checkpoint conserva tres componentes diferenciados: el modelo de lenguaje (95,192B), un codificador de visión (1,670B) y una cabeza MTP (multi-token prediction) de 3,300B, lo que indica que el modelo base es multimodal y soporta decodificación especulativa mediante predicción multi-token. El tamaño total del repositorio es de 44,0 GB, con 40,923 GiB de almacenamiento efectivo en pesos.

La relevancia de esta ficha radica en que permite ejecutar un modelo de la clase 95B-A7B (probablemente una arquitectura MoE con unos 7B de parámetros activos, según la nomenclatura) en hardware Apple Silicon con MLX, algo inviable en precisión completa. No obstante, la información pública disponible es muy limitada: no se especifican licencia, idiomas ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con cabeza MTP (etiqueta `mistral_large5`); nomenclatura A7B sugiere MoE con ~7B activos, no confirmado |
| Parametros totales | 100,162B lógicos (95,192B LM + 1,670B visión + 3,300B MTP) |
| Parametros activos | No disponible (la nomenclatura A7B sugiere ~7B, sin confirmar) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Precisión mixta oQ: affine 2-bit (grupo 64), affine 3-bit (grupo 64), MXFP4 (grupo 32), affine 8-bit (grupo 64), BF16 y FP32; media efectiva 3,510 bits/peso |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | MLX safetensors (librería `mlx`) |

## Arquitectura y entrenamiento

El modelo base pertenece a la familia Mistral Large 5, según la etiqueta `mistral_large5`. La nomenclatura "95B-A7B" indica una arquitectura de mezcla de expertos (MoE) con aproximadamente 95 mil millones de parámetros totales y unos 7 mil millones activos por token, aunque esta inferencia no está confirmada en la información disponible. El checkpoint incluye además un codificador de visión de 1,670B parámetros, lo que confirma capacidad multimodal, y una cabeza MTP (multi-token prediction) de 3,300B parámetros que habilita decodificación especulativa para acelerar la generación.

No se dispone de información sobre los datos de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF o DPO). La única innovación técnica documentada en el propio checkpoint es el esquema de cuantización mixta oQ aplicado con oMLX v0.8.6rc2: el 48,24% de los pesos se almacena en affine 2-bit, el 41,81% en affine 3-bit, el 3,22% en MXFP4, el 4,99% en affine 8-bit y el 1,75% en BF16, lo que reduce el almacenamiento a 40,923 GiB manteniendo un promedio de 3,510 bits por peso.

## Capacidades

- Generación de texto y razonamiento (heredadas del modelo base Mistral Large 5, no verificadas en esta ficha).
- Procesamiento de imágenes gracias al codificador de visión incluido (1,670B parámetros).
- Decodificación especulativa mediante la cabeza MTP (multi-token prediction), que permite proponer varios tokens por paso y acelerar la inferencia.
- Ejecución nativa en Apple Silicon mediante la librería MLX.
- Capacidades de tool calling, function calling, agentes y multilingüismo: no disponibles en la información proporcionada.
- Modo de razonamiento extendido (thinking): no disponible en la información proporcionada.

## Casos de uso

- Inferencia local en Mac con Apple Silicon: el checkpoint está optimizado para MLX y su cuantización a 3,510 bits/peso permite cargar un modelo de la clase 95B en equipos con memoria unificada de 64 GB o superior, algo imposible en BF16.
- Prototipado de aplicaciones multimodales en local: el codificador de visión incluido permite experimentar con tareas de imagen y texto sin depender de APIs externas.
- Aceleración de la generación mediante MTP: la cabeza de predicción multi-token puede aprovecharse en pipelines de generación de texto largo donde la latencia por token es crítica.
- Evaluación comparativa de esquemas de cuantización: el desglose detallado por formato (2-bit, 3-bit, MXFP4, 8-bit, BF16) sirve para estudiar el impacto de la precisión mixta en la calidad de salida.
- Despliegue en entornos con restricciones de memoria: al ocupar 40,923 GiB en disco, es adecuado para estaciones de trabajo con memoria unificada limitada donde un checkpoint BF16 no cabría.
- Investigación sobre decodificación especulativa: la combinación de MoE y MTP ofrece un banco de pruebas para medir ganancias de throughput en arquitecturas de este tipo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: al menos 41 GiB solo para los pesos (40,923 GiB), más overhead de activaciones y KV cache; se recomienda un mínimo de 48-64 GB de memoria unificada.
- GPU recomendadas: Apple Silicon con memoria unificada de 64 GB o más (M2 Ultra, M3 Ultra, M4 Max con 64 GB+); no está pensado para GPUs NVIDIA porque el formato es MLX.
- Cabe en GPU consumer: sí, en Mac con Apple Silicon de gama alta; no en GPUs consumer NVIDIA por incompatibilidad de formato.
- Opciones de despliegue: librería MLX (mlx-lm) y oMLX; no se indica soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-oQ2.7e-mtp | 100,162B lógicos (MoE ~7B activos, no confirmado) | No disponible | No disponible | MLX safetensors (cuantización mixta oQ) | Hugging Face (0 descargas, 0 likes) |
| Mistral Large 5 (modelo base) | ~95B (no confirmado) | No disponible | No disponible | No disponible | No disponible en la información |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes para establecer una comparativa rigurosa con modelos alternativos de la misma categoría.

## Limitaciones y advertencias

- La cuantización a una media de 3,510 bits/peso (con casi la mitad de los pesos en 2-bit) puede degradar la calidad de salida respecto al modelo base; no hay evaluaciones publicadas que cuantifiquen esta pérdida.
- El repositorio tiene 0 descargas y 0 likes, y fue creado y actualizado el mismo día (2026-12-20), lo que indica que es un checkpoint recién publicado y sin validación comunitaria.
- No se especifica la licencia, por lo que no puede asumirse uso comercial sin verificar la licencia del modelo base Mistral Large 5.
- No se indican los idiomas soportados ni la longitud de contexto.
- El formato MLX limita su uso a ecosistema Apple; no es directamente portable a vLLM, llama.cpp u otros motores.
- El recuento de parámetros es lógico y no está verificado; no debe inferirse el tamaño real de los pesos ni la VRAM a partir de él.
- Riesgo de alucinación y sesgos: no disponibles en la información proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/allenfp20/NemoChonk-Nano-95B-A7B-Preview-oQ2.7e-mtp
- Repositorio de oQ/oMLX: https://github.com/jundot/omlx
