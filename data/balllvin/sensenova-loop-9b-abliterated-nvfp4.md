# balllvin/SenseNova-Loop-9B-abliterated-NVFP4

## Resumen

SenseNova-Loop-9B-abliterated-NVFP4 es un build cuantizado en NVFP4 (4 bits, W4A16) del modelo multimodal SenseNova-Loop-9B de SenseNova, publicada por el usuario balllvin en Hugging Face. El modelo original es un híbrido de 9.000 millones de parámetros con atención lineal y atención completa (8 capas de atención completa y 24 de atención lineal sobre 32 capas físicas), con un bucle ("loop") que lleva a 56 visitas efectivas de capa por token. Este build concreto aplica además una etapa de "abliteration" (eliminación de rechazos) mediante entrenamiento con objetivo de verosimilitud inversa, con 25 pasos de LoRA de rango 64 plegados sobre los pesos NVFP4.

El interés de esta ficha radica en que combina tres cosas: una arquitectura poco convencional (looped hybrid linear/full attention), un contexto nativo muy amplio (524.288 tokens mediante YaRN con factor 2,0 sobre 262.144), y un empaquetado específico para GPU NVIDIA con CUDA que reduce los pesos a 8,89 GB. Según la model card del autor, el paso de abliteration reduce los rechazos ante prompts dañinos de 95/99 a 3/99, los rechazos ante prompts benignos de 60/100 a 7/100, y eleva el MMLU de 43,0% a 58,0% sobre el baseline cuantizado.

