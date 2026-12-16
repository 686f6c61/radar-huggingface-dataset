# atutej/Grug-67B-A2B-DrDoom-DSpark-Drafter

## Resumen

Grug-67B-A2B-DrDoom-DSpark-Drafter es un modelo "drafter" para decodificacion especulativa (speculative decoding) desarrollado por el usuario atutej, disenado especificamente para acelerar la inferencia de la familia de modelos Marin Snowball (Grug-67B-A2B). No es un modelo generativo autonomo, sino un componente auxiliar que propone tokens candidatos que el modelo objetivo verifica en paralelo, reduciendo la latencia de generacion sin alterar la distribucion de salida.

Utiliza el algoritmo DSpark (DFlash backbone, cabeza de Markov y cabeza de confianza) con seis capas Grug, un FFN de 7.936 dimensiones, cinco capas objetivo "tapped" (2, 7, 12, 17 y 22), tamano de bloque de 8 tokens y un vocabulario de borrador de 32.000 tokens. El checkpoint contiene 669,1 M de parametros entrenables (1.161,3 M incluyendo embeddings y cabezas congeladas) y fue entrenado durante 75.834 pasos (aproximadamente 24 horas en 2 nodos GB200, unas 192 GPU-horas) sobre las completions SFT originales de Datakit.

Su relevancia radica en que ofrece una mejora medible de rendimiento en produccion: en prompts held-out de Datakit alcanza una longitud de aceptacion (AL) de 3,29, lo que supone una aceleracion de decodificacion de 2,04x frente a decodificacion plana, y en rollouts de RL reduce el tiempo total un 1,70x. Es un ejemplo practico de como los drafters especulativos entrenados sobre datos del modelo objetivo pueden desplegarse en infraestructura vLLM con configuracion minima.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DSpark (DFlash backbone con cabeza de Markov y cabeza de confianza), 6 capas Grug |
| Parametros totales | 669,1 M entrenables; 1.161,3 M incluyendo embeddings y cabezas congeladas |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens (longitud de secuencia de entrenamiento) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria `speculators`, codigo personalizado) |

Datos adicionales: tamano del repositorio 3,0 GB; 5 capas objetivo tapped (2, 7, 12, 17, 22); tamano de bloque 8; vocabulario de borrador de 32.000 tokens; rango de la cabeza de Markov 1024; FFN 7.936.

## Arquitectura y entrenamiento

El drafter emplea el algoritmo DSpark, que combina un backbone DFlash con una cabeza de Markov (rango 1024) y una cabeza de confianza para predecir multiples tokens por ronda. Toma estados ocultos de cinco capas del modelo objetivo (2, 7, 12, 17 y 22) mas la capa final, que se transmiten en linea mediante vLLM y Mooncake durante el entrenamiento online. El modelo propone hasta 8 tokens por ronda, con un vocabulario de borrador restringido a los 32.000 tokens supervisados mas frecuentes del dataset de entrenamiento.

El entrenamiento se realizo sobre la mezcla SFT de Datakit (las mismas completions con las que se ajusto el modelo objetivo, sin rollouts del modelo objetivo), con longitud de secuencia de 32.768, 12.288 anclas por fila, tasa de aprendizaje 3e-4 y semilla 0. La funcion de perdida combina 0,1 de entropia cruzada y 0,9 de variacion total. El checkpoint publicado corresponde al paso 75.834 de un schedule de una epoca (382.747 pasos) cuya tasa de aprendizaje aun no habia decaido (0,81 del pico), por lo que no esta annealed. El repositorio incluye tambien un checkpoint intermedio en `step37917/` tras las primeras 12 horas (96 GPU-horas).

## Capacidades

- Decodificacion especulativa para modelos de la familia Marin Snowball (Grug-67B-A2B): propone hasta 8 tokens por ronda que el modelo objetivo verifica.
- Reutilizable sin reentrenamiento en varios checkpoints de la familia: Dr. Doom, Merge-Campaign2-DARE-TIES-02 y Marin-Snowball-67B-A2B-v0.1.
- Integracion con vLLM (fork de Marin) mediante `method: dspark`, con metodos de muestreo probabilistico y rechazo estandar.
- Soporte de decodificacion con muestreo (temperature 1) y decodificacion greedy (aunque el muestreo greedy produce menor aceptacion).
- No es un modelo generativo autonomo: no genera texto por si mismo, no soporta tool calling, agentes, vision ni capacidades multilingues propias.

## Casos de uso

- Aceleracion de inferencia en produccion para modelos Grug-67B-A2B: desplegar el drafter junto al modelo objetivo en vLLM con `--speculative-config` para reducir la latencia de generacion hasta 2,04x en prompts cercanos a Datakit.
- Rollouts de RL mas rapidos: en entrenamiento por refuerzo con el preset `learning-medium` de Snowball, el drafter congelado reduce el tiempo total de los updates 2-25 en 1,70x (de 31,2 a 18,4 minutos), lo que abarata iteraciones de RLHF/GRPO.
- Servicio multi-modelo con un unico drafter: al servir Dr. Doom, Merge-Campaign2-DARE-TIES-02 o Marin-Snowball-67B-A2B-v0.1, basta cambiar el nombre del modelo objetivo y mantener el mismo drafter, simplificando la operativa.
- Evaluacion comparativa de checkpoints: usar el drafter congelado como sonda para medir la aceptacion de distintos checkpoints de Snowball en SPEED-Bench y Evalchemy, obteniendo una metrica de calidad de decodificacion.
- Despliegue en infraestructura con GPU Blackwell (GB200): el drafter ocupa 3,0 GB en disco y anade poca memoria al modelo objetivo, siendo adecuado para nodos con memoria abundante donde la latencia de decodificacion es el cuello de botella.
- Investigacion en decodificacion especulativa: el codigo del trainer (`atutej/speculators`, rama `grug-dspark-gate`) y las configuraciones de experimento permiten reproducir y extender el metodo DSpark a otros modelos.

