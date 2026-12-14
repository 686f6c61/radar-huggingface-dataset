# AlperKTS/KTS-Bilge-9B-Reasoning-FP8

## Resumen

KTS-Bilge-9B-Reasoning-FP8 es una cuantización en FP8 del modelo experimental de razonamiento bilingüe (turco e inglés) KTS-Bilge-9B-Reasoning, desarrollado por el usuario independiente AlperKTS sobre el modelo base BILGEM-AI/Bilge-9B-base, ligado a la infraestructura pública turca Bilge (TÜBİTAK BİLGEM). El modelo original se ha afinado con SFT y DPO sobre una mezcla de datasets en turco (instrucciones, CoT, chat, STEM, preguntas de exámenes universitarios, DPO de seguimiento de restricciones) para dotarlo de capacidad de razonamiento multi-paso con modos de pensamiento configurables.

Esta variante FP8 emplea `float8_e4m3fn` con `compressed-tensors` en esquema W8A8 dinámico y `lm_head` en BF16, y está pensada para servir el modelo con vLLM y SGLang en GPUs Ada Lovelace, Hopper y Blackwell (RTX 40/50, L40S, H100/H200), reduciendo el peso del repositorio a unos 10,2 GB frente a los ~18 GB de la versión BF16. El modelo tiene 9.031.693.312 parámetros y una arquitectura tipo Qwen3 según los tags del Hub.

Es relevante ahora porque cubre un nicho poco atendido: razonamiento de calidad en turco con soporte de inglés, modos de esfuerzo de razonamiento (`high`, `medium`, `low`, `off`), etiquetas think y despliegue eficiente en FP8. Se distribuye bajo una licencia comunitaria propia (`bilge-community-1.0`) y se declara explícitamente como una versión comunitaria no oficial, sin certificación de TÜBİTAK.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3 (tag `qwen3`), densa, con modo de razonamiento |
| Parametros totales | 9.031.693.312 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion (los ejemplos de despliegue usan `--max-model-len 8192`) |
| Tipos de cuantizacion | FP8 (`float8_e4m3fn`, `compressed-tensors` W8A8 dinamico, `lm_head` en BF16); existen variantes BF16, GGUF, MLX 4-bit, MLX 8-bit y NVFP4 del mismo modelo |
| Idiomas soportados | Turco (tr) e ingles (en) |
| Licencia | `bilge-community-1.0` (licencia `other` en el Hub) |
| Formato de pesos | safetensors (repo de 10,2 GB) |

## Arquitectura y entrenamiento

La model card identifica el modelo como de la familia Qwen3 y denso, con 9.031 millones de parámetros. El modelo base es BILGEM-AI/Bilge-9B-base, sobre el que se ha realizado un ajuste fino supervisado (SFT) y una fase de preferencias (DPO). Los datasets declarados en el Hub son, entre otros: MarulAI/Marul-SFT-TR, cisimcik/turkish-chat-max-25k, serhatkagans/turkish-chat-sft-v3, AlicanKiraz0/Turkce-Atlas-Instruct, AlicanKiraz0/Turkish-SFT-Dataset-v1.0, AlicanKiraz0/Turkish-CoT-Instruct-Dataset, erythropygia/ThinkingData-200K-Turkish, yeniguno/turkish-university-entrance-exam-questions, husnu/tquad2, cbarkinozer/LFM3-1.7B-Turkish-DPO-Constraint-Following-Dataset, malhajar/distilabel-intel-orca-dpo-pairs-tr, veripazari/Turkish-STEM-DPO-Dataset y malhajar/orca_dpo_pairs-tr. No se especifica el número exacto de tokens de entrenamiento ni la composición porcentual del dataset.

La innovación principal es el control del esfuerzo de razonamiento mediante el parámetro `reasoning_effort` con cuatro modos: `high` (precisión general y lógica multi-paso), `medium` (matemáticas, código y análisis de párrafos), `low` (razonamiento rápido, poesía y textos literarios) y `off` (chat rápido y traducción sin latencia de pensamiento). La model card recomienda hiperparámetros de muestreo distintos por modo (por ejemplo, `temp` 0,60 y presupuesto de pensamiento de 1536 tokens en `high`; `temp` 0,45 y 768 tokens en `low`). El modelo expone las etiquetas think a través del parser de razonamiento `qwen3` en vLLM y SGLang. La cuantización FP8 usa `compressed-tensors` con activaciones y pesos en 8 bits de forma dinámica, dejando `lm_head` en BF16.

## Capacidades

- Generación de texto y razonamiento multi-paso con presupuesto de pensamiento configurable (`high`, `medium`, `low`, `off`).
- Matemáticas y lógica: resolución de problemas tipo regla de tres, verificación de condiciones y CoT.
- Código: el modo `medium` está orientado explícitamente a matemáticas, código y análisis de párrafos.
- Texto literario y creativo: el modo `low` está pensado para poesía y prosa.
- Traducción y chat rápido con el modo `off` (sin latencia de razonamiento).
- Capacidades multilingües limitadas a turco e inglés; el foco principal es el turco.
- Soporte de etiquetas think y extracción separada de `reasoning_content` y `content` vía API compatible con OpenAI.
- No se documenta soporte de tool calling, function calling, agentes autónomos, visión ni audio en la información disponible.

