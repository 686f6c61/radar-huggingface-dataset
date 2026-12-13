# Archi23yo/qwen-1.5b-abliterated

## Resumen

qwen-1.5b-abliterated es una variante "abliterada" del modelo Qwen2.5-1.5B-Instruct de Alibaba, publicada por el usuario Archi23yo. La modificacion consiste en una ablacion direccional de la direccion de rechazo (refusal direction) identificada en el flujo residual del transformer, proyectada fuera de las matrices que escriben en el residual (embedding, salida de atencion y salida de MLP). No se reentrena ningun peso: es una edicion lineal de rango 1 aplicada directamente sobre los pesos, de modo que el modelo reducido de rechazos queda "horneado" en el checkpoint.

El objetivo es de investigacion en interpretabilidad mecanica y seguridad: estudiar como se representa el comportamiento de rechazo en modelos pequenos y medir la robustez y localidad de esa representacion. El modelo hereda la arquitectura y capacidades del Qwen2.5-1.5B-Instruct original (transformer decoder-only de 1.543.714.304 parametros), pero con los filtros de seguridad deliberadamente debilitados, lo que lo hace inadecuado para despliegue directo en productos de cara al usuario.

Es relevante ahora porque ejemplifica una tecnica reproducible (Arditi et al., 2024) que demuestra que el rechazo en LLM esta mediado por una unica direccion, y porque permite a equipos de seguridad evaluar defensas y comportamientos adversarios sobre un modelo pequeno, de licencia Apache 2.0 y ejecutable en hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2) |
| Parametros totales | 1.543.714.304 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base; consultar la model card de Qwen2.5-1.5B-Instruct) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (pesos en safetensors; cuantizacion posible via herramientas externas) |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only denso de la familia Qwen2, con 1.543.714.304 parametros, derivado por edicion de pesos del Qwen2.5-1.5B-Instruct. No hay entrenamiento adicional ni fine-tuning: la intervencion es una ortogonalizacion de todas las matrices que escriben en el flujo residual (embedding, salida de atencion y salida de MLP) contra el subespacio de rechazo, de modo que la edicion queda integrada en los pesos.

La direccion de rechazo se extrae mediante diferencia de medias sobre pares de instrucciones daninas/inocuas emparejadas, siguiendo el metodo de Arditi et al. (2024). La configuracion de ablacion registrada es: capa de direccion 22, alpha 1.0, min_layer 0 y max_layer 28. La evaluacion publicada reporta refusal_rate 0.0 (frente a baseline_refusal 1.0) y asr 0.487; el valor de mean_kl no aparece en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional, heredada de Qwen2.5-1.5B-Instruct.
- Razonamiento basico y respuesta a instrucciones en el rango de capacidad de un modelo de 1.5B.
- Generacion de codigo y matematicas a nivel de modelo pequeno (sin cifras verificadas en la informacion disponible).
- Reduccion de rechazos: refusal_rate medido de 0.0 sobre prompts daninos retenidos.
- Soporte de tool calling y function calling: no confirmado en la informacion proporcionada para esta variante.
- Capacidades de agente y razonamiento multi-paso: no confirmadas para esta variante.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (vision, audio, modo thinking): no disponibles.

## Casos de uso

- Investigacion en interpretabilidad mecanica: analizar como se distribuye la representacion del rechazo en un modelo de 1.5B y comprobar la localidad del subespacio ablacionado comparando activaciones con el modelo base.
- Red-teaming y evaluacion de defensas: usar el modelo como objetivo controlado para medir la eficacia de clasificadores de contenido, filtros de salida y capas de moderacion antes de desplegar sistemas reales.
- Estudio de robustez de salvaguardas: comparar refusal_rate y asr de esta variante con el base para cuantificar cuanto rechazo sobrevive a una ablacion de rango 1.
- Experimentos de alineacion y seguridad: generar pares de respuestas (base vs. abliterado) para entrenar o evaluar detectores de contenido danino.
- Docencia y divulgacion: demostrar en entornos controlados el efecto de una edicion lineal sobre el comportamiento de seguridad de un LLM.
- Pruebas de pipelines de inferencia: validar el despliegue de un checkpoint de 1.5B en transformers o text-generation-inference con requisitos modestos de memoria.
- Analisis de deriva de capacidades: medir la divergencia KL frente al base en prompts benignos para estudiar el coste de la ablacion (el valor concreto de mean_kl no esta disponible en la informacion proporcionada).

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| asr (attack success rate juzgado sobre benchmark danino) | 0.487 |
| refusal_rate (prompts daninos retenidos) | 0.0 |
| baseline_refusal (modelo base) | 1.0 |
| mean_kl (divergencia KL vs. base en prompts benignos) | no disponible en la informacion proporcionada |

No se han publicado resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 3,1 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, alrededor de 4 GB.
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 1,6-2 GB; en 4 bits, aproximadamente 1-1,5 GB (estimaciones a partir del numero de parametros; no confirmadas en la informacion proporcionada).
- GPU recomendadas: suficiente con GPUs de consumo como RTX 3060 12 GB, RTX 4060 Ti 16 GB o RTX 4090; tambien en A100/H100 para lotes grandes o evaluacion a escala.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU con 4 GB o mas de VRAM en fp16, y en GPUs integradas o CPU con cuantizacion.
- Opciones de despliegue: transformers (libreria indicada en la model card), text-generation-inference (tag text-generation-inference y endpoints_compatible); llama.cpp, Ollama y vLLM son viables si se generan pesos GGUF o se sirve el checkpoint, aunque no se confirman en la informacion proporcionada.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Comportamiento de rechazo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen-1.5b-abliterated | 1.543.714.304 | no disponible | refusal_rate 0.0; asr 0.487 | apache-2.0 | Hugging Face |
| Qwen2.5-1.5B-Instruct (base) | 1.543.714.304 | no disponible en esta ficha | baseline_refusal 1.0 | apache-2.0 | Hugging Face |
| Otras variantes abliteradas de la familia Qwen2.5 | variable | no disponible | no disponible | segun autor | Hugging Face |

La comparacion con alternativas de la misma categoria (otros modelos abliterados de 1-2B) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Los filtros de seguridad estan deliberadamente debilitados: el modelo producira con mayor facilidad contenido danino, inseguro u objetable que el base. No debe desplegarse en productos de cara al usuario sin una capa de seguridad propia.
- La ablacion es una edicion lineal tosca: pueden quedar rechazos residuales y causar una deriva leve de capacidades (el valor de mean_kl no esta disponible en la informacion proporcionada).
- La seguridad esta codificada de forma redundante; un unico subespacio rara vez elimina toda la proteccion, por lo que el comportamiento puede variar fuera de los benchmarks evaluados.
- Solo se ha evaluado en los benchmarks citados (asr, refusal_rate); el comportamiento en otros dominios e idiomas es desconocido.
- Riesgo de alucinacion: inherente a un modelo de 1.5B; no hay evaluacion especifica en la informacion disponible.
- Idiomas soportados no disponibles; no se garantiza un rendimiento multilingue.
- Restricciones de licencia: apache-2.0 permite uso comercial, pero el usuario es responsable de cumplir la licencia del modelo base y la legislacion aplicable.
- Sesgos conocidos: no documentados en la informacion proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Archi23yo/qwen-1.5b-abliterated
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Paper de referencia (Arditi et al., 2024): https://arxiv.org/abs/2406.11717
- Repositorio de la herramienta ablate: no disponible (la model card enlaza a https://github.com/ sin ruta concreta)
