# JKU7/Inkling-2-Mini-colombia-tax-expert-lora

## Resumen

Inkling-2-Mini-colombia-tax-expert-lora es un adaptador LoRA sobre el modelo base thinkingmachines/Inkling-2-Mini, desarrollado por JKU7 para la competición White Circle Halo (pista de post-entrenamiento `ft-inkling`). Su propósito es explicar en castellano las reglas fiscales colombianas (IVA, retención en la fuente, renta de personas naturales y valores de la UVT para 2024-2026) citando el artículo correspondiente del Estatuto Tributario. El adaptador se entrena sobre el conjunto JKU7/colombia-tax-sft-es, compuesto por 618 filas.

El adaptador combina LoRA agrupado nativo sobre cada proyección de experto del modelo MoE (`gate_up_proj` y `down_proj`, con tensores `lora_A [E, in, r]` y `lora_B [E, r, out]`) y LoRA PEFT sobre la salida de atención (`o_proj.linear`), con rango 16 y alpha 32. Se entrenó con Halo 1.3.0 sobre una única GPU H200. El repositorio ocupa 0,8 GB y se distribuye bajo licencia Apache 2.0.

Su relevancia es doble: por un lado, demuestra una técnica de ajuste fino sobre las proyecciones de expertos de un MoE, algo que las herramientas PEFT estándar no cubren; por otro, aporta una evaluación cuantitativa honesta con tres semillas y una regla de corrección estricta, mostrando una mejora de precisión media de 0,3267 (base) a 0,4044 (adaptador fusionado en memoria) en 150 preguntas fiscales colombianas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre modelo base MoE (thinkingmachines/Inkling-2-Mini); adaptador con LoRA agrupado por experto + LoRA PEFT en `o_proj` |
| Parametros totales | no disponible (el adaptador ocupa 0,8 GB en el repo) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos del adaptador en safetensors; el modelo base admite las cuantizaciones que soporte su ecosistema) |
| Idiomas soportados | es (castellano) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador LoRA sin fusionar; `peft_type: LORA_WITH_EP_EXPERT_LORA`) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre un modelo base de arquitectura MoE (Inkling-2-Mini, de Thinking Machines), en la revisión `fcd43a4241eb71e9f56f5f4d4bb125438cc613d9`. La innovación técnica principal es el uso de LoRA agrupado nativo sobre cada proyección de experto: los tensores `lora_A` tienen forma `[E, in, r]` y los `lora_B` forma `[E, r, out]`, donde E es el número de expertos. Además, se aplica un LoRA PEFT convencional sobre la proyección de salida de atención (`o_proj.linear`). El rango es 16 y alpha 32.

El entrenamiento se realizó con Halo 1.3.0 sobre una GPU H200, usando el dataset JKU7/colombia-tax-sft-es (618 filas) durante 4 épocas. La fusión de los pesos requiere un procedimiento especial: `PeftModel.from_pretrained` no puede cargar la mitad de expertos, y el merge en streaming de Halo rechaza los tensores de experto de Inkling-2-Mini. El autor proporciona `colombia_tax/eval/fusionar_expertos.py`, que aplica en memoria la aritmética del fold `merge_expert_lora_on_save` de Halo: `W += (alpha/r * A @ B)^T` por experto en fp32 y luego bf16, y `W += alpha/r * B @ A` en `o_proj`. No se documenta el uso de RLHF o DPO; el ajuste es supervisado (SFT) sobre el dataset citado.

## Capacidades

- Explicación de reglas fiscales colombianas en castellano: IVA, retención en la fuente, renta de personas naturales y valores de la UVT para 2024-2026.
- Citación del artículo del Estatuto Tributario correspondiente a cada regla explicada.
- Recuperación de cifras, números de artículo y valores de UVT (la mejora medida se concentra en este aspecto).
- Generación de texto en castellano; no se documentan capacidades multilingües adicionales.
- No se documenta soporte de tool calling, function calling ni comportamiento agéntico multi-paso en la información disponible.
- No se documenta modo thinking en la evaluación: las respuestas se midieron sin el bloque de razonamiento del modelo.
- No se documentan capacidades de visión ni audio.

## Casos de uso

- Asistencia a contribuyentes: el adaptador puede responder en castellano preguntas sobre IVA, retención en la fuente y renta de personas naturales citando el artículo del Estatuto Tributario, lo que facilita la verificación de la respuesta por parte del usuario.
- Herramienta de consulta para contadores: integrado en un asistente interno, permite resolver dudas sobre valores de UVT 2024-2026 y la norma aplicable, reduciendo el tiempo de búsqueda manual en el ET.
- Generación de borradores explicativos: a partir de una pregunta del cliente, el modelo redacta una explicación de la regla fiscal con la referencia normativa, que el profesional revisa antes de entregar.
- Formación y onboarding: uso en entornos de capacitación para practicantes de contabilidad que necesitan repasar la aplicación de retenciones y renta con ejemplos y base legal.
- Clasificación y enrutado de consultas fiscales: el modelo puede identificar el tema (IVA, retención, renta, UVT) y el artículo relevante, sirviendo como primer paso en un pipeline de atención tributaria.
- Evaluación comparativa de técnicas de ajuste: el adaptador y su script de evaluación (`evaluar.py`, `recalificar.py`) sirven como referencia reproducible para investigar LoRA sobre proyecciones de expertos en modelos MoE.
- Prototipos de consultoría fiscal automatizada: dado su tamaño de adaptador (0,8 GB) y licencia Apache 2.0, es adecuado para experimentar en entornos de investigación sin coste de licencia.

