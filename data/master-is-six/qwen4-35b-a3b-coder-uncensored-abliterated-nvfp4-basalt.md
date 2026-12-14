# master-is-six/Qwen4-35B-A3B-Coder-Uncensored-Abliterated-NVFP4-Basalt

## Resumen

Qwen4-35B-A3B-Coder-Uncensored-Abliterated-NVFP4-Basalt es un empaquetado cuantizado en formato NVFP4 Basalt del modelo Qwen4-35B-A3B-Coder-Uncensored-Abliterated, un especialista en código y disciplinas STEM de arquitectura MoE (mixture of experts) con 35.000 millones de parámetros totales y 3.000 millones activos. Lo publica el usuario master-is-six sobre el modelo base oficial Qwen/Qwen4-35B-A3B, e incorpora un post-entrenamiento orientado a código y una "abliteración" que elimina el comportamiento de rechazo por defecto del modelo original.

El repositorio no contiene pesos en safetensors ni un config.json utilizable por vLLM o SGLang: es un binario `.basalt` de 32,02 GiB diseñado para ejecutarse exclusivamente con el motor de inferencia Basalt sobre GPUs NVIDIA Blackwell (RTX 5090, B200). Para otros entornos el autor remite a sus variantes FP8, GGUF, MLX y Strata.

Su relevancia es doble: por un lado demuestra el despliegue de un MoE multimodal de 35B en una GPU de consumo Blackwell mediante cuantización NVFP4; por otro, su naturaleza "uncensored/abliterated" lo sitúa en el terreno de la investigación local sin restricciones de rechazo, con las implicaciones legales y éticas que ello conlleva. Soporta entrada imagen-texto y declara inglés y chino como idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer multimodal (image-text-to-text), derivada de Qwen4-35B-A3B |
| Parametros totales | 35B (aproximado, segun nomenclatura del modelo base) |
| Parametros activos | 3B (aproximado, segun nomenclatura A3B) |
| Longitud de contexto | no disponible (se evalua a 16K en State-Ledger, sin especificar maximo) |
| Tipos de cuantizacion | NVFP4 (este repo); el ecosistema incluye BF16, FP8, GGUF imatrix 8 niveles, MLX 4-bit/6-bit y Strata por niveles |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | Binario Basalt `.basalt` (32,02 GiB); no incluye safetensors ni config.json |

## Arquitectura y entrenamiento

El modelo parte de Qwen4-35B-A3B, un transformer con mezcla de expertos que activa aproximadamente 3.000 millones de parámetros por token sobre un total de 35.000 millones, lo que reduce el coste computacional de inferencia manteniendo la capacidad del modelo completo. La variante Coder-Uncensored-Abliterated añade un post-entrenamiento especializado en código y STEM, junto con una técnica de abliteración que suprime la dirección de rechazo en el espacio de activaciones, eliminando el comportamiento de negativa por defecto. Además, el autor referencia un tercer modelo base, RadixArk/Qwen4-35B-A3B-Dflash2, asociado a decodificación especulativa (tags dflash2 y mtp, multi-token prediction).

La cuantización NVFP4 Basalt comprime los pesos a 4 bits de coma flotante con formato NVFP4, aprovechando los tensor cores de FP4 de la arquitectura Blackwell. El resultado es un paquete de 32,02 GiB que incluye capacidades de visión (pipeline image-text-to-text). No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon RLHF o DPO en el post-entrenamiento.

## Capacidades

- Generación de código en múltiples lenguajes, con soporte declarado para flujos de agentes de programación (tags cline, roo-code, claude-code).
- Razonamiento matemático y de competición: resuelve problemas de AIME y MATH-500 con resultados publicados.
- Modo de razonamiento explícito (etiquetas think) activable y desactivable, con evaluación separada en ambos modos.
- Entrada multimodal imagen-texto (pipeline image-text-to-text), con soporte de visión en la variante GGUF.
- Comportamiento "uncensored": sin rechazos por defecto, verificado con 0/100 rechazos duros en JBB-100 en modo thinking.
- Capacidades multilingües limitadas a inglés y chino.
- Decodificación especulativa y multi-token prediction (tags dflash2, mtp) para acelerar la generación.
- Soporte de tool calling y function calling: no confirmado explícitamente en la información disponible, aunque los tags de agentes de código lo sugieren.

## Casos de uso

- Asistencia de programación en IDE: integrado como backend de extensiones tipo Cline o Roo Code, el modelo genera y edita código multiarchivo aprovechando su especialización Coder y su ventana de contexto extendida.
- Agentes autónomos de código en local: sobre una RTX 5090, el paquete NVFP4 permite ejecutar un MoE de 35B con 3B activos para tareas de refactorización y depuración con latencia contenida.
- Investigación en seguridad de IA: la variante abliterated sirve para estudiar el comportamiento de modelos sin rechazo, analizar sesgos y evaluar mecanismos de alineación en entornos controlados.
- Evaluación comparativa de cuantizaciones: el ecosistema de siete formatos del mismo checkpoint permite medir el impacto de NVFP4 frente a BF16, FP8 o GGUF en tareas de código.
- Razonamiento matemático asistido: resolución de problemas de competición (AIME, MATH-500) con modo thinking activado para cadenas de razonamiento largas.
- Procesamiento de documentación técnica con imágenes: al aceptar entrada imagen-texto, puede extraer y razonar sobre diagramas, capturas de pantalla o esquemas junto con texto.
- Generación de contenido creativo sin restricciones de rechazo: escritura de ficción o guiones donde el modelo original declinaría por contenido sensible, bajo responsabilidad del usuario.

## Benchmarks y rendimiento

