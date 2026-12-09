# aicodeking2/panda-1-nano

## Resumen

Panda-1-Nano es un ajuste fino del modelo `google/gemma-4-E2B-it` desarrollado por Bambooed / Panda Models (publicado bajo el identificador `aicodeking2`). Se trata del miembro mas pequeno de la familia Panda y esta orientado a escritura casual, registro adaptativo, conversacion de acompanamiento y consistencia en contexto largo. El modelo parte de una base Gemma-4 con 5.104.297.504 parametros totales, segun los pesos en safetensors, y se distribuye tanto como pesos fusionados en bf16 como en forma de adaptador LoRA.

La innovacion principal es el uso de SMPO (una variante de optimizacion por preferencias) sobre pares de preferencia destilados de la propia familia Panda-1. El entrenamiento se realizo con LoRA de rango 64 y alpha 128 sobre las proyecciones de atencion y MLP del modelo de lenguaje, con `beta=0.70` y un margen objetivo programado desde 0.10 hasta 0.25. El resultado es un modelo que mejora el registro, reduce el "slop" (texto generico de relleno), refuerza la identidad de marca y mantiene mejor la coherencia en contextos largos, aunque empeora en tareas de reescritura frente a su base.

Es relevante ahora porque apunta a despliegue en dispositivo (on-device): el autor indica que cabe en una sola GPU L4 de 24 GB o en una GPU de consumo, y ofrece una receta lista para `vllm serve` con ventana de 8192 tokens. No obstante, el modelo es muy reciente (creado en diciembre de 2026), no tiene descargas ni likes, y sus benchmarks provienen de conjuntos de evaluacion pequenos y propios, lo que exige cautela antes de usarlo en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Gemma-4-E2B-it) |
| Parametros totales | 5.104.297.504 |
| Parametros activos | no disponible |
| Longitud de contexto | 8192 tokens (configurado en el ejemplo de vLLM); contexto nativo de la base no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16; se asume compatibilidad con cuantizaciones estandar de transformers/vLLM, no confirmado) |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT con atribucion de modelo y pesos (`mit-attribution-panda`), sujeto ademas a los terminos de Gemma |
| Formato de pesos | safetensors (pesos fusionados en bf16 en la raiz del repo; adaptador LoRA en `adapter/`) |

## Arquitectura y entrenamiento

El modelo es un fine-tune del Gemma-4-E2B-it de Google, por lo que hereda la arquitectura transformer de la familia Gemma-4. El ajuste se realizo mediante LoRA con rango 64, alpha 128 y dropout 0.0, aplicado sobre las proyecciones `self_attn.{q,k,v,o}_proj` y `mlp.{gate,up,down}_proj` del modelo de lenguaje. El objetivo de entrenamiento es SMPO con `beta=0.70`, `target_margin=0.25` (programado desde 0.10) y `chosen_sft_ratio=1.0`. La programacion uso `lr=2.0e-5`, una epoca y `max_length=4096`.

Los datos de entrenamiento consisten en pares de preferencia destilados de la familia Panda-1 (`panda1_nano`). El repositorio contiene tanto los pesos fusionados en bf16 como el adaptador LoRA original, lo que permite cargar el modelo completo o aplicar el adaptador sobre `google/gemma-4-E2B-it` con PEFT. No se especifica el numero total de tokens de entrenamiento ni la composicion detallada del dataset mas alla de esa referencia a la destilacion de preferencias.

## Capacidades

- Generacion de texto conversacional y escritura casual en ingles.
- Registro adaptativo: ajusta el tono segun el contexto (evaluado con un conjunto de "adaptive EQ").
- Conversacion de acompanamiento ("companion chat") con un tono definido.
- Consistencia en contexto largo (evaluada con un conjunto de 16 casos).
- Identidad de marca consistente (conjunto "Panda identity" de 20 casos).
- Reduccion de texto generico o de relleno ("slop"), con una metrica media de 0.0031 frente a 0.0983 de la base.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles.
- Capacidades especiales (modo thinking, vision, audio): no disponible; el pipeline declarado es `text-generation`, aunque los tags incluyen `image-text-to-text` por herencia de la base.

## Casos de uso

