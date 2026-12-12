# CohereLabs/North-Mini-Code-1.0-dspark

## Resumen

North Mini Code 1.0 — Cohere DSpark es un modelo borrador (*drafter*) de decodificacion especulativa desarrollado por CohereLabs, disenado para acelerar la inferencia del modelo objetivo North Mini Code 1.0 FP8. No es un modelo generativo autonomo: se sirve junto al modelo objetivo y propone bloques de tokens candidatos que el modelo grande verifica, reduciendo el numero de pasos de decodificacion secuencial.

Tecnicamente es un transformer compacto de cinco capas secuenciales, cada una con una ventana de atencion deslizante (*sliding window attention*, SWA) de 4.096 tokens. Emite un bloque borrador de siete tokens y utiliza una cabeza recurrente de rango 256. Su vocabulario de salida es de 32.000 tokens, con un mapeo `d2t` hacia los IDs de token del modelo objetivo, del que reutiliza tambien los embeddings de entrada y el tokenizador.

Con 415.492.353 parametros totales y un shard de pesos de aproximadamente 831 MB en BF16, es relevante ahora porque permite desplegar aceleracion especulativa con una huella de memoria reducida, bajo licencia Apache 2.0, sobre el mismo stack de vLLM que ya sirve el modelo objetivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de 5 capas secuenciales con atencion deslizante (SWA) de 4.096 tokens; cabeza recurrente de rango 256; bloque borrador de 7 tokens |
| Parametros totales | 415.492.353 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | ventana de atencion de 4.096 tokens por capa; contexto de servicio del objetivo: 12.288 tokens (segun ejemplo de vLLM) |
| Tipos de cuantizacion | pesos publicados en BF16; no disponible informacion sobre cuantizaciones adicionales |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (un shard de 831.182.554 bytes con 55 tensores BF16 y un tensor `d2t` int64) |

## Arquitectura y entrenamiento

El modelo es un borrador de decodificacion especulativa de tipo DSpark. Consta de cinco capas transformer secuenciales, cada una limitada por una ventana de atencion deslizante de 4.096 tokens, lo que restringe el coste de atencion y hace que el borrador sea muy ligero en comparacion con el modelo objetivo. La generacion de candidatos usa un bloque borrador de siete tokens, coherente con el parametro `num_speculative_tokens: 7` del ejemplo de despliegue en vLLM, y una cabeza recurrente de rango 256.

El vocabulario de salida del borrador es compacto (32.000 tokens) y se traduce a los IDs del modelo objetivo mediante el tensor `d2t`. Ademas, el borrador reutiliza los embeddings de entrada y el tokenizador del objetivo, lo que reduce el numero de parametros propios y garantiza consistencia en la representacion de tokens. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en la documentacion proporcionada.

## Capacidades

- Decodificacion especulativa: propone bloques de siete tokens candidatos que el modelo objetivo North Mini Code 1.0 FP8 verifica en paralelo.
- Aceleracion de generacion de texto: se sirve junto al objetivo para reducir la latencia de decodificacion.
- Integracion con vLLM mediante el metodo `dspark` en `--speculative-config`.
- Soporte de tensor parallelism (el ejemplo usa `draft_tensor_parallel_size: 2`).
- Reutilizacion del tokenizador y de los embeddings de entrada del modelo objetivo.
- No es un modelo autonomo: no genera texto por si mismo sin el modelo objetivo.
- Capacidades multilingues: no disponible.
- Tool calling, agentes o modo de razonamiento: no disponible (no aplica como borrador).

## Casos de uso

- Aceleracion de asistentes de codigo en produccion: desplegar el borrador junto a North Mini Code 1.0 FP8 en vLLM para reducir la latencia por token en autocompletado y generacion de codigo, manteniendo la calidad del modelo objetivo gracias a la verificacion.
- Servicio de chat de baja latencia: usar la decodificacion especulativa para disminuir el tiempo hasta el primer token efectivo en conversaciones multi-turno, con el contexto de servicio configurado en 12.288 tokens.
- Reduccion de coste en GPU: al ser un borrador de 415 M de parametros y unos 831 MB en BF16, la memoria adicional sobre el objetivo es pequena, lo que permite acelerar inferencia sin duplicar el coste de hardware del modelo grande.
- Despliegue multi-GPU con tensor parallelism: el soporte de `draft_tensor_parallel_size` permite repartir el borrador en el mismo numero de GPUs que el objetivo, adecuado para entornos con A100 o H100 en paralelo.
- Evaluacion comparativa de tecnicas de decodificacion especulativa: sirve como referencia para medir la ganancia de throughput frente a decodificacion autoregresiva estandar en pipelines de investigacion.
- Integracion en pipelines de generacion de codigo por lotes: acelerar tareas de sintesis de codigo a gran escala donde el throughput agregado es mas critico que la latencia individual.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para el borrador: aproximadamente 0,8 GB en BF16 (shard de 831 MB); la VRAM total depende del modelo objetivo North Mini Code 1.0 FP8.
- GPU recomendadas: el ejemplo oficial usa tensor parallelism de 2, por lo que se plantea sobre GPUs de datacenter como A100 o H100 en pares; no se especifican modelos concretos en la documentacion.
- Cabe en GPU consumer: el borrador por si solo si (menos de 1 GB), pero requiere el modelo objetivo para funcionar; no disponible informacion sobre si el conjunto cabe en GPUs consumer.
- Opciones de despliegue: vLLM con `--speculative-config` y metodo `dspark`; no se documentan otras opciones (llama.cpp, Ollama, TGI).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos borradores comparables ni datos de rendimiento que permitan una comparacion cuantitativa.

## Limitaciones y advertencias

- No es un modelo autonomo: sin el modelo objetivo North Mini Code 1.0 FP8 no puede generar texto.
- Dependencia estricta del tokenizador y de los embeddings del objetivo; no es portable a otros modelos sin adaptacion.
- Ventana de atencion limitada a 4.096 tokens por capa, muy inferior al contexto de servicio del objetivo.
- No disponible informacion sobre sesgos, riesgo de alucinacion o cobertura idiomatica del borrador.
- El identificador de Hugging Face del borrador esta pendiente segun la model card; el ejemplo de despliegue usa una ruta local.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo objetivo con el que se combina.
- Requiere una version de vLLM con soporte del metodo `dspark` y el override `head_dtype: model`.

## Enlaces

- Hugging Face: https://huggingface.co/CohereLabs/North-Mini-Code-1.0-dspark
- Modelo objetivo: https://huggingface.co/CohereLabs/North-Mini-Code-1.0-fp8
- Config del modelo: https://huggingface.co/CohereLabs/North-Mini-Code-1.0-dspark/blob/main/config.json
