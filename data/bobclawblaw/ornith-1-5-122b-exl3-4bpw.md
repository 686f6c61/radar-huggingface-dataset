# BobClawblaw/Ornith-1.5-122B-EXL3-4bpw

## Resumen

Ornith-1.5-122B-EXL3-4bpw es una cuantización mixta de precisión del modelo ornith-ai/Ornith-1.5-122B, un transformer de tipo Qwen3.5-MoE con 122B de parámetros totales (10B activos) y capacidad de visión, publicado por el usuario BobClawblaw. El checkpoint combina expertos MoE cuantizados en EXL3 a 4.00 bits por peso con un backbone de texto en 8 bits MLX affine (group size 64) y una torre de visión conservada en BF16/F32 sin tocar. Está diseñado específicamente para servir en Apple Silicon con Metal 4 mediante el motor TensorFold, lo que lo convierte en una pieza orientada a inferencia local de gran escala en hardware de consumo profesional (M-series Ultra).

La relevancia de esta ficha radica en que demuestra una ruta viable para ejecutar un modelo de 122B con visión y contexto extendido a 1M tokens (mediante YaRN x4) en una sola máquina Apple M5 Ultra de 256 GB, con velocidades de decodificación de 115-224 tok/s y prefill de hasta 3.600 tok/s en prompts cortos. El checkpoint reporta una divergencia KL media frente a los pesos BF16 de 0.02829 y un delta de perplejidad de -2.66%, lo que indica una degradación muy contenida para una cuantización de 4 bits en los expertos.

El repositorio ocupa 66,5 GB y los pesos safetensors declaran 31.899.299.568 parámetros (aproximadamente 31,9B), una cifra que no coincide con los 122B del nombre ni con la arquitectura MoE descrita; esta discrepancia debe tenerse en cuenta al planificar el despliegue. La licencia es MIT y el pipeline declarado es image-text-to-text, con soporte de decodificación especulativa mediante el drafter DFlash2 de 4 bits.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen3.5-MoE (transformer MoE con atención, Gated DeltaNet y torre de visión Qwen-VL de 27 capas) |
| Parámetros totales | 122B según nombre y model card; 31.899.299.568 según safetensors (dato discrepante) |
| Parámetros activos | 10B (A10B, top-8 de 256 expertos enrutados por capa, 48 capas) |
| Longitud de contexto | 1.048.576 tokens con YaRN x4 (contexto nativo no especificado) |
| Tipos de cuantización | EXL3 4.00 bpw (expertos MoE), 8-bit MLX affine g64 (backbone), BF16/F32 (visión) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (EXL3 + MLX affine + BF16) |

## Arquitectura y entrenamiento

El modelo base es un Qwen3.5-MoE con 48 capas y 256 expertos enrutados por capa, activando los 8 principales (top-8) en cada token, lo que da lugar a 122B parámetros totales y aproximadamente 10B activos. La arquitectura combina capas de atención con capas Gated DeltaNet (un mecanismo de estado lineal recurrente) y una torre de visión Qwen-VL de 27 capas con merger, lo que habilita entradas image-text-to-text. El checkpoint cuantizado conserva la torre de visión en BF16/F32 sin modificar y aplica EXL3 a los expertos y 8-bit MLX affine a 373 lineales del backbone (atención, Gated DeltaNet, expertos compartidos, embeddings y lm_head).

El proceso de cuantización incluye una LoRA BF16 "KL-safe" (v2-a05) fusionada antes de la cuantización a 8 bits del backbone, con el objetivo de minimizar la divergencia respecto a los pesos originales. Los datos de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF/DPO) no están disponibles en la información proporcionada. La innovación técnica destacable es la combinación de EXL3 para los expertos con un backbone en 8 bits y visión intacta, más el soporte de decodificación especulativa mediante el drafter DFlash2 de 4 bits, que alcanza paridad exacta en greedy y aceleraciones de hasta 3,22x en salidas estructuradas.

## Capacidades

