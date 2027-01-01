# 420pyrokid/dolphin-2.9-llama3-8b-Q4_K_M-GGUF

## Resumen
Esta ficha describe `420pyrokid/dolphin-2.9-llama3-8b-Q4_K_M-GGUF`, una conversion a formato GGUF de cuantizacion Q4_K_M del modelo `cognitivecomputations/dolphin-2.9-llama3-8b`. No es un modelo nuevo entrenado desde cero, sino un artefacto derivado que empaqueta los pesos del Dolphin 2.9 (familia Llama 3 de 8B, ajustada con Axolotl sobre una mezcla de datasets conversacionales) en un fichero de ~4,9 GB listo para ejecutarse con `llama.cpp` o entornos que consuman GGUF (Ollama, LM Studio, etc.).

El interes practico reside en que permite ejecutar localmente un modelo conversacional de 8.030.277.632 parametros en hardware de consumo, sin necesidad de GPU dedicada de gran VRAM. La cuantizacion Q4_K_M reduce la huella de memoria manteniendo el uso del tokenizador y la arquitectura Llama 3 originales.

Se trata de un repositorio recien creado (0 descargas, 0 likes) con licencia `other` en el Hub, lo que exige revisar los terminos de la licencia heredada del modelo base antes de un uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only tipo Llama 3 (derivado del base Dolphin 2.9 Llama 3 8B) |
| Parametros totales | 8.030.277.632 |
| Parametros activos | No es MoE; no aplica |
| Longitud de contexto | no disponible en esta ficha (extraer del `config.json` del base; el ejemplo de `llama-server` usa `-c 2048`) |
| Tipos de cuantizacion | Q4_K_M (formato GGUF) |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento
El artefacto es una conversion de pesos, no un entrenamiento nuevo. El modelo base `cognitivecomputations/dolphin-2.9-llama3-8b` emplea una arquitectura Transformer decoder-only de la familia Llama 3 con 8.030.277.632 parametros. El ajuste del base se realizo con Axolotl (tag `generated_from_trainer`, `axolotl`) sobre una mezcla heterogenea de datasets conversacionales e instructivos: `cognitivecomputations/Dolphin-2.9`, `teknium/OpenHermes-2.5`, `m-a-p/CodeFeedback-Filtered-Instruction`, `cognitivecomputations/dolphin-coder`, `cognitivecomputations/samantha-data`, `HuggingFaceH4/ultrachat_200k`, `microsoft/orca-math-word-problems-200k`, `abacusai/SystemChat-1.1`, `Locutusque/function-calling-chatml` e `internlm/Agent-FLAN`.

La conversion a GGUF se hizo con `llama.cpp` a traves del space `ggml-org/gguf-my-repo`. No se indica en la informacion disponible el numero de tokens de entrenamiento, la composicion porcentual de los datasets ni el uso de tecnicas de alineamiento (RLHF/DPO). Tampoco se documenta ninguna innovacion tecnica adicional (atencion linear, decodificacion especulativa, etc.) mas alla de la propia cuantizacion Q4_K_M.

## Capacidades
- Generacion de texto conversacional multi-turno, con soporte de plantillas de chat (formato conversacional).
- Razonamiento instruccional y seguimiento de system prompts (el base incluye `SystemChat-1.1` en su mezcla).
- Generacion de codigo e instrucciones tecnicas, gracias a `CodeFeedback-Filtered-Instruction` y `dolphin-coder` en el dataset de ajuste.
- Resolucion de problemas matematicos de tipo word problem (fuente `orca-math-word-problems-200k`).
- Soporte de tool calling / function calling en el dataset del base (`function-calling-chatml`), aunque no se garantiza su estabilidad tras la cuantizacion ni se documenta un protocolo concreto.
- Capacidades de agente multi-paso limitadas y no verificadas en esta ficha (la mezcla incluye `Agent-FLAN`, pero no hay evaluacion publicada en el repo).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito con etiquetas think.

