# BobClawblaw/Ling-3.2-flash-EXL3-4bpw

## Resumen

Ling-3.2-flash-EXL3-4bpw es una cuantización EXL3 de 4 bits por peso (4.00 bpw, variante `mul1`) del modelo multimodal inclusionAI/Ling-3.2-flash, publicada por el usuario BobClawblaw. El modelo base es un transformer híbrido de tipo MoE con arquitectura `bailing_moe_v3_vl`, orientado a tareas de image-text-to-text, con 156.395.958.832 parámetros totales según los safetensors del repositorio. La cuantización preserva en BF16 las capas densas, los backbones KDA y MLA, los expertos compartidos, los embeddings, el `lm_head`, el backbone MTP de la capa 72 y la torre de visión Qwen3-VL, y aplica EXL3 4.00 bpw únicamente a los expertos enrutados de las 68 capas MoE (L04-L71) más la capa 72 de MTP.

El interés de esta ficha reside en que el checkpoint está empaquetado específicamente para inferencia nativa en Apple Silicon mediante Metal 4 NAX a través del motor TensorFold, con un tamaño de 291,4 GiB repartidos en 144 shards de safetensors. Esto lo hace viable en equipos con 512 GB de memoria unificada (por ejemplo, un Apple M5 Ultra), dejando aproximadamente un 35% de RAM libre con una caché de prefijo de 32 GiB. No es, por tanto, un checkpoint para GPUs convencionales de consumo, sino una pieza de infraestructura para despliegues locales de gran memoria en plataforma Apple.

La relevancia actual del modelo está en su combinación de contexto nativo de 262.144 tokens (ampliable a 1M con YaRN x4), soporte de visión BF16, Multi-Token Prediction nativo en la capa 72 y decodificación especulativa opcional con un drafter externo (DFlash2), que según la model card eleva el throughput de 34,3 a 76,4 tok/s de media en el hardware de referencia. La licencia es MIT, lo que facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoE con atención KDA + MLA (7:1), vision tower Qwen3-VL de 27 capas, MTP nativo en capa 72 (`bailing_moe_v3_vl`) |
| Parametros totales | 156.395.958.832 |
| Parametros activos | No disponible (MoE con 512 expertos enrutados por capa, top-8) |
| Longitud de contexto | 262.144 tokens nativo (RoPE plano); 1M opt-in con YaRN x4 |
| Tipos de cuantizacion | EXL3 4.00 bpw (`mul1`) en expertos enrutados; BF16 en capas densas, backbones, expertos compartidos, embeddings, `lm_head`, backbone MTP y torre de visión |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (144 shards, 291,4 GiB), librería `tensorfold` con código custom |

## Arquitectura y entrenamiento

El modelo base Ling-3.2-flash emplea una arquitectura híbrida de 72 capas que combina atención KDA (Kimi Delta Attention) y MLA (Multi-head Latent Attention) en proporción 7:1, junto con un MoE de 512 expertos enrutados por capa con activación top-8. Incorpora además Multi-Token Prediction nativo en la capa 72 y una torre de visión Qwen3-VL de 27 capas con 333 tensores. Esta cuantización concreta no modifica la arquitectura: mantiene los backbones en BF16 y solo comprime los expertos enrutados a EXL3 4.00 bpw, con calibración Hessiana por capas en streaming sobre 65.536 tokens multi-dominio.

La innovación técnica de este checkpoint es fundamentalmente de despliegue. El motor TensorFold implementa decodificación Metal 4 NAX con `q4_g64` (BN=16, K=32), kernel fusionado `q4g64_gu_swiglu`, split KDA de 2 etapas y 8 vías, prefill `p64_8sg` con R=4096, FlashMLA v2 con aliasing y un kernel SwiGLU BF16 NAX de 64x128 con 8 grupos. La decodificación especulativa se externaliza a un drafter DFlash2 separado (`BobClawblaw/Ling-3.2-flash-DFlash2`), que acelera la generación sin alterar los pesos cuantizados. No se dispone de información sobre el dataset de entrenamiento original ni sobre el proceso de RLHF/DPO del modelo base en la información proporcionada.

## Capacidades