## Benchmarks y rendimiento

Longitud de aceptacion (AL) contando el token bonus; maximo 9 con 8 tokens borrador. Servido en el fork de vLLM de Marin a temperatura 1.

| Objetivo | SPEED-Bench AL | Evalchemy AL |
|---|---|---|
| Dr. Doom | 2,80 | 3,73 |
| Merge-Campaign2-DARE-TIES-02 | 2,75 | 4,12 |
| Marin-Snowball-67B-A2B-v0.1 | 3,10 | 4,25 |

Dr. Doom, nueve tareas de Evalchemy y SPEED-Bench: SPEED-Bench AL 2,80; media de Evalchemy sobre nueve tareas 3,55; prompts held-out de Datakit AL 3,29, equivalente a 2,04x de aceleracion frente a decodificacion plana.

Rollouts de RL (25 updates del preset `learning-medium` de Snowball desde Dr. Doom, drafter congelado, cuatro tokens borrador): 1,70x menos tiempo total en los updates 2-25 (de 31,2 a 18,4 minutos), AL media 2,95.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint pesa 3,0 GB en disco (1.161,3 M de parametros incluyendo embeddings y cabezas congeladas); en precision completa rondaria los 4-5 GB, aunque la cuantizacion no esta documentada.
- GPU recomendadas: el entrenamiento se realizo en 2 nodos GB200 (192 GPU-horas); para inferencia se requiere el fork de vLLM de Marin con soporte de `method: dspark`, orientado a GPUs de datacenter (Blackwell GB200 y similares).
- Cabe en GPU consumer: no disponible; no se documenta soporte para llama.cpp, Ollama ni GPUs consumer.
- Opciones de despliegue: vLLM (fork de Marin, release `marin-vllm-gpu-20260929-39e62869693c`), con configuracion de tensor-parallel 1, data-parallel 4, expert-parallel y `--max-model-len 32768`. Requiere la libreria `speculators` para cargar el `DSparkSpeculatorConfig`.
- Latencia y throughput: aceleracion de 2,04x en decodificacion sobre prompts held-out de Datakit; 1,70x menos tiempo en rollouts de RL. No se publican cifras absolutas de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia |
|---|---|---|---|---|---|
| Grug-67B-A2B-DrDoom-DSpark-Drafter | Drafter DSpark para Grug-67B-A2B | 669,1 M entrenables (1.161,3 M totales) | 32.768 | AL 2,80-3,29 segun tarea y objetivo | Apache-2.0 |
| Drafter generico para Grug-67B-A2B | No disponible | No disponible | No disponible | No disponible | No disponible |
| Drafters especulativos de otras familias (p. ej. EAGLE, Medusa) | No disponible en la informacion proporcionada | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de modelos comparables en la informacion proporcionada; la comparativa se limita a la categoria de drafters especulativos del mismo modelo objetivo.

## Limitaciones y advertencias

- Entrenado y evaluado exclusivamente para la familia Marin Snowball (Grug-67B-A2B); no esta pensado para otros modelos objetivo.
- La longitud de aceptacion cae en prompts alejados de la mezcla Datakit; el blog del autor detalla los resultados por categoria.
- Los resultados provienen de una unica ejecucion de entrenamiento por drafter, evaluada con dos semillas.
- El checkpoint no esta annealed (tasa de aprendizaje al 0,81 del pico), por lo que el rendimiento podria mejorar con un schedule completo.
- Los campos de muestreo (`draft_sample_method`, `rejection_sample_method`) no se almacenan en el checkpoint; vLLM usa por defecto drafting greedy, que da menor aceptacion en decodificacion con muestreo.
- Requiere el fork de vLLM de Marin y la libreria `speculators`; no es compatible con despliegues estandar de vLLM, llama.cpp u Ollama.
- La model card esta marcada como borrador (DRAFT) con elementos pendientes: licencia del objetivo por verificar, nombre final del repositorio y enlaces publicos de W&B y codigo.
- No es un modelo generativo autonomo: no debe usarse como sustituto del modelo objetivo.

## Enlaces

- Hugging Face: https://huggingface.co/atutej/Grug-67B-A2B-DrDoom-DSpark-Drafter
- Modelo objetivo (Dr. Doom): https://huggingface.co/open-athena/Grug-67B-A2B-Datakit-SFT-262K-2026.09.21-dr-doom
- Merge-Campaign2-DARE-TIES-02: https://huggingface.co/open-athena/Grug-67B-A2B-Merge-Campaign2-DARE-TIES-02-2026.10.10
- Marin-Snowball-67B-A2B-v0.1: https://huggingface.co/open-athena/Marin-Snowball-67B-A2B-v0.1
- Paper DSpark: https://arxiv.org/abs/2607.05147
- Fork de vLLM de Marin: https://github.com/marin-community/vllm/releases/tag/marin-vllm-gpu-20260929-39e62869693c
- Trainer (`speculators`): https://github.com/atutej/speculators (rama `grug-dspark-gate`)
- Configuraciones y scripts de evaluacion: https://github.com/atutej/spec-experiments/tree/7840587
- Logs W&B (job 1): https://wandb.ai/atutej/marin_speculator/runs/6wysvo9d
- Logs W&B (job 2): https://wandb.ai/atutej/marin_speculator/runs/rg8h8ins
