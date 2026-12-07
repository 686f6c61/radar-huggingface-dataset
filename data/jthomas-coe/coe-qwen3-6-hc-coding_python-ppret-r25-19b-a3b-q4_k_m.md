# JThomas-CoE/coe-qwen3.6-hc-coding_python-ppret-r25-19b-a3b-q4_k_m

## Resumen

`coe-qwen3.6-hc-coding_python-ppret-r25-19b-a3b-q4_k_m` es un especialista en Python derivado por poda y reparacion posterior del modelo MoE `Qwen/Qwen3.6-35B-A3B`. Lo publica JThomas-CoE dentro de su programa de investigacion College of Experts (CoE), que estudia la extraccion quirurgica de subredes especializadas a partir de arquitecturas mixture-of-experts. El modelo parte de una version ya podada al 50% de los expertos enrutados (de 256 a 128 por capa en las 40 capas, conservando el experto compartido y la cabeza MTP) y anade una etapa de entrenamiento de reparacion y mejora (`ppret`) que no incrementa el tamano del archivo.

La relevancia del release es que demuestra que un especialista podado puede recuperar y superar a su modelo padre sin podar en tareas de su dominio. Segun la model card, el especialista previo sin reparar necesitaba modo think-off porque la poda eliminaba expertos de supresion de bucles, provocando bucles severos en modo think-on. La etapa `ppret` restaura el modo think-on nativo y reduce el consumo de tokens en mas de un orden de magnitud.

El modelo se distribuye en cuantizacion Q4_K_M (GGUF) con un tamano en disco de 13,38 GB, lo que lo hace apto para entornos con 16 GB de VRAM. La licencia es Apache 2.0 y el unico idioma declarado es el ingles. Se trata de un artefacto de investigacion en fase beta, no de un sistema listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con expertos enrutados podados (128 de 256 por capa, 40 capas), experto compartido y cabeza MTP conservados |
| Parametros totales | 19B nominales (denominacion del autor); no disponible el desglose exacto |
| Parametros activos | 3B nominales (denominacion del autor, `a3b`); no disponible el desglose exacto |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF); el padre sin podar se distribuye como UD-Q4_K_M |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |
| Modelo base | Qwen/Qwen3.6-35B-A3B |
| Tamano en disco | 13.376.130.240 bytes (13,38 GB) |
| Fecha de publicacion | 2026-12-07 |

## Arquitectura y entrenamiento

El modelo es un transformer de mezcla de expertos con 40 capas. La intervencion principal es una poda guiada por dominio (`r25`, mascara de activacion Python) que retiene 128 de los 256 expertos enrutados por capa, reduciendo el peso en disco de aproximadamente 22,7 GB (padre UD-Q4_K_M) a 13,38 GB. Se preservan el experto compartido y la cabeza de prediccion multi-token (MTP). Sobre esa base podada se aplica un entrenamiento de reparacion y mejora (`ppret`) en dos etapas ligeras con fusion exacta en la rejilla de pesos, de modo que el checkpoint final ocupa exactamente los mismos bytes que la base podada y no introduce sobrecarga de LoRA en tiempo de ejecucion.

El entrenamiento `ppret` se centra exclusivamente en correccion de codigo Python. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. La innovacion tecnica declarada es la restauracion del modo think-on: la poda eliminaba de forma desproporcionada expertos que suprimen bucles al cerrar el bloque de razonamiento (etiquetas think), lo que provocaba un 60% de bucles en HumanEval en modo think-on; la etapa `ppret` corrige ese colapso sin necesidad de trucos de prefill con cierre de think.

## Capacidades

- Generacion de codigo Python, con foco en correccion funcional segun los benchmarks declarados.
- Razonamiento en modo think-on nativo, sin necesidad de forzar el cierre del bloque de razonamiento.
- Modo think-off disponible como alternativa de menor coste computacional.
- Capacidad de resolver problemas de programacion competitiva y tareas de nivel benchmark (HumanEval, LiveCodeBench).
- No se declara soporte de tool calling ni function calling en la informacion disponible.
- No se declara soporte de agentes ni de razonamiento multi-paso mas alla del modo think.
- No se declaran capacidades de vision, audio ni multimodalidad.
- Multilingue: no, solo ingles declarado.

## Casos de uso

- Asistencia de programacion en Python en local: el modelo cabe en 16 GB de VRAM en Q4_K_M, por lo que puede desplegarse en una estacion de trabajo consumer para autocompletado y generacion de funciones Python sin conexion a la nube.
- Evaluacion de pipelines de poda de MoE: util como referencia reproducible para investigadores que quieran replicar el flujo de poda guiada por activacion y reparacion posterior sobre otros dominios o modelos base.
- Generacion de codigo en entornos con restricciones de memoria: su huella de 13,38 GB frente a los ~22,7 GB del padre permite ejecutarlo donde el modelo original no cabria, manteniendo rendimiento en dominio Python segun la model card.
- Resolucion de problemas de programacion tipo benchmark: adecuado para experimentos de evaluacion automatizada en HumanEval o LiveCodeBench en modo think-on, donde el autor reporta mejoras frente al padre sin podar.
- Prototipado de especialistas por dominio: sirve como plantilla para crear especialistas en otros lenguajes o tareas aplicando la misma metodologia CoE (perfilado de activaciones, poda y `ppret`).
- Investigacion sobre supresion de bucles en modelos con razonamiento: el checkpoint permite estudiar como la poda afecta a los mecanismos de cierre cognitivo y como el reentrenamiento ligero los restaura.

