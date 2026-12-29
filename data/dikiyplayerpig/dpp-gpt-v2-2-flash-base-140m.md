# dikiyplayerpig/dpp-gpt-V2.2-flash-base-140m

## Resumen

dpp-gpt V2.2 flash Base es un modelo de lenguaje base de 140 millones de parámetros (119 millones únicos, con embeddings de entrada y salida compartidos) desarrollado por el usuario dikiyplayerpig y entrenado completamente desde cero en una única GPU doméstica RTX 4060 de 8 GB. Está orientado a generación de texto multilingüe en ruso, inglés y francés, y se distribuye bajo licencia Apache 2.0 con pesos en safetensors, GGUF y `.pth`.

Es relevante porque documenta un caso extremo de autoentrenamiento con recursos limitados: 34 000 millones de tokens procesados a unos 21 000 tokens por segundo en hardware de consumo. La model card destaca un hallazgo técnico concreto durante el entrenamiento: al pasar de 26,7B tokens, el autor detectó que el learning rate inicial (0,0001) era cinco veces demasiado bajo; subirlo a 0,0005 junto con una extensión de contexto a 8192 y una decaimiento WSD hasta 0,000003 redujo el BPB de validación avg5 de 1,16 a 0,903 y elevó la aritmética zero-shot del 42,7% al 57,6%.

Se trata de un modelo base puro, sin ajuste conversacional. Para diálogo, el autor remite a la variante dpp-gpt-V2.2-flash-140m con GRPO v4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Llama-style (LlamaForCausalLM), transformer decoder-only con GQA |
| Parametros totales | 140M (119M únicos; embeddings de entrada y salida atados) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8192 tokens (rope_theta = 50000, rms_norm_eps = 1e-6) |
| Tipos de cuantizacion | GGUF f16 y Q8_0 (safetensors en precisión de entrenamiento) |
| Idiomas soportados | Ruso, inglés, francés |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF, `.pth` (solo pesos) |

Configuración de red: 21 capas, dimensión oculta 640, 10 cabezas de atención y 5 cabezas KV (GQA), FFN SwiGLU con dimensión 1792, vocabulario BPE propio de 32 768 tokens con dígitos individuales.

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Llama (LlamaForCausalLM) con atención con query grouping (GQA, 10 cabezas y 5 KV), normalización RMSNorm y FFN SwiGLU de 1792 unidades. El tokenizador es un BPE propio de 32 768 entradas con números de un solo dígito como tokens separados, lo que favorece tareas aritméticas. La longitud de contexto efectiva es de 8192 tokens mediante RoPE con theta 50000.

El preentrenamiento cubrió 34B tokens sobre datos en ruso, inglés y francés: Python limpio de Stack-Edu, FineWeb-Edu y FineWeb2-HQ, Wikipedia, y datos sintéticos de matemáticas, textops y traducciones. No se documenta uso de RLHF ni DPO (es un modelo base). El schedule de learning rate empleó un pico de 0,0005 con decaimiento WSD hasta 0,000003 tras detectar que un LR de 0,0001 era insuficiente; el autor reporta una aceleración de convergencia del orden de 100× tras el ajuste.

## Capacidades

- Generación de texto autoregresiva por continuación de secuencia (modelo base, sin plantilla de chat).
- Aritmética y matemáticas básicas zero-shot (bench_math: 57,6%).
- Tareas de deletreo y manipulación de texto ("spelling", "textops") según la model card.
- Traducción entre ruso, inglés y francés (datos sintéticos de traducción incluidos en el entrenamiento).
- Generación y continuación de código Python (entrenado sobre Stack-Edu Python).
- Multilingüe en ruso, inglés y francés.
- Etiquetas think opcionales en el template de ChatML embebido (`[THINK]` / `[NOTHINK]`) para recuperar habilidades de preentrenamiento en LM Studio mediante prefijos `.` y `..`.
- No dispone de tool calling, function calling, visión, audio ni modo de agente documentado.
- No es un modelo instructivo: carece de ajuste conversacional.

## Casos de uso

- Autocompletado de texto y código en editores locales: el modelo continúa prefijos de Python o texto técnico en inglés y ruso; su tamaño de 140M permite inferencia en CPU y GPU de consumo con baja latencia.
- Generación de datos sintéticos en ruso: sirve como generador de texto controlado para aumentar datasets rusos de baja representación, al haber sido entrenado sobre una mezcla significativa de fuentes rusas (Wikipedia RU, FineWeb2-HQ RU, CulturaX RU).
- Experimentos académicos de entrenamiento from-scratch: reproduce un pipeline completo de preentrenamiento multilingüe de 140M con 34B tokens en una RTX 4060, útil como referencia de hiperparámetros (LR 0,0005, WSD, context 8192).
- Evaluación de dinámicas de learning rate y BPB: la model card documenta la curva de mejora (BPB avg5 1,16 → 0,903) y la comparativa con modelos de 60M y 260M del mismo linaje, útil para estudiar escalado a pequeña escala.
- Traducción automática de bajo recurso RU/EN/FR en entornos embebidos: por su tamaño reducido puede desplegarse en dispositivos con 8 GB de VRAM o menos, siempre que la calidad sea aceptable para el dominio.
- Prototipado de tareas aritméticas tokenizadas por dígitos: la tokenización de números individuales lo hace adecuado como base para estudios de razonamiento numérico en modelos pequeños.