## Casos de uso
- Asistente conversacional local en portatil o estacion de trabajo: cargar el GGUF con `llama-cli` o `llama-server` y servir un chat de proposito general sin conexion, aprovechando el tamano reducido del fichero (~4,9 GB).
- Generacion de codigo asistida en editor: usar el modelo como backend local para autocompletado o explicacion de fragmentos, apoyandose en el ajuste sobre CodeFeedback y dolphin-coder.
- Prototipado de agentes con function calling: aprovechar el entrenamiento sobre `function-calling-chatml` y `Agent-FLAN` para experimentar con flujos que invocan herramientas, validando manualmente el formato de llamada.
- Educacion y resolucion de problemas matematicos basicos: plantear problemas de palabras y pedir derivaciones paso a paso, con la advertencia de que el modelo puede alucinar resultados.
- Investigacion sobre cuantizacion: comparar la calidad de Q4_K_M frente a pesos safetensors originales del base en tareas de instruccion y conversacion.
- Integracion en pipelines sin GPU: servir el modelo en CPU con `llama-server -c 2048` para tareas de generacion corta en entornos con memoria limitada.
- Chat interno con datos sinteticos: escenarios donde por confidencialidad se requiere un modelo que no salga de la maquina y donde no se necesitan garantias de razonamiento de frontera.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. El `model-index` de la model card declara un bloque vacio (`"name": "out", "results": []`) y no incluye metricas de MMLU, HumanEval, GSM8K ni comparaciones con otros modelos.

## Requisitos de hardware
- VRAM estimada: ~4,6-5,0 GB para Q4_K_M (fichero de 4,9 GB en disco), con margen adicional para el contexto KV (depende de la longitud de secuencia; a 2048 tokens es de unos cientos de MB).
- GPU recomendadas: NVIDIA RTX 3060 6 GB, RTX 4060 8 GB o superiores pueden cargar el modelo completo en VRAM. En GPUs con menos de 5 GB se requieren tecnicas de offloading parcial a CPU.
- Cabe en GPU de consumo: si, en tarjetas de 6 GB o mas (RTX 3060, RTX 4050, RTX 4060, RTX 4070, RTX 4090, etc.).
- Opciones de despliegue: `llama.cpp` (`llama-cli`, `llama-server`), y por compatibilidad con GGUF, normalmente en Ollama y LM Studio (no documentado en esta model card). No se menciona vLLM ni TGI, que prefieren safetensors del base.
- Latencia y throughput: no disponibles en la informacion proporcionada. El repo no publica mediciones de tokens por segundo ni latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Benchmark |
|---|---|---|---|---|---|
| dolphin-2.9-llama3-8b-Q4_K_M-GGUF (este) | 8.030.277.632 | no disponible | other | Hub (0 descargas) | Sin datos |
| cognitivecomputations/dolphin-2.9-llama3-8b (base) | 8.030.277.632 | no disponible | other | Hub | Sin datos en esta ficha |
| dolphin-2.9-llama3-8b Q4_K_M en formato GGUF (llama.cpp) | 8.030.277.632 | no disponible | other | Ejecutable local | Sin datos |

No se dispone de resultados de benchmarks comparativos en la informacion proporcionada que permitan contrastar este artefacto frente a otras cuantizaciones del mismo base o a modelos similares (p. ej. variantes de Llama 3 8B de terceros).

## Limitaciones y advertencias
- Es una cuantizacion Q4_K_M: introduce perdida de precision frente al modelo en safetensors; no se documentan evaluaciones que cuantifiquen dicha perdida.
- La licencia `other` proviene del modelo base. Es imprescindible revisar los terminos del repo `cognitivecomputations/dolphin-2.9-llama3-8b` (y de la licencia subyacente de Llama 3) antes de cualquier uso comercial.
- Riesgo de alucinacion relevante en modelos ajustados sobre datos conversacionales sinteticos como Dolphin; sin evaluaciones publicadas de factualidad.
- Idiomas soportados no documentados; aunque el base Llama 3 es multilingue, no hay garantia de calidad en espanol.
- El repositorio tiene 0 descargas y 0 likes y se ha creado el 2027-01-01: no existe validacion comunitaria del artefacto.
- La model card hereda la plantilla `itlwas/dolphin-2.9-llama3-8b-Q4_K_M-GGUF`, distinta del author declarado (`420pyrokid`), lo que sugiere una recarga automatica sin revision manual detallada.
- El soporte de function calling esta presente en los datos de entrenamiento pero no se documenta el formato esperado; hay que validar el prompt de sistema y el esquema de herramientas.
- No se documenta la longitud de contexto efectiva del GGUF; el comando de ejemplo usa `-c 2048`, muy por debajo del potencial de Llama 3, por lo que el rendimiento en contextos largos no esta verificado.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/420pyrokid/dolphin-2.9-llama3-8b-Q4_K_M-GGUF
- Modelo base: https://huggingface.co/cognitivecomputations/dolphin-2.9-llama3-8b
- Space de conversion GGUF: https://huggingface.co/spaces/ggml-org/gguf-my-repo
- llama.cpp: https://github.com/ggerganov/llama.cpp
