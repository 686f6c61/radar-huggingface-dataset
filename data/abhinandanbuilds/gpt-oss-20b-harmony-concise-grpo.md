# abhinandanbuilds/gpt-oss-20b-harmony-concise-grpo

## Resumen

`gpt-oss-20b-harmony-concise-grpo` es un ajuste fino del modelo `unsloth/gpt-oss-20b-BF16` desarrollado por el usuario `abhinandanbuilds` (equipo liderado por `@awesome-pro`) para la competicion White Circle Halo. El objetivo del ajuste es resolver un problema de calibracion del modelo base en el formato Harmony: bajo limites de salida de 2K y 4K tokens, el modelo original trunca una fraccion muy alta de sus trazas de razonamiento (hasta el 86,3% en modo `high` con 2K), lo que degrada la precision. Este checkpoint aplica GRPO iterativo offline para comprimir las trazas de razonamiento manteniendo o mejorando la precision.

El modelo base es un MoE de 20,9B parametros totales con 3,6B activos, 32 expertos con top-4 y attention sinks activos. El ajuste se realiza sobre LoRA agrupado (rango 32, alpha 64) que se fusiona a BF16 al guardar, preservando los sinks de atencion. El entrenamiento se ejecuto en una NVIDIA B200 en Modal con Halo 1.3.0.

La relevancia de este checkpoint es que demuestra que un ajuste con recompensa de concision puede reducir el consumo de tokens de razonamiento entre un 46% y un 55% segun el presupuesto, con una mejora de precision de hasta +13 puntos porcentuales en el limite de 2K tokens. Es un caso practico de como el RL con recompensas compuestas puede corregir la calibracion de presupuesto de un modelo de razonamiento sin sacrificar calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts), 32 expertos, top-4, attention sinks activos |
| Parametros totales | 20.914.757.184 (20,9B) |
| Parametros activos | 3,6B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 32 expertos y enrutamiento top-4, con 3,6B parametros activos sobre 20,9B totales, e incorpora attention sinks activos que se preservan durante el ajuste (`reset_sinks: false`). El ajuste se realiza mediante LoRA agrupado (rango 32, alpha 64) sobre las proyecciones `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_up_proj` y `down_proj`, con `merge_expert_lora_on_save: true` para fusionar a BF16. La implementacion de atencion es `flash_attention_4`.

El entrenamiento usa GRPO iterativo offline en tres rondas sobre 14.400 rollouts verificados, con `G = 8` rollouts por prompt. La recompensa es dominante en precision: los fallos reciben 0,0 y los aciertos puntuan en [0,65, 1,00] mediante `0,65 + 0,35 × (0,60 × rel_conciseness + 0,40 × exp(-max(0, L - 260) / 650))`. Se corrigio un colapso en la ronda 1 cambiando de `loss_type: dr_grpo` a `grpo` por completion, con `lr` de 6e-6 a 1e-5, `kl_beta` de 0,05 a 0,03 y `best_completion_emphasis: 1.5`, manteniendo KL entre 0,011 y 0,016 nats. El dataset de entrenamiento es `abhinandanbuilds/ft-gpt-oss-harmony-verify` (640 splits deterministas de prompts mas un informe de evaluacion unificado de 2K).

## Capacidades

- Generacion de texto y razonamiento en formato Harmony, con separacion entre canal de analisis y canal final mediante etiquetas think.
- Razonamiento con presupuesto de tokens controlado mediante los modos de esfuerzo `low`, `medium` y `high`.
- Razonamiento conciso: reduce trazas de analisis entre un 46,7% y un 55,2% en `medium` segun el limite de salida.
- Generacion de codigo y matematicas (heredadas del modelo base, no evaluadas especificamente en esta ficha).
- Soporte de tool calling y function calling (heredado del modelo base gpt-oss).
- Capacidades conversacionales multi-turno.
- Capacidad multilingue limitada: la model card solo declara ingles.

## Casos de uso

- Razonamiento con presupuesto de tokens ajustado: en entornos donde la latencia o el coste por token importan, el modelo produce trazas de analisis mucho mas cortas que el base, lo que reduce el coste de inferencia entre un 38% y un 50% en tokens totales segun el limite.
- Servicio con limite de salida de 2K tokens: el checkpoint mejora la precision de 62,50% a 75,50% frente al base en el conjunto `combined200`, lo que lo hace adecuado para APIs con topes de generacion estrictos.
- Agentes con razonamiento multi-paso: el formato Harmony y el soporte de tool calling permiten encadenar llamadas a herramientas manteniendo trazas de analisis compactas.
- Evaluacion comparativa de metodos de RL: util como referencia reproducible de GRPO offline con recompensa de concision para investigadores que estudien calibracion de presupuesto en modelos de razonamiento.
- Generacion de respuestas conversacionales en ingles con esfuerzo `medium`: el modo `medium` es el que muestra la mayor compresion de tokens con mejora de precision significativa.
- Prototipado de pipelines de razonamiento en produccion con vLLM: el checkpoint se evaluo con `vllm.LLM` en vLLM 0.32.0, por lo que es directamente desplegable en esa pila.