## Casos de uso

- Tutoría académica en turco: el modelo puede resolver preguntas de exámenes de acceso a la universidad (dataset `yeniguno/turkish-university-entrance-exam-questions`) usando el modo `high` para razonamiento multi-paso y verificando condiciones una a una, tal como indica su system prompt por defecto.
- Resolución de problemas de matemáticas y STEM: con `reasoning_effort="medium"` y presupuesto de pensamiento de 1024 tokens, es adecuado para problemas de física, química o matemáticas de nivel secundario y universitario.
- Generación y revisión de código en turco: el modo `medium` está orientado a código; puede integrarse en asistentes de IDE o pipelines de revisión que requieran explicaciones en turco.
- Atención al cliente en turco: el modo `off` permite conversaciones multi-turno sin latencia de razonamiento, con el system prompt por defecto que fija tono y formato.
- Redacción literaria y poesía en turco: el modo `low` con `temp` 0,45 produce textos creativos con menor coste computacional.
- Traducción turco-inglés: el modo `off` está pensado para traducción rápida, con vocabulario técnico cubierto por los datasets de instrucciones bilingües.
- Despliegue en producción con vLLM/SGLang: al estar cuantizado en FP8, permite servir el modelo en una sola GPU L40S o RTX 4090/5090 con throughput alto, integrándose vía API compatible con OpenAI.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo pesa 10,2 GB en FP8; con overhead de KV cache y activaciones, se recomienda al menos 12-16 GB de VRAM para contexto moderado (8K) y 24 GB para contextos mayores.
- GPUs recomendadas por el autor: RTX 40 y 50 series, L40S, H100 y H200 (soporte nativo de FP8).
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB), RTX 5090 y GPUs Ada/Blackwell con al menos 12-16 GB; en GPUs Ampere (RTX 30xx, A100) el FP8 no tiene aceleración nativa y el rendimiento será inferior.
- Opciones de despliegue: vLLM (`vllm serve ... --reasoning-parser qwen3 --max-model-len 8192`), SGLang (`python -m sglang.launch_server --reasoning-parser qwen3 --context-length 8192`), y variantes GGUF/MLX del mismo modelo para llama.cpp, Ollama y Apple Silicon.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| KTS-Bilge-9B-Reasoning-FP8 | 9,03 B | no disponible (ejemplos a 8K) | tr, en | bilge-community-1.0 | safetensors FP8 |
| KTS-Bilge-9B-Reasoning (BF16) | 9,03 B | no disponible | tr, en | bilge-community-1.0 | safetensors BF16 |
| Qwen3-8B (referencia de familia) | ~8 B | no disponible en esta ficha | multilingue | Apache 2.0 (segun el modelo original) | safetensors, GGUF |
| BILGEM-AI/Bilge-9B-base | ~9 B | no disponible | tr, en | no disponible en esta ficha | safetensors |

No se dispone de datos de benchmarks que permitan comparar rendimiento entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Modelo declarado explícitamente como experimental por el autor; no debe usarse para decisiones críticas (médicas, legales o financieras).
- Versión comunitaria no oficial: no es una publicación de TÜBİTAK ni de TÜBİTAK BİLGEM y no cuenta con aprobación ni certificación oficial.
- Licencia `bilge-community-1.0`: es una licencia propia, no estándar; es imprescindible revisar LICENSE, NOTICE y TRADEMARK.md antes de cualquier uso comercial, ya que puede contener restricciones adicionales.
- Riesgo de alucinación inherente a los modelos de razonamiento, especialmente en matemáticas y datos factuales; conviene validar las salidas con verificadores externos.
- Cobertura lingüística limitada a turco e inglés; el rendimiento en castellano u otros idiomas no está garantizado.
- La longitud de contexto no se especifica en la model card; los ejemplos de despliegue usan 8192 tokens, por lo que contextos mayores requieren verificación empírica.
- El FP8 solo ofrece aceleración nativa en GPUs Ada, Hopper y Blackwell; en Ampere o anteriores el rendimiento puede degradarse.
- No se documenta soporte de tool calling ni de agentes, lo que limita su uso en pipelines agénticos.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, lo que indica escasa validación por parte de la comunidad.

## Enlaces

- Hugging Face (FP8): https://huggingface.co/AlperKTS/KTS-Bilge-9B-Reasoning-FP8
- Modelo BF16: https://huggingface.co/AlperKTS/KTS-Bilge-9B-Reasoning
- GGUF: https://huggingface.co/AlperKTS/KTS-Bilge-9B-Reasoning-GGUF
- MLX 4-bit: https://huggingface.co/AlperKTS/KTS-Bilge-9B-Reasoning-MLX-4bit
- MLX 8-bit: https://huggingface.co/AlperKTS/KTS-Bilge-9B-Reasoning-MLX-8bit
- NVFP4: https://huggingface.co/AlperKTS/KTS-Bilge-9B-Reasoning-NVFP4
- Sohbet: https://huggingface.co/AlperKTS/KTS-Bilge-9B-Sohbet
- Sohbet GGUF: https://huggingface.co/AlperKTS/KTS-Bilge-9B-Sohbet-GGUF
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Licencia Bilge: https://bilge.gov.tr/license