## Benchmarks y rendimiento

Evaluación sobre 150 preguntas fiscales colombianas, 3 semillas por modelo, muestreo con temperatura 0,7 y top_p 0,95, respuestas sin bloque de razonamiento. La corrección es por código: se puntúa la cifra, letra de opción o número de artículo en la línea final; una respuesta cuyas líneas finales se contradicen cuenta como incorrecta (regla vigente desde 2026-12-06).

| Modelo | Precisión media | Semillas |
|---|---|---|
| Inkling-2-Mini (base) | 0,3267 | 0,3333 / 0,3133 / 0,3333 |
| Attention LoRA r16, 3 épocas | 0,3333 | 0,3333 / 0,3333 / 0,3333 |
| Attention LoRA r64, 4 épocas | 0,2933 | 0,2933 / 0,2867 / 0,3000 |
| Este adaptador (expertos + o_proj, r16, 4 épocas), fusionado en memoria | 0,4044 | 0,3867 / 0,4200 / 0,4067 |
| Este adaptador, checkpoint fusionado por Halo al guardar | 0,4022 | 0,3800 / 0,4067 / 0,4200 |

Desglose por categoría (adaptador frente a base): cálculo empeora de 0,2593 a 0,2222; IVA baja ligeramente de 0,3472 a 0,3403; opción múltiple no mejora (0,8333 a 0,825). Bajo la regla de corrección anterior, el adaptador final obtenía 0,4244 (0,4067 / 0,4400 / 0,4267); el modelo base no cambió. El autor advierte que la comparación con los runs de solo atención cambia dos factores a la vez (se añade LoRA de expertos y la atención LoRA pasa a solo `o_proj`), por lo que la ganancia no es atribuible únicamente a los expertos.

## Requisitos de hardware

- El adaptador pesa 0,8 GB en safetensors; la VRAM total depende del modelo base Inkling-2-Mini, cuyo tamaño no se detalla en la información disponible.
- El entrenamiento se realizó en una GPU H200 (una unidad), según la model card.
- No se especifican requisitos de VRAM para inferencia del modelo base ni si cabe en GPU de consumo (RTX 4090, etc.); dato no disponible.
- Despliegue: la fusión del adaptador requiere el contenedor Halo (`public.ecr.aws/whitecircle/halo:hopper-1.3.0`) y el script `colombia_tax/eval/fusionar_expertos.py`; `PeftModel.from_pretrained` no puede cargar la mitad de expertos y el merge en streaming de Halo rechaza los tensores de experto del base.
- El modelo base se carga con `halo.checkpoint.tools.bf16_conversion.load_model` en `causal_lm`, dtype bfloat16 y `device_map="cuda"`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Precisión en la tarea | Licencia |
|---|---|---|---|---|---|
| Este adaptador (expertos + o_proj, r16, 4 épocas) | LoRA sobre MoE | no disponible | no disponible | 0,4044 | apache-2.0 |
| Inkling-2-Mini (base) | MoE | no disponible | no disponible | 0,3267 | no disponible |
| Attention LoRA r16, 3 épocas | LoRA solo atención | no disponible | no disponible | 0,3333 | no disponible |
| Attention LoRA r64, 4 épocas | LoRA solo atención | no disponible | no disponible | 0,2933 | no disponible |

No se dispone de datos de otros adaptadores fiscales comparables ni de modelos especializados en fiscalidad colombiana en la información proporcionada.

## Limitaciones y advertencias

- No es asesoramiento fiscal profesional: explica la regla y cita el artículo, pero no sustituye a un contador o abogado tributario.
- Cobertura limitada a los temas entrenados (IVA, retención en la fuente, renta de personas naturales y UVT 2024-2026), con las cifras del texto del ET consultado para 2026.
- El cálculo empeora respecto al base (0,2593 a 0,2222) y la precisión en IVA baja ligeramente (0,3472 a 0,3403); la opción múltiple no mejora (0,8333 a 0,825).
- La ganancia medida se concentra en la recuperación de cifras, números de artículo y valores de UVT, no en el razonamiento aritmético.
- Las respuestas se evaluaron sin el bloque de razonamiento del modelo; el comportamiento con thinking activado no está medido.
- La comparación con los runs de solo atención introduce dos cambios simultáneos, por lo que no aísla el efecto del LoRA de expertos.
- La fusión requiere un procedimiento manual en memoria; las herramientas estándar (PEFT, merge en streaming de Halo) no cargan los tensores de experto correctamente.
- Riesgo de alucinación en cifras y referencias normativas: la evaluación estricta contabiliza como incorrectas las respuestas con líneas finales contradictorias, y el autor detectó 9 respuestas del modelo final con esa contradicción.
- Solo se documenta soporte de castellano; no hay datos sobre otros idiomas.
- Licencia Apache 2.0 en el adaptador; las condiciones del modelo base deben verificarse por separado (no disponibles en la información proporcionada).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/JKU7/Inkling-2-Mini-colombia-tax-expert-lora
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Dataset de entrenamiento: https://huggingface.co/datasets/JKU7/colombia-tax-sft-es
- Repositorio de Halo: https://github.com/whitecircle/halo
