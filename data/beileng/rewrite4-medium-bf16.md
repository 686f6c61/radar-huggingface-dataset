# beileng/rewrite4-medium-bf16

## Resumen

`rewrite4-medium` es un modelo de generación de texto en chino especializado en la reescritura de novelas web (网文) para eliminar el estilo "AI slop" o "八股" (fórmulas repetitivas típicas de los modelos generativos). Lo desarrolla el usuario independiente `beileng` y se publica bajo licencia Apache 2.0. Se trata de un fine-tuning del modelo base `Qwen/Qwen3.8-27B`, un transformer denso de aproximadamente 27 mil millones de parámetros (26.895.998.464 según los pesos en safetensors), distribuido en formato BF16 con un tamaño de repositorio de 54,7 GB.

El modelo no está pensado para crear ficción desde cero, sino para recibir un texto ya generado por otro LLM (con anotaciones de probabilidad de "AI-ismo" por frase, generadas por un clasificador externo `jevnovel3 0.8B`) y reescribirlo manteniendo la trama y los personajes, pero con un registro más natural y humano. Su flujo característico incluye una cadena de pensamiento de edición (etiquetas think) en la que diagnostica muletillas, calcos del inglés, ritmo y estructura de acciones, seguida del texto reescrito.

La versión actual (diciembre de 2026) incorpora mejoras específicas en expresión NSFW, preservación de formato frontend (etiquetas HTML, barras de estado `<MagicStatus>`) y consistencia multilingüe/dialectal. Además, incluye una cabeza de decodificación especulativa MTP (Multi-Token Prediction) reentrenada mediante destilación KL on-policy, lo que acelera la inferencia en vLLM y llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3.8-27B), con cabeza MTP de decodificación especulativa |
| Parametros totales | 26.895.998.464 (~26,9 B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No especificada en la model card; se recomienda configurar el servidor con 14336–16384 tokens y `max_tokens` de 10240 |
| Tipos de cuantizacion | BF16 (este repo), FP8 (W8A8), GGUF IQ4_XS, NVFP4 v3 (mencionados por el autor) |
| Idiomas soportados | Chino (`zh`) principal; preserva otros idiomas y dialectos presentes en el texto de entrada |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16); GGUF disponible en variantes del autor |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3.8-27B`, un transformer denso de aproximadamente 27B parámetros. Sobre esa base, el autor aplica un fine-tuning con LoRA estratificado ("分层 LoRA") con rangos efectivos ajustados por módulo, entrenado sobre el dataset `v15` (publicado en `beileng/rewrite-v15`). Este dataset está orientado a la tarea de reescritura de novelas web chinas y cubre cuatro dominios según la descripción del autor.

La innovación técnica más destacable es la inclusión de una cabeza MTP (Multi-Token Prediction) reentrenada mediante destilación KL on-policy, que actúa como decodificador especulativo para acelerar la generación. El autor indica que las versiones recientes de vLLM y llama.cpp soportan esta cabeza de forma nativa. No se especifican en la información disponible el número exacto de tokens de entrenamiento, la composición detallada del dataset ni si hubo fases de RLHF o DPO; el autor solo menciona "on-policy KL distillation" para la cabeza MTP.

## Capacidades

- Reescritura de texto narrativo en chino con eliminación de fórmulas repetitivas ("去 AI 味"), preservando trama y personajes.
- Generación de una cadena de pensamiento de edición (etiquetas think) que diagnostica problemas de estilo antes de producir el texto final.
- Expresión NSFW especializada (el autor la destaca como capacidad diferencial de esta generación).
- Preservación de formato frontend: etiquetas HTML y barras de estado como `<MagicStatus>` se mantienen intactas (100 % según la prueba del autor).
- Consistencia multilingüe y dialectal: mantiene el idioma o dialecto del texto original.
- Procesamiento de anotaciones de probabilidad de "AI-ismo" por frase (`【0.xxx】` o `【NA】` cuando no hay clasificador).
- Modo conversacional (`conversational` en los tags) y compatibilidad con endpoints de inferencia.
- No se documentan capacidades de visión, audio, tool calling ni razonamiento matemático o de código.

## Casos de uso

- Reescritura editorial de novelas web: recibir capítulos generados por un LLM y reescribirlos para que suenen humanos, manteniendo la trama; el modelo está entrenado exactamente para este flujo con anotaciones JEV por frase.
- Humanización de contenido generado en pipelines de publicación: integrar el modelo como paso posterior a la generación para reducir la detección de "AI slop" antes de publicar en plataformas de ficción.
- Preservación de formato en ficción interactiva: al mantener etiquetas HTML y barras de estado, se puede usar en novelas web con elementos de interfaz (estados de personaje, marcadores) sin romper el renderizado.
- Localización y consistencia de registro: para textos con diálogos en dialectos o cambios de idioma, el modelo conserva el registro original mientras mejora la naturalidad.
- Edición asistida con diagnóstico: la cadena de pensamiento de edición puede revisarse para entender qué problemas detectó el modelo, útil en herramientas de asistencia editorial.
- Investigación sobre estilos generativos: como banco de pruebas para estudiar la eliminación de sesgos estilísticos de LLM en chino, con métricas JEV y solapamiento de 4-gramas reportadas por el autor.

## Benchmarks y rendimiento

El autor reporta una evaluación propia basada en JEV (una métrica de probabilidad de "AI-ismo" por frase) sobre 13 textos de distintos géneros, con la configuración de muestreo recomendada (`T=0.90, min_p=0.08, top_p=1.0, top_k=-1, rp=1.0`):

| Metrica | Resultado |
|---|---|
| Textos evaluados | 13 |
| JEV medio del original | 0,1692 |
| JEV medio tras reescritura | 0,1045 (−38,2 %) |
| Frases con JEV ≥ 0,20 antes / después | 173 / 54 (−68,8 %) |
| Frases con JEV ≥ 0,35 antes | 92 |
| Tasa de truncamiento | 0/13 |
| Solapamiento de 4-gramas con el original | 0,274 |
| Preservación de `<MagicStatus>` | 100 % |

No se han publicado resultados en benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Las cifras anteriores son métricas internas del autor, no comparables directamente con benchmarks académicos.

## Requisitos de hardware

- BF16 (este repo): 54,7 GB de pesos; requiere aproximadamente 60 GB de VRAM solo para pesos, más KV cache; GPU de 80 GB (A100/H100) o multi-GPU.
- FP8 (W8A8): recomendado por el autor para 32 GB o 48 GB de VRAM; es el peso usado en producción según la model card.
- GGUF IQ4_XS: 14,4 GB; el autor lo recomienda como opción principal para la mayoría de usuarios y cabe en GPU de 16 GB.
- NVFP4 v3: variante cuantizada adicional mencionada, sin cifras de VRAM en la información disponible.
- Despliegue: vLLM (con soporte MTP y `min_p`) y llama.cpp (con `--min-p`, `--top-p 1.0`, `--top-k 0`, `--repeat-penalty 1.0`).
- Contexto de servidor recomendado: 14336–16384 tokens; `max_tokens` de hasta 10240.
- Latencia y throughput: no disponibles; el autor menciona que la cabeza MTP acelera la decodificación especulativa, pero sin cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especialidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rewrite4-medium (este) | ~26,9 B denso | no especificado (recomendado 14k–16k) | Reescritura de novelas web en chino, NSFW, formato frontend | Apache 2.0 | Hugging Face |
| Qwen3.8-27B (base) | ~27 B denso | no disponible | Modelo generalista multilingüe | según Qwen (no indicada aquí) | Hugging Face |
| rewrite3 (generación anterior del mismo autor) | no disponible | no disponible | Reescritura de novelas web | Apache 2.0 (presumible) | Hugging Face |
| rewrite4-flash (mismo autor, en desarrollo) | ~3 B activos (MoE) | no disponible | Reescritura rápida, checkpoint temprano | no disponible | Hugging Face (colección) |

No se dispone de datos de benchmarks comparativos entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- El modelo está especializado en chino y en la tarea de reescritura; no es un modelo generalista ni un generador de ficción desde cero.
- Requiere obligatoriamente el `INSTRUCTION.txt` de la versión actual; mezclar prompts de `rewrite3` u omitir el prompt degrada mucho el resultado, según el autor.
- El uso de `repetition_penalty` (incluso 1,02) o de `top_p`/`top_k` produce errores gramaticales y pérdida de caracteres según las pruebas del autor; hay que usar `min_p` y desactivar el resto.
- La cadena de pensamiento de edición puede ser muy larga (miles de caracteres), lo que consume muchos tokens de contexto.
- El autor advierte que en escenas con cambios rápidos entre múltiples personajes puede haber confusión de referentes (problema heredado del dataset `v15` frente a `v16+`).
- Riesgo de alucinación y de desviación de la trama: aunque el modelo busca mantener la historia, no hay garantía de fidelidad total.
- Capacidad NSFW explícita: puede generar contenido para adultos; el autor declara que el modelo es solo para investigación y pide no usarlo para fines ilegales.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías y la model card no documenta evaluaciones de sesgo.
- No se han publicado evaluaciones con benchmarks estándar ni auditorías externas; las métricas son internas del autor.

## Enlaces

- Hugging Face: https://huggingface.co/beileng/rewrite4-medium-bf16
- Dataset de entrenamiento: https://huggingface.co/datasets/beileng/rewrite-v15
- Colección rewrite4-flash: https://huggingface.co/collections/beileng/rewrite4-flash-6b1d6649badee1f4161b53bb
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