- Generación de texto conversacional multi-turno con contexto de hasta 1M tokens mediante YaRN x4.
- Razonamiento en modo thinking (etiquetas think) con hasta 50.176 tokens de generación; el harness reporta 10/10 en pruebas de lógica con thinking activado.
- Razonamiento sin thinking (modo directo) con 8/10 en las mismas pruebas.
- Comprensión de imágenes: descripción de color y forma, conteo de objetos, disposición espacial, comparación multi-imagen y lectura de gráficos de barras.
- Salida estructurada: cumplimiento de esquemas JSON con validación por regex (18/18 en el harness, HTTP 400 ante regex inválida).
- Tool calling / function calling: 4/5 en las pruebas del harness (fallo en `named/thinking` por límite de longitud).
- Decodificación especulativa con DFlash2 4-bit, con paridad exacta en greedy y aceleración de 1,86x a 3,22x según carga.
- Capacidades multilingües: no disponible.
- Soporte de prompt cache (12 GiB configurados en el harness) y TTFT de 0,066 s con caché.

## Casos de uso

- Asistente de razonamiento largo en local: con 1M de contexto y modo thinking, el modelo puede analizar documentos extensos, contratos o codebases completos en una sola pasada, manteniendo coherencia gracias a la ventana extendida por YaRN y al prompt cache.
- Análisis de documentos con imágenes: la torre de visión BF16 permite procesar capturas, gráficos y diagramas junto con texto, útil para auditoría de informes financieros o revisión de documentación técnica escaneada.
- Generación de código en producción: el harness reporta 224,6 tok/s en cargas de código con decodificación especulativa, lo que lo hace adecuado para autocompletado y generación en IDE sobre Apple Silicon.
- Extracción de datos estructurados: la validación estricta de esquemas JSON (18/18) y el rechazo de regex inválidas lo hacen apto para pipelines ETL que necesitan salidas parseables sin post-procesado frágil.
- Agentes con tool calling: aunque el harness muestra 4/5, el soporte de function calling y el contexto largo permiten construir agentes multi-paso que consulten APIs y mantengan estado conversacional extenso.
- Búsqueda y recuperación sobre corpus masivos: la prueba NIAH con recall exacto más allá de 262K tokens y prefill de 750 tok/s a 430K tokens habilita RAG sobre bases documentales muy grandes sin fragmentación agresiva.
- Despliegue en estación de trabajo Apple: con 66,5 GB de checkpoint y una M5 Ultra de 256 GB, es viable servir el modelo localmente para equipos de investigación sin depender de GPU en cloud.

## Benchmarks y rendimiento

Resultados verificados con `recipe-harness` en 1x Apple M5 Ultra 256 GB, YaRN x4, contexto 1.048.576, drafter 4 bits:

| Prueba | Resultado | Velocidad |
|---|---|---|
| Lógica (thinking on, max_tokens 50.176) | 10/10 (100%) | 202,0 tok/s medio (pico 296,9) |
| Lógica (thinking off, max_tokens 4.096) | 8/10 (80%) | 207,0 tok/s medio |
| Visión (torre BF16) | 5/6 (83,3%) | 96,1 tok/s |
| Salida estructurada | PASS 18/18 | - |
| Tool calling | 4/5 | - |
| Sampling y prompt cache | 9/9 paridad | TTFT 0,066 s |
| Decodificación especulativa | PASS 4/4 paridad greedy | 160,4 vs 63,7 tok/s (2,52x) |

| Carga (decode) | Velocidad con drafter | TTFT |
|---|---:|---:|
| Prosa | 115,9 tok/s | 0,05-0,08 s |
| Código | 224,6 tok/s | 0,05-0,08 s |
| Estructurado | 145,2 tok/s | 0,05-0,08 s |
| Listas | 127,1 tok/s | 0,05-0,08 s |

| Prefill (cold, YaRN x4) | Thinking off | Thinking on | Mejora vs MLX-4bit |
|---:|---:|---:|---:|
| 2,2K | 3.422,2 tok/s (0,65 s) | 3.032,6 tok/s | +15,5% |
| 8,8K | 3.611,1 tok/s (2,43 s) | 3.550,2 tok/s | +23,3% |
| 35,0K | 3.083,8 tok/s (11,35 s) | 3.040,3 tok/s | +39,9% |
| 139,9K | 1.733,3 tok/s (80,71 s) | 1.753,4 tok/s | +22,7% |
| 430,9K (NIAH) | 750,4 tok/s (574,3 s) | - | recall exacto >262K |

