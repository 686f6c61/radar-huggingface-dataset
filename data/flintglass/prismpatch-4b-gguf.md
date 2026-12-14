# flintglass/PrismPatch-4B-GGUF

## Resumen

PrismPatch-4B-GGUF es la distribucion en formato GGUF del modelo PrismPatch-4B, desarrollado por Flintglass Labs. Se trata de un modelo de lenguaje de 4.205.751.296 parametros (~4,2 B) afinado especificamente para una tarea muy concreta: la aplicacion quirurgica de parches de codigo mediante bloques SEARCH/REPLACE, el formato que emplean herramientas de agente programador como Aider o Cline. El modelo base es flintglass/PrismPatch-4B y el ajuste se realizo sobre el corpus propietario flintglass/PrismPatch-Hard-Corpus.

La relevancia de este modelo radica en su especializacion: en lugar de competir como modelo generalista, optimiza la tasa de aplicacion exacta de parches (99,00% segun la model card) y reduce de forma notable el numero de lineas modificadas por parche (2,90 frente a 3,94 del base sin afinar) y los tokens generados (90,9 frente a 208,4, un 56,4% menos). Esa combinacion de precision y brevedad es critica en pipelines de agentes de codigo, donde cada token de mas y cada linea cambiada de mas incrementan el coste y el riesgo de romper el repositorio.

Esta version GGUF esta pensada para inferencia local en llama.cpp, Ollama, LM Studio y herramientas de agente compatibles, con cuantizaciones Q4_K_M, Q5_K_M y Q8_0. La licencia es Apache-2.0, lo que permite uso comercial sin restricciones adicionales mas alla de las de dicha licencia. El modelo solo declara soporte de ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base flintglass/PrismPatch-4B; no se detalla en la informacion proporcionada) |
| Parametros totales | 4.205.751.296 (~4,2 B) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (2,55 GB), Q5_K_M (2,88 GB), Q8_0 (4,17 GB) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (repo de 10,3 GB; el modelo original en BF16 no se distribuye en este repo) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base (tipo de transformer, atencion, capas, etc.). Lo que si se documenta es el proceso de ajuste: PrismPatch-4B se entrena sobre el corpus flintglass/PrismPatch-Hard-Corpus mediante LoRA, y las metricas de la model card se midieron sobre el modelo fusionado (merged) en BF16. El objetivo del entrenamiento es la generacion de parches quirurgicos en formato SEARCH/REPLACE, es decir, el modelo aprende a localizar un fragmento exacto del codigo y sustituirlo por otro minimizando los cambios colaterales.

El resultado del ajuste se mide en tres ejes: tasa de parches correctos (Surgical Pass@1), tasa de ejecucion correcta tras aplicar el parche (Exec Pass@1) y tasa de aplicacion exacta del bloque SEARCH/REPLACE (Exact Apply Rate). Frente a su base sin afinar (Qwen/Qwen3.5-4B), el modelo afinado mejora 8,80 puntos en Surgical Pass@1 y reduce un 56,4% los tokens generados por parche, lo que indica que el ajuste ensena al modelo a ser mas conciso y preciso, no solo mas correcto. No se especifica en la informacion proporcionada si hubo RLHF, DPO u otras fases de alineamiento adicionales.

## Capacidades

- Generacion de parches de codigo en formato SEARCH/REPLACE, con bloques de busqueda y reemplazo aplicables de forma automatica.
- Edicion quirurgica de codigo: minimiza el numero de lineas modificadas por parche (2,90 de media en la evaluacion).
- Integracion con agentes de codigo: disenado para Aider, Cline y flujos equivalentes basados en edicion por parches.
- Generacion de texto conversacional (pipeline text-generation, etiqueta conversational).
- Compatibilidad con endpoints (etiqueta endpoints_compatible del Hub).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Razonamiento multi-paso o modo thinking: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles declarado.
- Vision o audio: no disponible.

## Casos de uso

- Edicion automatica de repositorios con Aider: el modelo genera bloques SEARCH/REPLACE que Aider aplica directamente sobre los ficheros; su alta Exact Apply Rate (99,00%) reduce los fallos de aplicacion y las iteraciones de reintento.
- Agentes de codigo en local con Ollama o LM Studio: al distribuirse en GGUF de 2,55 a 4,17 GB, permite ejecutar un agente de parcheo en una maquina de desarrollo sin GPU dedicada, manteniendo la calidad de parcheo del modelo BF16.
- Pipelines de CI/CD con parcheo automatizado: el modelo puede generar parches para tareas de correccion de lint, actualizacion de dependencias o fixes acotados, y el bajo numero de lineas cambiadas (2,90 de media) facilita la revision y reduce el ruido en el diff.
- Asistentes integrados en el IDE (Cline y similares): el modelo responde con parches concisos (90,9 tokens de media), lo que abarata cada turno del agente y acelera la interaccion en conversaciones multi-turno.
- Correccion de errores en produccion con contexto acotado: dado que el modelo solo declara ingles y no se documenta su ventana de contexto, es adecuado para parchear funciones o ficheros concretos en lugar de razonar sobre repositorios completos.
- Evaluacion y benchmarking de agentes de codigo: el corpus PrismPatch-Hard y las metricas publicadas (Surgical Pass@1, Exec Pass@1, Exact Apply Rate) permiten usarlo como referencia en pruebas comparativas de pipelines de parcheo.
- Despliegue en entornos con requisitos de licencia permisiva: la licencia Apache-2.0 permite integrarlo en productos comerciales sin obligaciones de apertura del codigo derivado.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre PrismPatch-Hard (n = 500 parches, evaluacion en BF16 sobre el modelo fusionado):

