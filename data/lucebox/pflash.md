# Lucebox/pflash

## Resumen

PFlash es un conjunto de componentes auxiliares desarrollado por Lucebox para la compresion de prefill en prompts largos y sesiones agenticas. No es un modelo de lenguaje autonomo, sino una pila de cuatro modulos ligeros que se ejecutan sobre las activaciones de un modelo borrador (drafter) pequeno, Qwen3.5-0.8B, para decidir que fragmentos del contexto debe procesar realmente el modelo lector de mayor tamano. El objetivo es reducir el coste computacional del prefill en ventanas de contexto muy largas sin degradar la calidad de la respuesta.

Tecnicamente, PFlash combina un segmentador de estructura del prompt, un localizador de la peticion del usuario, una cabeza de puntuacion basada en atencion NoPE y un reranker bidireccional de segmentos. Todos los componentes leen una unica senal interna del drafter (el residual del bloque 14) en una sola pasada forward, lo que mantiene el coste anadido por debajo del milisegundo en GPU. El sistema se activa a partir de 8192 tokens y ajusta dinamicamente la fraccion de contexto que se conserva segun la masa de atencion y la perplejidad estimada.

La relevancia actual de PFlash radica en que aborda uno de los cuellos de botella mas acuciantes en despliegues de agentes y RAG: el coste de prefill crece de forma superlineal con la longitud del prompt. Al comprimir selectivamente el contexto antes de que llegue al modelo grande, permite mantener sesiones largas con menor latencia y menor uso de VRAM, sin necesidad de reentrenar el modelo lector.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pila de 4 componentes: Conv1d (segment probe), MLP (request probe), proyecciones Q/K NoPE (scoring head), Transformer bidireccional 3L/384d/6H (reranker) |
| Parametros totales | 264.705 (dato real de safetensors; suma de los cuatro componentes: ~263K + ~265K + 2,62M + reranker) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Activa desde 8192 tokens; curvas hasta 120000 tokens |
| Tipos de cuantizacion | GGUF (FP16 en scoring head y reranker); drafter en BF16 |
| Idiomas soportados | en |
| Licencia | other |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

PFlash no entrena un modelo generativo, sino cuatro cabezas ligeras que operan sobre las activaciones de Qwen3.5-0.8B. El segment probe es una Conv1d de 3 cabezas y 5 taps que divide el prompt en unidades estructurales de 32 a 512 tokens (enunciados, definiciones, frases, registros, turnos de chat, llamadas a herramientas) y emite probabilidades de frontera. El request probe es un MLP de dos capas (1024 -> 256 -> 1) que localiza los tokens que contienen la peticion del usuario dentro de pegados, prompts RAG o historial de chat, y fija esas unidades de forma literal (hasta 512 tokens). La scoring head calcula densidades de atencion query-contexto calibradas en modo NoPE, junto con centroides de claves L2-normalizados ponderados por atencion (`k_bar` uniforme y `k_att` ponderado). El reranker es un Transformer bidireccional de 3 capas, 384 dimensiones y 6 cabezas, con RoPE de indice de segmento, que refina la relevancia usando representaciones concatenadas `[k_bar, k_att]` de 1024 dimensiones y 12 caracteristicas de segmento/frontera.

La innovacion clave es que las cuatro etapas leen la misma senal (el residual `post_block14_residual_before_block15` del drafter) en una unica pasada forward, lo que evita costes redundantes. El reranker anade un impulso no negativo (`delta >= 0`) sobre el `log_density` de la etapa 1, promoviendo evidencia multi-salto sin suprimir agujas aisladas. El presupuesto adaptativo (menos de 0,1 ms) aplica un suelo de masa de nucleo (`p = 0.90`, tope 0.58) y una red de seguridad de perplejidad (`eff = exp(H_tok) / N_opt`, `T = 0.85`) que amplia la curva de retencion o recurre a prefill completo si el prompt cabe en `max_ctx`. No se dispone de informacion sobre el volumen de datos de entrenamiento ni sobre el uso de RLHF o DPO.

## Capacidades

- Compresion selectiva de prefill para prompts largos y sesiones agenticas multi-turno.
- Segmentacion estructural del prompt en unidades semanticas (enunciados, frases, turnos, llamadas a herramientas).
- Localizacion y fijacion de la peticion del usuario dentro de contextos extensos.
- Puntuacion de relevancia por segmento mediante atencion query-contexto calibrada.
- Reranking bidireccional de segmentos con contexto cruzado entre segmentos.
- Presupuesto adaptativo de retencion basado en masa de atencion y perplejidad.
- Soporte de tool calling y turnos de herramientas autonomos (promocion de salidas de herramientas activas).
- Paginacion de historial frio en Lucebox Mix.
- Integracion con el servidor Lucebox mediante `--pflash auto` u `--pflash on`.

