# AlperKTS/KTS-Bilge-9B-Reasoning-FP8

## Resumen
KTS-Bilge-9B-Reasoning-FP8 es la version cuantizada en FP8 (W8A8 dinamico) del modelo de razonamiento turco KTS-Bilge-9B-Reasoning (v3 Apex) del autor AlperKTS. Se construye sobre BILGEM-AI/Bilge-9B-base, un modelo base de 9B desarrollado por TUBITAK BILGEM, y esta orientado a generacion de texto conversacional y razonamiento con enfasis en turco e ingles.

El modelo resuelve la necesidad de un asistente de razonamiento en turco con ventana de contexto de 40.960 tokens, modo de pensamiento opcional (etiquetas think) y soporte de llamadas a funciones mediante el parametro tools. La version FP8 reduce el peso a 9,51 GiB en tres shards safetensors, lo que permite desplegarlo en GPUs NVIDIA Ada Lovelace, Hopper y Blackwell con 12 GB o mas de VRAM.

Es relevante porque la comunidad turca cuenta con pocas opciones de razonamiento afinado especificamente con datos en turco (SFT, DPO, RLVR y datasets de tool calling y ciberseguridad), y esta variante facilita la inferencia en produccion con vLLM y SGLang sin renunciar a la precision del modelo BF16 original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3 (inferida de la tag qwen3; detalles no disponibles) |
| Parametros totales | 9.031.693.312 |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | 40.960 tokens (modelo fuente); 16.384 recomendados en vLLM/SGLang |
| Tipos de cuantizacion | FP8 W8A8 dinamico (float8_e4m3fn, compressed-tensors); capas lm_head y embed_tokens en BF16 |
| Idiomas soportados | Turco (tr) e ingles (en) |
| Licencia | bilge-community-1.0 (other) |
| Formato de pesos | safetensors (3 shards, 9,51 GiB); repo total 20,4 GB |

## Arquitectura y entrenamiento
La arquitectura es un transformer denso de 9B, coherente con la base Qwen3 y el modelo turco Bilge-9B-base. La cuantizacion FP8 es de tipo W8A8 dinamico (activaciones y pesos en FP8, escala dinamica) implementada con `compressed-tensors`; las capas de embedding y `lm_head` se mantienen en BF16 para preservar la calidad de la proyeccion de salida.

El modelo fuente se afino sobre `BILGEM-AI/Bilge-9B-base` con una mezcla extensa de datasets turcos: SFT conversacional (MarulAI/Marul-SFT-TR, serhatkagans/turkish-chat-sft-v4, bilalabic/turkish-instruct-reasoning-dpo-3.4m), razonamiento con cadena de pensamiento (bugrabilge/Bilge-Turkish-CoT-50K, barandinho/turkish-reasoning-distilled-sft, DAPO-Math-14k-Turkish, turkish-mcq-rlvr), matemáticas (ytu-ce-cosmos/gsm8k_tr), instrucciones generales (AlicanKiraz0/Turkce-Atlas-Instruct, yusufbaykaloglu/helpsteer3-tr), tool calling (ituperceptron y bilalabic) y ciberseguridad (Trendyol y AlicanKiraz0/Cybersecurity-Dataset-Fenrir-v2.1). Se emplearon etapas de SFT, DPO y RLVR (ELVR con preguntas de eleccion multiple), aunque el numero exacto de tokens de entrenamiento no esta disponible en la informacion proporcionada.

## Capacidades
- Generacion de texto conversacional en turco e ingles con contexto de hasta 40.960 tokens.
- Razonamiento explicito con modo de pensamiento opcional (etiquetas think, activado con `enable_thinking=True`).
- Razonamiento matematico y aritmetico (dataset GSM8K-TR, DAPO-Math-14k-Turkish).
- Llamadas a funciones y uso de herramientas mediante el parametro `tools` y salida etiquetada como `tool_call`.
- Soporte de flujos de agentes y razonamiento multi-paso segun los datasets de tool calling y RLVR empleados.
- Instrucciones y dialogo multi-turno (IFEval-TR, HelpSteer3-TR).
- Contenido de ciberseguridad e instrucciones tecnicas segun los datasets incluidos en el entrenamiento.
- Capacidades recomendadas: `repetition_penalty=1.0` en todos los modos; con pensamiento activado, `temperature=0.6`, `top_p=0.95`, `top_k=20`, `presence_penalty=0.5`.
- Compatible con OpenAI API via vLLM y SGLang (reasoning parser qwen3, tool call parser hermes).