Fidelidad frente a BF16: AvgKL 0,02829; dPPL -2,66%. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/espacio estimado: 66,5 GB de checkpoint (61,96 GiB); en Apple Silicon se usa memoria unificada, por lo que se recomienda al menos 96-128 GB para dejar margen a KV cache y prompt cache (12 GiB configurados en el harness).
- GPU recomendadas: Apple M5 Ultra de 256 GB (configuración verificada); en el ecosistema NVIDIA no hay receta publicada para este checkpoint EXL3/MLX.
- Cabe en consumer GPU: no en GPU de consumo convencionales (RTX 4090 con 24 GB); sí en estaciones Apple Silicon de gama alta con memoria unificada amplia.
- Opciones de despliegue: TensorFold (rama `feat/qwen4-metal4-unified`, commit `d9e384fb6e`) sobre Metal 4 en macOS arm64; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: TTFT de 0,05-0,08 s con caché; decodificación de 115,9-224,6 tok/s con drafter; prefill de 3.611 tok/s a 8,8K y 750 tok/s a 430K.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Ornith-1.5-122B-EXL3-4bpw | 122B totales / 10B activos (31,9B según safetensors) | 1M con YaRN x4 | MIT | Hugging Face, receta TensorFold |
| ornith-ai/Ornith-1.5-122B (BF16) | 122B totales / 10B activos | no disponible | MIT | Hugging Face |
| MLX-4bit de referencia (citado en el harness) | mismo modelo base | no disponible | MIT | no disponible |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoría en la información proporcionada; la única comparación cuantitativa es frente a la cuantización MLX-4bit previa, con mejoras de prefill de +15,5% a +39,9%.

## Limitaciones y advertencias

- Discrepancia de parámetros: el nombre y la model card indican 122B, pero los safetensors declaran 31.899.299.568 parámetros; verificar antes de dimensionar infraestructura.
- Requiere hardware Apple Silicon con Metal 4 y el motor TensorFold en una rama de desarrollo concreta; no hay soporte documentado para CUDA, vLLM o llama.cpp.
- El modo sin thinking baja del 100% al 80% en las pruebas de lógica del harness (fallos en `river-capacity` y `adversarial-pigeonhole`).
- Tool calling con thinking activado falla en una de cinco pruebas por límite de longitud; revisar `max_tokens` en producción.
- La visión falla en OCR de código (1 de 6 pruebas), por lo que no es fiable para transcripción literal de texto en imágenes.
- Riesgo de alucinación inherente a modelos generativos; no se han publicado evaluaciones de sesgo en la información disponible.
- Idiomas soportados no documentados; no asumir cobertura multilingüe sin validación.
- Licencia MIT permite uso comercial, pero el modelo base y el drafter DFlash2 deben verificarse por separado.
- El contexto de 1M depende de YaRN x4; sin esa configuración el contexto efectivo es menor y no está documentado.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema de validación muy limitado fuera del harness del autor.

## Enlaces

- Hugging Face: https://huggingface.co/BobClawblaw/Ornith-1.5-122B-EXL3-4bpw
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-122B
- Drafter especulativo: https://huggingface.co/incoai/Ornith-1.5-122B-DFlash2
- Motor TensorFold: https://github.com/BobClawblaw/TensorFold/tree/feat/qwen4-metal4-unified
- Receta de serving macOS: https://github.com/BobClawblaw/ornith-15-122b-exl3-m5-ultra
- Dashboard de telemetría: https://bobclawblaw.github.io/recipe-harness/target/ornith-15-122b-exl3-m5/
- Quick gate: https://bobclawblaw.github.io/recipe-harness/target/ornith-15-122b-exl3-m5/20261209-050150-quick/
- Prefill: https://bobclawblaw.github.io/recipe-harness/target/ornith-15-122b-exl3-m5/20261209-050452-prefill/
- Logic diffs: https://bobclawblaw.github.io/recipe-harness/logic/ornith-15-122b-exl3-m5/
