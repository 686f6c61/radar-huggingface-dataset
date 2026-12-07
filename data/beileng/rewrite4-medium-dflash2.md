# beileng/rewrite4-medium-dflash2

## Resumen

`rewrite4-medium-dflash2` es un modelo borrador (draft model) de decodificación especulativa publicado por el usuario beileng, diseñado para acelerar la inferencia del modelo principal `rewrite4-medium`, un modelo de reescritura de novelas web chinas basado en Qwen/Qwen3.8-27B. No es un modelo generativo autónomo: su función es proponer tokens candidatos que el modelo de 27B verifica, reduciendo así el coste por token generado en despliegues con vLLM.

El modelo tiene 1.924.404.480 parámetros en formato safetensors (3,8 GB de repositorio) y se distribuye bajo licencia Apache 2.0. Emplea una arquitectura derivada de Qwen3 con cabeza MTP (multi-token prediction) reentrenada mediante destilación KL on-policy, integrada en vLLM bajo el método de speculative decoding denominado `dflash`.

Su relevancia es acotada y práctica: el propio autor advierte que la mejora de rendimiento es modesta (aproximadamente +9 % a un flujo y +12 % a cuatro flujos frente al MTP nativo k=2, y peor a partir de ocho flujos). Además, la model card indica que la versión principal presenta signos de sobreajuste, por lo que el ecosistema completo debe tratarse como experimental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen3 con cabeza MTP (multi-token prediction) para decodificacion especulativa |
| Parametros totales | 1.924.404.480 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible para el draft; el modelo principal se sirve con `--max-model-len 16384` |
| Tipos de cuantizacion | no disponible para este repositorio (pesos safetensors); el modelo principal ofrece BF16, FP8, NVFP4 e IQ4_XS GGUF |
| Idiomas soportados | zh (chino) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Se trata de un modelo borrador de 1,9 mil millones de parámetros construido sobre la familia Qwen3 y acoplado al modelo principal `rewrite4-medium` (27B denso, a su vez afinado desde Qwen/Qwen3.8-27B). La innovación declarada es una cabeza MTP de decodificación especulativa reentrenada mediante destilación KL on-policy, pensada para integrarse en vLLM con `--speculative-config '{"method":"dflash","model":"...","num_speculative_tokens":7}'`.

No se detallan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset del draft ni si hubo fases de RLHF o DPO. La model card del modelo principal menciona un dataset `v15` (publicado como beileng/rewrite-v15) con LoRA estratificada por rango efectivo y la citada destilación KL para la cabeza MTP, pero esos detalles corresponden al modelo principal y no se cuantifican para este borrador.

## Capacidades

- Decodificación especulativa: propone hasta 7 tokens candidatos por paso para que el modelo principal de 27B los verifique.
- Aceleración de inferencia en vLLM mediante el método `dflash`.
- Compatibilidad con pesos FP8 y BF16 del modelo principal.
- No genera texto de forma autónoma ni está pensado para usarse como modelo independiente.
- No soporta tool calling, agentes ni razonamiento multi-paso por sí mismo.
- Capacidad multilingüe limitada al chino en el ecosistema del modelo principal.

## Casos de uso

- Servicio de reescritura de novelas web en producción: se despliega junto a `rewrite4-medium-fp8` en vLLM para reducir la latencia por token en la generación de reescrituras largas (hasta 10 240 tokens de salida).
- Despliegue de baja concurrencia (1 a 4 peticiones simultáneas): es el escenario donde el autor mide la mejora real (+9 % a un flujo, +12 % a cuatro), adecuado para herramientas internas de edición.
- Pruebas comparativas de decodificación especulativa: sirve como referencia para evaluar `dflash` frente al MTP nativo k=2 del modelo principal en distintas cargas.
- Entornos con GPU de 48 GB o 72 GB que ya ejecutan el modelo principal en FP8: el borrador añade 3,8 GB y permite ajustar el throughput sin cambiar de hardware.
- Investigación sobre cabezas MTP destiladas: útil para estudiar la transferencia de técnicas de destilación KL on-policy a modelos borrador de tamaño medio.
- No recomendado para despliegues de alta concurrencia (8 o más flujos), donde el propio autor indica que es más lento que el MTP nativo (261,4 tok/s frente a 318,6 tok/s).