## Casos de uso
- Atencion al cliente en turco: el modelo maneja conversaciones multi-turno con hasta 40.960 tokens de contexto, permitiendo arrastrar el historial completo de la sesion sin recortar informacion clave; las penalizaciones recomendadas (repetition_penalty=1.0) evitan degradar los sufijos aglutinantes del turco.
- Asistente de codigo con tool calling: puede invocar funciones con salida estructurada `tool_call` en pipelines de CI/CD, por ejemplo para consultar APIs internas o ejecutar scripts, usando el tool parser hermes en vLLM.
- Razonamiento matematico educativo: el modo de pensamiento con cadena de pasos permite mostrar derivaciones a estudiantes, con rendimiento medido en GSM8K-TR del 59,67% (5-shot strict) en BF16.
- Analisis de seguridad y ciberseguridad: fue afinado con datasets especificos (Trendyol/Trendyol-Cybersecurity-Instruction-Tuning-Dataset y AlicanKiraz0/Cybersecurity-Dataset-Fenrir-v2.1) para tareas de explicacion de vulnerabilidades y guias de respuesta a incidentes.
- Despliegue en GPU de consumo: con 9,51 GiB en FP8 y requisito minimo de 12 GB de VRAM, cabe en una RTX 4090 o L40S para prototipos locales y pruebas, o en H100/H200/Blackwell para produccion.
- Investigacion en modelos ligeros para turco: el modelo permite evaluar el impacto de la cuantizacion FP8 frente a BF16, GGUF, NVFP4 y MLX en tareas como TurkishMMLU, Belebele-TR o IFEval-TR.
- Generacion de instrucciones y agentes multi-paso: los datasets de RLVR (DAPO-Math-14k-Turkish, turkish-mcq-rlvr) permiten usar el modelo para resolver preguntas de eleccion multiple y tareas con verificacion de razonamiento.

## Benchmarks y rendimiento
Las siguientes puntuaciones corresponden al modelo fuente BF16 (KTS-Bilge-9B-Reasoning v3 Apex) y han sido medidas bajo el protocolo `ipekbayrak/bilge-benchmark-audit` con lm-eval + vLLM, thinking desactivado, greedy (`temperature=0.0`) y `repetition_penalty=1.0`:

| Benchmark | Metrica / Ajuste | KTS-Bilge-9B-Reasoning (BF16) |
|---|---:|---:|
| HellaSwag-TR | acc_norm (0-shot) | 64,74 % |
| TurkishMMLU | 0-shot / 5-shot | 41,44 % / 48,44 % |
| Belebele-TR | 0-shot | 74,22 % |
| PIQA-TR | acc_norm (0-shot) | 73,07 % |
| ARC-TR | MC / acc_norm (0-shot) | 71,16 % / 46,50 % |
| GSM8K-TR | 5-shot base (strict / flex) | 59,67 % / 60,05 % |
| IFEval-TR | prompt / inst (strict) | 40,29 % / 50,57 % |

La model card menciona adicionalmente una tabla `GSM8K-TR` en modo `thinking` activado sobre BF16, pero los valores concretos no aparecen completos en la informacion proporcionada. No se han publicado resultados comparativos directos de la version FP8 frente a BF16.

