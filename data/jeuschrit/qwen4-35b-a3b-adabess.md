# JeusChrit/Qwen4-35B-A3B-Adabess

## Resumen

Qwen4-35B-A3B-Adabess es un empaquetado cuantizado en formato `.basalt` del modelo MoE Qwen/Qwen4-35B-A3B, publicado por el usuario JeusChrit bajo el framework Adabess (rama `adabess` del repositorio Basalt-Ada). El pack sustituye los 10.240 expertos enrutados del modelo original por pesos cuantizados a 4,50 bits por parámetro (bpp) mediante rotación Hadamard y cuantización Lloyd-Max gaussiana simétrica de 16 niveles con B=16, calibrados con GPTQ sobre 262.000 tokens de seis dominios. El resultado ocupa 30,3 GiB en disco, con un tamaño de repositorio de 34,4 GB.

El objetivo declarado es ofrecer una alternativa al pack oficial NVFP4 (type 40) con el mismo tamaño de fichero y huella de VRAM, pero con menor error de cuantización en los expertos (-15,4% de KLD) y mayor velocidad de decodificación real en una RTX 4090. El modelo está pensado para ejecutarse en GPUs Ada Lovelace (sm_89), Ampere (sm_86) y Blackwell (sm_120) mediante el runtime Adabess. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (modelo base Qwen4-35B-A3B); pack cuantizado en formato `.basalt` con rotación Hadamard y Lloyd-Max de 16 niveles |
| Parámetros totales | 35B (según denominación del modelo base) |
| Parámetros activos | 3B (según denominación A3B del modelo base) |
| Longitud de contexto | No disponible en la información proporcionada (el benchmark reporta prefill con chunks de 16K tokens, `pp16384`) |
| Tipos de cuantización | 4,50 bpp (type 48, `LM31_ROT`), 16 niveles simétricos gaussianos Lloyd-Max `+/-{1, 4, 7, 10, 14, 18, 23, 31}`, calibración GPTQ; KV cache INT8; prefill W4A8 (INT8) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.basalt` (pack propietario del runtime Adabess/Basalt) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de Qwen con 35B parámetros totales y 3B activos. El pack Adabess reemplaza los 10.240 expertos enrutados (16,875 GiB) por pesos cuantizados a 4,50 bpp exactos, manteniendo el tronco denso y el módulo Engram en `IQ4_NL`. La cuantización aplica una rotación Hadamard previa a la cuantización Lloyd-Max gaussiana simétrica de 16 niveles con bloque B=16, y se calibra mediante GPTQ sobre 262.000 tokens de seis dominios con Hessianas exactas de 512x512 por experto para las matrices `down_proj`.

El pack requiere el runtime Adabess (rama `adabess` de Basalt-Ada), que autodetecta el tipo 48 sin variables de entorno. Incluye soporte de decodificación especulativa DFlash 2 y prefill W4A8 (INT8) a cualquier longitud de prompt. No se dispone de información sobre el entrenamiento original del modelo base (número de tokens, composición del dataset, RLHF/DPO) en la información proporcionada.

## Capacidades

- Generación de texto y razonamiento conversacional (evaluado en 410 conversaciones del benchmark `basalt-quality-v2`).
- Capacidad MoE con 3B parámetros activos, lo que reduce el coste computacional por token frente a un modelo denso de 35B.
- Decodificación especulativa DFlash 2 con tasas de aceptación del 67,5% en conversación y 63,0% en prosa.
- Prefill W4A8 (INT8) para prompts largos (chunks de 16K tokens).
- Soporte de KV cache cuantizada a INT8.
- No se dispone de información sobre tool calling, function calling, capacidades de agente, multilingüismo, visión, audio ni modo thinking en la información proporcionada.

## Casos de uso

- Inferencia local en RTX 4090: el pack ocupa 30,3 GiB y está diseñado para ejecutarse en una RTX 4090 headless con KV INT8 y `--ple-io ram`, ofreciendo 425 tok/s en conversación y 348 tok/s en prosa según el autor.
- Sustitución del pack NVFP4 en despliegues existentes: al tener el mismo tamaño (30,3 GiB) y footprint de VRAM, se puede intercambiar directamente en pipelines que ya usan el pack oficial NVFP4 (type 40) sobre Adabess, con menor KLD (-15,4% en expertos).
- Servicio de chat conversacional de alto rendimiento: el modelo base MoE con 3B activos y la decodificación especulativa DFlash 2 permiten atender conversaciones multi-turno con throughput superior a 400 tok/s en una sola GPU consumer.
- Procesamiento de prompts largos: el prefill W4A8 (INT8) con chunks de 16K tokens (24,8K tokens procesados en `pp16384`) lo hace adecuado para tareas de resumen o análisis de documentos extensos.
- Evaluación de técnicas de cuantización: el pack sirve como referencia reproducible (seed 42, benchmark `basalt-quality-v2`) para comparar esquemas de cuantización de expertos MoE (Lloyd-Max rotado frente a NVFP4).
- Despliegue en GPUs Ampere o Blackwell: el runtime Adabess soporta sm_86 y sm_120 además de sm_89, permitiendo usar el pack en RTX 30-series y RTX 50-series.

## Benchmarks y rendimiento

Evaluado con `basalt-bench --quality` contra `jesdga/basalt-quality-v2` (410 conversaciones, 201.448 filas de asistente) en una RTX 4090 headless (`--seed 42 --kv int8 --ple-io ram --vram-reserve-mib 0`, DFlash 2 activado):

| Pack (30,3 GiB, mismo Engram IQ4_NL) | KLD BF16 410 conv | Same Top-1 | PPL (base 1,1753) | p99.9 KLD | pp16384 | tg conv / struct / prose |
|---|---:|---:|---:|---:|---:|---:|
| Official Qwen4-35B-A3B-NVFP4.basalt (type 40) | 0,071760 +/- 0,0038 | 93,62% | 1,2302 | 3,5337 | 24.749 | 408 / 892 / 328 |
| Qwen4-35B-A3B-LM31-B16.basalt (type 48) | 0,066726 +/- 0,0036 | 93,86% | 1,2239 | 3,1979 | 24.782 | 425 / 897 / 348 |

El autor reporta -15,4% de KLD de cuantización de expertos frente al NVFP4 oficial (0,0328 -> 0,0277 por encima del suelo no-experto de ~0,0390) y mayor aceptación de DFlash 2 (67,5% conv / 63,0% prosa frente a 64,6% / 60,9%).

## Requisitos de hardware

- VRAM estimada: el pack ocupa 30,3 GiB en disco; con KV INT8 y `--ple-io ram` está diseñado para caber en una RTX 4090 (24 GB) según el autor, aunque no se detalla el desglose exacto de VRAM.
- GPU recomendadas: RTX 4090 (sm_89) es la plataforma de referencia del benchmark; compatible con RTX 30-series (sm_86) y RTX 50-series (sm_120).
- GPU consumer: sí, diseñado explícitamente para RTX 4090 (tag `rtx-4090`).
- Opciones de despliegue: runtime Adabess (rama `adabess` de Basalt-Ada), comando `basalt serve --model Qwen4-35B-A3B-LM31-B16.basalt --kv int8 --ple-io ram --vram-reserve-mib 0`. No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 425 tok/s en conversación, 897 tok/s en estructura y 348 tok/s en prosa (tg) en RTX 4090; prefill de 24.782 tokens en `pp16384`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | KLD (410 conv) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Adabess (type 48) | 35B totales / 3B activos | No disponible | 0,066726 | Apache 2.0 | Hugging Face (JeusChrit) |
| Qwen4-35B-A3B-NVFP4.basalt (type 40) | 35B totales / 3B activos | No disponible | 0,071760 | Apache 2.0 (base) | Pack oficial en Adabess |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | No disponible | No disponible | Apache 2.0 | Hugging Face (Qwen) |

## Limitaciones y advertencias

- Dependencia obligatoria del runtime Adabess (rama `adabess` de Basalt-Ada); no es un formato estándar (safetensors/GGUF) y no se indica compatibilidad con otros motores de inferencia.
- El pack está calibrado para el modelo base Qwen4-35B-A3B; cualquier uso con otros pesos o versiones del base invalida la calibración GPTQ.
- Los benchmarks provienen del propio autor y de un único entorno (RTX 4090, seed 42); no hay validación independiente.
- No se dispone de información sobre sesgos, riesgo de alucinación, idiomas soportados ni restricciones adicionales de uso comercial más allá de la licencia Apache 2.0.
- El repositorio tiene 0 descargas y 2 likes en el momento de la consulta; es un pack recién publicado (creado el 21 de diciembre de 2026) sin histórico de uso en producción.
- La cuantización a 4,50 bpp introduce pérdida de calidad medible (KLD 0,0667 frente a BF16); no es equivalente al modelo en precisión completa.

## Enlaces

- Hugging Face: https://huggingface.co/JeusChrit/Qwen4-35B-A3B-Adabess
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Runtime Adabess (Basalt-Ada, rama `adabess`): https://github.com/JeusChrit/Basalt-Ada
- Benchmark de calidad referenciado: `jesdga/basalt-quality-v2` (referenciado en la model card; no se proporciona URL directa)