## Benchmarks y rendimiento

Los únicos datos publicados son mediciones de throughput del autor en FP8 con temperatura 1.0:

| Escenario | dflash2 (este modelo) | MTP nativo k=2 | Variacion |
|---|---:|---:|---:|
| 1 flujo (tok/s) | 64,3 | 58,9 | +9 % |
| 4 flujos concurrentes (tok/s) | 203,6 | no disponible | +12 % |
| 8 flujos concurrentes (tok/s) | 261,4 | 318,6 | -18 % aprox. |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM del borrador: 3,8 GB en safetensors, adicionales a los del modelo principal.
- Modelo principal en FP8: 30,4 GB, por lo que se recomiendan GPU de 48 GB o 72 GB (A100 80 GB, H100, L40S con suficiente memoria).
- Modelo principal en BF16: 54,7 GB, requiere A100/H100 de 80 GB.
- Modelo principal en NVFP4: 19,7 GB, exclusivo de GPU Blackwell.
- Modelo principal en GGUF IQ4_XS: 14,4 GB, viable en GPU de consumo con 16 GB de VRAM.
- Despliegue: vLLM con `--speculative-config` y método `dflash`; el modelo principal también admite llama.cpp y Ollama en formato GGUF.
- Throughput medido: 64,3 tok/s a un flujo y 203,6 tok/s a cuatro flujos en FP8 con temperatura 1.0.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Funcion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rewrite4-medium-dflash2 (este) | 1,92 B | no disponible | Borrador especulativo para rewrite4-medium | Apache 2.0 | Hugging Face |
| MTP nativo de rewrite4-medium | no disponible | no disponible | Borrador integrado en el modelo principal | Apache 2.0 | Incluido en los pesos principales |
| rewrite4-medium (modelo principal) | 27 B (denso) | 16 384 en despliegue | Reescritura de novelas web en chino | Apache 2.0 | Hugging Face (BF16, FP8, NVFP4, GGUF) |

La comparación relevante es frente al MTP nativo del modelo principal: dflash2 gana en baja concurrencia y pierde en alta concurrencia. No se dispone de comparación con borradores de otras familias en la información proporcionada.

## Limitaciones y advertencias

- El autor advierte que la versión principal presenta signos de sobreajuste y numerosos errores gramaticales; recomienda no usarla todavía en producción.
- El modelo está especializado en chino y en reescritura de novelas web; no es un modelo generalista.
- La model card menciona capacidades NSFW; su uso debe ajustarse a la legalidad y a las políticas del servicio.
- Solo funciona correctamente con el `INSTRUCTION.txt` de la versión rewrite4; mezclar con el de rewrite3 degrada gravemente el resultado.
- Es obligatorio desactivar `repetition_penalty` (mantener 1.0); valores de 1.02 ya provocan pérdida de caracteres y errores de concordancia según el autor.
- Con decodificación especulativa en vLLM no se admite `min_p`; debe usarse `top_k=20` y `top_p=0.90`.
- La ganancia de throughput es modesta y se invierte a partir de ocho flujos concurrentes.
- Licencia Apache 2.0: permite uso comercial, pero el estado experimental y los avisos del autor desaconsejan su despliegue en producción sin validación propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/beileng/rewrite4-medium-dflash2
- Modelo principal BF16: https://huggingface.co/beileng/rewrite4-medium-bf16
- Modelo principal FP8: https://huggingface.co/beileng/rewrite4-medium-fp8
- Dataset v15: https://huggingface.co/datasets/beileng/rewrite-v15
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
