# atutej/Grug-67B-A2B-DrDoom-DSpark-Drafter

## Resumen

Grug-67B-A2B-DrDoom-DSpark-Drafter es un modelo borrador (drafter) para decodificación especulativa, publicado por el usuario atutej, diseñado específicamente para acelerar la inferencia de la familia Marin Snowball (Grug-67B-A2B). No es un modelo generativo independiente: su función es proponer tokens candidatos que el modelo objetivo verifica, reduciendo la latencia de decodificación sin alterar la distribución de salida. Utiliza el algoritmo DSpark (DFlash backbone, cabeza de Markov y cabeza de confianza) y propone bloques de ocho tokens por ronda.

El modelo se entrenó sobre las completions SFT originales del mixture Datakit, tomando estados ocultos del checkpoint objetivo Dr. Doom (capas 2, 7, 12, 17 y 22, más la capa final). Consta de seis capas Grug con FFN de 7.936 unidades y una cabeza de Markov de rango 1.024, con un vocabulario de borrador de 32.000 tokens. El coste de entrenamiento fue de 75.834 pasos, unas 24 horas en dos nodos GB200 (192 GPU-hours).

Su relevancia radica en que permite obtener aceleraciones de decodificación de aproximadamente 2,04x sobre decodificación plana en prompts retenidos de Datakit, con una longitud de aceptación media de 3,29, y de hasta 3,10 en SPEED-Bench según el checkpoint objetivo. Es un componente de infraestructura más que un modelo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DSpark (DFlash backbone, cabeza de Markov, cabeza de confianza); 6 capas Grug, FFN 7.936, 5 capas objetivo muestreadas (2, 7, 12, 17, 22), block size 8 |
| Parametros totales | 669,1M entrenables; 1.161,3M incluyendo embedding y cabezas congeladas (751.156.225 según metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | 32.768 tokens (longitud de secuencia de entrenamiento) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | openmdw-1.1 (OpenMDW License Agreement v1.1) |
| Formato de pesos | safetensors (librería `speculators`, con `custom_code` y `DSparkSpeculatorConfig` en `config.py`) |

## Arquitectura y entrenamiento

El drafter emplea el algoritmo DSpark descrito en el paper de Cheng et al. (2026), con un backbone DFlash de seis capas Grug, una cabeza de Markov de rango 1.024 y una cabeza de confianza. Toma estados ocultos de las capas 2, 7, 12, 17 y 22 del modelo objetivo más la capa final, y propone ocho tokens por ronda con un vocabulario de borrador de 32.000 tokens (los 32.000 tokens supervisados más frecuentes del mixture Datakit).

El entrenamiento fue online, con los estados ocultos del objetivo transmitidos por vLLM a través de Mooncake. La función de pérdida combina 0,1 de entropía cruzada y 0,9 de variación total. Se usó longitud de secuencia de 32.768, 12.288 anclas por fila, learning rate de 3e-4 y semilla 0. El checkpoint publicado corresponde al paso 75.834 de un esquema de una época (382.747 pasos); el learning rate aún no había decaído (0,81 de su pico), por lo que no está annealed. El repositorio incluye además `step37917/`, el checkpoint tras las primeras 12 horas (96 GPU-hours).

## Capacidades

- Propuesta de tokens para decodificación especulativa: genera hasta ocho tokens candidatos por ronda que el modelo objetivo verifica.
- Aceleración de inferencia: 2,04x de speedup sobre decodificación plana en prompts retenidos de Datakit (AL 3,29).
- Compatibilidad con múltiples checkpoints objetivo de la familia Snowball: Dr. Doom, Merge-Campaign2-DARE-TIES-02 y Marin-Snowball-67B-A2B-v0.1, sin reentrenamiento.
- Soporte de muestreo probabilístico y rechazo estándar mediante `draft_sample_method: probabilistic` y `rejection_sample_method: standard` en la configuración de vLLM.
- Aceleración de rollouts de RL: 1,70x menos tiempo total en las actualizaciones 2-25 del preset `learning-medium` de Snowball (de 31,2 a 18,4 minutos).
- No es un modelo de propósito general: no genera texto final, no razona, no hace tool calling ni tiene capacidades multilingües propias.

## Casos de uso

- Servicio de inferencia de baja latencia con Marin Snowball: configurando el drafter en vLLM con `method: dspark` y `num_speculative_tokens: 8`, se reduce la latencia de decodificación del modelo objetivo en torno a un factor 2 en prompts cercanos al dominio Datakit.
- Rollouts de RL y generación sintética masiva: el drafter acelera la generación de trayectorias del modelo objetivo, como demuestra el experimento con el preset `learning-medium` de Snowball (1,70x menos tiempo en las actualizaciones 2-25).
- Evaluación de checkpoints de la familia Snowball: al ser un drafter congelado que sirve para Dr. Doom, Merge-Campaign2-DARE-TIES-02 y Marin-Snowball-67B-A2B-v0.1, permite acelerar benchmarks (Evalchemy, SPEED-Bench) sobre distintos puntos de control sin reentrenar el borrador.
- Despliegue de asistentes conversacionales sobre el modelo objetivo: en escenarios de chat con respuestas largas y temperatura 1, el drafter mantiene longitudes de aceptación de 2,75-3,10 según el checkpoint, reduciendo el coste por token generado.
- Investigación en decodificación especulativa: sirve como referencia reproducible para estudiar el efecto de DSpark, la selección de capas objetivo y el tamaño de bloque en modelos open-data, con código y logs públicos.
- Integración en pipelines de serving con vLLM: el fork de Marin soporta `method: dspark` y permite servir el modelo objetivo con `--data-parallel-size 4` y `--enable-expert-parallel`, usando el drafter como configuración especulativa adicional.

## Benchmarks y rendimiento

Longitud de aceptación (AL) contando el token bonus; el máximo es 9 con ocho tokens borrador. Servido en el fork de vLLM de Marin a temperatura 1.

| Objetivo | SPEED-Bench AL | Evalchemy AL |
|---|---|---|
| Dr. Doom | 2,80 | 3,55 |
| Merge-Campaign2-DARE-TIES-02 | 2,75 | 3,97 |
| Marin-Snowball-67B-A2B-v0.1 | 3,10 | 4,05 |

Dr. Doom, nueve tareas de Evalchemy y SPEED-Bench: SPEED-Bench AL 2,80; media de Evalchemy en nueve tareas 3,55; prompts retenidos de Datakit AL 3,29, con 2,04x de speedup sobre decodificación plana.

Rollouts de RL (25 actualizaciones del preset `learning-medium` de Snowball desde Dr. Doom, drafter congelado, cuatro tokens borrador): 1,70x menos tiempo total en las actualizaciones 2-25 (de 31,2 a 18,4 minutos), AL media 2,95.

## Requisitos de hardware

- VRAM para el drafter: no disponible de forma explícita; el tamaño del repositorio es de 3,0 GB, lo que da una cota inferior aproximada para pesos en safetensors.
- VRAM para el modelo objetivo: no disponible en la información proporcionada; el objetivo es un modelo Grug-67B-A2B (67B con arquitectura A2B), por lo que requiere despliegue multi-GPU.
- GPU recomendadas: el entrenamiento se realizó en dos nodos GB200 (192 GPU-hours); para inferencia se documenta el uso de vLLM con `--tensor-parallel-size 1 --data-parallel-size 4 --enable-expert-parallel`, lo que implica al menos cuatro GPUs para el objetivo.
- Cabe en GPU consumer: no disponible; el tamaño del objetivo (67B) lo descarta en configuraciones de una sola GPU consumer.
- Opciones de despliegue: fork de vLLM de Marin (`marin-vllm-gpu-20260929-39e62869693c`) con soporte de `method: dspark`; requiere la librería `speculators` instalada para resolver `DSparkSpeculatorConfig`.
- Latencia y throughput: 2,04x de speedup sobre decodificación plana en prompts retenidos de Datakit; 1,70x menos tiempo en rollouts de RL. No se publican valores absolutos de tokens por segundo.

## Comparativa con modelos similares

No se han publicado en la información disponible datos de otros drafters comparables de la misma familia o con el mismo algoritmo DSpark. Como referencia cualitativa, los drafters especulativos convencionales (por ejemplo, basados en EAGLE o Medusa) suelen ser modelos pequeños de una o varias capas acoplados a un objetivo concreto; este drafter se distingue por su backbone de seis capas Grug, su cabeza de Markov de rango 1.024 y su reutilización entre tres checkpoints de la familia Snowball. No hay cifras comparativas disponibles.

## Limitaciones y advertencias

- Entrenado y evaluado exclusivamente para la familia Marin Snowball (Grug-67B-A2B); no está pensado para otros modelos objetivo.
- La longitud de aceptación cae en prompts alejados del mixture Datakit; el blog del autor detalla los resultados por categoría.
- Los resultados provienen de un único entrenamiento por drafter, evaluados con dos semillas.
- El checkpoint publicado no está annealed: es el paso 75.834 de un esquema de 382.747 pasos con el learning rate aún al 0,81 de su pico.
- Los campos de muestreo (`draft_sample_method`, `rejection_sample_method`) no están almacenados en el checkpoint; vLLM usa por defecto drafting greedy, que da menor aceptación en decodificación muestreada.
- Requiere el fork de vLLM de Marin y la librería `speculators`; no funciona con vLLM estándar ni con llama.cpp, Ollama o TGI según la información disponible.
- Licencia OpenMDW 1.1 heredada del modelo objetivo; deben revisarse sus términos para uso comercial.
- No es un modelo de propósito general: no debe usarse para generación directa, razonamiento, código ni tareas multilingües.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/atutej/Grug-67B-A2B-DrDoom-DSpark-Drafter
- Modelo objetivo Dr. Doom: https://huggingface.co/open-athena/Grug-67B-A2B-Datakit-SFT-262K-2026.09.21-dr-doom
- Merge-Campaign2-DARE-TIES-02: https://huggingface.co/open-athena/Grug-67B-A2B-Merge-Campaign2-DARE-TIES-02-2026.10.10
- Marin-Snowball-67B-A2B-v0.1: https://huggingface.co/open-athena/Marin-Snowball-67B-A2B-v0.1
- Paper DSpark: https://arxiv.org/abs/2607.05147
- Blog del autor: https://atutej.github.io/blog/closer-look-speculative-decoding.html
- Fork de vLLM de Marin: https://github.com/marin-community/vllm/releases/tag/marin-vllm-gpu-20260929-39e62869693c
- Trainer: https://github.com/atutej/speculators (rama `grug-dspark-gate`)
- Experimentos y evaluación: https://github.com/atutej/spec-experiments/tree/7840587
- Logs de Weights & Biases: https://wandb.ai/atutej/marin_speculator/runs/6wysvo9d y https://wandb.ai/atutej/marin_speculator/runs/rg8h8ins
- Licencia OpenMDW 1.1: https://huggingface.co/open-athena/Grug-67B-A2B-Datakit-SFT-262K-2026.09.21-dr-doom/blob/main/LICENSE
