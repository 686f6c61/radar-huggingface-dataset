# MAdel121/rubato-qwen3-4b-dual-clock-twins

## Resumen

RUBATO Dual-Clock Twins es un par de adaptadores LoRA (`two_clock` y `single_clock`) que implementan el mecanismo de RoPE con relojes desacoplados descrito en el articulo RUBATO (`arXiv:2610.14299`) sobre el modelo base `Qwen/Qwen3-4B-Thinking-2507`. Lo publica el usuario MAdel121 en Hugging Face bajo licencia Apache 2.0 y esta orientado a investigacion en modelos de habla full-duplex que razonan mientras conversan.

El problema que aborda es la interferencia entre el avance temporal de la conversacion y el avance del razonamiento interno: en un modelo full-duplex, los tokens de conversacion y los tokens de pensamiento comparten el mismo contador posicional RoPE, lo que degrada el rendimiento cuando el presupuesto de pensamiento cambia. La variante `two_clock` separa dos relojes (uno para slots de conversacion `UT`/`ST` y otro para slots de pensamiento `TT`), mientras que `single_clock` mantiene un contador monotono compartido como control experimental.

Ambos adaptadores se entrenan desde los mismos pesos base, semilla y orden de datos sobre Spoken GSM8K (`2,000` ejemplos de entrenamiento, `72` de validacion), con LoRA `r=32, alpha=64` sobre `504` tensores, cuatro tokens especiales duplex (`151669..151672`) y una matriz `stream_emb` de `4 x 2560`. El resultado principal es que `two_clock` mantiene un espaciado posicional exacto de `Delta = 2` y reduce el tiempo hasta respuesta (TTA) de `5.28 s` a `0.41 s` entre `B=1` y `B=8` con precision estable (`58-70%`), mientras que `single_clock` tambien mantiene precision en este setup pese al estiramiento posicional, un hallazgo abierto que el autor atribuye a factores no aislados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3-4B-Thinking-2507) con adaptadores LoRA y mecanismo RoPE de relojes desacoplados (RUBATO) |
| Parametros totales | Modelo base Qwen3-4B-Thinking-2507 (tamano exacto no disponible en la informacion); adaptadores LoRA de `504` tensores en fp32 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los checkpoints se distribuyen en fp32) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | `ckpt_final.pt` (PyTorch, `252 MB` por checkpoint) con `lora_state_dict`, `stream_emb` y `new_tok_emb` |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3-4B-Thinking-2507`, un transformer decoder-only con modo de razonamiento explicito (etiquetas think) y un valor de RoPE `theta = 5,000,000`. Sobre esa base se anaden dos adaptadores LoRA (`r=32, alpha=64`, `504` tensores) que modifican el comportamiento posicional: `two_clock` usa dos contadores RoPE independientes, `CLOCK_RT` para slots de conversacion (`UT`, `ST`) y `CLOCK_THINK` para slots de pensamiento (`TT`); `single_clock` usa un unico contador monotono compartido. Ademas se incorporan cuatro tokens especiales duplex (`151669..151672`) y una matriz `stream_emb` de `4 x 2560` que identifica el rol de cada slot con independencia de la posicion.

El entrenamiento se realiza sobre Spoken GSM8K con `2,000` ejemplos de entrenamiento y `72` de validacion, sin fugas hacia el conjunto de evaluacion, y con orden de datos, semilla y pesos base identicos entre los dos gemelos para permitir una comparacion controlada. Se evalua con presupuestos de pensamiento `B=1`, `B=2`, `B=4`, `B=8`, `B=infinito` y un regimen aleatorio `R[1,16]`, midiendo precision, TTA (frames simulados x `80 ms`, `12.5 Hz`) y el desplazamiento posicional `UT Delta`. El autor reporta `0` NaN en todas las ejecuciones y un `98%` de cierre de la etiqueta think para `two_clock` en todos los presupuestos. Existe tambien un ajuste completo companion en H100 (`n=100`) con resultados en `h100_fullft_results/`.

## Capacidades

- Razonamiento en modo thinking con trazas de cadena de pensamiento (etiquetas think) sobre el modelo base Qwen3-4B-Thinking-2507.
- Procesamiento full-duplex de habla simulada: slots de conversacion (`UT`, `ST`) y de pensamiento (`TT`) con relojes RoPE desacoplados en la variante `two_clock`.
- Razonamiento matematico de tipo GSM8K en formato hablado (Spoken GSM8K).
- Control del presupuesto de pensamiento (`B=1` a `B=infinito`), con reduccion del tiempo hasta respuesta al aumentar el presupuesto.
- Identificacion explicita del rol de slot mediante `stream_emb` (`4 x 2560`) y tokens especiales duplex.
- Soporte de tool calling, agentes, vision, audio real o capacidades multilingues: no disponible en la informacion proporcionada (el modelo es solo en ingles y el audio es simulado).

## Casos de uso

- Investigacion en modelos de habla full-duplex: comparar `two_clock` frente a `single_clock` bajo presupuestos de pensamiento variables para estudiar como el desacoplamiento de relojes RoPE afecta la latencia y la precision en tareas de razonamiento hablado.
- Reproduccion de resultados de RUBATO: los checkpoints incluyen `table4_eval.json` y `train_summary.json`, lo que permite replicar la tabla de evaluacion sobre `spoken_gsm8k_eval[:50]` y verificar el espaciado `Delta = 2` de `two_clock`.
- Experimentos de latencia en asistentes de voz con razonamiento: el modelo permite medir TTA desde `5.28 s` (`B=1`) hasta `0.41 s` (`B=8`) en `two_clock`, util para disenar politicas de presupuesto de pensamiento en funcion del tiempo de respuesta objetivo.
- Estudio de estabilidad posicional en RoPE: la comparativa entre `two_clock` (max `UT Delta = 2`) y `single_clock` (max `UT Delta` hasta `450` en `B=infinito`) sirve para analizar la resiliencia de Qwen3 con `theta = 5,000,000` frente al estiramiento posicional.
- Base para ajuste fino adicional: al ser adaptadores LoRA sobre Qwen3-4B-Thinking-2507 con licencia Apache 2.0, se pueden combinar con otros adaptadores o continuar el entrenamiento sobre dominios especificos de habla.
- Evaluacion de tecnicas de razonamiento eficiente: el regimen `R[1,16]` (presupuesto aleatorio) permite estudiar el comportamiento del modelo cuando la longitud de pensamiento no es fija, con TTA de `0.52 s` en `two_clock`.
- Analisis de cierre de trazas de pensamiento: el `98%` de cierre de la etiqueta think en `two_clock` lo hace util para estudiar la consistencia del modo thinking bajo restricciones de presupuesto.

## Benchmarks y rendimiento

Resultados de los gemelos LoRA sobre `spoken_gsm8k_eval[:50]` (pesos en el repositorio). TTA en segundos; `UT Delta` como media/maximo.

| Presupuesto | Visto | Two-Clock Acc | Two-Clock TTA | Two-Clock UT Delta | Single-Clock Acc | Single-Clock TTA | Single-Clock UT Delta |
|---|---|---|---|---|---|---|---|
| `B=1` | Si | 60.0% | 5.28 s | 2.0 / 2 | 70.0% | 5.33 s | 3.00 / 3 |
| `B=2` | No | 70.0% | 2.51 s | 2.0 / 2 | 68.0% | 2.65 s | 3.15 / 4 |
| `B=4` | No | 64.0% | 1.08 s | 2.0 / 2 | 74.0% | 1.08 s | 3.25 / 6 |
| `B=8` | No | 60.0% | 0.41 s | 2.0 / 2 | 76.0% | 0.50 s | 3.31 / 10 |
| `B=infinito` | Si | 70.0% | 0.00 s | 2.0 / 2 | 70.0% | 0.00 s | 3.35 / 450 |
| `R[1,16]` | No | 58.0% | 0.52 s | 2.0 / 2 | 76.0% | 0.71 s | 3.30 / 18 |

Resultados del ajuste completo companion en H100 (`n=100`, JSON en `h100_fullft_results/`):

| Presupuesto | Visto | Two-Clock Acc | Two-Clock TTA | Single-Clock Acc | Single-Clock TTA |
|---|---|---|---|---|---|
| `B=1` | Si | 61.0% | 5.04 s | 65.0% | 5.37 s |
| `B=2` | No | 61.0% | 2.66 s | no disponible | no disponible |
| `B=4` | No | 61.0% | 1.45 s | no disponible | no disponible |
| `B=8` | No | 58.0% | 0.88 s | 64.0% | 0.86 s |

Con parametros de muestreo Meta (`n=50`), Two-Clock pasa de `48%` a `56%` y Single-Clock se mantiene en `64%` a `64%`. El autor senala como hallazgo abierto que, a diferencia de la Tabla 4 de RUBATO con Gemma-4 E4B-IT (donde Single-Clock cae de `46.7%` en `B=1` a `12.6%` en `B=8`), aqui Single-Clock mantiene precision pese al estiramiento posicional (`max Delta: 3 -> 10 -> 450`).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia, el modelo base Qwen3-4B-Thinking-2507 en fp16 requiere aproximadamente 8-10 GB de VRAM, y los adaptadores LoRA anaden una sobrecarga pequena; estas cifras son estimaciones generales, no datos publicados por el autor.
- GPU recomendadas: el autor reporta un ajuste completo en H100; para inferencia de un modelo de 4B no se especifican GPU concretas.
- Cabe en GPU consumer: no confirmado en la informacion; por tamano del modelo base (4B) es plausible en GPUs consumer de gama alta, pero no hay dato publicado.
- Opciones de despliegue: no disponible. Los checkpoints son archivos `.pt` con `lora_state_dict`, `stream_emb` y `new_tok_emb`, pensados para cargarse sobre Qwen3-4B-Thinking-2507 en PyTorch; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: TTA reportado de `5.28 s` a `0.41 s` segun presupuesto de pensamiento en `two_clock` LoRA (`12.5 Hz` de frames simulados); throughput en tokens por segundo no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RUBATO Dual-Clock Twins (Qwen3-4B-Thinking-2507) | Base 4B + LoRA `504` tensores | No disponible | GSM8K hablado: `58-70%` (LoRA), `58-61%` (H100 full-FT) | Apache 2.0 | Hugging Face |
| Qwen3-4B-Thinking-2507 (modelo base) | 4B | No disponible | No disponible en la informacion | Apache 2.0 | Hugging Face |
| Gemma-4 E4B-IT (referencia de RUBATO, Tabla 4) | No disponible | No disponible | Single-Clock cae de `46.7%` (`B=1`) a `12.6%` (`B=8`) | No disponible | No disponible |

No se dispone de datos de benchmarks de los modelos comparables en la informacion proporcionada, salvo la referencia a la Tabla 4 de RUBATO con Gemma-4 E4B-IT.

## Limitaciones y advertencias

- Solo soporta ingles (`en`); no hay capacidades multilingues declaradas.
- El audio es simulado (Spoken GSM8K con frames a `12.5 Hz`); no es un modelo de habla real con entrada o salida de audio.
- El conjunto de evaluacion es pequeno (`spoken_gsm8k_eval[:50]` en LoRA, `n=100` en H100), por lo que las diferencias de precision de pocos puntos porcentuales pueden no ser estadisticamente significativas.
- El hallazgo de que Single-Clock mantiene precision en este setup no esta explicado: el autor lista cuatro factores candidatos no aislados (`stream_emb`, `theta = 5,000,000` de Qwen3 frente a `10,000` de Gemma-4, trazas de razonamiento mas cortas con mediana de `46` tokens frente a ~`221`, y `2,000` frente a ~`581,000` ejemplos de entrenamiento).
- El repositorio tiene `0` descargas y `0` likes en el momento de la consulta, y el pipeline no esta disponible; es un artefacto de investigacion sin validacion externa.
- Los adaptadores son especificos para Qwen3-4B-Thinking-2507 y el formato de slots duplex; no son intercambiables con otros modelos base.
- Riesgo de alucinacion y sesgos: no disponible en la informacion proporcionada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen3-4B-Thinking-2507 tiene su propia licencia que debe verificarse por separado.

## Enlaces

- Hugging Face: https://huggingface.co/MAdel121/rubato-qwen3-4b-dual-clock-twins
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Thinking-2507
- Paper RUBATO: https://arxiv.org/abs/2610.14299
- Dataset: https://huggingface.co/datasets/openai/gsm8k