## Requisitos de hardware
- VRAM estimada: 9,51 GiB para los pesos FP8 en safetensors (3 shards); la model card recomienda 12 GB o mas de VRAM para operar comodamente.
- GPUs recomendadas: NVIDIA Ada Lovelace (RTX 4090, L40S), Hopper (H100, H200) y Blackwell. La tarjeta oficial exige 12 GB o mas de VRAM.
- Compatibilidad con GPU de consumo: si, en modelos como RTX 4090 o superiores; no se recomienda en GPUs con menos de 12 GB por el overhead de contexto y activaciones.
- Otras precisiones disponibles: BF16, GGUF, NVFP4, MLX 8-bit y MLX 4-bit publicados por el autor como repositorios alternativos.
- Opciones de despliegue: vLLM (`vllm serve ... --reasoning-parser qwen3 --enable-auto-tool-choice --tool-call-parser hermes`), SGLang (`sglang.launch_server ... --reasoning-parser qwen3`), transformers, text-generation-inference segun los tags del repo. Soporte explicitado de endpoints compatibles.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; la cuantizacion FP8 suele reducir el coste de memoria y acelerar la inferencia en GPUs Ada/Hopper frente al BF16, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| KTS-Bilge-9B-Reasoning-FP8 | 9,03B | 40.960 (16.384 recomendado) | tr, en | bilge-community-1.0 | Hugging Face, vLLM, SGLang |
| KTS-Bilge-9B-Reasoning (BF16) | 9,03B | 40.960 | tr, en | bilge-community-1.0 | Hugging Face |
| KTS-Bilge-9B-Reasoning-GGUF | 9,03B | 40.960 | tr, en | bilge-community-1.0 | Hugging Face |
| KTS-Bilge-9B-Reasoning-NVFP4 | 9,03B | 40.960 | tr, en | bilge-community-1.0 | Hugging Face |

Otras alternativas de tamano y foco comparables (Qwen3 8B, modelos turcos de 7-9B o instruct generalistas) no aparecen valorados en la informacion proporcionada; no se dispone de datos comparativos directos.

## Limitaciones y advertencias
- El modelo no es una publicacion oficial de TUBITAK / BILGEM; la model card aclara que se trata de un modelo comunitario independiente construido sobre `BILGEM-AI/Bilge-9B-base`.
- La licencia `bilge-community-1.0` es de tipo "other" y sus terminos completos deben revisarse antes de uso comercial; el enlace apunta a `bilge.gov.tr/license`, no disponible para su verificacion en la informacion proporcionada.
- Riesgo de alucinacion inherente a modelos de 9B con afinado SFT/DPO; no se han publicado tasas de veracidad en produccion.
- Sensibilidad a hiperparametros: la model card advierte que `repetition_penalty > 1.0` degrada los sufijos turcos y los bloques think.
- Cobertura linguistica limitada a turco e ingles; el rendimiento fuera de estos dos idiomas no esta documentado.
- La cuantizacion FP8 puede introducir perdida de precision frente al modelo BF16 en tareas sensibles (matematicas o instrucciones estrictas); no se han publicado evaluaciones comparativas FP8 frente a BF16.
- El modelo esta orientado a razonamiento y conversacion; no se documentan capacidades de vision, audio ni multimodalidad.
- Contexto: aunque el modelo fuente soporta 40.960 tokens, los ejemplos oficiales de vLLM y SGLang usan `--max-model-len 16384` / `--context-length 16384`, lo que sugiere un margen practico menor en produccion.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/AlperKTS/KTS-Bilge-9B-Reasoning-FP8
- Modelo base BF16: https://huggingface.co/AlperKTS/KTS-Bilge-9B-Reasoning
- Version GGUF: https://huggingface.co/AlperKTS/KTS-Bilge-9B-Reasoning-GGUF
- Version NVFP4: https://huggingface.co/AlperKTS/KTS-Bilge-9B-Reasoning-NVFP4
- Version MLX 8-bit: https://huggingface.co/AlperKTS/KTS-Bilge-9B-Reasoning-MLX-8bit
- Version MLX 4-bit: https://huggingface.co/AlperKTS/KTS-Bilge-9B-Reasoning-MLX-4bit
- Modelo base original: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Licencia: https://bilge.gov.tr/license
- Protocolo de benchmark: https://github.com/ipekbayrak/bilge-benchmark-audit
- Notebook de Colab: https://colab.research.google.com/gist/alperktt/73b535507abbc667cf8b9df4f0523bbf/KTS_Bilge_9B_Reasoning_Colab.ipynb