## Benchmarks y rendimiento

Resultados de la model card sobre 14.400 rollouts verificados, 3 semillas, temperatura 0,6, top_p 0,95, con intervalos de confianza bootstrap del 95% y valores p de permutacion pareada (B = 10.000).

| Modelo y esfuerzo | Precision `combined200` [IC 95%] | Tokens `analysis` (mediana) / totales | Truncamiento | Precision `dev120` |
|---|---:|---:|---:|---:|
| `Base (low)` | 53,83% [48,2; 59,3] | 363,9 (242,0) / 553,6 | 14,0% | 55,28% |
| `Base (medium)` | 62,50% [56, ...] | no disponible en el extracto | 24,3% | no disponible |
| `Arm B R3` (2K) | 75,50% (+13,00 pp, p = 0,0001) | reduccion -46,7% en analisis (mediana -60,5%), -38,7% total | no disponible | no disponible |
| `Arm B R3` (4K) | 79,17% (+9,17 pp, p = 0,0006) | reduccion -48,4% analisis, -42,3% total | no disponible | no disponible |
| `Arm B R3` (8K) | 81,17% (+4,33 pp, p = 0,0978 n.s.) | reduccion -55,2% analisis, -49,7% total | no disponible | no disponible |

En el conjunto no visto `fresh80` (n = 80), las diferencias de precision no son significativas (p = 0,2252 / 0,5286 / 0,2147) aunque la compresion de tokens se mantiene (-49,9% / -53,9% / -64,7% en analisis). En `ood120` a 2K la compresion es de -29,0% en analisis.

## Requisitos de hardware

- VRAM estimada: el checkpoint se publica en BF16 (repo de 41,9 GB), por lo que requiere aproximadamente 42 GB de VRAM para inferencia en BF16. La cuantizacion a 8 bits reduciria el requisito a unos 21 GB y a 4 bits a unos 11 GB, aunque no se documentan cuantizaciones oficiales.
- GPU recomendadas: NVIDIA B200 (usada en el entrenamiento y evaluacion), A100 80 GB, H100 80 GB. En consumer, una RTX 4090 (24 GB) solo admitiria el modelo cuantizado a 8 o 4 bits.
- Opciones de despliegue: vLLM 0.32.0 (pila usada en la evaluacion), transformers con `flash_attention_4`. No se documentan integraciones con llama.cpp, Ollama ni TGI.
- Throughput: los rollouts de entrenamiento alcanzaron 25k-35k tokens/s en `modal.Sandbox` con `halo:vllm-0.32.0` sobre una B200. No se publica latencia de inferencia en produccion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision 2K | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| `gpt-oss-20b-harmony-concise-grpo` | 20,9B (3,6B activos) | no disponible | 75,50% (`combined200`) | Apache-2.0 | Hugging Face |
| `unsloth/gpt-oss-20b-BF16` (base) | 20,9B (3,6B activos) | no disponible | 62,50% (`combined200`) | Apache-2.0 | Hugging Face |
| `gpt-oss-20b` original | 20,9B (3,6B activos) | no disponible | no disponible | Apache-2.0 | Hugging Face |

La comparativa se limita al modelo base y su version original, ya que la informacion proporcionada no incluye otros modelos de la misma categoria evaluados con el mismo harness.

## Limitaciones y advertencias

- Solo soporta ingles segun la model card; no se declaran capacidades multilingues.
- Las mejoras de precision solo son significativas en los limites de 2K y 4K tokens; a 8K la mejora no es estadisticamente significativa (p = 0,0978).
- En el conjunto no visto `fresh80` las diferencias de precision no son significativas en ningun limite, lo que sugiere que la ganancia de precision puede no generalizar a dominios fuera de la distribucion de entrenamiento.
- Riesgo de alucinacion inherente al modelo base; el ajuste no aborda este problema.
- El checkpoint se entreno sobre la revision `main` del modelo base sin fijar (`unpinned`), lo que puede afectar a la reproducibilidad.
- No se documentan cuantizaciones oficiales ni el comportamiento del modelo cuantizado.
- La licencia Apache-2.0 permite uso comercial, pero se recomienda verificar las condiciones del modelo base y del dataset de entrenamiento.
- El modelo esta disenado para el formato Harmony; su uso fuera de ese formato puede degradar el rendimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/abhinandanbuilds/gpt-oss-20b-harmony-concise-grpo
- Modelo base: https://huggingface.co/unsloth/gpt-oss-20b-BF16
- Dataset de entrenamiento: https://huggingface.co/datasets/abhinandanbuilds/ft-gpt-oss-harmony-verify
- Codigo de entrenamiento y evaluacion (Halo, rama ft-gpt-oss): https://github.com/awesome-pro/halo/tree/ft-gpt-oss/projects/ft_gpt_oss
- Repositorio Halo: https://github.com/whitecircle/halo
- Writeup tecnico y explorador Pareto: https://huggingface.co/spaces/abhinandanbuilds/halo-ft-gpt-oss-writeup
- Competicion White Circle Halo: no disponible
