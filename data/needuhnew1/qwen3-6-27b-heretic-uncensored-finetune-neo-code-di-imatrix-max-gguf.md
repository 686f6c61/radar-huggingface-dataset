# needuhnew1/Qwen3.6-27B-Heretic-Uncensored-FINETUNE-NEO-CODE-Di-IMatrix-MAX-GGUF

## Resumen

Qwen3.6-27B-Heretic-Uncensored-FINETUNE-NEO-CODE-Di-IMatrix-MAX-GGUF es una cuantizacion GGUF de un fine-tune no censurado del modelo Qwen3.6-27B. El autor de la cuantizacion es needuhnew1, mientras que el modelo base sobre el que se construye es DavidAU/Qwen3.6-27B-Heretic2-Uncensored-Finetune-Thinking, que a su vez parte del Qwen3.6-27B original de Team Qwen. El pipeline declarado es image-text-to-text y los tags incluyen heretic, uncensored, abliterated y fine tune, lo que indica que se ha aplicado una tecnica de abliteracion (eliminacion de direcciones de rechazo en el espacio de activaciones) seguida de un ajuste fino.

El modelo resuelve el problema de los rechazos excesivos en modelos alineados: segun la model card, la version heretic pasa de 99/100 rechazos en el modelo original a 4/100, con una divergencia KL de 0.0469 respecto al original. Esta orientado a escritura creativa, ficcion, roleplaying y generacion de tramas, aunque la model card afirma que mantiene o supera el rendimiento del Qwen3.6-27B base. El contexto declarado es de 256k tokens.

La relevancia de esta ficha radica en que combina tres capas: un modelo base de 27B (26.895.998.464 parametros segun safetensors), un proceso de des-censura y un ajuste fino, todo empaquetado en cuantizaciones GGUF con matrices de importancia (imatrix) orientadas a preservar precision. El repositorio ocupa 182,2 GB, lo que refleja el conjunto completo de cuantizaciones publicadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.6-27B; detalles internos no disponibles) |
| Parametros totales | 26.895.998.464 (26,9B) |
| Parametros activos | no disponible (no se declara como MoE) |
| Longitud de contexto | 256k tokens (segun model card) |
| Tipos de cuantizacion | GGUF en varios niveles: IQ2_M, Q4/IQ4, Q6, entre otros (NEO/Code Di-IMatrix) |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (repo de cuantizaciones); el base se entrena en bfloat16 |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer derivado de Qwen3.6-27B, con 26,9B parametros y una ventana de contexto de 256k tokens. El proceso de construccion tiene tres etapas: primero, una tecnica de abliteracion ("heretic") que elimina las direcciones de activacion asociadas a rechazos; segundo, un ajuste fino mediante Unsloth sobre un dataset personalizado segun la model card; y tercero, la cuantizacion GGUF con matrices de importancia NEO/Code Di-IMatrix, disenadas para equilibrar precision y tamano en lugar de priorizar solo la potencia bruta.

La model card reporta metricas del proceso heretic: divergencia KL de 0.0469 frente al modelo original (valores por debajo de 0.3 se consideran buenos) y 4/100 rechazos frente a 99/100 del original. No se detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni si hubo RLHF o DPO. La innovacion principal declarada es la combinacion de des-censura con un ajuste fino que, segun el autor, mantiene o supera el rendimiento del Qwen3.6-27B base, junto con cuantizaciones que conservan hasta el 94% del rendimiento en BF16 para Q4/IQ4 y cerca del 98% para Q6.

## Capacidades

- Generacion de texto y razonamiento, heredados del modelo Qwen3.6-27B base.
- Escritura creativa: ficcion, cuentos, generacion de tramas y subtramas, continuacion de escenas y roleplaying.
- Capacidades de codigo y matematicas (la model card menciona codigo y matematicas entre los ambitos evaluados en las cuantizaciones).
- Procesamiento image-text-to-text segun el pipeline declarado, aunque no se detallan las capacidades de vision.
- Modo thinking: el modelo base se llama "Thinking" y la model card distingue entre modo instruct y modo thinking.
- Conversaciones multi-turno y contexto largo gracias a los 256k tokens.
- Capacidades multilingues limitadas a ingles y chino segun los metadatos.
- No se documenta soporte explicito de tool calling ni de function calling.

## Casos de uso

