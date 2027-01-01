# matched-ports-anon/Qwen2.5-7B-bnq-TN-100k

## Resumen
Qwen2.5-7B-bnq-TN-100k es un checkpoint de referencia publicado por el autor anonimo matched-ports-anon como parte del banco de pruebas del articulo "Did the Tuning Arrive? Matched Native References for Chat Vectors on 36 Continually Pretrained Models". Se trata del modelo objetivo `atsuki-yamaguchi/Qwen2.5-7B-bn-lapt-madlad` (una variante de Qwen2.5-7B de 7.615.616.512 parametros continuamente preentrenada para bengali) tras recibir la receta completa de ajuste fino supervisado de 100.000 ejemplos del benchmark.

Su proposito no es ser un asistente conversacional, sino servir como referencia nativa (T_N) para reproducir las puntuaciones del benchmark y comparar metodos de portabilidad de ajuste de instrucciones entre modelos emparentados. El modelo parte de la familia Qwen2.5-7B (licencia Apache 2.0), usa precision bfloat16 y se distribuye en safetensors por shards, con tokenizer y plantilla de chat de Qwen2.5-7B-Instruct.

Su interes actual es metodologico: permite estudiar diferencias de pesos entre ejecuciones emparejadas y validar si el ajuste fino se transfiere correctamente a modelos derivados, un problema habitual en el ecosistema de modelos open source continuamente preentrenados.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen2 (rope_parameters, atencion eager), ajuste fino completo |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no disponible (modelo denso) |
| Longitud de contexto | 1.024 tokens durante el entrenamiento (truncado); contexto nativo Qwen2.5 no especificado en la model card |
| Tipos de cuantizacion | no disponible (pesos liberados en bfloat16) |
| Idiomas soportados | no disponibles formalmente; datos de entrenamiento mayoritariamente en ingles, objetivo bengali |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors por shards, bfloat16 |

## Arquitectura y entrenamiento
El modelo es un transformer denso Qwen2 de 7.615.616.512 parametros. Se inicia desde el checkpoint `atsuki-yamaguchi/Qwen2.5-7B-bn-lapt-madlad` (commit `2fe4c8c7819909d83cd6ce8018bc160ba111c07d`), que a su vez deriva de `Qwen/Qwen2.5-7B` (commit `d149729398750b98c0af14eb82c78cfe92750796`). El ajuste fino es de parametros completos mediante TRL `SFTTrainer` (transformers 5.17.0), una epoca, 3.125 pasos de optimizador, batch efectivo 32 (4 por dispositivo x 8 de acumulacion), AdamW con betas 0.9/0.999, epsilon 1e-8, sin weight decay, clipping de gradiente a 1.0, learning rate pico 5e-6 con 10 pasos de warmup y decaimiento lineal hasta cero. Pesos en float32 con autocast bfloat16, gradient checkpointing, semillas de entrenamiento y datos 0.

Los datos son la mezcla Tulu 3 SFT publicada con OLMo 2 (`allenai/tulu-3-sft-olmo-2-mixture-0225`, split de entrenamiento), barajada con semilla 0; se toman las primeras 100.000 conversaciones que terminan en turno de asistente y no superan 6.000 caracteres. Se usa la plantilla de chat de `Qwen/Qwen2.5-7B-Instruct` (tokenizer y template empleados en entrenamiento), con perdida sobre tokens de prompt y respuesta y truncado a 1.024 tokens. El coste de calculo es de aproximadamente 3,6 horas-GPU en una NVIDIA H200 por ejecucion completa (unas 0,2 horas-GPU para los primeros 156 pasos). No hubo optimizacion de preferencias, ajuste de seguridad ni evaluacion de seguridad.

## Capacidades
- Generacion de texto conversacional en formato chat segun la plantilla de Qwen2.5-7B-Instruct.
- Seguimiento de instrucciones evaluable con IFEval: 53,6 % prompt-level strict, frente al 21,8 % del target sin ajustar.
- Capacidad de referencia para el banco de pruebas: reproduce las puntuaciones canonicas del benchmark y permite analizar diferencias de pesos entre ejecuciones emparejadas.
- Entrada de multiples turnos segun plantilla de chat (sin datos de contexto maximo de inferencia en la model card).
- Capacidades multilingues: el modelo objetivo esta orientado a bengali, pero el entrenamiento es mayoritariamente en ingles y no se ha medido la calidad en bengali.
- No se documenta soporte de tool calling, function calling, modo de razonamiento think, vision ni audio.

## Casos de uso
- Referencia de reproduccion del benchmark: permite recalcular las puntuaciones canonicas de T_N con los scorers del benchmark y validar resultados publicados.
- Comparacion de metodos de portabilidad: se usa como referencia frente a metodos de chat-vector, evaluando la diferencias con la metrica (metodo - untuned)/(este modelo - untuned).
- Analisis de diferencias de pesos: permite comparar pesos entre ejecuciones emparejadas (donante vs. objetivo) para estudiar como se transfiere el ajuste fino.
- Estudio de semillas y variabilidad: sirve de ejecucion base para cuantificar el efecto de la semilla de entrenamiento y de la reevaluacion en distintas GPU.
- Evaluacion de truncado y plantilla: al usar una plantilla fija de Qwen2.5-7B-Instruct y truncado a 1.024 tokens, sirve para probar sensibilidad de los scorers al formato de prompt.
- Investigacion en modelos continuamente preentrenados: permite medir si una receta de ajuste fino generica reaparece en un modelo derivado pospreentrenado, en especial en un objetivo de estres como el idioma bengali.
- No esta pensado para uso en produccion ni como asistente en aplicaciones reales.

