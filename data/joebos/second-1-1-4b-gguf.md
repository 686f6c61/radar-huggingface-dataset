# joebos/Second-1.1-4B-GGUF

## Resumen

Second-1.1-4B-GGUF es la distribucion cuantizada en formato GGUF del modelo Second-1.1-4B, un modelo de lenguaje de 4.205.751.296 parametros desarrollado por joebos y especializado en el analisis de partidas de ajedrez. El modelo esta disenado especificamente para revision post-partida y estudio, tomando como referencia el motor Stockfish y partidas de Lichess, y esta empaquetado para inferencia local en escritorio mediante llama.cpp asi como para su ejecucion en navegador a traves de wllama con shards de menos de 500 MB.

La relevancia de esta ficha radica en que se trata de un modelo de nicho (ajedrez) con un pipeline de evaluacion propio y congelado (testset-1.1, 320 items, reward v3) que reporta metricas concretas de tasa de fallo duro, recompensa media y precision de veredicto. El repositorio incluye tanto el GGUF monolitico Q4_K_M (~2.5 GB) como siete shards para cache OPFS en navegador, lo que facilita el despliegue en entornos con recursos limitados.

La licencia es Apache 2.0 y el unico idioma declarado es el ingles. La model card restringe explicitamente el uso a revision y estudio post-partida, con un mecanismo de bloqueo en la extension de navegador que impide su uso durante partidas en vivo y puzles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Second-1.1-4B; no se detalla en la informacion proporcionada) |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible (el ejemplo de ejecucion usa `-c 1024`, pero no se declara contexto maximo) |
| Tipos de cuantizacion | Q4_K_M (GGUF monolitico y shards para navegador) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (monolitico `Second-1.1-4B-Q4_K_M.gguf` y 7 shards `00001-of-00007` a `00007-of-00007`); safetensors disponible en el modelo base `joebos/Second-1.1-4B` |

## Arquitectura y entrenamiento

La informacion proporcionada no detalla la arquitectura interna del modelo base Second-1.1-4B (no se especifica si es un transformer denso, MoE, SSM o hibrido). Se conoce el numero exacto de parametros (4.205.751.296) a partir de los pesos en safetensors del modelo base, y que la version distribuida aqui es una cuantizacion Q4_K_M en GGUF derivada de ese modelo base mediante `base_model_relation: quantized`.

Tampoco se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. La model card menciona un "non-thinking template" y un formato de prompt estructurado documentado en `docs/prompt_format.md`, lo que sugiere un template de conversacion especifico orientado a la tarea de analisis de ajedrez. El sistema de evaluacion asociado (reward v3, testset-1.1 con 320 items) y la comparacion head-to-head contra Second-1.1-2B indican un proceso de iteracion y evaluacion propio del autor, aunque los detalles del pipeline de entrenamiento no se han publicado en la informacion disponible.

## Capacidades

- Generacion de texto orientada al analisis de partidas de ajedrez (revision post-partida y estudio).
- Evaluacion de posiciones y veredictos sobre jugadas, con una precision de veredicto reportada del 99,44% en el testset congelado testset-1.1.
- Generacion de texto estructurado con longitud controlada: la model card reporta un 100,0% de respuestas dentro de la banda de longitud objetivo.
- Formato conversacional (tag `conversational`) con template de prompt estructurado y modo no-thinking documentado.
- Soporte de ejecucion local en escritorio mediante llama.cpp y en navegador mediante wllama con cache OPFS.
- Integracion como extension de navegador (Chrome / Edge) con bloqueo durante partidas en vivo y puzles.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles declarado.
- Vision, audio u otras modalidades: no disponible.

## Casos de uso

- Revision post-partida de ajedrez: el modelo analiza una partida ya finalizada y emite veredictos sobre las jugadas, apoyandose en su entrenamiento con referencias de Stockfish y Lichess; es adecuado porque su evaluacion congelada mide precisamente precision de veredicto y recompensa sobre posiciones de ajedrez.
- Estudio de posiciones y errores: el usuario introduce una posicion o secuencia y el modelo genera explicaciones dentro de una banda de longitud controlada (100% en target band), lo que facilita la lectura de analisis homogeneos.
- Extension de navegador para coaching local: la version con shards de menos de 500 MB permite cargar el modelo en Chrome o Edge mediante wllama y OPFS, ofreciendo analisis sin enviar datos a un servidor; el bloqueo `lock.ts` garantiza que no se use en partidas vivas.
- Despliegue en escritorio con llama.cpp: con el GGUF monolitico Q4_K_M (~2.5 GB) y el comando documentado (`llama-cli -hf ... --hf-file ... -c 1024 --temp 0.0`), se puede integrar en herramientas locales de analisis de partidas.
- Evaluacion comparativa de modelos de ajedrez: el repositorio incluye informes de evaluacion y comparaciones head-to-head (155W-88L-77T frente a Second-1.1-2B), utiles para investigadores que quieran reproducir o ampliar la evaluacion.
- Demostracion web sin instalacion: el Space `joebos/second-chess-demo` permite probar el modelo en el navegador, adecuado para validacion rapida antes de descargar los pesos.
- Integracion en pipelines de estudio automatizado: dado que el modelo emite veredictos estructurados y controla la longitud, puede encadenarse en scripts que procesen lotes de partidas y generen informes de revision.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el testset congelado testset-1.1 (320 items, reward v3):

