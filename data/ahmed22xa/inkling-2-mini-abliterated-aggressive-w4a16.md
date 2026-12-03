# ahmed22xa/Inkling-2-Mini-Abliterated-Aggressive-W4A16

## Resumen

Inkling-2-Mini-Abliterated-Aggressive-W4A16 es una variante modificada del modelo Inkling 2 Mini, publicada por el usuario ahmed22xa en Hugging Face. Se trata de un modelo multimodal de tipo image-text-to-text con 26.770.847.232 parámetros totales, empaquetado en 25 shards de safetensors con un total de 17,8 GB en el repositorio. La modificación consiste en una edición denominada "abliterated aggressive" aplicada sobre los pesos de atención, orientada a reducir el comportamiento de rechazo del modelo original.

El cambio principal afecta a 40 tensores de atención (denominados `wo_ud` y `wq_du`, en las capas 4 a 23), donde se reescribe la dirección de rechazo directamente en los pesos en lugar de mediante un fichero adicional. Respecto al checkpoint de referencia de unsloth, difieren 164 de 734 tensores, incluyendo los tensores de atención de todos los bloques y los tensores `ffn_down_exps` y `ffn_gate_inp` en los bloques 6 a 23. Los 570 tensores restantes son idénticos bit a bit.

La versión publicada está cuantizada en W4A16 (NVFP4, mediante ModelOpt) y está pensada para ser servida con vLLM o SGLang, que leen los shards directamente. Incluye además un bloque drafter MTP separado (`mtp.safetensors`) que el servidor utiliza para decodificación especulativa con DFlash2. La licencia es "other" y no se especifican los idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), segun los tensores `ffn_down_exps` y `ffn_gate_inp`; familia Inkling 2 |
| Parametros totales | 26.770.847.232 (26,77 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W4A16 (NVFP4, ModelOpt); existe una version GGUF de referencia del autor (UD-Q4_K_XL) |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | safetensors (25 shards + `mtp.safetensors` para el drafter MTP) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura de la familia Inkling 2, de tipo transformer con componentes de mezcla de expertos, tal como evidencian los tensores `ffn_down_exps` y `ffn_gate_inp` presentes en los bloques 6 a 23. Incluye un bloque MTP (multi-token prediction) separado en `mtp.safetensors`, que actúa como drafter para decodificación especulativa mediante DFlash2, lo que permite acelerar la generación al proponer varios tokens por paso y validarlos en paralelo.

No se dispone de información sobre el proceso de entrenamiento original (número de tokens, composición del dataset, uso de RLHF o DPO). La modificación "abliterated aggressive" no es un reentrenamiento, sino una edición de pesos: se altera un valor en 40 tensores de atención (`wo_ud`, `wq_du`, capas 4 a 23) para reescribir la dirección de rechazo dentro de las propias matrices de atención, sin ficheros auxiliares. El pipeline de construcción descrito por el autor consta de tres pasos: edición del safetensors, conversión a GGUF mediante `tools/ik2/checkpoint_gguf.py` y requantización de los expertos a W4A16, dejando el resto de tensores sin cambios para preservar el efecto de la edición.

## Capacidades

- Generación de texto y conversación multi-turno en un modelo de 26,77 mil millones de parámetros.
- Procesamiento de imagen y texto (pipeline image-text-to-text), con entrada multimodal.
- Razonamiento y generación de código, capacidades heredadas del modelo base Inkling 2 Mini (no verificadas en la información disponible).
- Decodificación especulativa mediante el drafter MTP incluido, con soporte del servidor para DFlash2.
- Comportamiento de rechazo reducido por diseño, fruto de la edición abliterated aggressive.
- Compatibilidad con endpoints y despliegue en vLLM y SGLang.
- Soporte de tool calling y agentes: no disponible en la información proporcionada.

## Casos de uso

- Despliegue de un asistente conversacional multimodal en producción: el modelo acepta imagen y texto y puede servirse con vLLM o SGLang leyendo directamente los 25 shards, lo que facilita su integración en infraestructura existente de inferencia.
- Investigación sobre alineación y comportamiento de rechazo: al incorporar una edición abliterated documentada tensor a tensor, permite estudiar cómo cambia la tasa de rechazo al modificar únicamente los pesos de atención de las capas 4 a 23, comparándolo con el checkpoint original.
- Evaluación de cuantización NVFP4 en hardware moderno: la versión W4A16 con ModelOpt sirve para medir la pérdida de calidad y la ganancia de throughput frente al modelo en precisión completa en GPUs con soporte de FP4.
- Aceleración de inferencia con decodificación especulativa: el bloque MTP separado permite configurar DFlash2 en el servidor para reducir la latencia por token en cargas de generación larga.
- Prototipado de aplicaciones image-text-to-text: pipelines de descripción de imágenes, extracción de información de documentos escaneados o respuesta a preguntas sobre capturas, aprovechando la entrada multimodal.
- Benchmarking de modelos abliterated: comparar los 164 tensores modificados frente a los 570 idénticos permite aislar el efecto de la edición en tareas de seguridad y utilidad, con una reproducibilidad alta gracias a la documentación del pipeline.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El repositorio ocupa 17,8 GB en safetensors W4A16, por lo que los pesos caben en GPUs con al menos 24 GB de VRAM para la carga del modelo, si bien el runtime y el contexto consumen memoria adicional.
- Para inferencia con vLLM o SGLang se recomienda GPU de centro de datos con soporte de FP4: NVIDIA H100, H200 o B200; las tarjetas Ada (L40S, RTX 4090) pueden ejecutar la cuantización NVFP4 pero con menor eficiencia.
- En GPUs de consumo, una RTX 4090 (24 GB) o RTX 5090 (32 GB) son candidatas para el peso cuantizado, aunque el margen para contexto largo y caché KV es limitado; no se dispone de cifras verificadas de VRAM total en ejecución.
- Opciones de despliegue: vLLM y SGLang son los motores indicados por el autor; llama.cpp y Ollama no están confirmados para este formato W4A16, aunque existe una versión GGUF de referencia del mismo autor.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-Abliterated-Aggressive-W4A16 | 26,77 mil millones | no disponible | W4A16 (NVFP4) | other | Hugging Face, 86 descargas |
| Inkling-2-Mini-Abliterated-Aggressive-UD-Q4_K_XL (unsloth) | no disponible | no disponible | GGUF Q4_K_XL | no disponible | Hugging Face |
| Modelo base Inkling 2 Mini | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- La edición abliterated aggressive reduce deliberadamente el comportamiento de rechazo, lo que puede aumentar la probabilidad de generar contenido inapropiado, inseguro o fuera de política; no es adecuado para aplicaciones orientadas al público sin filtros adicionales.
- La licencia "other" no especifica términos de uso comercial; es necesario consultar el texto completo de la licencia antes de desplegar el modelo en producción.
- No se documentan los idiomas soportados, por lo que el rendimiento multilingüe es incierto y debe validarse empíricamente.
- No se publican datos de contexto máximo, benchmarks ni evaluación de sesgos; el riesgo de alucinación es el propio del modelo base, no medido en esta variante.
- El autor indica que los protocolos de medición están en un repositorio privado (`maya-external-engines`), por lo que las afirmaciones sobre la edición no son verificables de forma independiente a partir de la información pública.
- El modelo requiere motores específicos (vLLM, SGLang) y un bloque drafter MTP separado; un despliegue incorrecto de `mtp.safetensors` puede degradar el rendimiento o impedir la decodificación especulativa.
- La fecha de creación del repositorio (2026-12-02) y el reducido número de descargas (86) y likes (0) sugieren poca validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ahmed22xa/Inkling-2-Mini-Abliterated-Aggressive-W4A16
- Repositorio de protocolos de medición (privado, citado por el autor): https://github.com/nopnop9090/maya-external-engines
