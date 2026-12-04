# beileng/rewrite4-medium-dflash2

## Resumen

`rewrite4-medium-dflash2` es un modelo borrador (draft model) de decodificación especulativa publicado por el usuario beileng, pensado para acelerar la inferencia del modelo principal `rewrite4-medium`, un fine-tuning de `Qwen/Qwen3.8-27B` orientado a la reescritura de novelas web chinas. No es un modelo generativo autónomo: su función es proponer tokens candidatos que el modelo principal verifica en paralelo, reduciendo el coste por token generado. Emplea la técnica de decodificación especulativa propietaria del autor, denominada DFlash2, y se distribuye en formato safetensors con 1.924.404.480 parámetros (aproximadamente 1,9 mil millones) y un tamaño de repositorio de 3,8 GB.

El modelo hereda la licencia Apache 2.0 y está etiquetado con el idioma chino (`zh`), en coherencia con su propósito: la reescritura de novelas web en chino con preservación de formato, consistencia de personajes y eliminación de marcas estilísticas de IA. La familia Rewrite4 incluye versiones BF16, FP8, NVFP4 y varias cuantizaciones GGUF del modelo principal; este repositorio es únicamente el componente auxiliar de aceleración.

La relevancia de esta ficha es acotada: se trata de un artefacto de infraestructura, no de un modelo de propósito general. El propio autor advierte que la mejora de rendimiento es modesta (en torno al 9-12 % en baja concurrencia) y que en regímenes de alta concurrencia el MTP integrado en el modelo principal rinde mejor. Cualquier evaluación debe hacerse en el contexto del pipeline completo de reescritura.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo borrador para decodificación especulativa DFlash2); detalles internos no disponibles |
| Parametros totales | 1.924.404.480 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el pipeline principal usa `max-model-len` 16384) |
| Tipos de cuantizacion | El repositorio se distribuye en safetensors; no se documentan cuantizaciones propias del draft |
| Idiomas soportados | Chino (`zh`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del borrador más allá de su naturaleza transformer y su función como modelo de decodificación especulativa bajo el método DFlash2. El autor indica que el borrador fue reentrenado específicamente para el modelo principal `rewrite4-medium` (fine-tuning de Qwen3.8-27B), y que se integra en vLLM mediante `--speculative-config` con `num_speculative_tokens: 7`. No se publican datos sobre volumen de tokens de entrenamiento, composición del dataset ni si hubo fases de RLHF o DPO para este componente auxiliar.

El modelo principal sobre el que opera sí está documentado con más detalle: es un modelo de cadena de pensamiento larga (CoT de 6k a 10k caracteres), entrenado para reescritura de novelas web con marcado de puntuación JEV, preservación de formato front-end y coherencia multilingüe. El borrador DFlash2 hereda ese dominio, de modo que sus predicciones son más útiles cuanto más se parezca la distribución de salida a la del modelo principal.

## Capacidades

- Aceleración de inferencia mediante decodificación especulativa: propone tokens candidatos que el modelo principal `rewrite4-medium` valida en paralelo.
- Integración con vLLM a través del método `dflash` y 7 tokens especulativos por paso.
- Especialización en el dominio de reescritura de novelas web en chino, alineada con el modelo principal.
- No soporta tool calling ni function calling de forma documentada.
- No se documentan capacidades de agente, razonamiento multi-paso autónomo, visión ni audio.
- Capacidad multilingüe limitada al chino según el campo `language` de la model card.
- No es un modelo de chat ni de generación directa: su uso previsto es exclusivamente como borrador.

## Casos de uso

- Aceleración de un servicio de reescritura de novelas en producción: desplegar `rewrite4-medium-fp8` como modelo principal y este borrador como configuración especulativa en vLLM, con el objetivo de reducir la latencia en peticiones de baja concurrencia (hasta 4 peticiones simultáneas), donde el autor mide entre un 9 % y un 12 % de mejora.
- Procesamiento por lotes de capítulos largos: con `max_tokens` de 10240 y textos de 2500-3000 caracteres, el borrador ayuda a sostener el throughput en pipelines offline de reescritura masiva.
- Evaluación comparativa de técnicas de decodificación especulativa: sirve como referencia práctica para medir DFlash2 frente al MTP integrado del modelo principal en distintos niveles de concurrencia.
- Despliegue en entornos con GPUs de gama alta (48 GB o 72 GB) donde el modelo principal FP8 ocupa la mayor parte de la VRAM y el borrador añade una sobrecarga moderada de 3,8 GB.
- Investigación sobre decodificación especulativa en dominios especializados: permite estudiar cómo se comporta un borrador afinado para un dominio concreto (novela web china) frente a borradores genéricos.
- Integración en pipelines de CI/CD de calidad de reescritura: usar el borrador para acelerar la generación de borradores de salida que luego se validan con el scorer `jevnovel3 0.8B`.

## Benchmarks y rendimiento

El autor publica mediciones de throughput en FP8 con `temp=1.0`, comparando DFlash2 frente al MTP integrado (k=2) del modelo principal:

| Escenario | DFlash2 (tok/s) | MTP k=2 (tok/s) | Diferencia |
|---|---:|---:|---:|
| 1 petición concurrente | 64,3 | 58,9 | +9 % |
| 4 peticiones concurrentes | 203,6 | — | +12 % |
| 8 peticiones concurrentes | 261,4 | 318,6 | -18 % (peor) |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible, lo que es coherente con la naturaleza del modelo: no es un modelo evaluable de forma independiente.

## Requisitos de hardware

- VRAM estimada para el borrador: 3,8 GB en safetensors; el modelo principal requiere además 30,4 GB en FP8 o 54,7 GB en BF16.
- GPU recomendadas: el autor orienta el despliegue principal a tarjetas de 48 GB o 72 GB para FP8; el borrador añade una carga adicional moderada.
- No cabe de forma aislada en GPUs de consumo como solución completa, porque necesita el modelo principal; en conjunto, un despliegue FP8 más borrador exige más de 32 GB de VRAM.
- Opciones de despliegue: vLLM con `--speculative-config '{"method":"dflash","model":"beileng/rewrite4-medium-dflash2","num_speculative_tokens":7}'`; el autor recomienda `VLLM_USE_FLASHINFER_SAMPLER=0` y desactivar kernels NVFP4 de FlashInfer.
- Latencia y throughput: 64,3 tok/s a una petición, 203,6 tok/s a cuatro y 261,4 tok/s a ocho, según las mediciones del autor en FP8.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Función | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| rewrite4-medium-dflash2 | 1,9 B | No disponible | Borrador especulativo DFlash2 | Apache 2.0 | Hugging Face |
| MTP integrado de rewrite4-medium | No disponible | No disponible | Borrador especulativo nativo (k=2) | Apache 2.0 | Incluido en el modelo principal |
| Borradores especulativos genéricos (p. ej. EAGLE, Medusa) | Variable | No disponible | Decodificación especulativa genérica | Variable | Repositorios públicos |

La comparación directa con otros borradores especializados no está disponible en la información proporcionada. El competidor natural es el MTP integrado del propio modelo principal, que supera a DFlash2 a partir de 8 peticiones concurrentes.

## Limitaciones y advertencias

- Mejora de rendimiento modesta y no monotónica: gana en baja concurrencia pero pierde frente al MTP integrado a partir de 8 peticiones simultáneas.
- No es un modelo autónomo: sin el modelo principal `rewrite4-medium` no produce salidas útiles.
- Dependencia estricta del prompt `INSTRUCTION.txt` de la versión rewrite4; mezclar prompts de rewrite3 degrada la calidad de reescritura.
- El autor advierte que no debe usarse `repetition_penalty` distinto de 1.0, ya que valores como 1.02 inducen pérdida de caracteres y errores de concordancia.
- vLLM con MTP no soporta `min_p`; hay que recurrir a `top_k=20` y `top_p=0.90`.
- El modelo principal está orientado a contenido NSFW y reescritura de novelas; existen riesgos de generación de contenido sensible y de alucinación en la reescritura de hechos.
- El campo de idioma se limita al chino; no hay garantías de calidad en castellano u otros idiomas.
- La licencia Apache 2.0 permite uso comercial, pero el autor restringe el uso a fines de investigación y prohíbe explícitamente usos ilegales.
- El repositorio no presenta descargas ni likes en el momento de la consulta, lo que limita la validación comunitaria independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/beileng/rewrite4-medium-dflash2
- Modelo principal BF16: https://huggingface.co/beileng/rewrite4-medium-bf16
- Modelo principal FP8: https://huggingface.co/beileng/rewrite4-medium-fp8
- Modelo principal NVFP4: https://huggingface.co/beileng/rewrite4-medium-nvfp4
- GGUF Q8_0: https://huggingface.co/beileng/rewrite4-medium-q8_0
- GGUF IQ4_XS: https://huggingface.co/beileng/rewrite4-medium-iq4xs
- GGUF Q4_K_M: https://huggingface.co/beileng/rewrite4-medium-q4km
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
