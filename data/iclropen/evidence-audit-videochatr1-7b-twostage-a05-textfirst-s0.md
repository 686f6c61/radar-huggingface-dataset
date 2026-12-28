# iclropen/evidence-audit-videochatr1-7b-twostage-a05-textfirst-s0

## Resumen

`evidence-audit-videochatr1-7b-twostage-a05-textfirst-s0` es un adaptador LoRA publicado por `iclropen` sobre el modelo base OpenGVLab/VideoChat-R1_7B, orientado a la tarea de video temporal grounding (localización de eventos en vídeo). Forma parte del material de revisión del artículo *Accuracy Is Not Evidence: Measuring and Training Evidence Dependence in Video Temporal Grounding* (ICLR 2027), que propone medir y entrenar la dependencia de la evidencia en lugar de optimizar solo la precisión.

El adaptador se entrena con el objetivo "placebo-controlled" descrito en la sección 4 del artículo, con α = 0.5, partiendo de un adaptador SFT previo (`evidence-audit-videochatr1-7b-sft-textfirst-s0`) y con el texto colocado antes del vídeo. La idea es que el modelo no solo acierte la respuesta, sino que su predicción caiga cuando se edita el evento relevante del vídeo y se mantenga cuando se aplica una edición placebo fuera del evento.

Es relevante porque aborda un problema conocido en modelos de grounding: modelos con alta precisión pueden estar respondiendo a sesgos o atajos en lugar de a la evidencia visual real. El adaptador es pequeño (repositorio de 0,2 GB) y se aplica sobre un VLM de 7B con backbone tipo Qwen2.5-VL, por lo que es desplegable en hardware modesto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre VLM transformer Qwen2.5-VL (modelo base VideoChat-R1_7B) |
| Parametros totales | No disponible (adaptador LoRA de r=16 sobre q/k/v/o y gate/up/down; tamano de repo 0,2 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el entrenamiento usa vídeo a 2 fps, máximo 768 frames) |
| Tipos de cuantizacion | No disponible (el ejemplo de uso emplea bfloat16) |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre OpenGVLab/VideoChat-R1_7B, un modelo de visión-lenguaje basado en Qwen2.5-VL (`Qwen2_5_VLForConditionalGeneration`). El LoRA tiene rango r=16, alpha=32 y dropout 0,05, aplicado a las proyecciones q/k/v/o y gate/up/down. El entrenamiento parte del adaptador `evidence-audit-videochatr1-7b-sft-textfirst-s0`.

El objetivo de entrenamiento es "placebo-controlled" con α = 0.5 y β = 0.1: mantiene la verosimilitud de la respuesta anotada ponderada por α y añade dos márgenes por cada operador de edición: la respuesta anotada debe ser más probable en el vídeo limpio y en un vídeo con edición placebo fuera del evento que en el vídeo con el evento editado. Un término hinge acota la caída bajo la edición placebo a `1.25 × caída de referencia + 0.10`. Los operadores de edición son swap, mask, blur, tshift y shuffle (dos por ejemplo), con pesos Group-DRO.

Datos de entrenamiento: 2.400 pares del split de entrenamiento de Charades-STA, 300 pasos de optimizador, acumulación de gradiente 8, learning rate 5e-6, semilla 0. El vídeo se introduce a 2 fps con un máximo de 768 frames, plantilla de prompt `vchat` y orden texto primero, vídeo después.

## Capacidades

- Localización temporal de eventos en vídeo (video temporal grounding) sobre el dominio de Charades-STA.
- Razonamiento dependiente de evidencia: el entrenamiento busca que la predicción caiga ante ediciones del evento relevante.
- Capacidades heredadas del modelo base VideoChat-R1_7B (visión-lenguaje general sobre vídeo), sujetas al adaptador.
- No se documentan capacidades específicas de tool calling, agentes o multilingüismo en la información disponible.

## Casos de uso

