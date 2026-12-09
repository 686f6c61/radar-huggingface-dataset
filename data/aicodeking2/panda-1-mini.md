# aicodeking2/panda-1-mini

## Resumen

Panda-1-Mini es un ajuste fino del modelo base thinkingmachines/Inkling-2-Mini, desarrollado por aicodeking2 (Bambooed / Panda Models), orientado a la reescritura de texto con estilo humano, la escritura breve, el registro adaptativo y el chat de acompanamiento. El modelo parte de Inkling-2-Mini y se alinea mediante SMPO (una variante de optimizacion por preferencias), con el objetivo de producir textos que suenen mas naturales y menos "artificiales" que los del modelo base, especialmente en tareas de reescritura y generacion creativa corta.

El repositorio contiene dos artefactos: en la raiz, los pesos fusionados en bf16 listos para vLLM o transformers (no requiere el modelo base); y en el subdirectorio `adapter/`, el adaptador LoRA original para aplicarlo sobre Inkling-2-Mini. El modelo tiene 26.388.646.440 parametros (unos 26,4 mil millones) y un tamano de repositorio de 19,6 GB.

Es relevante ahora porque aborda un nicho concreto: la generacion de texto con registro humano y la escritura creativa corta, un area donde los modelos base suelen producir salidas mas largas y con mayor "slop" (artificialidad). No obstante, sus propios benchmarks muestran un compromiso claro: mejora el estilo y el registro a costa de una peor preservacion del significado en algunos conjuntos de evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Inkling-2-Mini); ajuste LoRA sobre la torre de texto (`self_attn`) |
| Parametros totales | 26.388.646.440 (26,4 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la model card; el quickstart sugiere `--max-model-len 8192` |
| Tipos de cuantizacion | 8-bit (tag `modelopt`); pesos fusionados en bf16; adaptador LoRA |
| Idiomas soportados | ingles (en) |
| Licencia | MIT con atribucion de modelo y pesos (`mit-attribution-panda`), sujeta ademas a la licencia de Inkling-2-Mini |
| Formato de pesos | safetensors (bf16 fusionado en la raiz); adaptador LoRA en `adapter/` |

## Arquitectura y entrenamiento

Panda-1-Mini se construye sobre thinkingmachines/Inkling-2-Mini mediante un adaptador LoRA con `r=64`, `alpha=128`, dropout 0.0, aplicado unicamente a las capas `self_attn` de la torre de texto. El objetivo de alineacion es SMPO con `beta=0.70` y `target_margin=0.25` (programado desde 0.10), con `chosen_sft_ratio=1.0`. El entrenamiento uso `lr=1.5e-5`, una epoca y `max_length=4096`.

Los datos de entrenamiento son pares de preferencia por destilacion de la familia Panda-1 (conjunto `panda1_mini`). El resultado se distribuye como pesos fusionados en bf16 (listos para vLLM o transformers sin necesidad del modelo base) y tambien como adaptador LoRA para aplicarlo sobre Inkling-2-Mini con PEFT. No se detalla en la informacion disponible la composicion exacta del dataset ni el numero de tokens de entrenamiento.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline `text-generation`, `conversational`).
- Reescritura de texto con estilo humano-natural (objetivo principal del ajuste).
- Escritura creativa breve y escritura corta.
- Registro adaptativo: ajusta el tono segun el contexto (evaluado en suites de "adaptive EQ" y "wit companion").
- Chat de acompanamiento (companion chat).
- Soporte de plantilla de chat (`apply_chat_template`) e integracion con la API compatible de OpenAI via vLLM.
- Capacidad multimodal declarada en los tags (`image-text-to-text`), aunque la model card se centra en texto y no detalla el uso de vision.
- Idiomas: solo ingles declarado.

## Casos de uso

- Reescritura de contenido para marketing y blogs: el modelo transforma borradores en textos con registro mas natural, aprovechando su ventaja en "human rewrite score" (81,273 frente a 3,429 en heldout100).
- Generacion de textos cortos para redes sociales y mensajeria: su tendencia a salidas breves (media de 41,4 palabras frente a 598,4 del base) encaja en formatos de mensaje corto.
- Asistencia de escritura creativa: relatos breves, dialogos y textos de tono ligero, con un "mean slop" de 0,0050 (frente a 0,0501 del base).
- Chat de acompanamiento y asistente conversacional: registros adaptativos con tasa de acierto de 1,000 en adaptive EQ y 0,792 en wit companion.
- Ajuste de tono en atencion al cliente: reescritura de respuestas para que suenen mas humanas y empaticas, manteniendo el registro adecuado.
- Prototipado rapido con vLLM: despliegue mediante `vllm serve` con nombre de modelo servido y consumo via cliente compatible con OpenAI.
- Experimentacion con adaptadores LoRA: aplicacion del adaptador sobre Inkling-2-Mini con PEFT para estudiar el efecto del ajuste SMPO.