- Generación de texto conversacional multi-turno con contexto nativo de hasta 262K tokens.
- Razonamiento de varios pasos, incluyendo modo "thinking" (la model card reporta 10/10 en pruebas de lógica con y sin thinking).
- Generación de código y ensamblador (la model card reporta 4/4 en pruebas `asm` a 70,0 tok/s).
- Capacidades matemáticas y de lógica simbólica (pruebas `chain` 4/4).
- Visión multimodal: entrada de imágenes PNG, JPEG y WebP, además de PDF en línea mediante flags `--vision` y `--vision-pdf`.
- Tool calling / function calling (5/5 en pruebas de herramientas según la model card).
- Comportamiento agéntico con Hermes (prueba `agentic-hermes` superada en 48,2 s, sin lecturas repetidas).
- Salida estructurada (18/18 en pruebas de structured output).
- Multi-Token Prediction nativo en la capa 72, con decodificación especulativa opcional mediante drafter externo.
- Soporte multilingüe: no disponible en la información proporcionada.

## Casos de uso

- Asistente conversacional local de contexto largo: con 262K tokens nativos, el modelo puede mantener conversaciones con documentos extensos o historiales largos sin truncamiento, adecuado para despliegues en estaciones de trabajo Apple Silicon de gran memoria.
- Análisis de documentos con imágenes y PDF: la torre de visión BF16 y el flag `--vision-pdf` permiten procesar documentos escaneados, capturas y PDFs en línea dentro del mismo flujo conversacional.
- Generación de código en pipelines locales: el modelo reporta 85,9 tok/s en pruebas de código y soporta tool calling, lo que permite integrarlo en asistentes de programación o revisión automatizada ejecutados en local.
- Agentes autónomos con Hermes: la prueba `agentic-hermes` superada en 48,2 s con caché cálida del 83,2% indica que el modelo es apto para flujos de agente con múltiples turnos y lecturas de herramientas.
- Extracción de datos estructurados: con 18/18 en pruebas de structured output, puede emplearse para convertir texto libre o imágenes en JSON validado en pipelines de ingestión.
- Razonamiento matemático y lógico asistido: útil en entornos educativos o de análisis donde se requiere cadena de razonamiento explícita (modo thinking) y verificación de resultados.
- Prototipado de investigación multimodal: al ser una cuantización de un modelo MIT con visión y contexto largo, sirve para experimentar con arquitecturas híbridas KDA/MLA en hardware Apple sin necesidad de GPUs dedicadas.

## Benchmarks y rendimiento

Los datos disponibles son métricas de rendimiento del motor TensorFold en un Apple M5 Ultra de 512 GB, no benchmarks académicos estándar (MMLU, HumanEval, GSM8K). Se presentan tal cual los reporta la model card.

| Metrica | Valor |
|---|---|
| Decodificacion con DFlash2 (media) | 76,4 tok/s |
| Decodificacion plana sin drafter | 34,3 tok/s |
| Aceleracion media / pico | 2,23x / 2,55x |
| Decodificacion en codigo | 85,9 tok/s |
| Decodificacion en structured output | 87,5 tok/s |
| Decodificacion en listas | 73,7 tok/s |
| MTP nativo standalone | 57,8-62,3 tok/s |
| Prefill frio 4K / 8K / 16K / 32K | 1.147,0 / 1.265,7 / 1.208,5 / 1.042,0 tok/s |
| TTFT frio 40 tokens (sin cache) | 166 ms |
| TTFT frio 23 tokens (cache 12/23) | 60 ms |
| Reanudacion con cache calida 5,6K | 0,354 s |
| Turno 1 frio Hermes (13,2K tokens) | 11,50 s |
| Prueba `agentic-hermes` | PASS en 48,2 s, 0 lecturas repetidas, 83,2% cache calida |
| Vision (6/6) | 51,1 tok/s |
| Logica sin thinking (10/10) | 45,6 tok/s |
| Logica con thinking (10/10) | 47,1 tok/s |
| Ensamblador (4/4) | 70,0 tok/s |

