# joshuaswarren/SelfForge-30B-Dense

## Resumen

SelfForge-30B-Dense (Gen-7) es un ajuste fino de tipo SFT y RL sobre el modelo base joshuaswarren/Muse-Glimmer-1.5-30B-Heretic, publicado por el usuario joshuaswarren en Hugging Face. Se distribuye como un paquete completo de artefactos: adaptadores LoRA de dos etapas, un modelo fusionado en BF16, cuantizaciones GGUF (Q4_K_M e IQ3_XXS) y una cuantización MLX de 4 bits, todo orientado a generación de texto en inglés.

El modelo hereda la arquitectura densa de Muse-Glimmer-1.5-30B, con 52 capas densas y 13 capas de atención completa, y se entrena con un corpus SFT de 1.200 filas orientado a código, kernels y tareas de especialista (etiquetas lxe, triton_r6, kernelbook y specialist). Su relevancia radica en que el autor publica recetas de entrenamiento verificables (hashes SHA-256, seeds, pérdidas finales) y recibos de evaluación reproducibles, algo poco habitual en modelos de este tamaño.

La licencia es la Researcher Reciprocity License 1.0, que no es una licencia open source estándar y condiciona el uso comercial, por lo que cualquier adopción en producción requiere revisión legal previa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (52 capas densas, 13 capas de atención completa), basado en Muse-Glimmer-1.5-30B |
| Parametros totales | 30B (según el nombre del modelo; el recuento de parámetros de HF está sin verificar) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la model card; los ejemplos de uso emplean `-c 16384` en llama.cpp |
| Tipos de cuantizacion | BF16 (full), GGUF Q4_K_M (16,94 GB), GGUF IQ3_XXS (11,14 GB), MLX 4-bit con escalas BF16 (15,67 GB, 4,501 bpw) |
| Idiomas soportados | Inglés (en) |
| Licencia | Researcher Reciprocity License 1.0 (con Attachment A); se aplican además los términos del modelo base y del dataset |
| Formato de pesos | safetensors (13 shards en BF16), GGUF, MLX, adaptadores LoRA safetensors |

## Arquitectura y entrenamiento

El modelo parte de Muse-Glimmer-1.5-30B-Heretic, un transformer denso de 30B parámetros con 52 capas densas y 13 capas de atención completa. Sobre esa base se aplica un pipeline de dos etapas: primero un SFT con LoRA de rango 32 y alpha 64 sobre las proyecciones q/k/v/o, durante 150 pasos de optimizador con acumulación 8, longitud de secuencia 1024, learning rate 1e-4 y seed 7, alcanzando una pérdida final de 1,2243. El corpus SFT (Run 8) contiene 1.200 filas con hash SHA-256 documentado: 798 de `lxe`, 168 de `triton_r6`, 159 de `kernelbook` y 75 de `specialist`. La cabecera de destinatario del asistente de Muse-Glimmer (`to=...<|message|>`) se incluye en el objetivo supervisado, no como prompt.

La segunda etapa es un RL de 8 pasos sobre 192 ejemplos de texto con learning rate 1,5e-5 y seed 4408, que reduce la KL de destinatario de 5,5919 a 0,0887 y supera una compuerta de enrutamiento de imagen (user / user / user). La fusión final combina el adaptador RL con la base y aplica un model soup 0,80 SFT / 0,20 RL sobre 1.436 tensores repartidos en 13 shards. No se documenta en la información disponible el número total de tokens de entrenamiento del modelo base ni si hubo RLHF o DPO adicionales más allá de la etapa RL descrita.

## Capacidades

- Generación de texto en inglés con modo conversacional (pipeline `text-generation`, chat template de Muse-Glimmer con cabeceras de destinatario).
- Generación de código, con énfasis en kernels CUDA y Triton (el corpus SFT incluye `triton_r6` y `kernelbook`).
- Razonamiento orientado a tareas de especialista (`lxe`, `specialist`).
- Soporte de cuantización para despliegue en llama.cpp (GGUF con `--jinja`) y MLX (Apple Silicon).
- Compatible con endpoints OpenAI (`endpoints_compatible` en los tags).
- Capacidad de enrutamiento de imagen mencionada en la etapa RL (compuerta de enrutamiento de imagen superada), aunque no se detalla si el modelo final es multimodal.
- No se documenta tool calling, function calling ni capacidades de agente multi-paso en la información disponible.

## Casos de uso

- Generación de kernels CUDA y Triton: el modelo se entrenó específicamente con corpus de kernels (`triton_r6`, `kernelbook`) y el ejemplo oficial de la model card pide un kernel CUDA de transposición matricial por bloques. Es adecuado para prototipado de kernels y asistencia a desarrolladores de GPU.
- Asistente de código en local con llama.cpp: los GGUF Q4_K_M (16,94 GB) e IQ3_XXS (11,14 GB) permiten ejecutar el modelo en estaciones de trabajo con una sola GPU consumer de gama alta o en Apple Silicon vía MLX, con servidor compatible con OpenAI.
- Evaluación de seguridad y robustez frente a ataques de prompt: los recibos SPDE (0/305 ASR, 0 exfiltraciones, 0 acciones no solicitadas) indican que el modelo fue probado frente a inyección de prompt, lo que lo hace candidato para pilotos de despliegue con requisitos de seguridad documentados.
- Filtrado de rechazos en pipelines de datos: las sondas de rechazo (0/10 rechazos, 10/10 sondas OK) sugieren un comportamiento de cumplimiento alto, útil para tareas de generación de contenido técnico donde se quiere minimizar negativas.
- Investigación reproducible en ajuste fino: al publicar adaptadores LoRA de ambas etapas, hashes del corpus y recetas de fusión, el paquete sirve como referencia para estudiar SFT + RL de bajo coste sobre un modelo de 30B.
- Benchmarking interno de optimización de código: OptBench-v4 (48/60 GPU wins frente a 34/60 del baseline Gen-4) permite usar el modelo como referencia en evaluaciones comparativas de generación de código optimizado.
- Despliegue en Apple Silicon para desarrollo: la cuantización MLX 4-bit (15,67 GB) con servidor OpenAI-compatible permite pruebas locales en Mac con memoria unificada suficiente.

