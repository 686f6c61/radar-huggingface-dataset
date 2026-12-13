# flintglass/PrismDiff-27B-GGUF

## Resumen

PrismDiff-27B-GGUF es la distribucion en formato GGUF del modelo PrismDiff-27B, desarrollado por Flintglass Labs. Se trata de un modelo de lenguaje de 27.320.697.856 parametros (aproximadamente 27,3 mil millones) afinado especificamente para la revision de diffs de pull requests, deteccion de bugs y clasificacion de cambios de codigo. La version GGUF esta pensada para inferencia local en llama.cpp, Ollama, LM Studio y Jan, lo que permite desplegar el modelo en hardware de consumo sin depender de infraestructura en la nube.

El modelo parte de una base no afinada (identificada en la model card como Qwen3.8-27B) sobre la que se aplico un ajuste supervisado con el corpus propietario PrismDiff-Hard-Corpus. Su propuesta de valor es concreta: mejorar la precision a la hora de distinguir cambios benignos de cambios que introducen bugs en un diff de Git, reduciendo ademas la tasa de falsos positivos sobre cambios benignos dificiles, un problema habitual en herramientas de revision automatizada.

La relevancia actual del modelo reside en su orientacion a un caso de uso muy especifico del ciclo de desarrollo (revision de PRs) y en su empaquetado en cuantizaciones Q4_K_M, Q5_K_M y Q6_K que caben en GPUs de consumo de 24 GB o menos. La licencia Apache-2.0 facilita su integracion en productos comerciales y en pipelines de CI/CD.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (arquitectura base no detallada en la informacion disponible) |
| Parametros totales | 27.320.697.856 (~27,3 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (15,84 GB), Q5_K_M (18,29 GB), Q6_K (20,89 GB); modelo base en BF16 |
| Idiomas soportados | en (ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones); BF16 para el modelo base |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base mas alla de su identificacion como Qwen3.8-27B sin afinar. El modelo se obtuvo mediante un ajuste (la model card menciona un modelo LoRA fusionado, evaluado en BF16) sobre el corpus PrismDiff-Hard-Corpus, un dataset propio de Flintglass Labs orientado a revision de diffs. El entrenamiento se evaluo con 500 pares contrafactuales y 1.000 diffs de PR, lo que indica un enfasis en la discriminacion fina entre cambios correctos e incorrectos mas que en la generacion libre de texto.

No se especifican en la informacion proporcionada el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se documentan innovaciones arquitectonicas como atencion lineal o decodificacion especulativa. La model card indica que las metricas se midieron sobre el modelo BF16/LoRA fusionado y que las cuantizaciones GGUF solo se probaron con `llama-cli` (smoke test), sin reevaluacion completa de benchmarks.

## Capacidades

- Revision de diffs de Git y pull requests: deteccion de bugs introducidos por un cambio.
- Clasificacion de cambios en 8 categorias (segun la metrica "8-Class Cat Acc").
- Discriminacion entre cambios benignos dificiles y cambios defectuosos (pares contrafactuales).
- Generacion de texto conversacional (pipeline text-generation, tag conversational).
- Soporte de tool calling / function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion.
- Capacidades multilingues: limitadas al ingles segun los metadatos.
- Capacidades especiales (modo thinking, vision, audio): no disponibles en la informacion.

## Casos de uso

- Revision automatizada de pull requests en CI/CD: el modelo analiza el diff de cada PR y emite una senal de riesgo de bug antes del merge, integrándose como paso previo a la revision humana para priorizar que cambios requieren atencion.
- Filtrado de falsos positivos en linters y analisis estatico: gracias a su baja tasa de falsos positivos sobre cambios benignos dificiles (4,80% en Hard-Benign FPR), puede usarse como segunda opinion que descarte alertas ruidosas.
- Deteccion de regresiones en monorepos: con 1.000 diffs de PR en el conjunto de evaluacion, el modelo esta ajustado para cambios reales de repositorio; puede desplegarse como servicio interno que consuma webhooks de Git.
- Clasificacion y etiquetado de cambios: la clasificacion en 8 categorias permite enrutar PRs a los revisores o equipos adecuados de forma automatica.
- Asistente local para desarrolladores: las cuantizaciones Q4_K_M y Q5_K_M permiten ejecutar el modelo en estaciones de trabajo con GPU de consumo, ofreciendo revision de codigo sin enviar codigo propietario a servicios externos.
- Auditoria de cambios en entornos regulados: al ser Apache-2.0 y ejecutable en local con llama.cpp u Ollama, encaja en organizaciones que no pueden enviar codigo a APIs de terceros.
- Generacion de resumenes de cambios: el modelo puede producir descripciones breves de un diff (la metrica de tokens medios, 85,3, sugiere respuestas concisas) para changelogs o comentarios de PR.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre PrismDiff-Hard (n = 500 pares contrafactuales / 1.000 diffs de PR, evaluacion en BF16):

| Modelo | Pairwise Acc ↑ | Bug F1 ↑ | Hard-Benign FPR ↓ | Bug Recall ↑ | 8-Class Cat Acc ↑ | Avg Tokens |
|---|---:|---:|---:|---:|---:|---:|
| PrismDiff-27B (BF16) | 77,20% (+28,60 pts) | 87,67% | 4,80% | 81,80% | 74,80% | 85,3 (-23,4%) |
| Qwen3.8-27B (base sin afinar) | 48,60% | 75,83% | 38,20% | 84,40% | 67,60% | 111,3 |

Las metricas corresponden al modelo BF16/LoRA fusionado; las cuantizaciones GGUF solo se sometieron a pruebas de humo con `llama-cli`, por lo que no hay datos de rendimiento especificos para Q4_K_M, Q5_K_M o Q6_K. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 16 GB para Q4_K_M, 18-19 GB para Q5_K_M y 21 GB para Q6_K, mas overhead de contexto KV cache.
- GPU recomendadas: RTX 4090 (24 GB) o RTX 3090 (24 GB) para Q4_K_M y Q5_K_M; A100 40/80 GB o H100 para BF16 y contextos largos.
- Cabe en GPU de consumo: si, en tarjetas de 24 GB con las cuantizaciones Q4_K_M y Q5_K_M; Q6_K queda muy ajustada y puede requerir offload parcial a CPU.
- Opciones de despliegue: llama.cpp (`llama-cli`), Ollama, LM Studio y Jan, segun la model card; otros runners compatibles con GGUF no se mencionan.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en PrismDiff-Hard | Licencia | Formato |
|---|---|---|---|---|---|
| PrismDiff-27B (BF16) | ~27,3 B | no disponible | Pairwise Acc 77,20%; Bug F1 87,67%; FPR 4,80% | Apache-2.0 | BF16 |
| PrismDiff-27B-GGUF | ~27,3 B | no disponible | Sin reevaluacion (solo smoke test) | Apache-2.0 | GGUF |
| Qwen3.8-27B (base sin afinar) | ~27 B | no disponible | Pairwise Acc 48,60%; Bug F1 75,83%; FPR 38,20% | no disponible | no disponible |

No se dispone de datos de otros modelos de revision de codigo comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible.
- Riesgo de alucinacion: no cuantificado; el modelo esta orientado a clasificacion y revision, pero puede generar explicaciones incorrectas sobre un diff.
- Limitaciones de idioma: solo ingles segun los metadatos, lo que puede degradar el rendimiento con comentarios de codigo o documentacion en castellano.
- Longitud de contexto no documentada: un diff de PR grande puede exceder la ventana del modelo, y no se indica como se trunca.
- Las metricas publicadas son del modelo BF16; las cuantizaciones GGUF no han sido reevaluadas, por lo que puede haber degradacion en Q4_K_M.
- El conjunto de evaluacion es propietario (PrismDiff-Hard), lo que limita la comparabilidad con benchmarks publicos.
- Uso comercial: permitido por Apache-2.0, sin restricciones adicionales indicadas.
- El modelo esta ajustado para revision de diffs; su comportamiento en tareas generales de generacion no esta caracterizado.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, y la model card no incluye informacion sobre el proceso de cuantizacion ni verificacion de calidad mas alla del smoke test.

## Enlaces

- Modelo GGUF: https://huggingface.co/flintglass/PrismDiff-27B-GGUF
- Modelo base: https://huggingface.co/flintglass/PrismDiff-27B
- Dataset: https://huggingface.co/datasets/flintglass/PrismDiff-Hard-Corpus
- Paper, blog, repositorio o demo: no disponibles en la informacion proporcionada.