## Benchmarks y rendimiento

Resultados verificados de la model card (reescritura con semillas 42/43/44, temperatura 0,85; otras suites con semilla 42; evaluado como modelo fusionado):

| Suite | Metrica | Panda-1-Mini | Base Inkling-2-Mini |
|---|---|---|---|
| frozen20 | human rewrite score | 13,213 | 0,804 |
| frozen20 | NLI pass rate | 0,183 | 0,767 |
| heldout100 | human rewrite score | 81,273 | 3,429 |
| heldout100 | NLI pass rate | 0,940 | 0,840 |
| universal writing (20) | mean slop (menor es mejor) | 0,0050 | 0,0501 |
| adaptive EQ (30) | register pass rate | 1,000 | 0,833 |
| wit companion (24) | register pass rate | 0,792 | 0,708 |
| Panda identity (20) | overall pass rate | 0,800 | 0,400 |
| long context (16) | overall pass rate | 0,750 | 0,438 |

No hay resultados de Pangram para este modelo (0 elementos puntuados en `pangram_panda1_family_4models.json`).

## Requisitos de hardware

- VRAM estimada para inferencia: con 26,4 mil millones de parametros en bf16, se requieren aproximadamente 53 GB de VRAM solo para pesos; en 8-bit, alrededor de 27 GB; en cuantizaciones de 4 bits (no confirmadas para este modelo) rondaria los 14-16 GB.
- GPU recomendadas: para bf16, A100 80 GB o H100; para 8-bit, A100 40 GB o H100. En consumer GPU, una RTX 4090 (24 GB) no admite bf16 completo, y en 8-bit queda muy justa.
- Cabe en consumer GPU solo con cuantizacion agresiva (4 bits), no documentada en la model card.
- Opciones de despliegue: vLLM (`vllm serve aicodeking2/panda-1-mini --served-model-name panda-1-mini --max-model-len 8192`), transformers con `AutoModelForCausalLM`, y PEFT para el adaptador LoRA sobre el modelo base.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Panda-1-Mini | 26,4 mil millones | no disponible (quickstart 8192) | Reescritura humano-natural, escritura creativa | MIT con atribucion (`mit-attribution-panda`) | Hugging Face (aicodeking2/panda-1-mini) |
| Inkling-2-Mini (base) | no disponible | no disponible | Modelo base generalista | Licencia de thinkingmachines | Hugging Face (thinkingmachines/Inkling-2-Mini) |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

La model card solo proporciona comparacion directa con su modelo base; no se identifican en la informacion disponible otras alternativas comparables de la misma categoria.

## Limitaciones y advertencias

- Debil preservacion del significado en frozen20: NLI pass rate de 0,183 frente a 0,767 del base, con human rewrite score bajo (13,213). Usar Panda-1 cuando la fidelidad de la reescritura sea critica.
- Salidas mucho mas cortas que el base: media de 41,4 palabras frente a 598,4 en universal writing.
- Caida en recuperacion de aguja en contexto largo (0,750 frente a 1,000 del base), aunque la tasa global de acierto suba.
- Sin resultados de Pangram; conjuntos de evaluacion pequenos.
- Solo ingles: no soporta otros idiomas de forma declarada.
- Hereda los sesgos del modelo base.
- Licencia restrictiva en la practica: el uso publico, derivados, fusiones o cuantizaciones deben nombrar visiblemente Panda-1-Mini y enlazar a la pagina de Hugging Face y a bambooed.ai, ademas de cumplir la licencia de Inkling-2-Mini.
- Riesgo de alucinacion no cuantificado en la informacion disponible.
- La capacidad multimodal (`image-text-to-text`) aparece en los tags pero no se documenta su uso; conviene verificarla antes de emplearla en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aicodeking2/panda-1-mini
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Sitio web del autor: https://bambooed.ai
- Licencia: LICENSE (incluido en el repositorio)