- Evaluación de robustez en video temporal grounding: usar el adaptador junto con los scripts del repositorio de código para auditar si un modelo responde a la evidencia o a atajos, aplicando operadores de edición y midiendo la caída de verosimilitud.
- Investigación en dependencia de evidencia: reproducir la Tabla 10 del artículo y comparar el adaptador con el modelo base y con el adaptador SFT previo.
- Búsqueda de momentos en vídeo: localizar el intervalo temporal de una acción descrita en texto, aprovechando el entrenamiento en Charades-STA.
- Detección de modelos "poco fiables": integrar el adaptador como referencia en experimentos que midan cuánto depende la predicción de la evidencia real frente a placebo.
- Prototipado académico sobre vídeo: experimentos con VLM de 7B y LoRA, con requisitos de hardware moderados (repositorio de 0,2 GB más el modelo base).
- Validación de pipelines de anotación temporal: comparar las predicciones del adaptador con anotaciones de eventos para identificar casos donde el modelo usa contexto fuera del evento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El artículo indica que el adaptador aparece en la Tabla 10, pero los números no se incluyen en la model card.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el adaptador pesa 0,2 GB y el modelo base es un VLM de 7B, que en bfloat16 requiere del orden de 15-16 GB de VRAM solo para pesos, más activaciones (estimación orientativa, no confirmada por el autor).
- GPU recomendadas: no disponibles; con el modelo base de 7B son razonables A100/H100 para evaluación a escala y RTX 4090 (24 GB) para inferencia en bfloat16.
- Cabe en GPU de consumo: previsiblemente en GPUs de 24 GB o más con el modelo base en 16 bits; no confirmado.
- Despliegue: el ejemplo usa `transformers` 5.x (probado 5.12.1) con `peft` 0.19.1 o posterior y `qwen-vl-utils`. No se documentan vLLM, llama.cpp, Ollama ni TGI para el adaptador PEFT.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| evidence-audit-videochatr1-7b-twostage-a05-textfirst-s0 | LoRA sobre 7B | No disponible | No disponible | Apache-2.0 | HF (`iclropen`) |
| OpenGVLab/VideoChat-R1_7B (base) | 7B | No disponible | No disponible | No disponible en esta ficha | HF (`OpenGVLab`) |
| evidence-audit-videochatr1-7b-sft-textfirst-s0 (adaptador inicial) | LoRA sobre 7B | No disponible | No disponible | No disponible en esta ficha | No disponible |

No se dispone de resultados numéricos para comparar rendimiento entre ellos en la información proporcionada.

## Limitaciones y advertencias

- El adaptador está entrenado solo con 2.400 pares de Charades-STA y 300 pasos de optimizador; su dominio y cobertura son limitados.
- Requiere `transformers` 5.x (probado 5.12.1) y `peft` 0.19.1 o posterior. Cargar el adaptador con transformers 4.51 no da error pero deja los pesos LoRA sin usar; el autor indica usar `tools/check_lora_keys.py` para verificarlo.
- El orden texto-primero-vídeo y la plantilla `vchat` forman parte del entrenamiento; usarlos de otra forma puede degradar el comportamiento.
- Riesgo de alucinación no cuantificado en la información disponible.
- Idiomas soportados no documentados.
- Licencia del modelo base no indicada en la información disponible; la del adaptador es Apache-2.0.
- Publicado como copia anónima para revisión de ICLR 2027; el repositorio se mantiene sin cambios como parte de la release de revisión.
- No se documentan garantías de uso comercial más allá de la licencia indicada.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/iclropen/evidence-audit-videochatr1-7b-twostage-a05-textfirst-s0
- Modelo base: https://huggingface.co/OpenGVLab/VideoChat-R1_7B
- Paper: https://arxiv.org/abs/2611.30320
- Código: https://github.com/jinzijie-bupt/Accuracy-Is-Not-Evidence
- Modelos y datos alternativos: https://huggingface.co/jinzijie-bupt
- Project page: https://jinzijie-bupt.github.io/Accuracy-Is-Not-Evidence/
- Repositorio de código y scripts (HF): https://huggingface.co/iclropen/evidence-audit-code