| Modelo | Surgical Pass@1 | Exec Pass@1 | Exact Apply Rate | Lineas cambiadas (media) | Tokens (media) |
|---|---:|---:|---:|---:|---:|
| PrismPatch-4B (BF16) | 77,40% (+8,80 pts) | 77,40% | 99,00% | 2,90 | 90,9 (-56,4%) |
| Qwen/Qwen3.5-4B (base sin afinar) | 68,60% | 70,20% | 94,00% | 3,94 | 208,4 |

La model card indica que las cuantizaciones GGUF solo se sometieron a pruebas de humo con llama-cli, por lo que no hay resultados de benchmark especificos para Q4_K_M, Q5_K_M o Q8_0. No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,5-3 GB para Q4_K_M, 3-3,5 GB para Q5_K_M y 4,5-5 GB para Q8_0, incluyendo overhead de contexto y cache KV (estimacion orientativa, no publicada por el autor).
- GPU recomendadas: cualquier GPU consumer con 6 GB o mas de VRAM (RTX 3060, RTX 4060, RTX 4070, RTX 4090) para las cuantizaciones Q4_K_M y Q5_K_M; Q8_0 requiere 6-8 GB. En GPU de datacenter (A100, H100) el modelo es sobredimensionado para su tamano y solo tendria sentido en despliegues multi-instancia.
- Cabe en GPU consumer: si, en todas las cuantizaciones publicadas; Q4_K_M es la opcion mas ligera para equipos con 6 GB de VRAM.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), Ollama, LM Studio, y cualquier runtime compatible con GGUF; tambien es compatible con endpoints segun la etiqueta del Hub.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.
- CPU: las cuantizaciones Q4_K_M y Q5_K_M son viables en CPU para uso interactivo, aunque sin datos de throughput publicados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PrismPatch-4B-GGUF | ~4,2 B | no disponible | Parcheo SEARCH/REPLACE especializado | Apache-2.0 | GGUF en Hugging Face |
| Qwen/Qwen3.5-4B (base sin afinar) | ~4 B | no disponible | Modelo generalista | no disponible | Hugging Face |
| Modelos generalistas de ~4 B para codigo | ~4 B | no disponible | Generacion de codigo general | varia | Hugging Face |

La comparacion directa disponible es con Qwen/Qwen3.5-4B sin afinar, del que PrismPatch-4B mejora 8,80 puntos en Surgical Pass@1, 5 puntos en Exact Apply Rate y reduce un 56,4% los tokens por parche. No se dispone de datos de otros modelos especializados en parcheo en la informacion proporcionada.

## Limitaciones y advertencias

- Solo declara soporte de ingles; el rendimiento en castellano u otros idiomas no esta documentado.
- La longitud de contexto no se especifica; no debe asumirse una ventana amplia para razonar sobre repositorios completos.
- Las metricas publicadas corresponden al modelo BF16 fusionado; las cuantizaciones GGUF solo se probaron con pruebas de humo, por lo que puede haber degradacion no medida en Q4_K_M y Q5_K_M.
- El modelo esta especializado en parcheo SEARCH/REPLACE; su rendimiento en tareas generales de codigo o texto no esta evaluado y probablemente sea inferior al de modelos generalistas del mismo tamano.
- Riesgo de alucinacion en la identificacion del fragmento SEARCH cuando el codigo de contexto no coincide exactamente; la Exact Apply Rate del 99,00% implica que aproximadamente 1 de cada 100 parches no se aplica de forma exacta.
- Sesgos conocidos: no documentados en la informacion proporcionada.
- Licencia Apache-2.0: permite uso comercial, modificacion y redistribucion con las obligaciones habituales de la licencia (incluir aviso de copyright y texto de licencia); no se identifican restricciones adicionales.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion por terceros.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/flintglass/PrismPatch-4B-GGUF
- Modelo base: https://huggingface.co/flintglass/PrismPatch-4B
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismPatch-Hard-Corpus
- Modelo de comparacion (base sin afinar): https://huggingface.co/Qwen/Qwen3.5-4B