## Benchmarks y rendimiento

Resultados publicados por el autor (base, 0-shot; benchmarks ingleses con lm-evaluation-harness, acc_norm para HellaSwag/ARC-Easy/PIQA):

| Metrica | 2.2 flash Base (140M, 34B) | 2.2 flash-lite Base (60M, 30B) | 2.2 Pro Base (260M, 31B) |
|---|---:|---:|---:|
| Validation avg5 BPB ↓ | 0,903 | 0,891 | 0,879 |
| Validation avg9 BPB ↓ | 0,877 | 0,866 | no disponible |
| HellaSwag EN (0-shot) | 27,50% | 28,23% | 28,81% |
| ARC-Easy (0-shot) | 35,94% | 39,06% | 39,18% |
| PIQA (0-shot) | 58,22% | 57,62% | 57,73% |
| BoolQ (0-shot) | 56,57% | 55,26% | no disponible |
| bench_math (2 200 tareas) | 57,6% | 60,5% | 47,2% |

No se proporcionan resultados de MMLU, HumanEval ni GSM8K en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,56 GB en f16 para los 140M parámetros (sin contar overhead de contexto KV); con Q8_0 alrededor de 0,3 GB. Cabe ampliamente en cualquier GPU de consumo y en CPU.
- GPU recomendadas: cualquier RTX 4060 o superior, o GPUs de datacenter (A100, H100) para lotes grandes; también funciona en iGPU y CPU.
- Cabe en GPU de consumo: sí, desde GTX 1060 o incluso Raspberry Pi con llama.cpp (la model card indica entrenamiento en RTX 4060 8 GB).
- Opciones de despliegue: llama.cpp y LM Studio (archivos GGUF f16 y Q8_0), Hugging Face transformers con safetensors; el autor describe plantillas integradas en el GGUF (base sin ChatML y ChatML con etiquetas think mediante prefijos `.` y `..`).
- Latencia y throughput: no se publican cifras de inferencia; el entrenamiento reportado fue ≈21 000 tokens/s en una RTX 4060.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Idiomas | Notas |
|---|---|---:|---|---|---|
| dpp-gpt V2.2 flash Base | 140M | 8192 | Apache 2.0 | ru, en, fr | Base de la misma familia; bench_math 57,6% |
| dpp-gpt V2.2 flash-lite Base | 60M | no disponible | Apache 2.0 (misma familia) | ru, en, fr | avg5 BPB 0,891; bench_math 60,5% |
| dpp-gpt V2.2 Pro Base | 260M | no disponible | Apache 2.0 (misma familia) | ru, en, fr | avg5 BPB 0,879; bench_math 47,2% |
| dpp-gpt V2.2 flash (chat) | 140M | no disponible | presumiblemente Apache 2.0 | ru, en, fr | Variante con GRPO v4 (24,57%) |

No se dispone de comparación directa publicada con modelos externos de la misma categoría (p. ej. SmolLM, Qwen pequeños) en la información proporcionada.

## Limitaciones y advertencias

- Es un modelo base sin ajuste instructivo ni conversacional: no responde a instrucciones en formato chat salvo usando las plantillas embebidas en el GGUF.
- Rendimiento limitado en tareas estándar de comprensión: HellaSwag 27,5%, ARC-Easy 35,9%, PIQA 58,2% y BoolQ 56,6%, muy por debajo de modelos contemporáneos de mayor tamaño.
- Riesgo alto de alucinación y coherencia limitada por el tamaño de 140M parámetros y 34B tokens de entrenamiento; adecuado para experimentación, no para producción sensible.
- Cobertura lingüística restringida a ruso, inglés y francés; no hay evidencia de soporte de español.
- La model card indica que el prompt de base no aplica etiquetas ChatML; usar formatos equivocados degrada la salida. El uso de etiquetas think es experimental (via prefijos `.` y `..`).
- Licencia Apache 2.0 permite uso comercial, pero el modelo carece de garantías; el autor no documenta evaluación de sesgos.
- El contador de descargas y likes es 0 en el momento de la consulta, lo que implica ausencia de validación externa comunitaria.
- Alcance del recuento de parámetros sin verificar; no se debe inferir tamaño de pesos ni VRAM solo a partir de la cifra de 140M.

## Enlaces

- Hugging Face: https://huggingface.co/dikiyplayerpig/dpp-gpt-V2.2-flash-base-140m
- Variante chat con GRPO v4: https://huggingface.co/dikiyplayerpig/dpp-gpt-V2.2-flash-140m