No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el checkpoint ocupa 291,4 GiB en disco; en el hardware de referencia (Apple M5 Ultra, 512 GB) deja un 35% de RAM libre con una caché de prefijo de 32 GiB.
- GPU recomendadas: Apple Silicon con memoria unificada de 512 GB (M5 Ultra según la model card). No hay datos de despliegue en A100, H100 ni RTX 4090.
- GPU de consumo: no cabe en GPUs de consumo convencionales (RTX 4090 con 24 GB, etc.) por el tamaño del checkpoint y la dependencia del motor TensorFold.
- Opciones de despliegue: motor TensorFold con backend Metal 4 NAX (build `edc7ba76`), decodificación especulativa opcional con DFlash2. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ver tabla de benchmarks; TTFT frío de 166 ms para 40 tokens y prefill de 1.042-1.265 tok/s en el rango 4K-32K.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Plataforma |
|---|---|---|---|---|---|
| Ling-3.2-flash-EXL3-4bpw (esta ficha) | 156,4B totales | 262K nativo / 1M YaRN | EXL3 4.00 bpw + BF16 | MIT | Apple Silicon (TensorFold/Metal) |
| inclusionAI/Ling-3.2-flash (base) | 156,4B totales | 262K nativo / 1M YaRN | BF16 original | MIT | Multiples (no detallado) |
| BobClawblaw/Ling-3.2-flash-EXL3-5bpw-h8 | No disponible | No disponible | EXL3 5 bpw | MIT | Apple Silicon (TensorFold/Metal) |
| BobClawblaw/Ling-3.2-flash-DFlash2 (drafter) | No disponible | No disponible | No disponible | No disponible | Apple Silicon (TensorFold/Metal) |

No se dispone de datos de benchmarks comparativos con modelos de otros autores en la información proporcionada.

## Limitaciones y advertencias

- El checkpoint está empaquetado exclusivamente para Apple Silicon con el motor TensorFold; no es directamente utilizable en GPUs NVIDIA, AMD ni en frameworks estándar como transformers, vLLM o llama.cpp sin conversión adicional.
- Requiere hardware de gama muy alta (512 GB de memoria unificada en el caso de referencia); no es viable en equipos de consumo.
- La cuantización EXL3 4.00 bpw introduce pérdida de precisión en los expertos enrutados (SNR de reconstrucción entre 19,53 y 22,39 dB según capa y proyección), lo que puede degradar tareas sensibles a la fidelidad numérica.
- La model card menciona un checkpoint alternativo de 5 bpw (`h8`) para mayor SNR en capas tardías, lo que sugiere que 4 bpw es un compromiso deliberado entre tamaño y calidad.
- Los idiomas soportados no están documentados; no se puede garantizar un rendimiento multilingüe uniforme.
- No hay información sobre sesgos, alucinación ni evaluación de seguridad del modelo base en la información proporcionada.
- La licencia MIT del modelo base se mantiene, pero conviene verificar las condiciones del motor TensorFold y del drafter DFlash2 antes de un despliegue comercial.
- Las métricas de rendimiento provienen de la model card del autor y no han sido verificadas de forma independiente.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/BobClawblaw/Ling-3.2-flash-EXL3-4bpw
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.2-flash
- Repositorio TensorFold (rama ling-3.2-flash-metal-exl3): https://github.com/BobClawblaw/TensorFold/tree/feat/ling-3.2-flash-metal-exl3
- Build del motor TensorFold: https://github.com/BobClawblaw/TensorFold/commit/edc7ba7629e3d1ba9956891f2364d22afb246a7a
- Drafter DFlash2: https://huggingface.co/BobClawblaw/Ling-3.2-flash-DFlash2
- Checkpoint alternativo 5 bpw: https://huggingface.co/BobClawblaw/Ling-3.2-flash-EXL3-5bpw-h8
- Receta turnkey para Mac: https://github.com/BobClawblaw/ling-32-flash-exl3-m5-ultra
- Dashboard de telemetria: https://recipes.c21r.com/target/ling-32-flash-exl3-m5/
- Ultima ejecucion verificada: https://recipes.c21r.com/target/ling-32-flash-exl3-m5/20261211-203637-quick/
- Trazas de logica (10 preguntas): https://recipes.c21r.com/logic/ling-32-flash-exl3-m5/
- Ejecucion MTP standalone: https://recipes.c21r.com/target/ling-32-flash-exl3-m5/20261211-030032-quick/
