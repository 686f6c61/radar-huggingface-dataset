# casperhansen/Qwen4-35B-A3B-CatTrellis

## Resumen

Qwen4-35B-A3B-CatTrellis es una cuantizacion del modelo Qwen4-35B-A3B, un transformer de tipo Mixture of Experts (MoE) desarrollado originalmente por el equipo Qwen (Alibaba). El modelo base cuenta con 35.000 millones de parametros totales, de los cuales aproximadamente 3.000 millones estan activos por token, e incorpora componentes adicionales descritos por el autor como "20B N-gram PLE" y "2B MTP". La version CatTrellis, publicada por casperhansen, aplica una tecnica de cuantizacion propia denominada CatTrellis para reducir el peso del modelo a bitrates muy bajos manteniendo la calidad.

El modelo resuelve el problema de desplegar un MoE de 35B en entornos con memoria limitada: ofrece tres variantes de cuantizacion (1,76, 2,05 y 2,25 bits por peso) que reducen drasticamente el espacio en disco y VRAM frente a los pesos en FP8 o BF16. La relevancia actual radica en que permite ejecutar un modelo de razonamiento y agentes de gran tamano en infraestructura mas modesta, con perdidas de calidad medidas y documentadas.

La ficha se basa exclusivamente en la informacion publicada en la model card y en los metadatos de Hugging Face. No se dispone de la model card del modelo base ni de especificaciones detalladas de arquitectura, entrenamiento o benchmarks estandar, por lo que muchos campos se marcan como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) transformer; incluye modulo MTP y componente N-gram PLE segun la model card |
| Parametros totales | 35B (aproximado, segun nombre del modelo) |
| Parametros activos | ~3B por token (segun nombre del modelo); la model card anade 20B N-gram PLE y 2B MTP |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | CatTrellis en 1,76 bpw, 2,05 bpw y 2,25 bpw (ramas separadas); torre de vision en 6 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (heredada del modelo base) |
| Formato de pesos | Pesos cuantizados para vLLM (libreria vllm); no se especifica safetensors/GGUF |
| Tamano del repositorio | 156,4 GB (todas las ramas) |
| Modelo base | Qwen/Qwen4-35B-A3B (revision 849378c8db0d) |
| Fecha de publicacion | 7 de diciembre de 2026 |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con 35B parametros totales y unos 3B activos por token, al que la model card anade un componente de 20B "N-gram PLE" y un modulo MTP (Multi-Token Prediction) de 2B. La cuantizacion CatTrellis se aplica mediante asignacion de bitrate mixta guiada por sensibilidad, inicializacion block-LDLQ bilateral (YAQA), reconstruccion con ventana deslizante y una etapa de destilacion KL end-to-end (Stage 2) con calibracion de parada estacionaria. Incluye un drafter MTP de 3 pasos (Scheme-A) y una torre de vision cuantizada a 6 bits.

Sobre esa base se aplica una etapa adicional (Stage 2.5) de destilacion on-policy offline iterativa (OPD) con divergencia KL forward y codigos trellis congelados, disenada para recuperar calidad tras la cuantizacion agresiva. No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo base, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento: la model card evalua el modelo en modo de razonamiento alto (`xhigh`) con `preserve_thinking=True`, lo que indica soporte de modo thinking con etiquetas think.
- Codigo y tareas de terminal: evaluado en Terminal-Bench 4.1 con `claude-code`, lo que sugiere capacidad para tareas de agente en terminal.
- Automatizacion de agentes: evaluado en AutomationBench v1.0.6 con 600 tareas.
- Vision: incluye torre de vision cuantizada a 6 bits, por lo que soporta entrada de imagenes.
- Tool calling / function calling: no confirmado explicitamente en la informacion disponible, aunque el uso con `claude-code` y benchmarks de agentes lo hace plausible.
- Decodificacion especulativa: incorpora un drafter MTP de 3 pasos (Scheme-A).
- Capacidades multilingues: no disponible.
- Audio: no disponible.

## Casos de uso

- Despliegue de agentes de codigo en produccion: la variante 2,05 bpw obtiene 49,50% en AutomationBench v1.0.6 (297/600), lo que la hace adecuada para pipelines de automatizacion con presupuesto de VRAM ajustado.
- Asistente de terminal y operaciones: evaluado con `claude-code` en Terminal-Bench 4.1, puede integrarse en flujos de trabajo de linea de comandos para tareas de administracion y scripting.
- Razonamiento de multiples pasos con contexto largo: el modo `xhigh` y `preserve_thinking` permiten cadenas de razonamiento extensas, util para analisis complejo y planificacion.
- Procesamiento de documentos con vision: la torre de vision a 6 bits permite extraer informacion de imagenes y capturas en flujos de automatizacion.
- Inferencia de bajo coste en vLLM: al estar empaquetado para vLLM, encaja en servicios de inferencia con GPUs de gama media, reduciendo coste por token frente a FP8.
- Experimentacion e investigacion en cuantizacion: las tres ramas de bitrate y los artefactos de evaluacion archivados permiten estudiar el compromiso calidad/compresion en MoE.
- Chat multi-turno con memoria de razonamiento: el modo thinking preservado facilita conversaciones largas donde el modelo conserva su cadena de razonamiento.

