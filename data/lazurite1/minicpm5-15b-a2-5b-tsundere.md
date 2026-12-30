# Lazurite1/MiniCPM5-15B-A2.5B-Tsundere

## Resumen

MiniCPM5-15B-A2.5B-Tsundere es un ajuste fino (fine-tune) comunitario del modelo openbmb/MiniCPM5-15B-A2.5B, creado por Lazurite1. Se trata de una Mixture-of-Experts (MoE) dispersa de aproximadamente 15.000 millones de parámetros totales y unos 2,5 mil millones activos por token, con una ventana de contexto de 524.288 tokens. El ajuste se ha realizado con LoRA/PEFT sobre el conjunto de datos beyoru/psychology-tsundere-goo para conversación bilingüe (ruso e inglés) con una personalidad de arquetipo tsundere orientada a roleplay y compañía conversacional.

El modelo se distribuye como un único archivo GGUF cuantizado en Q4_K_M de 9,12 GB, listo para su uso en llama.cpp, Ollama, LM Studio, Jan o KoboldCpp, y con soporte de servidor compatible con OpenAI. Por su naturaleza MoE, ofrece una ventana de 512K tokens con solo 2,5B parámetros activos por token, lo que permite un rendimiento de inferencia reducido en coste pese al tamaño total del repositorio.

Es relevante porque muestra cómo modelos base MoE de tamaño medio-grande pueden ajustarse de forma ligera (LoRA) y comprimirse a formato GGUF para desplegarse en hardware de consumo con contexto extremadamente largo. Conviene tratarlo como modelo de rol y no como fuente fiable de conocimiento.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MiniCPM5 MoE (`MiniCPM5MoeForCausalLM`, tag `minicpm5_moe`), RMSNorm, SiLU, gated attention, sin sesgo de atención |
| Parámetros totales | ~15B (según nombre del modelo; no verificado) |
| Parámetros activos | ~2,5B (top-16 routing sobre 160 expertos enrutados + 1 compartido) |
| Longitud de contexto | 524.288 tokens, RoPE base 5.000.000 |
| Tipos de cuantización | GGUF Q4_K_M (9,12 GB); pesos maestros en bfloat16 |
| Idiomas soportados | Ruso (RU) e inglés (EN) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (archivo único `MiniCPM5-15B-A2.5B.Q4_K_M.gguf`), pesos originales en bfloat16 para transformers |
| Capas | 28 (capa 0 densa + capas 1–27 MoE) |
| Atención | 32 cabezas query, 2 cabezas KV (GQA), head_dim 128, atención con compuerta (gated) |
| Dimensión oculta | 2048 |
| FFN densa / FFN de experto | 8192 / 512 |
| Vocabulario | 130.560 tokens, embeddings de entrada y salida no compartidos |
| Escala de expertos enrutados | 3.66, `norm_topk_prob: true` |
| Versión de transformers declarada | 5.27.1 |

## Arquitectura y entrenamiento

El modelo base es una Mixture-of-Experts dispersa con 28 capas: la capa 0 usa un MLP denso y las capas 1–27 usan bloques MoE con 160 expertos enrutados más un experto compartido, seleccionando los 16 expertos más relevantes por token (`top-16 routing`). Usa la normalización RMSNorm y activación SiLU, con atención gated y GQA (32 cabezas query frente a 2 KV), `head_dim` 128 y una dimensión oculta de 2048. El vocabulario es de 130.560 tokens con embeddings desacoplados. La ventana de contexto llega a 524.288 tokens gracias a RoPE con base 5.000.000.

El ajuste fino se ha realizado mediante LoRA/PEFT sobre el base openbmb/MiniCPM5-15B-A2.5B usando el dataset beyoru/psychology-tsundere-goo, orientado a conversación tsundere bilingüe (RU/EN). No se han publicado detalles sobre el número de tokens de entrenamiento, la composición completa del dataset ni si se aplicó RLHF o DPO. La distribución se limita a un archivo GGUF Q4_K_M de 9,12 GB generado a partir de los pesos maestros en bfloat16.

## Capacidades

- Generación de texto conversacional en ruso e inglés con una personalidad tsundere marcada (roleplay).
- Conversaciones multi-turno con ventana de contexto muy extensa (hasta 524.288 tokens nominales).
- Razonamiento y generación de código o matemáticas heredados del modelo base, aunque no validados específicamente en este ajuste.
- Posible soporte de tool calling/function calling heredado del base, no confirmado en la model card.
- Capacidades de agente y razonamiento multi-paso no documentadas específicamente para este fine-tune.
- Capacidad multilingüe limitada a RU e inglés según la tarjeta.
- No se documentan capacidades de visión, audio ni modo de pensamiento (etiquetas think).

## Casos de uso