| Metrica | Resultado |
|---|---|
| Hard-Fail Rate | 3,75% (12 / 320) |
| Mean Reward | 0,9418 |
| Verdict Accuracy | 99,44% |
| Length in Target Band | 100,0% |
| Debiased Rubric (gemini-3.8-flash) | 3,75 / 5,0 |
| Head-to-head vs Second-1.1-2B | 155W-88L-77T (60,49% LC-WR) |

No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) para este modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,5 GB para el GGUF Q4_K_M monolitico, mas overhead de contexto y runtime de llama.cpp.
- GPU recomendadas: no se especifican en la informacion proporcionada; por tamano, cualquier GPU consumer con al menos 4 GB de VRAM deberia poder ejecutar la cuantizacion Q4_K_M.
- Cabe en GPU consumer: si, previsiblemente en tarjetas con 4 GB o mas de VRAM; no se confirma en la informacion disponible.
- Opciones de despliegue: llama.cpp (documentado con `llama-cli`), wllama para navegador con shards de menos de 500 MB y cache OPFS; vLLM, Ollama o TGI no se mencionan en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada. El ejemplo de ejecucion usa `-c 1024` y `--temp 0.0`, lo que sugiere inferencia determinista con contexto corto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Second-1.1-4B-GGUF | 4.205.751.296 | no disponible | Mean Reward 0,9418; Verdict Accuracy 99,44% en testset-1.1 | apache-2.0 | GGUF en HF, shards para navegador, demo web |
| Second-1.1-2B | no disponible en la informacion proporcionada | no disponible | Pierde 155W-88L-77T frente a Second-1.1-4B (60,49% LC-WR) | no disponible | modelo base referenciado en la comparacion |
| Otros modelos de ajedrez de 4B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de datos suficientes para comparar con alternativas de la misma categoria mas alla de Second-1.1-2B.

## Limitaciones y advertencias

- Uso restringido por diseno: la model card indica que Second es estrictamente para revision y estudio post-partida; la extension de navegador falla cerrada durante partidas en vivo y puzles (`extension/src/lock.ts`). El uso durante partidas en curso puede considerarse fuera de las condiciones previstas por el autor.
- Idioma: solo se declara soporte de ingles; no hay evidencia de capacidades multilingues.
- Sesgos conocidos: no se documentan en la informacion proporcionada.
- Riesgo de alucinacion: no se cuantifica en la informacion disponible; la tasa de fallo duro del 3,75% en el testset congelado da una indicacion parcial del comportamiento en esa distribucion concreta, no en dominios generales.
- Contexto: no se declara la longitud maxima de contexto; el ejemplo de ejecucion usa 1024 tokens, lo que limita el analisis de partidas largas si ese es el limite practico.
- Licencia: Apache 2.0 permite uso comercial, pero la restriccion funcional de uso solo post-partida debe respetarse en productos derivados.
- Especializacion: el modelo esta orientado al dominio del ajedrez; su utilidad fuera de ese dominio no esta documentada.
- Fecha de creacion del repositorio: 2026-12-03, con actualizacion el 2026-12-10; el ecosistema y las evaluaciones son recientes y pueden cambiar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/joebos/Second-1.1-4B-GGUF
- Modelo base en safetensors: https://huggingface.co/joebos/Second-1.1-4B
- Demo web: https://huggingface.co/spaces/joebos/second-chess-demo
- Extension Chrome / Edge: https://chromewebstore.google.com/detail/second-local-ai-chess-coa/ddckghabjikodlmagijjaljbdcebeglb
- Landing page: https://kleinebossie.github.io/second
- Codigo fuente e informes de evaluacion: https://github.com/kleinebossie/second
- Formato de prompt: https://github.com/kleinebossie/second/blob/main/docs/prompt_format.md
- Informe de evaluacion Second-1.1-4B: https://github.com/kleinebossie/second/blob/main/eval/reports/Second-1.1-4B.md