## Benchmarks y rendimiento

Datos publicados en la model card (evaluaciones agenticas a `xhigh`, temperatura 1,0, top_p 0,95, top_k 20):

| Variante / rama | KL media (295K pos) | Top-1 | Tier-1 xhigh 16K Runaway / Loop | Terminal-Bench 4.1 (claude-code, 3x) | AutomationBench v1.0.6 (600 tareas) |
|---|---:|---:|---:|---:|---:|
| Qwen4-35B-A3B-FP8 (baseline) | — | — | 31,2% / 12,50% | 13,54% (26/192) | 51,33% (308/600) |
| 2,25 bpw | 0,2224 | 85,16% | 31,2% / 12,50% | pendiente | pendiente |
| 2,05 bpw | 0,2399 | 84,19% | 25,0% / 6,25% | en ejecucion | 49,50% (297/600) |
| 1,76 bpw | 0,2838 | 82,16% | 31,2% / 15,62% | pendiente | pendiente |

La variante 2,05 bpw queda a 1,83 puntos porcentuales del baseline FP8 en AutomationBench y mejora los ratios de runaway/loop en Tier-1. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el repositorio completo ocupa 156,4 GB, pero cada rama de cuantizacion es sustancialmente menor. A 2,05 bpw, un modelo de 35B requiere aproximadamente 9 GB solo para pesos, mas overhead de activaciones, KV cache y componentes adicionales.
- GPU recomendadas: no especificadas en la informacion disponible. Por tamano, una GPU de 24 GB (RTX 4090, L4) podria alojar las variantes de menor bitrate; A100/H100 para mayor contexto y throughput.
- Cabe en GPU de consumo: probable en las ramas de 1,76 y 2,05 bpw, aunque no confirmado por el autor.
- Opciones de despliegue: vLLM (libreria declarada); otras opciones no confirmadas.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-CatTrellis (2,05 bpw) | 35B | ~3B | no disponible | Apache 2.0 | vLLM cuantizado | Hugging Face |
| Qwen4-35B-A3B-FP8 (baseline) | 35B | ~3B | no disponible | Apache 2.0 | FP8 | Hugging Face |
| Qwen4-35B-A3B (original) | 35B | ~3B | no disponible | Apache 2.0 | BF16/safetensors | Hugging Face |

No se dispone de informacion sobre otros modelos comparables de la misma categoria en la documentacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion introduce perdida de calidad medible: KL media de 0,2224 a 0,2838 y Top-1 entre 82,16% y 85,16% frente al modelo sin cuantizar.
- En Terminal-Bench 4.1 solo el baseline FP8 tiene resultado publicado (13,54%); las ramas cuantizadas estan pendientes o en ejecucion, por lo que su rendimiento en tareas de terminal no esta verificado.
- El ratio de runaway/loop en Tier-1 varía entre variantes (6,25% a 15,62%), lo que indica riesgo de bucles en razonamiento largo.
- Riesgo de alucinacion: no cuantificado en la informacion disponible.
- Sesgos conocidos: no documentados.
- Idiomas soportados: no especificados; no se puede garantizar cobertura multilingue.
- Licencia Apache 2.0 permite uso comercial, pero hereda cualquier restriccion del modelo base Qwen4-35B-A3B.
- El modelo depende de vLLM; no se confirma compatibilidad con llama.cpp, Ollama u otros runners.
- El repositorio incluye varias ramas de bitrate; es necesario seleccionar la rama correcta al descargar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/casperhansen/Qwen4-35B-A3B-CatTrellis
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio CatTrellis (DwarfTree): https://github.com/casper-hansen/DwarfTree
- Artefactos de evaluacion: https://huggingface.co/datasets/casperhansen/CatTrellis-eval-results
- Rama 2,25 bpw: https://huggingface.co/casperhansen/Qwen4-35B-A3B-CatTrellis/tree/2.25bpw
- Rama 2,05 bpw: https://huggingface.co/casperhansen/Qwen4-35B-A3B-CatTrellis/tree/2.05bpw
- Rama 1,76 bpw: https://huggingface.co/casperhansen/Qwen4-35B-A3B-CatTrellis/tree/1.76bpw