- Escritura de ficcion y novelas: el modelo puede generar tramas, subtramas y continuaciones de escenas con coherencia en contextos largos, aprovechando los 256k tokens para mantener arcos narrativos extensos.
- Roleplaying y narrativa interactiva: la des-censura permite dialogos sin rechazos en generos como romance o ciencia ficcion, donde los modelos alineados suelen bloquear contenido.
- Generacion de guiones y storyboards: combinado con el pipeline image-text-to-text, puede servir para describir escenas visuales y generar texto asociado a imagenes.
- Asistencia a escritores en produccion editorial: borradores, reescrituras y variaciones de estilo con cuantizaciones Q6 que conservan cerca del 98% del rendimiento en BF16.
- Investigacion sobre alineacion y des-censura: util para estudiar el efecto de la abliteracion comparando el modelo heretic con el Qwen3.6-27B original (divergencia KL de 0.0469).
- Despliegue local con llama.cpp u Ollama: las cuantizaciones IQ2_M y Q4 permiten ejecutar el modelo en hardware de consumo, con IQ2_M conservando el 83% del rendimiento en BF16 segun la model card.
- Generacion de codigo y matematicas en entornos sin restricciones de contenido: la model card indica que las cuantizaciones se evaluaron tambien en codigo y matematicas.

## Benchmarks y rendimiento

La model card incluye benchmarks internos (Nightmedia) en modo instruct con cuantizacion mxfp8, comparando el fine-tune heretic con el Qwen3.6-27B base. Los valores se presentan de forma parcial.

| Benchmark | Heretic2-Finetune-Thinking | Qwen3.6-27B base |
|---|---|---|
| ARC-C | 0.673 | 0.647 |
| ARC-E | 0.846 | 0.803 |
| BoolQ | 0.905 | 0.910 |
| HellaSwag | no disponible | 0.773 |
| OpenBookQA | no disponible | 0.450 |
| PIQA | no disponible | 0.806 |
| Winogrande | no disponible | 0.742 |

Las metricas de heretic reportadas son divergencia KL de 0.0469 y 4/100 rechazos frente a 99/100 del original. No se han publicado resultados de MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; para 26,9B parametros, una cuantizacion Q4 ronda los 16-18 GB y Q6 en torno a 22-24 GB, aunque son estimaciones no confirmadas por el autor.
- GPU recomendadas: A100 o H100 para BF16 completo (aproximadamente 54 GB de pesos); RTX 4090 (24 GB) para cuantizaciones Q4/Q6.
- Cabe en GPU de consumo: si, en RTX 4090 con Q4 o Q6; las cuantizaciones IQ2_M podrian caber en GPUs de 12-16 GB.
- Opciones de despliegue: llama.cpp, Ollama y otros runners compatibles con GGUF; el tag endpoints_compatible sugiere compatibilidad con endpoints de inferencia.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Este modelo (Qwen3.6-27B heretic GGUF) | 26,9B | 256k | apache-2.0 | Des-censurado, orientado a ficcion y uso general |
| Qwen3.6-27B (base) | 27B (aprox.) | 256k | no disponible en la informacion | Modelo original alineado, 99/100 rechazos |
| DavidAU/Qwen3.6-27B-Fable-Fusion-711 | no disponible | no disponible | no disponible | Segun la model card, supera a este modelo e incluye cuantizaciones MTP |
| Qwen3.6-40B-Claude-4.6-Opus-Deckard | 40B (aprox.) | no disponible | no disponible | Version mayor orientada a creatividad e investigacion |

## Limitaciones y advertencias

- La des-censura implica que el modelo puede generar contenido sensible, ofensivo o inapropiado; no es apto para aplicaciones orientadas al publico sin filtros adicionales.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se han publicado evaluaciones especificas de factualidad.
- Idiomas limitados a ingles y chino; el rendimiento en castellano no esta documentado.
- La licencia apache-2.0 permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del modelo des-censurado en produccion.
- Las metricas de benchmarks son parciales y algunas filas no estan disponibles; la comparacion con el modelo base se hizo en modo instruct, no en modo thinking.
- El repositorio ocupa 182,2 GB, lo que exige planificacion de almacenamiento para descargar el conjunto completo de cuantizaciones.
- No se documenta soporte de tool calling ni de agentes, lo que limita su uso en pipelines automatizados complejos.

## Enlaces

- Hugging Face: https://huggingface.co/needuhnew1/Qwen3.6-27B-Heretic-Uncensored-FINETUNE-NEO-CODE-Di-IMatrix-MAX-GGUF
- Modelo base: https://huggingface.co/DavidAU/Qwen3.6-27B-Heretic2-Uncensored-Finetune-Thinking
- Perfil del autor del base: https://huggingface.co/DavidAU
- Colecciones del autor del base: https://huggingface.co/DavidAU/collections
- Modelo sucesor segun la model card: https://huggingface.co/DavidAU/Qwen3.6-27B-Fable-Fusion-711-Uncensored-Heretic-NM-DAU-NEO-MAX-MTP-GGUF
- Version 40B: https://huggingface.co/DavidAU/Qwen3.6-40B-Claude-4.6-Opus-Deckard-Heretic-Uncensored-Thinking-NEO-CODE-Di-IMatrix-MAX-GGUF