## Casos de uso

- Atencion al cliente automatizada: PFlash reduce el prefill de conversaciones multi-turno largas conservando solo los turnos y la peticion relevantes, lo que permite mantener historiales extensos con menor latencia en el modelo lector.
- Pipelines RAG con documentos extensos: el request probe localiza la pregunta del usuario dentro de prompts con multiples fragmentos recuperados y el reranker prioriza los pasajes que sostienen la respuesta, recortando el contexto enviado al modelo grande.
- Sesiones agenticas con tool calling: en turnos autonomos, PFlash promueve las salidas de herramientas activas y descarta el historial frio, lo que reduce el coste de prefill en cadenas largas de razonamiento multi-paso.
- Analisis de documentos legales o tecnicos: la segmentacion en unidades estructurales permite conservar definiciones y clausulas relevantes de contratos o especificaciones de decenas de miles de tokens.
- Asistentes de codigo con repositorios grandes: el segmentador divide el contexto en unidades y el scoring head retiene las funciones y definiciones relacionadas con la consulta, manteniendo el prefill acotado.
- Despliegue de bajo coste en produccion: al activarse a partir de 8192 tokens y ajustar dinamicamente la fraccion retenida, permite servir prompts largos en GPUs con VRAM limitada sin recurrir a prefill completo.
- Investigacion sobre compresion de contexto: los cuatro componentes son modulos GGUF independientes con arquitecturas documentadas, lo que facilita experimentar con estrategias de seleccion de contexto sobre Qwen3.5-0.8B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona mediciones end-to-end con los cuatro componentes activados y latencias del reranker de aproximadamente 1,5 a 4 ms en GPU, pero no incluye tablas de MMLU, HumanEval, GSM8K ni metricas comparativas de calidad.

## Requisitos de hardware

- VRAM estimada para inferencia: los cuatro componentes suman aproximadamente 20 MB en GGUF (1,06 MB + 1,06 MB + 5,24 MB + 12,53 MB); el drafter Qwen3.5-0.8B en BF16 requiere aproximadamente 1,6 GB adicionales.
- GPU recomendadas: cualquier GPU con soporte para el servidor Lucebox; el reranker se ejecuta en GPU en 1,5 a 4 ms.
- Cabe en GPU de consumo: si, dado el reducido tamano de los componentes y del drafter de 0,8B.
- Opciones de despliegue: servidor Lucebox (PR #1048, construido sobre PR #746); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: el presupuesto adaptativo consume menos de 0,1 ms; el reranker entre 1,5 y 4 ms en GPU. No se dispone de cifras de throughput del pipeline completo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Funcion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PFlash (Lucebox) | ~264K (4 componentes) + drafter 0,8B | Activo desde 8192, curvas hasta 120000 | Compresion de prefill | other | Hugging Face (GGUF) |
| Qwen3.5-0.8B | 0,8B | no disponible | Modelo generativo base (drafter) | no disponible | Hugging Face |
| Alternativas de compresion de contexto | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre otros sistemas de compresion de prefill comparables en la documentacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles (`language: en`); no se declara soporte multilingue.
- Requiere obligatoriamente el drafter `unsloth/Qwen3.5-0.8B-GGUF` con hash sha256 verificado; cualquier otro archivo provoca el rechazo de carga de los componentes.
- Los cuatro componentes son necesarios: si falta alguno, `--pflash auto` permanece desactivado y `--pflash on` se niega a arrancar.
- La licencia es `other`, sin terminos comerciales explicitos en la informacion disponible; es necesario revisar las condiciones antes de un uso en produccion.
- El mecanismo de compresion puede descartar contexto relevante en consultas difusas o multi-salto si la red de seguridad de perplejidad no se activa; la curva por defecto prioriza calidad pero no garantiza retencion completa.
- Riesgo de alucinacion inherente al modelo lector, no mitigado por PFlash; la compresion puede agravar la perdida de evidencia si el reranker puntua mal un segmento.
- Dependencia del servidor Lucebox y de las PR #1048 y #746; no se documentan integraciones con otros runtimes.
- El repositorio tiene 0,1 GB y 427 descargas, con 0 likes; no se dispone de validacion externa independiente.

## Enlaces

- Hugging Face: https://huggingface.co/Lucebox/pflash
- Drafter: https://huggingface.co/unsloth/Qwen3.5-0.8B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- PR del servidor Lucebox: https://github.com/Luce-Org/lucebox/pull/1048
- PR previa: https://github.com/Luce-Org/lucebox/pull/746
