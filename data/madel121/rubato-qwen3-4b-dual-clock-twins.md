# MAdel121/rubato-qwen3-4b-dual-clock-twins

## Resumen

RUBATO Dual-Clock Twins es un par de adaptadores LoRA emparejados (`two_clock` y `single_clock`) que implementan el mecanismo de RoPE con relojes desacoplados descrito en el artículo RUBATO (arXiv:2610.14299), aplicado sobre el modelo base Qwen/Qwen3-4B-Thinking-2507. Lo publica el usuario MAdel121 (repositorio de código en GitHub: moadel321/rubato-dual-clock), con licencia Apache 2.0 y un tamaño de repositorio de 0,5 GB.

El problema que aborda es el de los modelos full-duplex de voz que razonan: cuando el modelo piensa mientras mantiene una conversación en tiempo real, el contador posicional de RoPE avanza tanto en los turnos de conversación como en los tokens de razonamiento, lo que distorsiona las representaciones posicionales y alarga el tiempo hasta la respuesta (TTA). La propuesta separa dos relojes: el reloj 0 avanza solo en slots de conversación (`UT`, `ST`) y el reloj 1 solo en slots de razonamiento (`TT`), mientras que el gemelo `single_clock` usa un único contador monótono compartido.

Ambos adaptadores se entrenan desde los mismos pesos base, semilla y orden de datos sobre Spoken GSM8K (`2.000` ejemplos de entrenamiento y `72` de validación, sin fugas en evaluación), con LoRA de rango `32` y alpha `64` sobre `504` tensores, cuatro tokens especiales de duplex (`151669..151672`) y una matriz `stream_emb` de `4 × 2560`. Es relevante ahora porque documenta un hallazgo abierto: en este ajuste, el modelo de reloj único también mantiene la precisión pese al estiramiento posicional, algo que el artículo original no observaba.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3-4B-Thinking-2507) con adaptadores LoRA y bloque de embeddings de flujo (`stream_emb`) |
| Parametros totales | 4B en el modelo base; adaptador LoRA de `r=32`, alpha `64` sobre `504` tensores (tamaño del checkpoint: 252 MB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los checkpoints se publican en fp32 para el estado LoRA) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.pt` (checkpoints con `base_model`, `clock_mode`, `lora_state_dict`, `stream_emb`, `new_tok_emb`, `manifest` y `history`); evaluciones en JSON |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-4B-Thinking-2507, un transformer dense de 4.000 millones de parámetros con modo de razonamiento explícito (etiquetas think) y un valor alto de `theta` en RoPE (`5.000.000`). Sobre esa base se añaden adaptadores LoRA (`r=32`, alpha `64`, `504` tensores en fp32), una matriz `stream_emb` de `4 × 2560` que identifica el rol de cada slot (`UT`, `ST`, `TT`) y cuatro tokens especiales de duplex en los índices `151669..151672`. El mecanismo RUBATO sustituye el contador RoPE único por dos relojes independientes: `CLOCK_RT` avanza únicamente en slots de conversación y `CLOCK_THINK` únicamente en slots de pensamiento. El gemelo `single_clock` conserva un contador monótono compartido (`0, 1, 2, ...`) como control.

El entrenamiento se realizó con datos de Spoken GSM8K (`2.000` de train, `72` de validación, `0` fugas de evaluación), con presupuestos `B ∈ {1, ∞}` y sin control explícito sobre los presupuestos intermedios evaluados (`B=2, 4, 8` y `R[1,16]`). Ambos adaptadores comparten pesos base, semilla y orden de datos para aislar el efecto del mecanismo de relojes. Se reporta además un ajuste completo complementario en H100 (`n=100`) cuyos resultados en JSON están incluidos en `h100_fullft_results/`.

## Capacidades

- Razonamiento paso a paso con modo thinking, con etiquetas think (cierre del `98%` en `two_clock` en todos los presupuestos evaluados).
- Razonamiento aritmético y resolución de problemas de matemáticas escolares sobre Spoken GSM8K.
- Procesamiento de slots de audio entrantes y salientes en un esquema full-duplex (tokens especiales de duplex y `stream_emb` por rol de slot).
- Gestión desacoplada del tiempo de pensamiento respecto a los turnos de conversación (mecanismo dual-clock RoPE).
- Generación de texto en inglés.
- No consta soporte explícito de tool calling, uso de agentes ni capacidades de visión en la información disponible.

## Casos de uso

- Asistente de voz full-duplex con razonamiento en tiempo real: la separación de relojes permite que el modelo piense mientras el usuario habla sin que el contador posicional de conversación se contamine; el TTA cae de 5,28 s a 0,41 s en `B=8` en el gemelo `two_clock`.
- Estudio de investigación sobre robustez posicional en modelos de voz: los dos gemelos emparejados permiten comparar reloj dual y reloj único sobre idénticos pesos base, semilla y datos, aislando el efecto del mecanismo RoPE.
- Evaluación de razonamiento con presupuestos de cómputo variables: el modelo está validado sobre budgets `B=1, 2, 4, 8, ∞` y penalizaciones de descuento `R[1,16]` sobre Spoken GSM8K.
- Sistemas de atención telefónica con razonamiento limitado: la latencia hasta el primer token de conversación es predecible con el reloj de conversación y se puede acotar por presupuesto.
- Reproductor de tutoría de matemáticas habladas: el modelo resuelve problemas GSM8K con trazas cortas (mediana de 46 tokens) y slots de pensamiento silenciosos, apto para entornos con presupuesto de audio limitado.
- Punto de partida para fine-tune multimodal de voz: los tokens especiales y `stream_emb` pueden reutilizarse en adaptaciones sobre Qwen3-4B con nuevos datasets de diálogo, si bien el repo solo cubre Spoken GSM8K.

## Benchmarks y rendimiento

Adaptadores LoRA emparejados sobre `spoken_gsm8k_eval[:50]` (TTA = fotogramas simulados × 80 ms, 12,5 Hz):

| Presupuesto | Visto | Two-Clock Acc | Two-Clock TTA | Two-Clock `UT` Δ (med/máx) | Single-Clock Acc | Single-Clock TTA | Single-Clock `UT` Δ (med/máx) |
|---|---|---|---|---|---|---|---|
| B=1 | Sí | 60,0% | 5,28 s | 2,0 / 2 | 70,0% | 5,33 s | 3,00 / 3 |
| B=2 | No | 70,0% | 2,51 s | 2,0 / 2 | 68,0% | 2,65 s | 3,15 / 4 |
| B=4 | No | 64,0% | 1,08 s | 2,0 / 2 | 74,0% | 1,08 s | 3,25 / 6 |
| B=8 | No | 60,0% | 0,41 s | 2,0 / 2 | 76,0% | 0,50 s | 3,31 / 10 |
| B=∞ | Sí | 70,0% | 0,00 s | 2,0 / 2 | 70,0% | 0,00 s | 3,35 / 450 |
| R[1,16] | No | 58,0% | 0,52 s | 2,0 / 2 | 76,0% | 0,71 s | 3,30 / 18 |

Ajuste completo en H100 (`n=100`):

| Presupuesto | Visto | Two-Clock Acc | Two-Clock TTA | Single-Clock Acc | Single-Clock TTA |
|---|---|---|---|---|---|
| B=1 | Sí | 61,0% | 5,04 s | 65,0% | 5,37 s |
| B=2 | No | 61,0% | 2,66 s | — | — |
| B=4 | No | 61,0% | 1,45 s | — | — |
| B=8 | No | 58,0% | 0,88 s | 64,0% | 0,86 s |

Parámetros de muestreo Meta (`n=50`): Two-Clock pasa de 48% a 56% y Single-Clock de 64% a 64%. No se reportan resultados de benchmarks generales (MMLU, HumanEval, GSM8K textual) en la información disponible.

## Requisitos de hardware

- VRAM para inferencia: el modelo base de 4B en bf16 requiere del orden de 8 a 10 GB; con cuantización de 4 bits bajaría a un rango aproximado de 3 a 4 GB (no se publican medidas concretas).
- El adaptador LoRA ocupa 252 MB por checkpoint; se carga sobre el modelo base.
- GPU recomendadas: el proyecto reporta entrenamiento full fine-tune en H100; el adaptador LoRA es compatible con GPUs de consumo de gama alta (RTX 4090) para inferencia, aunque no se documentan tiempos.
- Opciones de despliegue: al publicarse como checkpoints `.pt` de LoRA, hace falta el código del repo (`moadel321/rubato-dual-clock`) para cargarlos; no se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y rendimiento: el TTA medido varía entre 0 s (`B=∞`) y 5,28 s (`B=1`) en la evaluación, con cierre de etiquetas think del 98% en `two_clock` y `0` NaN en todas las ejecuciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia |
|---|---|---|---|---|
| RUBATO Dual-Clock Twins (Qwen3-4B-Thinking-2507) | 4B + LoRA | No disponible | GSM8K hablado 58-76% en `spoken_gsm8k_eval[:50]` | Apache 2.0 |
| Qwen/Qwen3-4B-Thinking-2507 | 4B | No disponible | No disponible en esta ficha | Apache 2.0 |
| Gemma-4 E4B-IT (RUBATO Table 4) | 4B aprox. | No disponible | 46,7% en `B=1`, 12,6% en `B=8` | Términos de Gemma (no verificable aquí) |
| Single-Clock Twin | 4B + LoRA | No disponible | 65-76% en la misma evaluación | Apache 2.0 |

La comparación con Gemma-4 proviene del propio README (tabla 4 de RUBATO) y sirve para contrastar la resistencia a estiramiento posicional: en Gemma-4 el reloj único cae a 12,6% en `B=8`, mientras que aquí el gemelo `single_clock` mantiene 76%.

## Limitaciones y advertencias

- Solo se documenta idioma inglés; no se ha verificado capacidad multilingüe.
- El modelo está entrenado únicamente sobre Spoken GSM8K (`2.000` ejemplos); fuera de esa distribución su rendimiento no está caracterizado.
- La evaluación usa `spoken_gsm8k_eval[:50]` (50 muestras) para los adaptadores LoRA y `n=100` para el ajuste en H100, por lo que las diferencias de precisión de pocos puntos porcentuales pueden no ser significativas.
- El README reconoce un hallazgo abierto: no se han aislado las causas de por qué el gemelo de reloj único también resiste el estiramiento posicional (hipótesis candidatas: `stream_emb` explícito, `theta=5.000.000` frente a `10.000` en Gemma-4, trazas de razonamiento más cortas, slots de audio saliente silenciosos, menos ejemplos de entrenamiento).
- El cierre de etiquetas think es del 98% en `two_clock`; existe un 2% de generaciones sin cierre, lo que puede requerir post-procesado en producción.
- El repo tiene 0 descargas y 0 likes y fue creado el 16 de diciembre de 2026, sin validación de terceros ni proceso de revisión evidente.
- Requiere el código específico del repositorio de GitHub para cargar los checkpoints `.pt`; no hay integración estándar con servidores de inferencia habituales.
- Riesgo de alucinación: no evaluado en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/MAdel121/rubato-qwen3-4b-dual-clock-twins
- Código y tests: https://github.com/moadel321/rubato-dual-clock
- Artículo RUBATO: https://arxiv.org/abs/2610.14299
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Thinking-2507
- Dataset: https://huggingface.co/datasets/openai/gsm8k