- Asistente conversacional de acompanamiento: el modelo esta entrenado especificamente para chat casual y registro empatico, por lo que puede gestionar conversaciones multi-turno con un tono adaptado al usuario, apoyandose en una ventana de 8192 tokens.
- Generacion de textos cotidianos (mensajes, disculpas, correos informales): el quickstart del autor muestra la generacion de una disculpa breve; el modelo reduce el texto generico y mantiene un registro natural.
- Reescritura estilistica no critica: util para suavizar o adaptar el tono de textos cortos, aunque conviene evitarlo en tareas donde la fidelidad semantica sea critica (ver limitaciones).
- Personajes o asistentes con identidad de marca: el conjunto de evaluacion "Panda identity" sugiere que el modelo mantiene una personalidad consistente, util para bots de marca o companions.
- Aplicaciones on-device o de borde: al caber en una L4 de 24 GB o en GPU de consumo, puede desplegarse en entornos con recursos limitados para generacion de texto local.
- Prototipado rapido con vLLM y API compatible con OpenAI: el autor proporciona una receta de `vllm serve` y un cliente OpenAI, lo que facilita integrarlo en pipelines existentes.
- Coherencia en conversaciones largas: el buen resultado en el conjunto de contexto largo (1.000 de tasa de paso frente a 0.688 de la base) lo hace adecuado para sesiones prolongadas donde se requiere mantener el hilo.

## Benchmarks y rendimiento

Datos publicados por el autor en `halo_rewriter/outputs/eval/smpo_panda1_nano_vs_base_family_summary.json`. Los conjuntos de reescritura usan semillas 42/43/44 con temperatura 0.85; el resto, semilla 42. Panda-1-Nano se evaluo como modelo fusionado.

| Suite | Metrica | Panda-1-Nano | Base Gemma-4-E2B-it |
|---|---|---|---|
| frozen20 | human rewrite score | 65.270 | 86.149 |
| frozen20 | NLI pass rate | 0.733 | 0.950 |
| heldout100 | human rewrite score | 84.086 | 87.900 |
| heldout100 | NLI pass rate | 0.947 | 0.977 |
| universal writing (20) | mean slop (menor es mejor) | 0.0031 | 0.0983 |
| adaptive EQ (30) | register pass rate | 1.000 | 0.933 |
| wit companion (24) | register pass rate | 0.833 | 0.625 |
| Panda identity (20) | overall pass rate | 0.800 | 0.350 |
| long context (16) | overall pass rate | 1.000 | 0.688 |

No hay resultados de Pangram para este modelo: el fichero `pangram_panda1_family_4models.json` contiene 0 elementos puntuados para Panda-1-Nano. No se han publicado benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el autor indica que cabe en una sola GPU L4 de 24 GB con pesos bf16; con 5.100 millones de parametros, la inferencia en bf16 requiere aproximadamente 10-11 GB solo para pesos, mas memoria para KV cache y activaciones.
- GPU recomendadas: L4 (24 GB) segun el autor; GPU de consumo con suficiente VRAM (no se especifica modelo concreto).
- Cabe en GPU de consumo: si, segun el autor, aunque no se detalla cual.
- Opciones de despliegue: vLLM (`vllm serve aicodeking2/panda-1-nano --max-model-len 8192`), transformers con `AutoModelForCausalLM`, y PEFT para cargar solo el adaptador sobre la base.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Panda-1-Nano | 5.104.297.504 | 8192 (configurado) | Escritura casual, registro, companion, contexto largo | MIT con atribucion + terminos Gemma | Hugging Face (0 descargas) |
| google/gemma-4-E2B-it | no disponible | no disponible | Modelo base instructivo | Terminos Gemma | Hugging Face |
| Panda-1 (familia) | no disponible | no disponible | Reescritura (mejor que Nano en esta tarea) | no disponible | Hugging Face |

La comparativa con alternativas de la misma categoria (mismo tamano o misma tarea) no esta disponible en la informacion proporcionada mas alla de la base Gemma-4-E2B-it y la mencion a Panda-1.

## Limitaciones y advertencias

- Reescritura degradada: el propio autor advierte que la puntuacion de reescritura humana y la tasa de paso NLI son inferiores a la base tanto en frozen20 como en heldout100; recomienda usar Panda-1 para reescritura.
- Sin resultados de Pangram: no hay evaluacion de deteccion de texto generado para este modelo.
- Conjuntos de evaluacion pequenos: 20, 24, 30 y 16 casos segun la suite, lo que limita la significancia estadistica.
- Solo ingles: no soporta otros idiomas de forma declarada.
- Hereda sesgos y limitaciones de Gemma-4-E2B-it.
- Licencia restrictiva en la practica: aunque se denomina MIT, exige atribucion visible de Panda-1-Nano con enlace a Hugging Face y a bambooed.ai en cualquier uso publico, derivado, merge o cuantizacion; ademas obliga a cumplir y transmitir los terminos de Gemma y su politica de uso prohibido.
- Riesgo de alucinacion: no evaluado en la informacion disponible; al ser un fine-tune orientado a escritura, no se recomienda para tareas factuales sin verificacion.
- Modelo muy reciente y sin traccion: 0 descargas y 0 likes en el momento de la consulta, lo que implica ausencia de validacion independiente.
- Soporte de tool calling y agentes no documentado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aicodeking2/panda-1-nano
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Sitio web del autor: https://bambooed.ai
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
- Licencia del modelo: LICENSE (incluida en el repositorio de Hugging Face)