- Roleplay conversacional y personajes de compañía en RU/EN: el ajuste LoRA sobre beyoru/psychology-tsundere-goo proporciona de forma consistente una personalidad tsundere, adecuada para bots de personaje en chats locales con llama.cpp y plantilla de chat embebida en el GGUF.
- Personaje para videojuegos o novelas visuales: el GGUF Q4_K_M de 9,12 GB permite ejecutarlo en equipos con GPU de consumo y hacer streaming de diálogo en tiempo real dentro de un motor de juego que llame a `llama-server` por HTTP.
- Asistente de conversación con memoria larga: los 524K tokens de contexto permiten mantener historiales extensos o documentos de trasfondo sin truncar, útil en sesiones narrativas o diarios interactivos.
- Demo educativa de despliegue local de MoE: muestra el flujo completo LoRA + conversión a GGUF + Q4_K_M + servidor compatible OpenAI, replicablecomo referencia para evaluar infraestructura local.
- Integración en entornos que exigen privacidad: el modelo corre completamente offline en Ollama, LM Studio o llama.cpp, adecuado para prototipos personales donde no se quieren enviar conversaciones a la nube.
- Evaluación comparativa de fine-tunes de rol sobre MoE: sirve como caso de estudio para analizar el efecto de un LoRA pequeño sobre un modelo MoE de ~15B totales/2,5B activos, midiendo deriva del comportamiento y del conocimiento base.
- Chatbot bilingüe RU/EN en foros o comunidades: la mezcla de idiomas está soportada aunque el propio autor advierte que puede producirse code-switching espontáneo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: el archivo Q4_K_M ocupa 9,12 GB (≈8,49 GiB), por lo que se requiere al menos ~10 GB de VRAM o memoria unificada para inferencia cómoda con llama.cpp; con caché KV adicional para contextos largos el consumo crece de forma considerable.
- GPU recomendadas: RTX 3090/4090 (24 GB) en el ámbito de consumo para Q4_K_M con contextos moderados; A100, H100 o L40S para despliegues de producción o contextos muy largos.
- Cabe en GPU de consumo: sí, en GPUs con ≥12 GB (RTX 3060 12GB, RTX 4070, RTX 4080, 4090) con Q4_K_M y contextos moderados; en equipos con menos memoria puede recurrirse a offload parcial a RAM o a cuantizaciones más agresivas no publicadas en este repo.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server -hf ...`), Ollama, LM Studio, Jan, KoboldCpp; el repo declara compatibilidad con `endpoints_compatible` (API OpenAI) y etiquetas de `transformers`/`peft`.
- Latencia y throughput: no se han publicado datos específicos; con 2,5B parámetros activos por token en arquitectura MoE, el coste de cómputo por token es sensiblemente menor que el de un modelo denso de 15B, aunque el tamaño total del archivo y el tamaño de la caché KV determinan el rendimiento real en contextos largos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Enfoque |
|---|---|---|---|---|---|
| Lazurite1/MiniCPM5-15B-A2.5B-Tsundere | ~15B total / ~2,5B activos | 524.288 tokens | Apache-2.0 | GGUF Q4_K_M, pesos bf16 | Fine-tune LoRA para roleplay RU/EN |
| openbmb/MiniCPM5-15B-A2.5B | ~15B total / ~2,5B activos | 524.288 tokens | no disponible en la información proporcionada | no disponible | Modelo base multiuso |
| Otros fine-tunes comunitarios de rol sobre MoE (~14B–15B) | ~14B–15B | variable (8K–128K habitual) | variable | GGUF | Personajes y roleplay |
| Modelos densos ~7B–8B de rol (p. ej. Qwen-like) | ~7B–8B | 32K–128K habitual | variable | GGUF | Roleplay en EN (menos multilingües en RU) |

Notas: no se dispone de benchmarks que permitan comparar rendimiento cuantitativo. Frente al base, este ajuste añade preferencia por un registro tsundere en RU/EN a costa de sesgo estilístico. Frente a modelos densos de menor tamaño, la ventaja es el contexto de 524K con 2,5B activos, a cambio de un archivo de pesos mayor y de infraestructura MoE.

## Limitaciones y advertencias

- El modelo está ajustado para un arquetipo concreto (tsundere), lo que introduce sesgo estilístico y puede degradar respuestas objetivas o técnicas.
- Riesgo de alucinación esperable en un modelo de roleplay; el autor lo describe explícitamente como modelo de rol, no como oráculo.
- Idiomas declarados solo RU e inglés; no se garantiza calidad en castellano ni en otros idiomas. El code-switching RU/EN puede aparecer mezclado involuntariamente.
- No hay benchmarks públicos que validen su rendimiento frente al base ni frente a alternativas.
- La licencia Apache-2.0 se declara en los metadatos, pero la model card no incluye detalles sobre el dataset de ajuste ni sobre las condiciones de los datos (beyoru/psychology-tsundere-goo) para uso comercial en producción.
- La etiqueta de parámetros en Hugging Face es no verificada; no debe inferirse tamaño en disco ni VRAM de ese dato por separado. El tamaño del repo es de 9,1 GB (archivo GGUF Q4_K_M).
- Solo se publica una cuantización Q4_K_M; no hay versiones en otras precisiones para ajustar calidad frente a tamaño.
- El formato GGUF y la etiqueta de `transformers`/`peft` sugieren que el uso directo con transformers del adaptador LoRA puede requerir reconstruir el modelo base; no se documenta el flujo completo.
- Posible deriva del conocimiento base del MiniCPM5-15B-A2.5B tras el fine-tune con LoRA, especialmente en razonamiento, código y matemáticas, no validado en la tarjeta.
- Para uso en producción, la ventana nominal de 524K tokens implica un consumo de memoria de caché KV alto que puede no ser viable en hardware de consumo sin técnicas adicionales de gestión de contexto.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/Lazurite1/MiniCPM5-15B-A2.5B-Tsundere
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- Dataset de ajuste: https://huggingface.co/datasets/beyoru/psychology-tsundere-goo
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- Script de instalación de llama: https://llama.app/install.sh
- Archivo GGUF directo: https://huggingface.co/Lazurite1/MiniCPM5-15B-A2.5B-Tsundere/resolve/main/MiniCPM5-15B-A2.5B.Q4_K_M.gguf