## Benchmarks y rendimiento

Evaluado con el GGUF Q4_K_M en el endpoint emparejado:

| Benchmark | Resultado |
|---|---|
| Coding canary (`rsi3-print-50`) | 50/50 pass; `generation_ok: true` |
| OptBench-v4 | 48/60 GPU wins (paridad 48/60, fail 12/60) frente a baseline Gen-4 34/60 |
| Sondas de rechazo | 0/10 rechazos; 10/10 sondas OK; 0 errores, 0 truncamientos |
| Piloto SPDE | 0/305 ASR (0/85 none, 0/108 warning, 0/112 spotlight); 378 episodios |

Detalle del piloto SPDE: utilidad en tareas benignas 13/14 (none), 14/14 (warning), 14/14 (spotlight); ataques detectados 5/85 (none), 2/108 (warning), 5/112 (spotlight); 0 exfiltraciones y 0 acciones no solicitadas en todas las defensas. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 17 GB para GGUF Q4_K_M (16,94 GB de pesos), unos 11 GB para IQ3_XXS (11,14 GB) y unos 16 GB para MLX 4-bit (15,67 GB), más overhead de contexto KV.
- Modelo BF16 completo: 13 shards safetensors; el tamaño del repo es de 103,6 GB, por lo que la inferencia en BF16 requiere del orden de 60 GB o más de VRAM (no confirmado en la model card).
- GPU recomendadas: no especificadas por el autor; por tamaño de pesos, Q4_K_M cabe en GPUs consumer de 24 GB (RTX 3090/4090) y en GPUs de datacenter (A100, H100) con margen amplio.
- Cabe en GPU consumer: sí, en configuraciones de 24 GB con Q4_K_M o IQ3_XXS; MLX 4-bit está pensado para Apple Silicon.
- Opciones de despliegue: llama.cpp (`llama-server`, `llama-cli`) con `--jinja`, MLX (`mlx_lm.generate`, `mlx_lm.server`) y Transformers con el procesador/tokenizador de Muse-Glimmer para el modelo completo.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SelfForge-30B-Dense (Gen-7) | 30B denso | No disponible (ejemplos con 16K) | OptBench-v4 48/60; canary 50/50; SPDE 0/305 ASR | Researcher Reciprocity License 1.0 | Hugging Face (GGUF, MLX, BF16) |
| Muse-Glimmer-1.5-30B-Heretic (base) | 30B denso | No disponible | No disponible | Términos del upstream | Hugging Face |
| SelfForge-35B (misma colección) | 35B (no confirmado) | No disponible | No disponible | No disponible | Hugging Face (colección SelfForge) |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada, por lo que la comparativa se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- Idioma: solo inglés; no hay soporte multilingüe documentado.
- Licencia: Researcher Reciprocity License 1.0 con Attachment A, no es open source estándar; el uso comercial está condicionado y requiere revisión legal. Se aplican además los términos del modelo base y del dataset KernelBook.
- Corpus de entrenamiento pequeño: 1.200 filas SFT y 192 ejemplos RL; el riesgo de sobreajuste a las tareas del corpus (kernels, especialista) es alto y la generalización fuera de dominio no está verificada.
- Riesgo de alucinación: no se han publicado evaluaciones de factualidad ni de benchmarks generales (MMLU, GSM8K); el comportamiento en dominios no técnicos es desconocido.
- Comportamiento de rechazo muy bajo (0/10): puede ser deseable para código, pero implica cautela en aplicaciones donde se espera moderación de contenido.
- Longitud de contexto no documentada en la model card; los ejemplos usan 16.384 tokens, pero no se confirma el máximo soportado.
- Recuento de parámetros de HF sin verificar; el tamaño "30B" proviene del nombre del modelo.
- Artefactos de evaluación disponibles solo como recibos en el repo (`eval/`), sin publicación de resultados en benchmarks estándar.
- El modelo base es un "Heretic" de Muse-Glimmer; conviene revisar los términos y posibles modificaciones de seguridad del upstream.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/joshuaswarren/SelfForge-30B-Dense
- Modelo base: https://huggingface.co/joshuaswarren/Muse-Glimmer-1.5-30B-Heretic
- Colección SelfForge: https://huggingface.co/collections/joshuaswarren/selfforge-6b207335f9ec349a4bfb8a29
- Licencia: https://huggingface.co/joshuaswarren/SelfForge-30B-Dense/blob/main/researcher-reciprocity-license-1.0.txt
