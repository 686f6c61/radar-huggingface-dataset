# Arushhh/c1b-judge-lora-sdar30b-b32

## Resumen

`Arushhh/c1b-judge-lora-sdar30b-b32` es un conjunto de adaptadores LoRA publicados por el usuario Arushhh para el modelo base `JetLM/SDAR-30B-A3B-Chat-b32`, un modelo de difusión por bloques (block-diffusion) con arquitectura MoE. Los adaptadores no son un modelo generativo independiente: actúan como un "juez" (judge) que evalúa o puntúa las salidas de un modelo "drafter" más pequeño, en concreto `JetLM/SDAR-1.7B-Chat-b32`. El repositorio contiene múltiples checkpoints intermedios de una misma ejecución de entrenamiento, cada uno con su estado del optimizador, lo que permite reanudar el entrenamiento.

El entrenamiento se realizó sobre un corpus de aproximadamente 1.000 millones de tokens (de ahí "1B-token corpus"), con checkpoints que van desde los 0,50M hasta más de 113M de tokens procesados. Los adaptadores LoRA tienen rango 32 y alpha 64, aplicados a las proyecciones q, k, v, o en las 48 capas del modelo base, además de un flag de draft. Según la model card, el adaptador está "flag-gated" y debe cargarse con `draftalign.adapter.load_adapter`, sin fusionarse nunca con los pesos base.

La relevancia de esta ficha es limitada pero específica: se trata de un artefacto de investigación en fase temprana (phase-1), con cero descargas y un único "like" en el momento de la consulta, orientado a experimentos de alineación de drafters mediante un juez LoRA sobre un modelo de difusión MoE. No es un modelo listo para producción ni un asistente conversacional general.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre modelo base de difusión por bloques (block-diffusion) con MoE; adaptadores en proyecciones q, k, v, o de 48 capas |
| Parametros totales | No disponible (el adaptador LoRA no declara recuento; el modelo base es 30B-A3B según su nombre) |
| Parametros activos | No disponible (el modelo base sugiere ~3B activos por el sufijo A3B) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`adapter.safetensors`), más `adapter_config.json`, `trainer_state.pt` y `trainer_state.json` |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de rango 32 y alpha 64 aplicado sobre las proyecciones de atención q, k, v y o en las 48 capas del modelo base `JetLM/SDAR-30B-A3B-Chat-b32` (commit `c351bbc`, bloque 32), más un flag de draft. El modelo base es un modelo de difusión por bloques con mezcla de expertos, según indican las etiquetas y el nombre. El adaptador se entrena con el script `code/corpus1b/train_c1b.py` del repositorio GitHub `NoviceCoderInfinity/diffusion-moe-general-expert` (rama `phase1-datacorpus`).

El corpus de entrenamiento es el dataset público `Arushhh/c1b-judge-corpus-waveA`. Los checkpoints publicados cubren desde 0,50M hasta más de 113M de tokens vistos (el listado de la model card se corta en `main_128m/roll_00011066`, 113,02M de tokens, step 11066). Cada carpeta incluye estado de AdamW y contador de tokens, lo que permite reanudar con `--resume` / `--continue-from`. No se documentan datos sobre composición del corpus, número total de tokens efectivamente entrenados ni uso de RLHF/DPO.

## Capacidades

- Evaluación (judge) de salidas de un drafter: el adaptador está diseñado para puntuar o validar las generaciones del modelo `JetLM/SDAR-1.7B-Chat-b32`.
- Carga condicionada por flag: debe cargarse con `draftalign.adapter.load_adapter` y no fusionarse con los pesos base.
- Reanudación de entrenamiento: los checkpoints incluyen estado del optimizador y contador de tokens.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión, tool calling, agentes ni multilingüismo para este adaptador.
- No se documenta modo "thinking" ni etiquetas think.

## Casos de uso

- Investigación en alineación de drafters: usar el juez LoRA para puntuar las salidas del drafter de 1.7B y estudiar cómo varía la calidad a lo largo de los checkpoints intermedios.
- Reanudación de experimentos: cargar un checkpoint concreto (`main/final`, `main_128m/roll_00011066`, etc.) y continuar el entrenamiento con `--resume` o `--continue-from` para reproducir curvas de entrenamiento.
- Análisis de curvas de entrenamiento: comparar métricas entre checkpoints de 0,50M y 113M de tokens para estudiar la dinámica de convergencia del juez.
- Evaluación de modelos de difusión MoE: emplear el juez como componente de un pipeline de evaluación automática de modelos block-diffusion.
- Reproducibilidad de experimentos: el repositorio incluye configuración completa (`config.json`) y estado del entrenador, lo que facilita replicar la ejecución.
- Estudio de adaptadores flag-gated: investigar el comportamiento de LoRAs que no deben fusionarse y que dependen de un flag de draft en el modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el adaptador; depende del modelo base de 30B-A3B, que en cuantización de 4 bits requeriría del orden de 15-20 GB, pero este dato no está confirmado en la información proporcionada.
- GPU recomendadas: no disponible.
- ¿Cabe en GPU consumer? No disponible; el modelo base de 30B probablemente requiere GPUs de gama alta o cuantización agresiva, pero no se documenta.
- Opciones de despliegue: no se documentan vLLM, llama.cpp, Ollama ni TGI; la carga debe hacerse mediante `draftalign.adapter.load_adapter`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de la misma categoría (jueces LoRA sobre modelos de difusión MoE).

## Limitaciones y advertencias

- Artefacto de investigación en fase temprana (phase-1), con cero descargas y un único "like"; no apto para producción sin validación adicional.
- El adaptador está flag-gated y no debe fusionarse con los pesos base; fusionarlo puede producir comportamiento incorrecto.
- Depende de una versión concreta del modelo base (`c351bbc`) y del drafter (`2c83c05`); cambios de versión pueden romper la compatibilidad.
- No se documentan sesgos, riesgos de alucinación ni limitaciones idiomáticas del adaptador.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base puede tener sus propias condiciones que deben verificarse por separado.
- El listado de checkpoints de la model card está truncado en la información proporcionada; pueden existir checkpoints adicionales no listados.
- No se documentan requisitos de hardware ni proceso de despliegue en producción.

## Enlaces

- Hugging Face: https://huggingface.co/Arushhh/c1b-judge-lora-sdar30b-b32
- Modelo base: https://huggingface.co/JetLM/SDAR-30B-A3B-Chat-b32
- Drafter: https://huggingface.co/JetLM/SDAR-1.7B-Chat-b32
- Corpus de entrenamiento: https://huggingface.co/datasets/Arushhh/c1b-judge-corpus-waveA
- Repositorio de entrenamiento: https://github.com/NoviceCoderInfinity/diffusion-moe-general-expert