## Benchmarks y rendimiento
Unico dato publicado en la model card (protocolo del benchmark: generacion greedy en bfloat16 con vLLM 0.31.0 y lm-evaluation-harness 0.4.13, respuestas cortadas en el primer token de fin de turno, semilla 0, variante `reference/a40_cut`):

| Modelo / referencia | IFEval (prompt-level strict, 541 prompts) |
|---|---|
| Target sin ajustar | 21,8 % |
| Target primer 5 % (T5) | 39,9 % |
| Qwen2.5-7B-bnq-TN-100k (este modelo) | 53,6 % |

No se han publicado mas resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada en bfloat16: en torno a 15,2 GB de pesos, mas margen de activacion y KV cache; es practico en GPU con 24 GB o mas.
- Entrenamiento: 3,6 horas-GPU en una NVIDIA H200 por ejecucion completa con 3.125 pasos.
- GPUs recomendadas: H200 para reproduccion del entrenamiento; A100 y H100 para inferencia y evaluacion; funciona en RTX 4090 (24 GB) en bfloat16 con margen limitado.
- Opciones de despliegue: transformers 5.x (el config usa `rope_parameters` y `dtype`) o vLLM; el benchmark usa vLLM 0.31.0 con lm-evaluation-harness 0.4.13.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Cuantizaciones GGUF o de bajo bit no estan publicadas en este repositorio; habria que generarlas desde los safetensors.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | IFEval (strict) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-7B-bnq-TN-100k | 7.615.616.512 | 1.024 en entrenamiento | 53,6 % | Apache 2.0 | safetensors bfloat16 |
| atsuki-yamaguchi/Qwen2.5-7B-bn-lapt-madlad | misma familia (7B) | no disponible | 21,8 % (sin ajustar) | Apache 2.0 | safetensors |
| Qwen2.5-7B-bn-lapt-madlad con primeros 5 % (T5) | misma familia (7B) | no disponible | 39,9 % | Apache 2.0 | safetensors |
| matched-ports-anon/Qwen2.5-7B-donor-B-100k | 7B | no disponible | no disponible | Apache 2.0 | safetensors |

Las referencias comparadas son las que aparecen en la model card del modelo; no se publican datos de benchmarks de los modelos alternativos mas alla de las cifras mencionadas.

## Limitaciones y advertencias
- Uso previsto exclusivamente como referencia de benchmark; no debe usarse como asistente ni en productos.
- Solo ajuste fino supervisado: sin optimizacion de preferencias, sin ajuste de seguridad y sin evaluacion de seguridad; puede producir texto falso, danino u ofensivo.
- Una sola receta y una sola semilla de entrenamiento; el articulo reporta variaciones de hasta 3,2 puntos en IFEval segun la semilla.
- Reevaluar el mismo modelo en otro job desplaza IFEval entre 1,7 y 2,2 puntos en el mismo tipo de GPU y hasta 3,0 entre tipos; comparar solo dentro de un mismo job.
- La receta incluye Persona-IF, disenada para los tipos de restriccion que evalua IFEval, por lo que se espera una mejora en IFEval; se desconoce el solapamiento con los datos de preentrenamiento del objetivo.
- Los datos de entrenamiento son mayoritariamente en ingles; la calidad en bengali u otros dominios no se ha medido.
- La copia publicada es bfloat16 (redondeo de los pesos float32, que no se liberan); las diferencias estan al nivel del redondeo.
- La plantilla `chat_template.jinja` es la guardada en entrenamiento; el benchmark usa una plantilla fijada de Qwen2.5-7B-Instruct en un commit concreto, lo que puede afectar la comparacion.
- Los datos de entrenamiento provienen de la mezcla Tulu 3 SFT de OLMo 2 (partes con licencia ODC-BY; sin licencia unica en la tarjeta del dataset; algunos subconjuntos generados por modelos de terceros cuyos terminos aplican).
- No apto para usos medicos, legales o financieros.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/matched-ports-anon/Qwen2.5-7B-bnq-TN-100k
- Modelo objetivo base: https://huggingface.co/atsuki-yamaguchi/Qwen2.5-7B-bn-lapt-madlad
- Familia base: https://huggingface.co/Qwen/Qwen2.5-7B
- Donante de la familia: https://huggingface.co/matched-ports-anon/Qwen2.5-7B-donor-B-100k
- Dataset de entrenamiento: https://huggingface.co/datasets/allenai/tulu-3-sft-olmo-2-mixture-0225
- Articulo citado: "Did the Tuning Arrive? Matched Native References for Chat Vectors on 36 Continually Pretrained Models" (referencia anonima, sin enlace disponible)