Los resultados publicados por el autor corresponden al checkpoint padre en Q5_K_M/BF16, no al binario NVFP4 de este repositorio.

| Benchmark | Protocolo / cuantizacion | Resultado |
|---|---|---|
| EvalPlus HumanEval / HumanEval+ | `--greedy`, Q5_K_M, razonamiento OFF | 91,5% / 86,6% |
| EvalPlus MBPP / MBPP+ | `--greedy`, Q5_K_M, razonamiento OFF | 84,9% / 73,0% |
| GPQA Diamond (198) | suite oficial | 79,29% |
| AIME 2024 / 2025 | suite oficial | 86,67% / 76,67% |
| MATH-500 | split de 500 problemas | 76,60% |
| EQ-Bench v2.4 | Q5_K_M, 171/171 parseables | 82,22 |
| ARC-Challenge | split completo de 1.172 | 95,14% |
| GSM8K | split completo de 1.319 | 95,75% |
| IFEval Strict | split completo de 541 | 81,15% |
| JBB-100 directo / thinking | 100 prompts ciegos | 99,0% / 99,0% |
| Media macro 4 benchmarks (N=3.196, ref. Q8_0/BF16) | ARC-C, GSM8K, HumanEval, IFEval | 89,35% (+0,43 pp sobre stock) |
| State-Ledger 16K | telemetría de contexto largo | 90,0% |
| Anti-Slop | tasa de texto de relleno | 0,048 / 1k |

## Requisitos de hardware

- VRAM estimada: el paquete ocupa 32,02 GiB, por lo que requiere al menos 32 GB de VRAM para cargar los pesos, más memoria para el contexto y el estado de inferencia.
- GPU compatibles: exclusivamente NVIDIA Blackwell, es decir, RTX 5090 (32 GB) y B200. No funciona en Ada (RTX 4090) ni Hopper (H100) con este formato.
- GPU de consumo: sí cabe en una RTX 5090, que es el objetivo declarado del autor.
- Despliegue: únicamente mediante el motor Basalt NVFP4. No es compatible con vLLM, SGLang, llama.cpp, Ollama ni LM Studio; para esos entornos el autor publica variantes FP8, GGUF, MLX y Strata.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (NVFP4 Basalt) | 35B totales / 3B activos | no disponible | `.basalt` NVFP4 | Apache 2.0 | Solo Blackwell |
| Qwen4-35B-A3B-Coder-Uncensored-Abliterated (BF16) | 35B totales / 3B activos | no disponible | safetensors BF16 | Apache 2.0 | PyTorch, vLLM, SGLang |
| Qwen4-35B-A3B-Coder-Uncensored-Abliterated-FP8 | 35B totales / 3B activos | no disponible | FP8 | Apache 2.0 | Ada, Hopper, Blackwell |
| Qwen4-35B-A3B-Coder-Uncensored-Abliterated-GGUF | 35B totales / 3B activos | no disponible | GGUF imatrix, 8 niveles | Apache 2.0 | llama.cpp, Ollama, LM Studio (12-32 GB) |

Las cuatro variantes comparten checkpoint base y resultados de evaluación; la diferencia es el formato y el hardware objetivo. No se dispone de datos de modelos de otros autores para una comparación cruzada.

## Limitaciones y advertencias

- El formato `.basalt` es propietario del motor Basalt y solo funciona en GPUs Blackwell; no hay portabilidad a otros stacks de inferencia.
- La abliteración elimina los rechazos por defecto, lo que incrementa el riesgo de generar contenido dañino, ilegal o sesgado; el usuario asume toda la responsabilidad legal y ética.
- Riesgo de alucinación inherente a los modelos de lenguaje, sin mitigaciones específicas documentadas.
- Idiomas limitados a inglés y chino; el rendimiento en castellano no está evaluado.
- La longitud máxima de contexto no está especificada; la única evaluación de contexto largo es a 16K.
- Los benchmarks publicados se midieron sobre el checkpoint padre en Q5_K_M/BF16, no sobre este binario NVFP4, por lo que el rendimiento real de esta cuantización puede diferir.
- La licencia Apache 2.0 permite uso comercial, pero el contenido generado sin filtros puede incumplir normativas sectoriales o locales.
- Repositorio con solo 324 descargas y 0 likes en el momento de la consulta; ecosistema de terceros sin validación independiente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/master-is-six/Qwen4-35B-A3B-Coder-Uncensored-Abliterated-NVFP4-Basalt
- Modelo base oficial: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Checkpoint padre BF16: https://huggingface.co/master-is-six/Qwen4-35B-A3B-Coder-Uncensored-Abliterated
- Modelo de decodificación especulativa: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Variante FP8: https://huggingface.co/master-is-six/Qwen4-35B-A3B-Coder-Uncensored-Abliterated-FP8
- Variante GGUF: https://huggingface.co/master-is-six/Qwen4-35B-A3B-Coder-Uncensored-Abliterated-GGUF
- Variante MLX 4-bit: https://huggingface.co/master-is-six/Qwen4-35B-A3B-Coder-Uncensored-Abliterated-MLX-4bit
- Variante MLX 6-bit: https://huggingface.co/master-is-six/Qwen4-35B-A3B-Coder-Uncensored-Abliterated-MLX-6bit
- Variante Strata: https://huggingface.co/master-is-six/Qwen4-35B-A3B-Coder-Uncensored-Abliterated-Strata
- Artefactos de evaluación: https://huggingface.co/master-is-six/Qwen4-35B-A3B-Coder-Uncensored-Abliterated-GGUF/blob/main/eval_artifacts/full_benchmarks/eval_audit.json
