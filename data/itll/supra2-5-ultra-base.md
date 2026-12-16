# ITLL/Supra2.5-Ultra-Base

## Resumen

Supra2.5 Ultra Base es un modelo de lenguaje causal de tipo base (preentrenado, sin ajuste por instrucciones) de 148.864.256 parametros, desarrollado por SupraLabs y publicado en el Hub bajo el identificador ITLL/Supra2.5-Ultra-Base. Emplea una arquitectura decoder-only compatible con la clase `Qwen3ForCausalLM` de Transformers, con 16 capas, anchura oculta de 768 y atencion con query grouping (GQA), pero entrenado desde cero con pesos propios y un tokenizador BPE a nivel de byte de 32.000 tokens. Su contexto es de 2.048 tokens.

El modelo se entrena sobre una mezcla de 150.000 millones de tokens que combina texto web en ingles (Ultra-FineWeb y DCLM), contenido educativo sintetico (Cosmopedia V2), codigo en once lenguajes y matematicas. La propuesta es ocupar el nicho de los modelos compactos de ~150M de parametros, donde compite con SmolLM2-135M, MobileLLM-R1-140M-base o GPT-2, ofreciendo pesos en safetensors que cargan con Transformers estandar sin codigo remoto y licencia Apache 2.0.

Su relevancia practica es la de un modelo de laboratorio: sirve como base para experimentos de preentrenamiento, fine-tuning y destilacion en entornos con recursos muy limitados, y como referencia reproducible de recetas de entrenamiento (optimizador Muon2, cosine decay, BF16 con TF32). No es un modelo conversacional ni un asistente listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only causal, clase `Qwen3ForCausalLM`; 16 capas, hidden 768, FFN 2.688, SwiGLU, GQA 12 query heads / 4 KV heads, head dim 64, RoPE theta 100.000, RMSNorm + QK norm por cabeza |
| Parametros totales | 148.864.256 (embeddings atados, contados una vez) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (pesos publicados en FP32; el ejemplo de uso selecciona BF16 en CUDA) |
| Idiomas soportados | Ingles; el entrenamiento incluye lenguajes de programacion (Python, JavaScript, Java, C++, C#, Go, PHP, Rust, Ruby, Shell y R) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 0,6 GB, pesos en FP32) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only denso con los componentes de bloque de Qwen3 pero dimensiones y tokenizador propios: 16 capas, anchura oculta 768, anchura de feed-forward 2.688 con activacion SwiGLU, 12 cabezas de consulta y 4 cabezas clave/valor (GQA), dimension de cabeza 64, normalizacion RMSNorm con epsilon 1e-6 y normalizacion QK por cabeza, codificacion posicional RoPE con theta 100.000 y embeddings de entrada y salida atados. El vocabulario es de 32.000 tokens con un tokenizador BPE a nivel de byte congelado. Los pesos se entrenaron desde cero, no inicializados desde Qwen, y la exportacion carga con Transformers estandar sin codigo remoto (validada con Transformers 5.20.2).

El entrenamiento cubre un presupuesto de 150.000 millones de tokens repartidos en: Ultra-FineWeb en ingles (45%, 67,5B), DCLM `dclm_100bt` (25%, 37,5B), Cosmopedia V2 de `smollm-corpus` (10%, 15B), UltraData-Code L2 (15%, 22,5B) y UltraData-Math L1 (5%, 7,5B). Se uso Muon2 para matrices de pesos y AdamW para embeddings y normalizacion, con lr maxima de AdamW 6e-4 (minima 6e-5), lr de Muon2 0,02, betas (0,9, 0,95) y (0,95, 0,95) respectivamente, 3 iteraciones Newton-Schulz para Muon2, warm-up de 1B tokens seguido de cosine decay, batch global de 524.288 tokens (256 secuencias x 2.048), weight decay 0,1, gradient clipping 1,0 y optimizaciones de `torch.compile`, RMSNorm nativo y atencion cuDNN. El checkpoint publicado corresponde al paso 273.085. No se menciona RLHF ni DPO: es un modelo base puro.

## Capacidades

- Generacion de texto autoregresiva en ingles, pensada para continuacion de prompt en modo base (no chat).
- Capacidad incipiente de razonamiento aritmetico y sentido comun de nivel bajo, medible en benchmarks como PIQA, HellaSwag o ArithMark-3.
- Exposicion a codigo en once lenguajes de programacion durante el preentrenamiento, aunque sin ajuste especifico de instrucciones de codigo.
- Exposicion a contenido matematico sintetico (UltraData-Math), sin garantias de resolucion de problemas complejos.
- No dispone de soporte documentado de tool calling ni function calling.
- No dispone de soporte documentado de agentes ni razonamiento multi-paso.
- No dispone de modo de razonamiento explicito (etiquetas think) ni de capacidades de vision o audio.
- Multilingue limitado: el entrenamiento es en ingles; no hay datos de otros idiomas naturales.

## Casos de uso

- Investigacion en preentrenamiento a escala pequena: el modelo sirve como referencia reproducible para estudiar recetas de entrenamiento (Muon2 + AdamW, cosine decay) con un presupuesto de 150B tokens y comparar contra checkpoints publicos de tamano similar.
- Fine-tuning para tareas especificas en ingles: al ser un modelo base de 149M con licencia Apache 2.0, es adecuado para ajustar clasificacion, extraccion de entidades o resumen sobre corpus propios con una sola GPU de consumo.
- Desarrollo de prototipos de generacion de texto en local: su tamano permite ejecutarlo en portatiles y CPUs sin cuantizacion agresiva, util para validar pipelines de inferencia antes de escalar a modelos mayores.
- Experimentos de destilacion y compresion: puede actuar como alumno en pipelines de destilacion desde modelos grandes, dado que su arquitectura Qwen3-compatible permite reutilizar herramientas y recetas existentes.
- Benchmarking de infraestructura: por su carga ligera, sirve para medir latencia y throughput de frameworks de despliegue (Transformers, vLLM, llama.cpp) antes de migrar a modelos de mayor tamano.
- Educacion y divulgacion tecnica: el modelo y su ficha permiten explicar de forma practica el ciclo completo de un LLM desde la tokenizacion hasta la evaluacion en benchmarks.
- Generacion de codigo asistida muy basica en entornos sin recursos: puede completar fragmentos cortos de codigo en los lenguajes vistos durante el entrenamiento, siempre con revision humana.

## Benchmarks y rendimiento

Resultados publicados en la model card. Puntuacion INT: 25,80 en el paso 273.085.

| Modelo | Parametros | ARC-Easy | ARC-Challenge | PIQA | HellaSwag | ArithMark-3 | INT |
|---|---:|---:|---:|---:|---:|---:|---:|
| GPT-X3-150M | 149,0M | 59,64% | 31,31% | 71,33% | 46,16% | 50,90% | 33,05 |
| SmolLM2-135M | 135,0M | 58,63% | 29,69% | 68,44% | 43,22% | 39,20% | 27,13 |
| Supra2.5 Ultra (Base) | 148,9M | 53,70% | 27,22% | 69,10% | 41,96% | 39,70% | 25,80 |
| SmolLM-135M | 135,0M | 56,31% | 29,01% | 68,28% | 42,70% | 36,80% | 25,74 |
| MobileLLM-R1-140M-base | 140,0M | 49,92% | 24,74% | 63,22% | 33,84% | 65,70% | 24,64 |
| GPT-X2-125M | 125,0M | 51,47% | 27,82% | 67,30% | 40,41% | 37,20% | 23,36 |
| Supra2-100M-Base | 100,7M | 47,81% | 24,83% | 65,40% | 35,98% | 36,90% | 19,41 |
| OPT-125M | 125,0M | 40,28% | 22,70% | 62,24% | 31,31% | 35,20% | 13,80 |
| GPT-2 | 124,0M | 39,35% | 22,35% | 62,08% | 31,26% | 35,70% | 13,58 |
| Pythia-160M | 162,3M | 39,65% | 23,63% | 61,97% | 30,27% | 35,10% | 13,31 |

Lectura: Supra2.5 Ultra queda por delante de GPT-2, OPT-125M, Pythia-160M y Supra2-100M-Base, y en la misma banda que SmolLM-135M y MobileLLM-R1-140M-base, pero por detras de SmolLM2-135M y GPT-X3-150M en el agregado INT. Destaca en PIQA (69,10%) frente a SmolLM2-135M (68,44%) y en ArithMark-3 (39,70%) frente a SmolLM-135M (36,80%), mientras que MobileLLM-R1-140M-base obtiene la mejor puntuacion en ArithMark-3 (65,70%) con peor resultado en el resto.

## Requisitos de hardware

- VRAM estimada para inferencia: unos 600 MB en FP32 (pesos publicados), aproximadamente 300 MB en BF16 y del orden de 80-200 MB en cuantizaciones de 4-8 bits, mas la cache KV para 2.048 tokens (pequena por las 4 cabezas KV y head dim 64).
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre; funciona en RTX 3060, RTX 4090, A100, H100 y tambien en CPU.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: Transformers (validado con 5.20.2), text-generation-inference (etiqueta oficial del repo), endpoints compatibles; llama.cpp, Ollama o vLLM no estan confirmados en la informacion proporcionada, aunque el formato safetensors permite conversion a GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada; por tamano, se espera generacion en tiempo real en GPU consumer y varios tokens por segundo en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | INT | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| Supra2.5 Ultra Base | 148,9M | 2.048 | 25,80 | Apache 2.0 | Hugging Face (ITLL/Supra2.5-Ultra-Base) |
| SmolLM2-135M | 135,0M | no disponible en la informacion proporcionada | 27,13 | no disponible en la informacion proporcionada | Hugging Face (HuggingFaceTB) |
| MobileLLM-R1-140M-base | 140,0M | no disponible en la informacion proporcionada | 24,64 | no disponible en la informacion proporcionada | Hugging Face (facebook) |
| GPT-X3-150M | 149,0M | no disponible en la informacion proporcionada | 33,05 | no disponible en la informacion proporcionada | Hugging Face (AxiomicLabs) |
| GPT-2 | 124,0M | 1.024 | 13,58 | no disponible en la informacion proporcionada | Hugging Face (openai-community) |

Supra2.5 Ultra se situa en la zona media de los modelos de ~150M: supera claramente a GPT-2 y a los modelos de 2020-2023, empata con SmolLM-135M y queda por debajo de SmolLM2-135M y GPT-X3-150M. Su ventaja frente a alternativas es la licencia Apache 2.0 explicita y la compatibilidad directa con Transformers sin codigo remoto; su desventaja es un contexto de solo 2.048 tokens y un rendimiento agregado inferior a los lideres del segmento.

## Limitaciones y advertencias

- Es un modelo base sin ajuste por instrucciones: no responde a ordenes ni mantiene formato conversacional de forma fiable; requiere fine-tuning o prompting de continuacion.
- Contexto corto (2.048 tokens), insuficiente para tareas de documento largo o conversaciones extensas.
- Entrenado exclusivamente en ingles (mas codigo): el rendimiento en castellano u otros idiomas es impredecible y no esta evaluado.
- Riesgo de alucinacion alto por tamano y por ser base: no debe usarse como fuente de hechos sin verificacion.
- Sesgos heredados de los corpus web (Ultra-FineWeb, DCLM) y del contenido sintetico de Cosmopedia: no hay evaluacion de sesgos publicada.
- Las licencias de los datasets de entrenamiento (Ultra-FineWeb, DCLM, smollm-corpus, UltraData-Code, UltraData-Math) son independientes de la licencia Apache 2.0 del modelo; conviene revisar sus terminos para uso comercial.
- El identificador del Hub (ITLL/Supra2.5-Ultra-Base) no coincide con el enlace de la model card (SupraLabs/Supra2.5-Ultra-Base), lo que puede causar errores al cargar el modelo; verificar el repositorio activo antes de integrarlo.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en produccion ni de validacion comunitaria.
- No hay datos publicados de cuantizacion, latencia ni throughput: las estimaciones de despliegue son orientativas.

## Enlaces

- Hugging Face: https://huggingface.co/ITLL/Supra2.5-Ultra-Base
- Modelo citado en la model card: https://huggingface.co/SupraLabs/Supra2.5-Ultra-Base
- SmolLM2-135M: https://huggingface.co/HuggingFaceTB/SmolLM2-135M
- SmolLM-135M: https://huggingface.co/HuggingFaceTB/SmolLM-135M
- MobileLLM-R1-140M-base: https://huggingface.co/facebook/MobileLLM-R1-140M-base
- GPT-X3-150M: https://huggingface.co/AxiomicLabs/GPT-X3-150M
- GPT-X2-125M: https://huggingface.co/AxiomicLabs/GPT-X2-125M
- Supra2-100M-Base: https://huggingface.co/SupraLabs/Supra2-100M-Base
- OPT-125M: https://huggingface.co/facebook/opt-125m
- GPT-2: https://huggingface.co/openai-community/gpt2
- Pythia-160M: https://huggingface.co/EleutherAI/pythia-160m
- Datasets de entrenamiento: openbmb/Ultra-FineWeb, HuggingFaceFW/dclm_100bt, HuggingFaceTB/smollm-corpus, openbmb/UltraData-Code, openbmb/UltraData-Math
