# lxe/DeepSeek-V4.1-Flash-1017-dsx-t16-looped-lora-overlay

## Resumen

DeepSeek-V4.1-Flash-1017-dsx-t16-looped-lora-overlay es un artefacto de tipo overlay en formato GGUF publicado por el usuario lxe. No es un modelo completo, sino un conjunto de pesos delta que se carga sobre el modelo base lxe/DeepSeek-V4.1-Flash-1017-dsx-t16 para incorporar el efecto de un adaptador LoRA entrenado previamente por Jason Titus (sliderforthewin/Looped-DeepSeek-V4.1-Flash). El overlay modifica únicamente ocho matrices densas en cada una de las capas 24 a 39, dejando intactos los expertos enrutados, el módulo Engram, el MTP y los pesos de visión.

El modelo subyacente es un transformer de tipo mezcla de expertos (MoE) de la familia DeepSeek-V4.1-Flash, con 2.592.079.872 parámetros totales según los safetensors del repo base. La innovación del overlay es que reproduce la mejora del adaptador Looped-DeepSeek (que originalmente ejecuta las capas 24-35 dos veces por token) sin el coste de decodificación asociado: según las mediciones del autor, reduce la NLL sobre texto retenido en aproximadamente 0,07 nats (un 3 %) manteniendo la velocidad de decodificación original.

Es relevante ahora porque demuestra una técnica de empaquetado de adaptadores LoRA como overlays cuantizados a Q8_0 que se pueden superponer a un GGUF existente sin reentrenar ni recuantizar el modelo completo. El artefacto tiene 2,75 GB y se distribuye bajo licencia MIT, aunque su uso está restringido al ecosistema dsx y al paquete por defecto del modelo T16 (IQ4_NL Engram, rama main).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (DeepSeek-V4.1-Flash); el overlay es un conjunto de deltas LoRA fusionados sobre capas densas |
| Parametros totales | 2.592.079.872 (modelo base); overlay: 2,75 GB en GGUF |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Overlay en Q8_0; modelo base en IQ4_NL Engram (paquete por defecto) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (overlay); modelo base en GGUF y safetensors |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de DeepSeek con atención multi-cabeza con proyecciones separadas (wq_a, wq_b, wkv, wo_a, wo_b) y expertos compartidos en la FFN (shared_experts.w1, w3, w2). El overlay actúa sobre las capas 24 a 39 y modifica ocho matrices densas por capa: las cinco proyecciones de atención y las tres de los expertos compartidos. Cada matriz resulta de sumar al peso FP8 original de DeepSeek el término 2·(AB)ᵀ del LoRA del adaptador (módulos core para capas 24-35 y coda para 36-39), cuantizado después a Q8_0. El cambio relativo de norma por matriz es de entre 0,06 % y 0,37 %.

El adaptador original Looped-DeepSeek fue entrenado por Jason Titus con mlx-stq-trainer y ejecuta las capas 24-35 dos veces por token. El análisis del autor del overlay determinó que la segunda pasada y el módulo de entrada del adaptador no aportan ganancia: todo el beneficio proviene del LoRA de rango 16 sobre las capas 24-39. Al fusionar ese LoRA en los pesos se obtiene la mejora sin el 25 % de penalización en velocidad de decodificación que introduce el bucle. No se dispone de información sobre el dataset de entrenamiento, número de tokens ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto en el modelo base DeepSeek-V4.1-Flash (pipeline text-generation).
- Razonamiento y código heredados del modelo base, aunque el overlay no ha sido evaluado en tareas.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible (los idiomas no están declarados en el repo).
- Capacidad de visión: el modelo base incluye pesos de visión según la model card, pero el overlay no los modifica.
- El overlay en sí no añade capacidades nuevas: solo ajusta la distribución de probabilidad de las capas 24-39 para reducir la NLL.

## Casos de uso

- Investigación sobre fusionado de adaptadores LoRA: el overlay sirve como caso de estudio reproducible de cómo un LoRA de rango 16 puede integrarse en un GGUF cuantizado sin reentrenar, comparando NLL y KL frente al modelo base.
- Evaluación de técnicas de overlays en GGUF: permite medir el impacto de un delta de pesos sobre un modelo MoE ya cuantizado, con métricas de perplejidad y velocidad de decodificación en GPUs de consumo (RTX 3090).
- Despliegue de bajo coste en dos RTX 3090: el autor reporta 34,94 tok/s de decodificación en evaluación y 35,34 tok/s en servidor con el overlay, lo que lo hace viable para prototipos locales de generación de texto.
- Comparación de estrategias de inferencia (bucle vs. overlay): útil para decidir si compensa ejecutar el adaptador original con `--loop` (12,78 tok/s) o el overlay a velocidad nativa (16,99 tok/s en la misma configuración).
- Reproducción de experimentos de cuantización: el script quant/overlay_gguf.py --lora y la verificación byte a byte del cuantizador permiten auditar la metodología en otros modelos.
- Base para adaptadores adicionales: al no tocar expertos enrutados, Engram, MTP ni visión, el overlay puede combinarse conceptualmente con otros ajustes sobre esas partes (aunque el autor indica que solo se carga un overlay a la vez).

