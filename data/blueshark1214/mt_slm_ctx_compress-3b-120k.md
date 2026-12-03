# BlueShark1214/mt_slm_ctx_compress-3b-120k

## Resumen

mt_slm_ctx_compress-3b-120k es un ajuste fino (fine-tuning) del modelo ibm-granite/granite-4.0-h-micro, desarrollado por el usuario BlueShark1214 y publicado en Hugging Face. Se trata de un modelo especializado para la tarea de compresión de contexto dentro de la arena "ctx_compress-3b-120k" de la plataforma Microtensor, un entorno de evaluación competitiva de modelos de lenguaje pequeños.

El modelo parte de la arquitectura híbrida de Granite 4.0 (combinación de atención y capas lineales tipo Mamba, denominada granitemoehybrid) y aplica un ajuste LoRA con rango 32 sobre las capas de atención y las capas lineales Mamba, entrenando sobre sesiones de longitud completa y fusionando después los pesos a bf16. El resultado es un checkpoint de aproximadamente 3.190 millones de parámetros con pesos en safetensors.

Su relevancia es acotada: se trata de una submission a una competición concreta, con licencia propia de la plataforma (microtensor-submission) y sin documentación pública sobre idiomas, benchmarks o rendimiento. Es útil como referencia para quienes investigan técnicas de compresión de contexto o quieren reproducir el proceso de ajuste sobre Granite 4.0 h-micro.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | granitemoehybrid (híbrida atención + capas lineales Mamba), base Granite 4.0 h-micro |
| Parametros totales | 3.191.396.096 |
| Parametros activos | no disponible |
| Longitud de contexto | 120k (según el identificador del modelo y la arena ctx_compress-3b-120k) |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | no disponible |
| Licencia | microtensor-submission (other) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura granitemoehybrid de ibm-granite/granite-4.0-h-micro, que combina bloques de atención con capas lineales de tipo Mamba en un diseño híbrido orientado a eficiencia en contextos largos. Sobre esta base se aplicó un ajuste LoRA con rango r=32 sobre las capas de atención y las capas lineales Mamba, entrenando sobre sesiones de longitud completa (full-length sessions) y fusionando posteriormente los adaptadores en los pesos base en precisión bf16. El registro de entrenamiento se encuentra en el directorio `training/` del repositorio, con un fichero `recipe.json` que documenta la receta.

No se dispone de información pública sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. La model card únicamente indica el método LoRA y el checkpoint base (commit d5f01a3ea75f088947be3aae039f4ad52837dfde, Apache-2.0).

## Capacidades

- Generación de texto y razonamiento general, heredadas del modelo base Granite 4.0 h-micro.
- Compresión de contexto: capacidad especializada para la que fue entrenado, orientada a la arena ctx_compress-3b-120k.
- Procesamiento de contextos largos de hasta 120k tokens (según el identificador y la configuración de la arena).
- Soporte de tool calling y function calling: no confirmado en la información disponible, aunque el modelo base Granite 4.0 lo incluye.
- Capacidades multilingües: no disponibles.
- Modo thinking, visión o audio: no disponibles.

## Casos de uso

- Investigación en compresión de contexto: el modelo sirve como referencia para estudiar cómo un ajuste LoRA sobre Granite 4.0 h-micro afecta a tareas de resumen y condensación de contextos extensos de hasta 120k tokens.
- Reproducción de experimentos de ajuste: el directorio `training/` con `recipe.json` permite replicar la receta LoRA (r=32 sobre atención y capas Mamba) en entornos de investigación.
- Evaluación comparativa en arenas de modelos pequeños: útil para participantes de Microtensor que quieran comparar su propia submission contra este checkpoint.
- Procesamiento de documentos largos en prototipos: con 120k tokens de contexto, puede emplearse para tareas de extracción o resumen sobre documentos extensos en fase de experimentación.
- Base para fine-tuning posterior: al ser un checkpoint bf16 de 3,2B parámetros, puede servir como punto de partida para ajustes específicos de dominio.
- Docencia y divulgación: ejemplo práctico de fusión de adaptadores LoRA en un modelo híbrido atención-Mamba.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 6,4 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, entre 8 y 12 GB según longitud de contexto.
- VRAM estimada en cuantización de 8 bits: en torno a 3,5-4 GB para pesos.
- VRAM estimada en cuantización de 4 bits: en torno a 2-2,5 GB para pesos.
- GPU recomendadas: A100, H100 o L40S para contextos largos de 120k tokens; RTX 4090 (24 GB) para inferencia en bf16 con contextos moderados.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más en cuantización de 8/4 bits; en bf16 se recomienda 12 GB o más.
- Opciones de despliegue: transformers (AutoModelForCausalLM, según la model card), vLLM y TGI para servir en producción; llama.cpp y Ollama si se generan cuantizaciones GGUF (no publicadas en el repositorio).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| mt_slm_ctx_compress-3b-120k | 3,19B | 120k | microtensor-submission | Hugging Face (43 descargas) |
| ibm-granite/granite-4.0-h-micro | no disponible en la información | no disponible en la información | Apache-2.0 | Hugging Face (modelo base) |
| Alternativas de ~3B para contexto largo | no disponible | no disponible | no disponible | no disponible |

La única comparación fiable con los datos disponibles es frente al modelo base, del que este checkpoint deriva mediante ajuste LoRA. No se dispone de información sobre otros modelos comparables de la misma categoría.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al derivar de Granite 4.0 h-micro, puede heredar los sesgos del modelo base.
- Riesgo de alucinación: no evaluado; no hay benchmarks publicados que cuantifiquen su fiabilidad.
- Limitaciones de contexto o idioma: la ventana de 120k se infiere del identificador y la arena, no de una especificación formal; los idiomas soportados no están documentados.
- Restricciones de licencia: la licencia microtensor-submission remite a los términos de Microtensor (https://www.microtensor.cloud/terms), que deben revisarse antes de cualquier uso comercial; no es una licencia permisiva tipo Apache-2.0.
- El modelo está diseñado para una arena específica de competición; su rendimiento fuera de esa tarea no está validado.
- Ausencia de cuantizaciones publicadas (GGUF, AWQ, GPTQ) en el repositorio, lo que limita el despliegue en entornos de bajos recursos sin trabajo adicional.
- Repositorio con muy poca tracción (43 descargas, 0 likes) y sin pipeline declarado; no se recomienda para producción sin evaluación propia.

## Enlaces

- Hugging Face: https://huggingface.co/BlueShark1214/mt_slm_ctx_compress-3b-120k
- Modelo base: https://huggingface.co/ibm-granite/granite-4.0-h-micro
- Términos de licencia Microtensor: https://www.microtensor.cloud/terms
- Plataforma Microtensor: https://www.microtensor.cloud
