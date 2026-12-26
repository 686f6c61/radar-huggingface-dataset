# bobmaster/Muse-Glimmer-1.5-30B-FITQ-3.80bpw-16GB

## Resumen

Muse-Glimmer-1.5-30B-FITQ-3.80bpw-16GB es una cuantización comunitaria del modelo multimodal Muse-Glimmer-1.5-30B de Meta, publicada por el usuario bobmaster bajo licencia apache-2.0. El paquete redistribuye los pesos del modelo base en el contenedor propietario FITQ 1.0 (extensión `.fitq`), con una tasa media de 3,80 bits por peso y un archivo de 16.241.949.824 bytes, orientado a servir el modelo completo, incluido un borrador especulativo, dentro de 16 GiB de VRAM.

El modelo base es un decoder de 30.000 millones de parámetros con 50 capas (numeradas de 0 a 49), atención global y local alternada, y una torre visual ViT-G/14 de 50 capas. La cuantización mantiene en formato de mayor precisión la proyección de salida (`t6`), el embedding en `int8row` mapeado en memoria del host y la torre visual en `int8row`, lo que permite dejar fuera de la VRAM dedicada tanto el embedding como el codificador de imagen.

La relevancia del paquete está en su objetivo de despliegue: junto con el motor `glimmer-hip` (C++20/HIP nativo para AMD RDNA 4), demuestra inferencia de doble modelo —decoder de 30B más borrador DFlash-2 de 5 capas— en 16 GiB de VRAM con hasta 1 millón de tokens de contexto mediante KV cache escalonada. Es, por tanto, una alternativa a los artefactos oficiales de 4 bits de Meta, que apuntan a GPU de 24-32 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder con atención global y local alternada; torre visual ViT-G/14 de 50 capas; borrador especulativo DFlash-2 de 5 capas |
| Parametros totales | 30B (modelo base Muse-Glimmer-1.5-30B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | Hasta 1M tokens con KV cache escalonada (`q8` a 256K, `q4` a 512K, `q4-tiered` a 1M) |
| Tipos de cuantizacion | FITQ 1.0 a 3,79991 bpw efectivos con mezcla de niveles t3, t3p5, t4, t5 y t6; activaciones a8; embedding y torre visual en int8row |
| Idiomas soportados | no disponible (el conjunto de calibración incluye 84 prompts multilingües) |
| Licencia | apache-2.0 (pesos modificados de Meta; ver LICENSE, USAGE_POLICY.md, NOTICE, TEXT_NOTICE.md y LICENSE-CC-BY-4.0) |
| Formato de pesos | `.fitq` (contenedor FITQ 1.0, versión v1); safetensors en los paquetes de paridad (`reference_tensors.safetensors`, `quantized_fitq_tensors.safetensors`, `vision_reference.safetensors`) |

## Arquitectura y entrenamiento

El modelo base utiliza 50 capas de decoder con atención global y local intercalada, proyección de salida `t6` y softcap calculados en FP32 en la referencia. El paquete incluye un borrador de decodificación especulativa DFlash-2 con tamaño de bloque 16 que consume las entradas de las capas 1, 13, 25, 37 y 49 (índices desde cero), ocupando 1,24 GiB de VRAM. El mapeo de cuantización por grupos de capas es el siguiente: atención global con 28 matrices t4, 24 t5 y 13 t6; MLP global con 8 t3, 9 t3p5 y 22 t4; atención local con 8 t3p5, 74 t4 y 113 t5; MLP local con 28 t3, 40 t3p5 y 49 t4. El planner seleccionó 3,7999 bpw antes de codificar y el resultado final es 3,79991 bpw contando matrices.

La cuantización se generó con FITQ 1.0.5 (commit 231bc88) en modo "quality max" y esfuerzo 2x, con calibración en BF16 sobre 600 prompts (temperatura 1,0, top-p 0,95, top-k 64). La composición del conjunto de calibración es 120 agentic, 96 code, 90 chat, 84 multilingüe, 78 STEM, 72 contexto largo y 60 estructurados; se aceptaron 600 de 627 intentos y se empaquetaron en 408 filas de hasta 2048 tokens. Se usaron estadísticas de entrada y salida para las 416 matrices del decoder, con estadísticas de salida almacenadas sin pérdida y segmentos de recomputación de seis capas. El perfil Muse emplea una ruta de logits FP32 personalizada y redondeo bilateral para V. El paquete no incluye información sobre el entrenamiento del modelo base (número de tokens, RLHF/DPO ni composición del dataset original de Meta).

## Capacidades

- Generación de texto en 21 subdominios evaluados repartidos en 7 dominios: agentic, chat, código, contexto largo, multilingüe, STEM y estructurado.
- Razonamiento y ejecución de tareas agentic con múltiples pasos (dominio agentic con PPL BF16 de 2,09663).
- Generación de código (dominio code con PPL BF16 de 1,54829, el segundo más bajo de la evaluación).
- Matemáticas y problemas STEM (dominio stem con PPL BF16 de 1,91397 y top-1 del 98,247 % tras cuantizar).
- Comprensión multimodal de imagen mediante la torre ViT-G/14 integrada en `model.fitq` y transmitida por capas en streaming.
- Contexto largo: evaluación real con longitudes de pase de 4096 y 14595 tokens; el motor `glimmer-hip` implementa ventanas de 256K, 512K y 1M tokens.
- Decodificación especulativa con borrador DFlash-2 de 5 capas y tamaño de bloque 16.
- Salida estructurada (dominio structured incluido en calibración y evaluación).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno en el dominio chat (PPL cuantizada de 4,23488 frente a 4,23189 en BF16) y sostener sesiones muy largas gracias a las ventanas de 256K a 1M tokens del motor `glimmer-hip`, manteniendo el servicio dentro de una GPU de 16 GiB.
- Asistentes de código integrados en IDE: el dominio code presenta una diferencia mínima frente a BF16 (PPL 1,54747 frente a 1,54829); los 12,0805 GiB de pesos en GPU dejan margen para el borrador especulativo y para el contexto de proyecto en una GPU de 16 GiB.
- Pipelines de CI/CD con tareas agentic: el dominio agentic obtiene top-1 del 97,321 % y KL forward de 0,0138 frente al modelo BF16, lo que permite usar el modelo como agente de ejecución de pasos en entornos de integración continua sin degradación apreciable frente a la referencia.
- Análisis de documentos extensos: con contexto de 1M tokens en modo `q4-tiered`, el modelo puede procesar informes, expedientes o repositorios completos en una sola llamada; la longitud real de pase probada fue de 14595 tokens bajo el límite de 16K.
- Procesamiento de documentos con imagen: la torre ViT-G/14 en `int8row` se transmite capa a capa desde el host, permitiendo extracción de información de capturas, escaneos o gráficos sin ocupar VRAM permanente para los pesos visuales.
- Generación de salidas estructuradas (JSON, tablas, formularios): el paquete se calibró con 60 prompts estructurados y el dominio structured mantiene top-5 del 99,937 % frente al BF16.
- Despliegue local en estación de trabajo con GPU AMD RDNA 4: el paquete está verificado en una Radeon RX 9070 XT de 16 GiB con ROCm 10.2, lo que permite servir el modelo sin GPU de 24 o 32 GB.
- Investigación sobre cuantización: los paquetes de paridad (`golden_oracle/` con `reference_tensors.safetensors`, `quantized_fitq_tensors.safetensors` y `vision_reference.safetensors`) permiten reproducir la comparación tensor a tensor entre BF16 y FITQ.

## Benchmarks y rendimiento

Evaluación completa FITQ frente al modelo BF16 original: 340 filas cortas y 80 filas largas retenidas, ruta de activación `a8`, longitudes de pase de 4096 y 14595 tokens, 1.073.440 tokens puntuados en 21 subdominios.

| Dominio | Forward KL | Reverse KL | Top-1 | Top-5 | PPL BF16 | PPL FITQ |
|---|---:|---:|---:|---:|---:|---:|
| agentic | 0,01386316 | 0,01405359 | 97,321 % | 99,875 % | 2,09663 | 2,10094 |
| chat | 0,06934382 | 0,06783218 | 93,875 % | 99,203 % | 4,23189 | 4,23488 |
| code | 0,03471084 | 0,0371343 | 97,667 % | 99,760 % | 1,54829 | 1,54747 |
| long_context | 0,01330135 | 0,0140487 | 96,715 % | 99,928 % | 3,41481 | 3,44263 |
| multilingual | 0,08204517 | 0,08058443 | 93,447 % | 99,159 % | 5,0977 | 5,10694 |
| stem | 0,002765532 | 0,002787292 | 98,247 % | 99,996 % | 1,91397 | 1,91822 |
| structured | 0,01394034 | 0,01432835 | 97,660 % | 99,937 % | 2,0513 | 2,06867 |
| Overall | 0,02338447 | 0,02373913 | 96,456 % | 99,803 % | 3,14606 | 3,16459 |

El ruido de referencia (noise floor) del profesor BF16 medido sobre 16 filas fue de 8,798669e-05 de KL forward. Estas cifras miden fidelidad de la cuantización frente al BF16, no aceptación especulativa ni rendimiento en benchmarks estándar (MMLU, HumanEval, GSM8K): no se han publicado resultados de benchmarks de tarea en la información disponible.

## Requisitos de hardware

- VRAM para pesos en GPU: 12,0805 GiB de payload principal (decoder de 30B más `lm_head`) más 1,24 GiB del borrador DFlash-2 de 5 capas; en total, residencia simultánea de doble modelo dentro de 16 GiB.
- Fuera de VRAM permanente: `embed_tokens`, libros de códigos del selector y la torre visual ViT-G/14 quedan mapeados en memoria del host (`mmap`) con 0 B de VRAM dedicada; la torre visual se transmite capa a capa con doble búfer.
- Espacio adicional necesario: cache KV, activaciones y sobrecarga del asignador; el contexto escalonado consume `q8` a 256K, `q4` a 512K y `q4-tiered` a 1M.
- GPU verificada: AMD Radeon RX 9070 XT de 16 GiB (RDNA 4, `gfx1201`, ROCm 10.2) con ejecutables nativos C++20/HIP, sin Python ni PyTorch en tiempo de ejecución.
- Referencia de los artefactos oficiales de Meta: GGUF Q4_K 17,4 + 1,9 GB, NVFP4 17,4 + 1,9 GB e INT4 16,0 + 1,8 GB, dirigidos a GPU de 24 o 32 GB; este paquete reduce el requisito a 16 GiB.
- GPU recomendadas para el modelo base BF16: no disponibles en la información proporcionada.
- Opciones de despliegue: motor `glimmer-hip` (nativo HIP/RDNA 4). No se mencionan vLLM, llama.cpp, Ollama ni TGI para este contenedor `.fitq`.
- Latencia y throughput: no disponibles en la información proporcionada (la sección de benchmarks del autor aparece truncada).

## Comparativa con modelos similares

| Criterio | Muse-Glimmer-1.5-30B-FITQ-3.80bpw-16GB | Muse-Glimmer-1.5-30B (Meta, BF16) | Artefactos oficiales 4 bits de Meta (GGUF Q4_K, NVFP4, INT4) | Muse-Glimmer-1.5-30B-DFlash2-FITQ (companion) |
|---|---|---|---|---|
| Parametros | 30B | 30B | 30B | 30B |
| Formato | `.fitq` v1, 3,79991 bpw | BF16 | GGUF Q4_K / NVFP4 / INT4 | `.fitq` con borrador DFlash-2 empaquetado |
| Peso del archivo | 16,241.949.824 bytes (16,9 GB de repo) | no disponible | 17,4 + 1,9 GB; 17,4 + 1,9 GB; 16,0 + 1,8 GB | no disponible |
| VRAM objetivo | 16 GiB (doble modelo residente) | no disponible | 24 / 32 GB | 16 GiB |
| Contexto | hasta 1M tokens (KV escalonada en `glimmer-hip`) | no disponible | no disponible | no disponible |
| Rendimiento | Fidelidad frente a BF16 documentada (top-1 96,456 % global) | Referencia | no disponible | no disponible |
| Licencia | apache-2.0 con avisos adicionales | licencia de Meta | licencia de Meta | apache-2.0 |
| Disponibilidad | HF (109 descargas, 0 likes en la fecha de consulta) | HF (meta-models) | archivos oficiales de Meta en HF | HF (bobmaster) |

## Limitaciones y advertencias

- La licencia apache-2.0 del paquete convive con avisos de Meta: el README cita LICENSE, USAGE_POLICY.md, NOTICE, TEXT_NOTICE.md y LICENSE-CC-BY-4.0. Es obligatorio revisar la política de uso de Meta antes de cualquier uso comercial o redistribución.
- Es una cuantización a 3,80 bpw: aunque la fidelidad global medida es alta (top-1 del 96,456 % y top-5 del 99,803 % frente a BF16), las probabilidades no son idénticas y los dominios chat y multilingüe muestran el mayor KL (0,069 y 0,082 respectivamente).
- Riesgo de alucinación propio de un modelo de lenguaje de 30B: no se han publicado evaluaciones de veracidad ni de seguridad en la información disponible.
- El empaquetado depende de emparejar el identificador `muse_glimmer` y el SHA-256 de configuración `31b40c168a3f00c9ad4c4c480733b3329a11223fdd50b95d286350b3098cb30e`; un emparejamiento incorrecto con el borrador invalida el uso.
- La inferencia documentada requiere un motor específico (`glimmer-hip`) y hardware AMD RDNA 4 con ROCm 10.2; no hay soporte declarado en la información disponible para otros motores de inferencia, lo que limita la portabilidad a ecosistemas NVIDIA o CUDA.
- El peso en GPU de 12,0805 GiB no incluye cache KV, activaciones ni sobrecarga del asignador: con contexto muy largo se supera con facilidad el presupuesto de 16 GiB, de ahí los modos `q8@256K`, `q4@512K` y `q4-tiered@1M` con precisión reducida de la cache.
- El embedding y la torre visual están mapeados en memoria del host: el rendimiento dependerá del ancho de banda de PCIe y de la RAM del sistema en cargas multimodales intensivas.
- Idiomas soportados no documentados en la ficha, aunque el conjunto de calibración incluye 84 prompts multilingües y el dominio multilingual puntúa PPL 5,10694 (el más alto de todos).
- La evaluación de fidelidad no mide aceptación especulativa ni rendimiento real de servicio; no hay cifras de latencia o throughput publicadas en la información disponible.
- Paquete comunitario con poca tracción (109 descargas y 0 likes en la fecha de la ficha): se recomienda validación propia antes de producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bobmaster/Muse-Glimmer-1.5-30B-FITQ-3.80bpw-16GB
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Paquete companion (DFlash-2): https://huggingface.co/bobmaster/Muse-Glimmer-1.5-30B-DFlash2-FITQ
- Motor de inferencia glimmer-hip: https://github.com/hibobmaster/glimmer-hip
- Herramienta FITQ v1.0.5: https://github.com/Morrowmake/fitq/tree/v1.0.5
- Archivos citados en el paquete: `model.fitq`, `reader2.json`, `preview.json`, `sensitivity.json`, `auto_width_map.json`, `result.json`, `oracle-hf.json`, `golden_oracle/reference_tensors.safetensors`, `golden_oracle/quantized_fitq_tensors.safetensors`, `golden_oracle/quantized_fitq_manifest.json`, `golden_oracle/vision_reference.safetensors`
