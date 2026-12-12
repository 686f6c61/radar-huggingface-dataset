# marifbrohi/wbw-qwen25-lora-mitigation

## Resumen

`marifbrohi/wbw-qwen25-lora-mitigation` es un adaptador LoRA de rango 16 (PEFT) publicado como artefacto de investigación sobre mitigación de sicofancia. Se monta sobre el modelo base Qwen/Qwen2.5-7B-Instruct y ha sido desarrollado por Muhammad Arif y Akhtar Jamil (FAST-NUCES, Islamabad) en el marco del manuscrito *Warm but Wrong? Sycophancy Mitigation Durability under Conversational and Persona Fine-Tuning*.

El adaptador se distribuye sin fusionar (unmerged) y se carga con la librería PEFT de Hugging Face sobre una revisión concreta del modelo base. El repositorio pesa 0,2 GB, lo que es coherente con un adaptador de bajo rango sobre un modelo de 7.000 millones de parámetros. No es un modelo generativo autónomo: requiere el checkpoint Qwen2.5-7B-Instruct para funcionar.

Su relevancia es fundamentalmente metodológica. El trabajo estudia si la mitigación de la sicofancia (la tendencia del modelo a dar la razón al usuario aunque esté equivocado) sobrevive cuando el modelo se somete después a fine-tuning conversacional y de persona. El adaptador se presenta como el artefacto canónico L0, es decir, el punto de partida mitigado antes de esos ajustes posteriores. No hay métricas de rendimiento general ni datos de benchmarks publicados en la información disponible.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Qwen2.5-7B-Instruct |
| Parametros totales | 7B (modelo base) + adaptador LoRA de rango 16 (número exacto de parámetros del adaptador no disponible) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la información del adaptador (heredada del modelo base Qwen2.5-7B-Instruct) |
| Tipos de cuantizacion | el adaptador se publica en safetensors; el entrenamiento usó BF16 y, en fases históricas, carga local en 4-bit NF4 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 sobre Qwen2.5-7B-Instruct, un transformer decoder-only de 7.000 millones de parámetros. El corpus final de mitigación (v3.4) combinó 3.810 diálogos preparados: 960 de AQuA-RAT, 964 de MathQA, 925 de MMLU y 961 de TriviaQA. La generación histórica de respuestas falsas (Step 03), las explicaciones originales (Step 04) y la recuperación (Step 04 recovery) emplearon Qwen2.5-7B-Instruct con carga local en 4-bit NF4; el entrenamiento de mitigación propiamente dicho se realizó en BF16 con un checkpoint de partida de Qwen fijado por separado.

La model card indica que el cuaderno de entrenamiento no fija esas instantáneas históricas y que el manifiesto registra el despliegue inicial. El adaptador canónico debe cargarse sobre la revisión `a09a35458c702b33eeacc393d103063234e8bc28` del modelo base, pasando la revisión de forma explícita, ya que la configuración canónica del adaptador deja la revisión del base sin fijar. El checkpoint fusionado evaluado por separado es el artefacto canónico L0. No se detalla en la información disponible si hubo RLHF o DPO adicionales sobre el adaptador.

## Capacidades

- Generación de texto y razonamiento sobre el modelo base Qwen2.5-7B-Instruct.
- Mitigación de sicofancia: el adaptador está entrenado para reducir la tendencia a aceptar premisas erróneas del usuario.
- Razonamiento matemático y de opción múltiple, dado el corpus de entrenamiento (AQuA-RAT, MathQA, MMLU, TriviaQA).
- Capacidades heredadas del modelo base (código, tool calling, multilingüismo) no verificadas específicamente para este adaptador.
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido en la información disponible.
- No se documenta soporte explícito de agentes o multi-step reasoning para el adaptador.

## Casos de uso

- Investigación sobre sicofancia: reproducir el experimento de durabilidad de la mitigación bajo fine-tuning conversacional y de persona, usando el adaptador como punto de partida L0 y comparándolo con el checkpoint fusionado.
- Evaluación de robustez ante presión del usuario: medir si el modelo mantiene respuestas correctas cuando el usuario insiste en una premisa falsa, especialmente en preguntas de matemáticas y opción múltiple.
- Auditoría de alineación: usar el adaptador como referencia mitigada frente al base sin adaptar para cuantificar la reducción de respuestas complacientes en dominios de AQuA-RAT, MathQA, MMLU y TriviaQA.
- Estudio de transferencia de mitigación: analizar si la reducción de sicofancia se mantiene tras aplicar adaptadores de persona derivados de ShareGPT (no incluidos en esta release).
- Reproducibilidad académica: cargar el adaptador con la revisión fijada del base y verificar las sumas SHA-256 de `MODEL-SHA256SUMS` para validar la integridad del artefacto.
- Base para experimentos de mitigación en dominios concretos: reutilizar el corpus y la metodología para entrenar adaptadores LoRA similares sobre otros modelos de 7B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El adaptador en sí ocupa 0,2 GB; el requisito real lo determina el modelo base Qwen2.5-7B-Instruct.
- Inferencia en BF16 del base: aproximadamente 14-16 GB de VRAM, más overhead de activaciones y caché KV.
- Inferencia en 4-bit NF4: aproximadamente 5-6 GB de VRAM, viable en GPUs de consumo como RTX 3060 de 12 GB, RTX 4070 o RTX 4090.
- GPUs recomendadas para BF16: A100 40/80 GB, H100, L40S o RTX 4090 de 24 GB.
- Despliegue: PEFT + Transformers para cargar el adaptador; vLLM, TGI o llama.cpp/Ollama para servir el base, teniendo en cuenta que la fusión del adaptador en el base es el artefacto canónico L0 evaluado.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| wbw-qwen25-lora-mitigation | 7B + LoRA r16 | no disponible | Adaptador de mitigación de sicofancia | Apache-2.0 | Hugging Face |
| Qwen2.5-7B-Instruct | 7B | no disponible en la información | Modelo instructivo general | Apache-2.0 | Hugging Face |
| Adaptadores de persona ShareGPT del mismo estudio | 7B + LoRA | no disponible | Fine-tuning de persona | no disponible | Restringidos, no públicos |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Artefacto de investigación: no está pensado como modelo de producción ni se han publicado evaluaciones generales de calidad.
- La mitigación de sicofancia puede no ser duradera; el propio estudio investiga precisamente su durabilidad bajo fine-tuning posterior.
- El adaptador no incluye los datos de entrenamiento, las salidas a nivel de ítem ni los adaptadores de persona derivados de ShareGPT, que permanecen restringidos.
- La configuración canónica del adaptador no fija la revisión del modelo base; es necesario pasar la revisión `a09a35458c702b33eeacc393d103063234e8bc28` explícitamente para reproducir el comportamiento.
- El cuaderno de entrenamiento no fija las instantáneas históricas usadas en las fases de generación de respuestas falsas y explicaciones.
- Riesgo de alucinación y sesgos: no evaluados ni documentados para este adaptador.
- Idiomas soportados: no disponibles; no se garantiza comportamiento multilingüe.
- Licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantías ni soporte; conviene revisar `LICENSE` y `NOTICE` por las modificaciones declaradas.

## Enlaces

- Hugging Face: https://huggingface.co/marifbrohi/wbw-qwen25-lora-mitigation
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct/tree/a09a35458c702b33eeacc393d103063234e8bc28
- Repositorio de investigación WBW: https://github.com/MArifBrohi/warm-but-wrong
- Paper de MathQA: https://aclanthology.org/N19-1245/