## Benchmarks y rendimiento

Mediciones del autor sobre texto web retenido Lucebox 1017 (2 x 1.023 tokens), decodificación teacher-forced contra los top-256 log-probs FP8 de DeepSeek, en dos RTX 3090.

Con colocación de expertos fija (mismos expertos residentes, sin deferral):

| Modelo | NLL | KL vs FP8 | Decode tok/s |
|---|---:|---:|---:|
| T16 | 2,1380 | 0,2046 | 17,05 |
| T16 + este overlay | 2,0653 | 0,1969 | 16,99 |
| T16 + adaptador original (2 pasadas, dsx --loop) | 2,0683 | 0,1952 | 12,78 |

Con ajustes de servido de dsx (expert deferral rank 3, proyecciones Engram FP8, residencia adaptativa):

| Modelo | NLL | KL vs FP8 | Eval decode tok/s | Server tok/s |
|---|---:|---:|---:|---:|
| T16 | 2,1517 | 0,2217 | 34,85 | 35,67 |
| T16 + este overlay | 2,0827 | 0,2149 | 34,94 | 35,34 |

El autor advierte que son medidas de verosimilitud sobre 2.046 tokens de texto web y no miden calidad en tareas. El adaptador original reporta resultados de LiveCodeBench v6 en su propia model card, pero este overlay no ha sido evaluado en tareas.

## Requisitos de hardware

- El overlay pesa 2,75 GB en GGUF y se suma al modelo base T16 (tamaño del repo base no disponible en la información).
- El autor reporta mediciones en dos RTX 3090, por lo que el conjunto es desplegable en GPUs de consumo de 24 GB en configuraciones multi-GPU.
- VRAM total estimada para el modelo base más overlay: no disponible (depende del paquete IQ4_NL Engram y de la colocación de expertos).
- Opciones de despliegue: exclusivamente el servidor dsx (target/release/dsx-server) con el flag --overlay; no se menciona compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: 16,99 tok/s en decodificación con colocación fija y 35,34 tok/s en servidor con ajustes de dsx, según el autor.
- El overlay solo se acepta sobre el paquete por defecto del modelo T16 (IQ4_NL Engram, rama main); dsx lo rechaza sobre cualquier otro modelo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | NLL (texto retenido) | Decode tok/s | Licencia | Formato |
|---|---|---:|---:|---:|---|---|
| T16 (base) | 2.592.079.872 | no disponible | 2,1380 | 17,05 | MIT | GGUF |
| T16 + este overlay | 2.592.079.872 | no disponible | 2,0653 | 16,99 | MIT | GGUF |
| T16 + adaptador Looped (--loop) | 2.592.079.872 | no disponible | 2,0683 | 12,78 | MIT | GGUF + LoRA |

No se dispone de información sobre otros modelos comparables de la misma categoría en la documentación proporcionada.

## Limitaciones y advertencias

- El overlay no es un modelo autónomo: requiere el modelo base lxe/DeepSeek-V4.1-Flash-1017-dsx-t16 y el servidor dsx.
- Solo es compatible con el paquete por defecto (IQ4_NL Engram, rama main); dsx lo rechaza sobre otras variantes.
- Solo se puede cargar un overlay a la vez: no se combina con el overlay uncensored.
- No modifica expertos enrutados, Engram, MTP ni visión, por lo que no altera esas capacidades del modelo base.
- Las métricas publicadas son de verosimilitud (NLL y KL) sobre 2.046 tokens de texto web; no hay evaluación de calidad en tareas (razonamiento, código, matemáticas).
- Riesgo de alucinación y sesgos del modelo base: no documentados en la información disponible.
- Idiomas soportados no declarados; no se puede garantizar cobertura multilingüe.
- Licencia MIT permite uso comercial, pero el aviso de copyright de Jason Titus debe conservarse.
- El repo tiene 0 descargas y 0 likes en el momento de la ficha; es un artefacto reciente y poco validado por la comunidad.

## Enlaces

- Hugging Face del overlay: https://huggingface.co/lxe/DeepSeek-V4.1-Flash-1017-dsx-t16-looped-lora-overlay
- Modelo base T16: https://huggingface.co/lxe/DeepSeek-V4.1-Flash-1017-dsx-t16
- Adaptador original: https://huggingface.co/sliderforthewin/Looped-DeepSeek-V4.1-Flash
- Modelo DeepSeek-V4.1-Flash-1017: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Repositorio dsx: https://github.com/lxe/dsx
- Documentación de overlays: https://github.com/lxe/dsx/blob/main/docs/overlays.md
- Documentación del adaptador Looped: https://github.com/lxe/dsx/blob/main/docs/looped.md
- Script de generación de overlays: https://github.com/lxe/dsx/blob/main/quant/overlay_gguf.py
- Entrenador mlx-stq-trainer: https://github.com/jasontitus/mlx-stq-trainer
