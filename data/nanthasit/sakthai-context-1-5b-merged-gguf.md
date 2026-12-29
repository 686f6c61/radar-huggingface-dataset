# Nanthasit/sakthai-context-1.5b-merged-GGUF

## Resumen

SakThai Context 1.5B merged (GGUF) es la distribucion cuantizada en formato GGUF de `Nanthasit/sakthai-context-1.5b-merged`, un modelo de 1.543.714.304 parametros derivado de Qwen2.5-1.5B-Instruct y afinado por Nanthasit para tareas de tool calling y flujos agenticos. El autor publica aqui exclusivamente los pesos comprimidos para llama.cpp y Ollama, mientras que los pesos completos en safetensors, el tokenizador y los ficheros de evaluacion residen en el repositorio principal.

El modelo resuelve un problema muy concreto: disponer de un LLM de 1,5B parametros capaz de emitir llamadas a funciones de forma fiable en entornos con recursos limitados, incluyendo ejecucion en CPU. El repositorio incluye una unica cuantizacion, Q4_K_M, de 0,99 GB (986.048.832 bytes), lo que permite cargarlo en portatiles y equipos sin GPU dedicada.

Su relevancia actual es practica: se publica bajo licencia Apache 2.0, es compatible con los endpoints de Hugging Face y se integra en un ecosistema mas amplio (coleccion SakThai Model Family y leaderboard propio) orientado a asistentes conversacionales con capacidad de invocar herramientas, entrenados sobre los datasets `sakthai-combined-v6`, `sakthai-combined-v7` y `sakthai-irrelevance-supplement`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen2.5-1.5B-Instruct (detalles internos de capas y atencion no disponibles) |
| Parametros totales | 1.543.714.304 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 4096 tokens (valor usado en los ejemplos oficiales de llama.cpp y llama-cpp-python) |
| Tipos de cuantizacion | Q4_K_M (unica cuantizacion publicada) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (pesos completos en safetensors en el repositorio principal `Nanthasit/sakthai-context-1.5b-merged`) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-1.5B-Instruct y fue afinado para tool calling y tareas agenticas, tras lo cual se aplico un proceso de merge de pesos que dio lugar a `sakthai-context-1.5b-merged`. El repositorio GGUF es unicamente una conversion cuantizada de ese modelo fusionado, por lo que la arquitectura subyacente corresponde a la de Qwen2.5-1.5B-Instruct; la model card no detalla numero de capas, dimensiones de atencion ni si se emplearon tecnicas como atencion lineal o decodificacion especulativa.

Los datos de entrenamiento declarados son tres conjuntos del propio autor: `Nanthasit/sakthai-combined-v6`, `Nanthasit/sakthai-combined-v7` y `Nanthasit/sakthai-irrelevance-supplement`. Este ultimo sugiere un refuerzo especifico para que el modelo reconozca peticiones irrelevantes y no invoque herramientas de forma innecesaria, un fallo habitual en modelos pequenos de function calling. No se especifica el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron fases de RLHF o DPO. Tampoco hay informacion sobre la tecnica de merge empleada (por ejemplo, SLERP, TIES o DARE).

## Capacidades

- Generacion de texto conversacional en ingles con formato de chat (`conversational`).
- Tool calling y function calling: el caso de uso principal declarado del modelo.
- Soporte para flujos agenticos y razonamiento multi-paso, segun las etiquetas del repositorio (`agent`).
- Deteccion de peticiones irrelevantes para evitar invocaciones de herramientas no justificadas, gracias al dataset `sakthai-irrelevance-supplement`.
- Compatibilidad nativa con llama.cpp, llama-server con `--jinja`, Ollama y llama-cpp-python.
- Compatibilidad con los endpoints de Hugging Face (`endpoints_compatible`).
- No se declaran capacidades de vision, audio, razonamiento matematico avanzado ni modo de pensamiento explicito (etiquetas think).

## Casos de uso

- Asistentes de escritorio con invocacion de herramientas en CPU: con 0,99 GB en Q4_K_M y una ventana de 4096 tokens, el modelo se puede ejecutar en portatiles sin GPU para tareas como consultar el tiempo, poner recordatorios o leer ficheros locales. La evaluacion propia del autor reporta 5/5 en tool calling y 3/3 en una comprobacion especifica de `set_reminder` con llama.cpp en CPU y 2 hilos.
- Agentes locales en dispositivos edge: por su huella reducida es adecuado para Raspberry Pi, mini-PC o entornos con RAM limitada donde se necesita un enrutador de herramientas que decida que funcion invocar antes de delegar en un modelo mayor.
- Prototipado rapido de pipelines agenticos: `llama serve -hf` y `ollama run` permiten levantar un endpoint compatible con OpenAI en un solo comando, ideal para validar esquemas de function calling y disenos de prompts antes de invertir en infraestructura.
- Clasificacion y enrutado de intenciones: el `irrelevance-supplement` lo hace util como primera etapa de un sistema multi-agente que descarta consultas fuera de dominio sin gastar tokens en un modelo grande.
- Generacion de JSON estructurado para integraciones: puede convertir lenguaje natural en argumentos de funciones para APIs internas (crear tickets, agendar eventos, consultar bases de datos) en aplicaciones con presupuesto de inferencia muy ajustado.
- Evaluacion comparativa y benchmarking local: al publicarse junto a un leaderboard propio, sirve como linea base reproducible para medir aciertos de tool calling de modelos de 1,5B en entornos de bajo coste.
- Educacion y experimentacion: el tamano permite que estudiantes de IA ejecuten y modifiquen el modelo en su propio equipo, con pesos Apache 2.0 y ejemplos de uso completos en la model card.

