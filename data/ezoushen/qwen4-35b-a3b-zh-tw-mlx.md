# ezoushen/Qwen4-35B-A3B-zh-TW-MLX

## Resumen

Qwen4-35B-A3B-zh-TW-MLX es un ajuste fino (LoRA fusionado, cuantizado a 4 bits) del modelo Qwen4-35B-A3B de Alibaba Qwen, especializado en chino tradicional tal como se usa en Taiwan. Lo publica el usuario ezoushen en Hugging Face y está empaquetado en formato MLX para ejecutarse en Apple Silicon. El objetivo es corregir la deriva hacia caracteres y vocabulario simplificados que presenta el modelo base cuando se le pide responder en chino tradicional.

El modelo es de tipo MoE (mezcla de expertos) con 55.518.000.128 parámetros totales según los safetensors, aunque la nomenclatura "A3B" sugiere aproximadamente 3.000 millones de parámetros activos por token (dato no confirmado en la información disponible). El repositorio ocupa 31,9 GB repartidos en siete shards safetensors, lo que corresponde a una cuantización de 4 bits. Es un modelo solo de texto: no incluye codificador de visión ni cabeza MTP, heredado de mlx-community/Qwen4-35B-A3B-4bit-text.

Su relevancia es doble. Por un lado, demuestra que un ajuste fino ligero puede reducir drásticamente la contaminación de caracteres simplificados en respuestas zh-TW (del 60,53 % al 2,89 % en la prueba del autor). Por otro, expone las dependencias frágiles del ecosistema MLX para servir modelos Qwen4: requiere una versión concreta de mlx, un PR no fusionado y un parche propio para decodificación por lotes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe), solo texto |
| Parametros totales | 55.518.000.128 |
| Parametros activos | no disponible (la nomenclatura A3B sugiere ~3B, sin confirmar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits (MLX); existe build GGUF en otro repositorio |
| Idiomas soportados | zh (chino tradicional de Taiwan), en |
| Licencia | cc-by-sa-4.0 |
| Formato de pesos | safetensors (MLX, 7 shards, 31,9 GB) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con mezcla de expertos. La información disponible menciona componentes internos como un "indexer position" de Qwen4 y contadores de padding de Gated DeltaNet, lo que apunta a una arquitectura híbrida con atención lineal de tipo DeltaNet combinada con atención clásica. No se detalla el número de tokens de entrenamiento ni la composición exacta del dataset del modelo base.

El ajuste fino se realizó mediante LoRA sobre el modelo base y posteriormente se fusionó y cuantizó a 4 bits. Los datasets empleados incluyen yentinglin/twllm-data, twinkle-ai/tw-reasoning-instruct-50k, erhwenkuo/dolly-15k-chinese-zhtw, twinkle-ai/tw-function-call-reasoning-10k, HuggingFaceH4/ultrachat_200k y openai/gsm8k. La combinación cubre corpus nativo de Taiwan, instrucciones de razonamiento, datos de function calling y matemáticas. No se especifica si hubo RLHF o DPO adicional.

## Capacidades

- Generación de texto conversacional en chino tradicional de Taiwan y en inglés.
- Razonamiento configurable mediante etiquetas think, con niveles de esfuerzo (por defecto "high" en Qwen4; el autor recomienda "off" para chat y "low" para razonamiento).
- Tool calling / function calling: validado en 150 llamadas con 2-3 herramientas por prompt.
- Razonamiento agéntico multi-paso: supera una prueba con 111 herramientas disponibles.
- Razonamiento matemático básico (incluye gsm8k en el entrenamiento).
- Capacidad de mantener respuestas en inglés sin caracteres CJK (99 % en la prueba del autor).
- No dispone de visión ni audio.

## Casos de uso

- Atención al cliente en Taiwan: el modelo mantiene registro y vocabulario zh-TW con solo un 12,89 % de términos de China continental, adecuado para chatbots de soporte en empresas taiwanesas.
- Asistentes conversacionales locales en Mac: al ser MLX, puede ejecutarse en Apple Silicon sin GPU dedicada, útil para prototipos y demos privadas.
- Automatización de agentes con herramientas: la validación con 111 herramientas permite construir agentes que seleccionen APIs de forma fiable en entornos controlados.
- Generación de contenido editorial en chino tradicional: redacción de artículos, correos o documentación con menor riesgo de mezclar caracteres simplificados.
- Traducción inglés-chino tradicional: el 99 % de respuestas en inglés sin contaminación CJK sugiere un comportamiento limpio en ambos idiomas.
- Razonamiento matemático asistido: con thinking low puede resolver problemas de tipo GSM8K en flujos educativos o de análisis.
- Servicio local con API compatible OpenAI: mediante mlx_lm.server expone /v1/chat/completions, lo que facilita integrarlo en pipelines existentes.

## Benchmarks y rendimiento

Resultados medidos por el autor frente al modelo base mlx-community/Qwen4-35B-A3B-4bit-text (commit a273992c) sobre mlx_lm.server parcheado:

| Prueba | Base MLX | Este modelo |
|---|---:|---:|
| Respuestas zh-TW con algún carácter simplificado (thinking off, 380) | 60,53 % (230/380) | 2,89 % (11/380) |
| Caracteres simplificados por 10.000 caracteres CJK (thinking off) | 279,52 | 0,83 |
| Respuestas con término de China continental | 18,68 % (71/380) | 12,89 % (49/380) |
| Prompts simplificados nativos / convertidos que siguen simplificados | 100,00 % (98/98) / 97,96 % (96/98) | 98,99 % (98/99) / 83,67 % (82/98) |
| Respuestas en inglés sin CJK (100) | 98,00 % (98/100) | 99 % (99/100) |
| Llamadas a herramientas válidas, 2-3 herramientas por prompt (50) | 47/50 | 148/150 |
| Prueba de agente con 111 herramientas, thinking off (50): herramienta correcta / finales con fuga / vacías | – | 49/50 / 0/50 / 1 |
| Prueba de agente con 111 herramientas, thinking low (50): herramienta correcta / finales con fuga / vacías | – | 48/50 / 2/50 / 2 |

No se midieron en esta build MLX benchmarks generales como TMMLU+, GPQA Diamond, BBH o MMLU-Pro, ni divergencia KL ni throughput.

## Requisitos de hardware

- VRAM/unified memory estimada: el repositorio pesa 31,9 GB, por lo que se necesitan al menos unos 32 GB de memoria unificada para cargar los pesos, más margen para el contexto y la caché KV. Los Mac con 36 GB o más son el objetivo mínimo razonable; 64 GB ofrece holgura.
- GPU recomendadas: Apple Silicon (M1/M2/M3/M4 Pro, Max o Ultra). No está pensado para GPUs NVIDIA; para esas plataformas existe la build GGUF del mismo autor.
- Cabe en GPU de consumo: sí, en Apple Silicon de gama alta; no en GPUs de consumo NVIDIA con 24 GB por el tamaño del checkpoint en 4 bits.
- Opciones de despliegue: mlx_lm.server (requiere mlx==0.32.5, el PR ml-explore/mlx-lm#2140 en el commit 7b35ab57 y el parche mlx-lm-batched-cache.patch). Para GGUF, llama.cpp u Ollama con la build alternativa.
- Latencia y throughput: no disponibles; el autor no los midió en esta build.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-zh-TW-MLX (este) | 55,5B totales (MoE) | no disponible | Chino tradicional Taiwan, MLX 4 bits | cc-by-sa-4.0 | Hugging Face |
| mlx-community/Qwen4-35B-A3B-4bit-text | 55,5B totales (MoE) | no disponible | Base general, MLX 4 bits | según modelo base | Hugging Face |
| Qwen/Qwen4-35B-A3B | 55,5B totales (MoE) | no disponible | Base general original | según modelo base | Hugging Face |

No se dispone de datos de benchmarks comparativos con otros ajustes zh-TW en la información proporcionada.

## Limitaciones y advertencias

- Contaminación residual: el 2,89 % de respuestas zh-TW con thinking off aún incluye algún carácter simplificado; en thinking low, dos turnos de agente devolvieron texto final con un carácter simplificado.
- Vocabulario de China continental: el 12,89 % de respuestas zh-TW usan términos como 用戶, 性價比 o 反饋.
- Prompts en simplificado: el 83,67 % de prompts simplificados con fraseo taiwanés permanecen en simplificado, lo que puede sorprender si se espera conversión automática.
- Dependencia frágil: requiere mlx==0.32.5, un PR no fusionado y un parche propio; actualizar mlx o mlx-lm puede romper el servidor.
- Solo texto y una única cuantización MLX: sin visión ni cabeza MTP.
- Alcance de pruebas limitado: no se midieron benchmarks generales, fuga en thinking low aislado, divergencia KL ni throughput.
- Licencia cc-by-sa-4.0: permite uso comercial pero obliga a compartir obras derivadas bajo la misma licencia y a atribuir; conviene revisar la licencia del modelo base Qwen4.
- Riesgo de alucinación: inherente a los modelos de lenguaje; no se han publicado evaluaciones de factualidad específicas para este ajuste.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ezoushen/Qwen4-35B-A3B-zh-TW-MLX
- Build GGUF: https://huggingface.co/ezoushen/Qwen4-35B-A3B-zh-TW-GGUF
- Colección Qwen 4 35B A3B: https://huggingface.co/collections/ezoushen/qwen-4-35b-a3b-6b16ef9b43ea7054356b07a8
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Modelo base MLX: https://huggingface.co/mlx-community/Qwen4-35B-A3B-4bit-text
- PR de mlx-lm: https://github.com/ml-explore/mlx-lm/pull/2140
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Parche de caché por lotes: https://huggingface.co/ezoushen/Qwen4-35B-A3B-zh-TW-MLX/resolve/main/mlx-lm-batched-cache.patch
- Paper referenciado (arxiv:2406.18518): https://arxiv.org/abs/2406.18518