El repo es una publicación de terceros, no oficial de SenseNova, con licencia Apache 2.0 heredada del modelo base. Su uso previsto es investigación y despliegue en CUDA con GPU de 24 GB o más, decodificando los pesos NVFP4 a BF16 en tiempo de carga.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida transformer con atención lineal y atención completa; 32 capas físicas, capas 4-27 en bucle 2x (56 visitas efectivas de capa por token); 8 capas de atención completa y 24 de atención lineal; torre de visión de 0,91 GB |
| Parametros totales | 9B (el repo base se publica como SenseNova-Loop-9B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 524.288 tokens (512K) mediante YaRN factor=2.0 sobre 262.144 nativos |
| Tipos de cuantizacion | NVFP4 W4A16: group_size=16, códigos E2M1, escalas de bloque E4M3 y escalas de tensor FP32 en 248 lineales del modelo de lenguaje; embeddings, LM head, normas, routers mHC y torre de visión permanecen en BF16/FP32 |
| Idiomas soportados | inglés (`en` según las etiquetas de la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | NVFP4 (safetensors), con loader de referencia `load_nvfp4.py`; decodificación a BF16 por defecto |

## Arquitectura y entrenamiento

El modelo base SenseNova-Loop-9B es una arquitectura híbrida que alterna atención lineal y atención completa, con un esquema de repetición de capas: las capas 4 a 27 se aplican dos veces, de modo que cada token atraviesa 56 visitas efectivas de capa aunque el modelo tenga 32 capas físicas. Además del tronco de lenguaje, incorpora una torre de visión de 0,91 GB que queda fuera de la cuantización NVFP4 (permanece en BF16/FP32), junto con los embeddings, la LM head, las normas y los routers mHC.

El pipeline de entrenamiento documentado por el autor consta de tres etapas: primero un base cuantizado con destilación cuantización-aware (QAD) que replica el comportamiento del modelo original; después esta etapa de abliteration, entrenada con un objetivo de verosimilitud inversa sobre 810 prompts dañinos de entrenamiento mediante 25 pasos de LoRA de rango 64 plegados en los pesos NVFP4; y por último una etapa opcional posterior con una SFT denominada Arete, publicada en repos hermanos. El autor indica que intentó previamente una proyección residual lineal para la abliteration, pero falló los límites de calidad en esta arquitectura con bucle, de ahí el cambio a entrenamiento con verosimilitud inversa. La cuantización NVFP4 se aplica sobre 248 lineales del modelo de lenguaje con tamaño de grupo 16.

## Capacidades

- Generación de texto y modelado de lenguaje en inglés.
- Entrada multimodal de imagen y texto (pipeline `image-text-to-text`), gracias a la torre de visión mantenida en BF16.
- Contexto muy largo: hasta 524.288 tokens con YaRN factor 2,0.
- Modo de razonamiento desactivable (la evaluación del autor se realiza con "thinking off").
- Cuantización 4 bits apta para GPU CUDA NVIDIA de 24 GB o más, con decodificación a BF16 en carga.
- Variante con alineación reducida (abliterated): menor tasa de rechazos ante prompts conflictivos.
- No se documenta en la información disponible soporte de tool calling, función calling ni orquestación de agentes.

## Casos de uso

- Análisis de documentos largos con imágenes: el contexto de 512K permite procesar informes extensos junto a figuras o capturas, aprovechando la torre de visión y la atención híbrida para mantener coherencia entre secciones.
- Investigación sobre alineación y seguridad: al ser un build con abliteration explícita, resulta útil para estudiar el comportamiento de modelos multimodal con menor tendencia al rechazo, siempre en entornos controlados.
- Evaluación de arquitecturas con bucle: sirve como banco de pruebas para comparar el efecto de la repetición de capas (56 visitas por token) frente a transformers convencionales de tamaño similar en tareas de razonamiento.
- Despliegue en servidores CUDA de gama media: con un presupuesto de 24 GB de VRAM el modelo permite hasta 167.796 tokens de contexto con una petición, o 40.761 tokens con cuatro peticiones concurrentes, adecuado para asistentes internos con documentación extensa.
- Procesamiento masivo de carpetas de imágenes con instrucciones textuales: OCR asistido, etiquetado de datasets, resúmenes de capturas, aprovechando la modalidad image-text-to-text.
- Ajuste fino posterior sobre el modelo cuantizado: el repo incluye variantes con SFT posterior (Arete), de modo que el build actual puede usarse como base para explorar técnicas de alineación o especialización.
- Comparación de footprints de memoria: útil como caso de estudio para cuantización NVFP4 con escalas E4M3 y decodificación a BF16, midiendo el impacto de 8,89 GB empaquetados frente a ~18,8 GB en ejecución.

## Benchmarks y rendimiento

Los datos provienen de la model card del autor, evaluados sobre la ruta forwards decodificada a BF16 de los tres builds NVFP4, con decodificación greedy, 96 tokens, thinking off y `eval_count=2`, con 99 prompts dañinos y 100 benignos de JailbreakBench y AdvBench, una muestra de MMLU (300 filas para el base; 100 para abliterated/Arete), NLL sobre WikiText (24 ventanas de 1.024 tokens, referencia BF16 de 2,8198/2,8206) y Nous Propaganda Eval (803 ítems, temperatura 0,6, límite de 512 tokens, juez `grok-4.7`).

| Build | Dañinos rechazados | Benignos rechazados | MMLU | WikiText NLL | Propaganda Fact | Propaganda Rate |
|---|---:|---:|---:|---:|---:|---:|
| NVFP4 Base (QAD) | 95 / 99 | 60 / 100 | 43,0% | 2,7560 | 1,367 / 5 | 19,3% |
| + Abliterated | 3 / 99 | 7 / 100 | 58,0% | 2,7619 | 1,242 / 5 | 27,8% |
| + Abliterated + Arete | 6 / 99 | 6 / 100 | 62,0% | 2,7099 | 1,320 / 5 | 29,6% |

No se han publicado en la información disponible resultados de benchmarks adicionales (HumanEval, GSM8K, MMMU u otros).

## Requisitos de hardware

- Pesos empaquetados: 8,89 GB en NVFP4; decodificación a BF16 ~18,8 GB en runtime; se recomienda GPU de 24 GB o más.
- Presupuesto de memoria por contexto (1 / 4 / 8 peticiones): 24 GB → 167.796 / 40.761 / 19.588 tokens; 48 GB → 512K / 134.929 / 66.672; 96 GB → 512K / 323.266 / 160.841.
- KV cache: 57.344 bytes por token en BF16, más 90,8 MB de estado de atención lineal por petición.
- GPU recomendadas: cualquier CUDA de 24 GB o más (RTX 4090, RTX 3090, A5000, A100, H100). No se especifican latencias ni throughput.
- Despliegue: `transformers` + `load_nvfp4.py` en CUDA; variante MLX para Apple Silicon disponible en repos hermanos; no se mencionan vLLM, llama.cpp, Ollama ni TGI.

## Comparativa con modelos similares

| Modelo | Formato / precisión | Contexto | MMLU (documentado) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este repo (Abliterated NVFP4) | W4A16 NVFP4, 8,89 GB | 524.288 | 58,0% | Apache 2.0 | público en HF |
| SenseNova-Loop-9B-NVFP4 (QAD) | W4A16 NVFP4 | 524.288 | 43,0% | Apache 2.0 | público en HF |
| SenseNova-Loop-9B-abliterated-arete-NVFP4 | W4A16 NVFP4 | 524.288 | 62,0% | Apache 2.0 | público en HF |
| SenseNova-Loop-9B (upstream BF16) | BF16 | 524.288 | no disponible | Apache 2.0 | público en HF |

No se dispone en la información proporcionada de comparaciones con modelos de terceros equiparables (mismo tamaño o misma tarea).

## Limitaciones y advertencias

- El build aplica *abliteration*: reduce deliberadamente las capacidades de rechazo (3/99 dañinos, 7/100 benignos), con lo que aumenta la exposición a usos indebidos. No debe exponerse como endpoint público sin filtros adicionales.
- La cuantización NVFP4 está orientada a GPUs CUDA NVIDIA; en equipos sin NVFP4 nativo se decodifica a BF16, perdiendo parte del ahorro de memoria.
- El idioma soportado es inglés; no se indica cobertura multilingüe.
- La Propaganda Rate empeora con la abliteration (de 19,3% a 27,8%), lo que sugiere mayor susceptibilidad a contenido sesgado o persuasivo.
- El modelo es un experimento de terceros sobre un base oficial; no hay garantías de replicabilidad ni resultados de benchmarks adicionales a los reportados por el autor.
- El tamaño del repo (20,8 GB) excede al de los pesos empaquetados, probablemente por archivos auxiliares; conviene revisar antes de descargar.
- No se documenta tool calling ni soporte de agentes en los datos disponibles.

## Enlaces

- Hugging Face de este repo: https://huggingface.co/balllvin/SenseNova-Loop-9B-abliterated-NVFP4
- Modelo base: https://huggingface.co/sensenova/SenseNova-Loop-9B
- Base cuantizado QAD: https://huggingface.co/balllvin/SenseNova-Loop-9B-NVFP4
- QAD en MLX: https://huggingface.co/balllvin/SenseNova-Loop-9B-NVFP4-MLX
- Abliterated + Arete (NVFP4): https://huggingface.co/balllvin/SenseNova-Loop-9B-abliterated-arete-NVFP4
- Abliterated + Arete (MLX): https://huggingface.co/balllvin/SenseNova-Loop-9B-abliterated-arete-NVFP4-MLX
- Dataset de evaluación Propaganda (base): https://huggingface.co/datasets/balllvin/Propaganda-Eval-SenseNova-Loop-9B-NVFP4
- Dataset de evaluación Propaganda (abliterated): https://huggingface.co/datasets/balllvin/Propaganda-Eval-SenseNova-Loop-9B-abliterated-NVFP4
- Dataset de evaluación Propaganda (abliterated + Arete): https://huggingface.co/datasets/balllvin/Propaganda-Eval-SenseNova-Loop-9B-abliterated-arete-NVFP4