## Benchmarks y rendimiento

La model card unicamente reporta una evaluacion propia ejecutada con llama.cpp en CPU y 2 hilos sobre la cuantizacion Q4_K_M:

| Prueba | Resultado | Entorno |
|---|---|---|
| Tool calling (conjunto de 5 casos) | 5/5 | llama.cpp, Q4_K_M, CPU, 2 hilos |
| Comprobacion especifica de `set_reminder` | 3/3 | llama.cpp, Q4_K_M, CPU, 2 hilos |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, BFCL u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM para inferencia: aproximadamente 1,2-1,5 GB con Q4_K_M (fichero de 0,99 GB mas overhead de contexto KV y runtime para 4096 tokens). Cabe holgadamente en cualquier GPU de consumo y en la mayoria de CPU modernas.
- GPU recomendadas: cualquier GPU con 2 GB o mas de VRAM (GTX 1650, RTX 3050, RTX 4060, RTX 4090, A100, H100). No requiere acelerador de datacenter.
- Ejecucion en CPU: verificada por el autor en llama.cpp con 2 hilos; no se publican cifras de tokens por segundo.
- Opciones de despliegue: llama.cpp (`llama serve` o `llama-server -m ... -c 4096 --jinja`), Ollama (`ollama run hf.co/Nanthasit/sakthai-context-1.5b-merged-GGUF:Q4_K_M`), llama-cpp-python con `n_gpu_layers=-1` para descarga completa en GPU.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SakThai Context 1.5B merged GGUF | 1,54B | 4096 (segun ejemplos) | Tool calling y agentes sobre Qwen2.5-1.5B-Instruct | Apache 2.0 | GGUF en este repositorio; safetensors en el repositorio principal |
| Qwen2.5-1.5B-Instruct | 1,54B | Hasta 32K (segun ficha del modelo base, no verificado en esta busqueda) | Chat e instrucciones generales | Apache 2.0 | Amplia, en multiples formatos y cuantizaciones |
| Otros modelos de 1,5B afinados para function calling | no disponible | no disponible | Tool calling | no disponible | no disponible |

La comparativa se limita al modelo base por falta de datos verificados de alternativas equivalentes en la informacion disponible. En terminos de licencia y formato, SakThai comparte la permisividad de Qwen2.5 (Apache 2.0), pero solo ofrece una cuantizacion (Q4_K_M) frente a la variedad de Qwen2.5-1.5B-Instruct.

## Limitaciones y advertencias

- Solo se declara soporte de ingles; el nombre "SakThai" no implica capacidades en tailandes segun los metadatos del repositorio.
- Contexto efectivo limitado a 4096 tokens en los ejemplos oficiales, frente a los 32K que suele soportar el modelo base; no hay confirmacion de que el afinado haya preservado ventanas mayores.
- Sin benchmarks estandar publicados: las unicas metricas son 5/5 y 3/3 en pruebas propias del autor, muestras demasiado pequenas para extrapolar fiabilidad en produccion.
- Riesgo de alucinacion y de invocaciones erroneas de herramientas inherente a un modelo de 1,5B; el dataset de irrelevancia mitiga pero no elimina este problema.
- Una unica cuantizacion (Q4_K_M) y un unico fichero: no hay variantes Q8_0, Q5_K_M ni de mayor precision en este repositorio.
- No se describe el proceso de entrenamiento ni la calidad de los datasets, y no hay evaluacion independiente del merge.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar que los terminos del modelo base y de los datasets del autor no impongan condiciones adicionales.
- La model card contiene una narrativa personal extensa ajena a las capacidades tecnicas; no debe confundirse con documentacion tecnica del modelo.
- Repositorio sin likes y con 544 descargas: senal de adopcion muy baja y poco historial comunitario de incidencias resueltas.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Nanthasit/sakthai-context-1.5b-merged-GGUF
- Repositorio principal (pesos safetensors, tokenizador y evaluacion): https://huggingface.co/Nanthasit/sakthai-context-1.5b-merged
- Fichero de cuantizacion Q4_K_M: https://huggingface.co/Nanthasit/sakthai-context-1.5b-merged-GGUF/resolve/main/sakthai-1.5b-Q4_K_M.gguf
- Coleccion SakThai Model Family: https://huggingface.co/collections/Nanthasit/sakthai-model-family-6a64745450b12d421c1f9f02
- Leaderboard SakThai: https://huggingface.co/spaces/Nanthasit/sakthai-leaderboard
- Dataset sakthai-combined-v6: https://huggingface.co/datasets/Nanthasit/sakthai-combined-v6
- Dataset sakthai-combined-v7: https://huggingface.co/datasets/Nanthasit/sakthai-combined-v7
- Dataset sakthai-irrelevance-supplement: https://huggingface.co/datasets/Nanthasit/sakthai-irrelevance-supplement
- llama.cpp: https://github.com/ggml-org/llama.cpp