## Benchmarks y rendimiento

Datos declarados en la model card (modo think-on, harness de 900 s para LiveCodeBench):

| Benchmark | r25 base (sin ppret) | ppret (este modelo) | Padre 35B sin podar |
|---|---|---|---|
| HumanEval think-on, pases limpios de bucle | 94/164 | 151/164 (bruto 161/164) | no disponible |
| HumanEval think-on, tokens medios por problema | 16.013 | 1.849 | no disponible |
| LiveCodeBench-75 think-on | ~18-21/75 | 52,0/75 | 29,7/75 |

No se han publicado en la informacion disponible resultados de MMLU, GSM8K ni otros benchmarks generales.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 14-16 GB en Q4_K_M (archivo de 13,38 GB mas overhead de contexto y KV cache).
- GPU recomendadas: tarjetas con 16 GB o mas de VRAM, como RTX 4080, RTX 4090, RTX 5080, A100 o H100 para mayor throughput.
- Cabe en GPU consumer de 16 GB; el autor lo presenta explicitamente como especialista para presupuesto de 16 GB.
- Opciones de despliegue: llama.cpp y Ollama por el formato GGUF; vLLM o TGI requeririan conversion previa de pesos, no confirmada en la informacion disponible.
- Latencia y throughput: no disponibles de forma absoluta; la model card reporta una reduccion de ~8,7x en tokens generados por problema en HumanEval think-on (16.013 a 1.849), lo que implica un ahorro proporcional en tiempo de generacion a igual velocidad por token.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (ppret r25) | 19B nominales, 3B activos | no disponible | LiveCodeBench-75 think-on: 52,0/75 | Apache 2.0 | GGUF, 13,38 GB |
| coe-qwen3.6-hc-coding_python-r25-19b-a3b (base sin ppret) | 19B nominales, 3B activos | no disponible | LiveCodeBench-75 think-on: ~18-21/75 | Apache 2.0 | GGUF, 13,38 GB |
| Qwen/Qwen3.6-35B-A3B (padre sin podar) | 35B nominales, 3B activos | no disponible | LiveCodeBench-75 think-on: 29,7/75 | Apache 2.0 | GGUF UD-Q4_K_M, ~22,7 GB |

La comparativa se limita a los tres checkpoints documentados en la model card; no se dispone de datos de otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Artefacto de investigacion en fase beta: el autor lo declara explicitamente no listo para produccion.
- La poda no preserva mecanismos de alineacion, razonamiento etico ni salvaguardas de seguridad; el uso responsable recae en el usuario final.
- Riesgo de alucinacion no cuantificado en la informacion disponible.
- Solo ingles declarado; el rendimiento en castellano u otros idiomas no esta evaluado.
- Longitud de contexto no documentada, lo que impide planificar cargas con ventanas largas.
- Especializado en Python: el rendimiento en otros lenguajes o tareas generales no esta caracterizado y probablemente sea inferior al del padre.
- La licencia Apache 2.0 permite uso comercial, pero la ausencia de evaluaciones de seguridad desaconseja su despliegue directo en aplicaciones expuestas a usuarios finales.
- El checkpoint depende de la metodologia CoE y de su harness de runtime (repositorio CoE-coder-16GB); la integracion con otros stacks no esta verificada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/JThomas-CoE/coe-qwen3.6-hc-coding_python-ppret-r25-19b-a3b-q4_k_m
- Checkpoint base podado sin reparar: https://huggingface.co/JThomas-CoE/coe-qwen3.6-hc-coding_python-r25-19b-a3b-q4_k_m
- Modelo padre: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Whitepaper ppret (Paper 4): https://doi.org/10.5281/zenodo.24914643
- Copia del whitepaper en GitHub: https://github.com/JThomas-CoE/College-of-Experts-AI/blob/main/WHITEPAPER_PPRET_December_2026.md
- Repositorio general CoE: https://github.com/JThomas-CoE/College-of-Experts-AI
- Runtime local de 16 GB: https://github.com/JThomas-CoE/CoE-coder-16GB
- Informe tecnico CoE v0.9: https://doi.org/10.5281/zenodo.23403227
- Whitepaper de separabilidad: https://doi.org/10.5281/zenodo.23403231
- Documentacion Gemma4 CoE: https://doi.org/10.5281/zenodo.23403233
