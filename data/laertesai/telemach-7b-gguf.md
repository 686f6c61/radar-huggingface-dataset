# LaertesAI/Telemach-7B-GGUF

## Resumen

Telemach-7B-GGUF es la publicacion oficial de cuantizaciones GGUF del modelo LaertesAI/Telemach-7B, un modelo de generacion de texto de 7B de parametros orientado a generacion de codigo y uso local en un unico GPU. El modelo base se deriva de Qwen2.5-Coder-7B y se ha afinado mediante RLVR (reinforcement learning con recompensas verificables) y GRPO, segun las etiquetas y la model card del autor.

La relevancia de esta ficha radica en que ofrece pesos GGUF listos para usar en Ollama, LM Studio y llama.cpp, con tres niveles de cuantizacion (Q4_K_M, Q6_K y Q8_0) que cubren desde ~4,4 GB hasta ~7,5 GB en disco. Esto permite desplegar un modelo de codigo con 32K de contexto en hardware consumer, sin depender de infraestructura en la nube.

El modelo esta licenciado bajo Apache 2.0, soporta ingles y aleman y se enmarca en un ecosistema de la misma familia (Nostos 0.6B, Telemach 1.5B y Telemach 7B) junto a un harness de agentes en Rust llamado Penelope.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen2.5-Coder-7B), no disponible el detalle de atencion/MLP |
| Parametros totales | 7.615.616.512 (7,6B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32K (segun llm-explorer) |
| Tipos de cuantizacion | Q4_K_M, Q6_K, Q8_0 (formato GGUF) |
| Idiomas soportados | ingles (en), aleman (de) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (el modelo base esta en BF16 y safetensors) |

Tabla de ficheros GGUF disponibles:

| Fichero | Cuantizacion | Tamano |
|---|---|---:|
| `Telemach-7B-Q4_K_M.gguf` | Q4_K_M | 4,36 GB |
| `Telemach-7B-Q6_K.gguf` | Q6_K | 5,82 GB |
| `Telemach-7B-Q8_0.gguf` | Q8_0 | 7,54 GB |

## Arquitectura y entrenamiento

La arquitectura es un transformer derivado de Qwen2.5-Coder-7B, con 7,6B de parametros en precision completa y una ventana de contexto de 32K tokens. El modelo base se entrena con RLVR (reinforcement learning with verifiable rewards) y GRPO (Group Relative Policy Optimization), una combinacion que penaliza/recompensa al modelo en funcion de la verificabilidad de las soluciones generadas; en el contexto de codigo, esto suele implicar recompensas por tests unitarios o ejecucion correcta.

La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de SFT o DPO. El autor menciona un "agent harness" llamado Penelope implementado en Rust, del que no se especifican detalles tecnicos en la informacion disponible. Tampoco se confirma si existe decodificacion especulativa u otra innovacion de inferencia. El modelo se distribuye como cuantizacion oficial del original BF16, por lo que las capacidades son las del modelo base sin modificaciones arquitectonicas.

## Capacidades

- Generacion de codigo en varios lenguajes (la etiqueta principal del modelo es `code-generation` / `coding`).
- Razonamiento sobre tareas de programacion verificables, potenciado por el entrenamiento con RLVR/GRPO.
- Conversacion multi-turno (`conversational` en los tags).
- Integracion con herramientas y agentes a traves del harness Penelope (Rust, open source) y de endpoints compatibles (`endpoints_compatible` en los tags).
- Capacidad de ejecucion local en Ollama, LM Studio y llama.cpp, con cuantizaciones Q4/Q6/Q8.
- Idiomas: ingles y aleman, segun los metadatos del Hub.
- No se documentan capacidades de vision, audio ni modo "thinking" explicito con etiquetas think.

## Casos de uso

- Autocompletado y generacion de codigo en el editor: el modelo, por su ventana de 32K, admite ficheros de codigo completos como contexto y puede usarse en IDEs con extensiones que hablen llama.cpp o con LM Studio.
- Agente de codigo local con tool calling: a traves del harness Penelope o de cualquier cliente que implemente el protocolo OpenAI-compatible, el modelo puede invocar funciones definidas por el desarrollador (por ejemplo, ejecutar tests, leer ficheros) sin salir de la maquina.
- CI/CD asistido para generacion de tests y parches: se puede integrar en scripts que llamen a Ollama (`ollama run hf.co/LaertesAI/Telemach-7B-GGUF:Q4_K_M`) y que evalues la salida con verificadores automaticos, aprovechando el entrenamiento con RLVR.
- Asistentes de documentacion tecnica: tareas de resumen y generacion de comentarios a partir de ficheros de codigo, con coste marginal cero al ejecutarse en GPU consumer.
- Refactorizacion asistida en local: el modelo puede recibir bloques de codigo extensos (hasta 32K) y proponer reescrituras, integrable como backend de un teclado o script personal.
- Despliegue en entornos con requisitos de privacidad (por ejemplo, sanidad, defensa, banca): al ser Apache 2.0 y ejecutarse en local, no requiere enviar codigo o datos a terceros.
- Evaluacion comparativa de modelos de codigo: util como baseline reproducible en investigacion, gracias a la licencia permisiva y a las cuantizaciones estandar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a la ficha del modelo base (LaertesAI/Telemach-7B) para ver el detalle completo de benchmarks, pero esa informacion no forma parte del material proporcionado. Tampoco hay cifras de HumanEval, MMLU, GSM8K ni equivalentes en las fuentes consultadas.

## Requisitos de hardware

- VRAM estimada: las cuantizaciones Q4_K_M (4,36 GB), Q6_K (5,82 GB) y Q8_0 (7,54 GB) implican un consumo inferior a la VRAM nominal del fichero una vez cargadas, sumando la cache KV. Con 32K de contexto la cache puede anadir 1-2 GB, por lo que se recomienda al menos 6 GB para Q4_K_M, 8 GB para Q6_K y 10 GB para Q8_0.
- GPU consumer: cabe en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4070 Super, RTX 4090 y tarjetas Apple Silicon con 8-32 GB unificados. En GPUs de 8 GB cabe Q4_K_M con contextos reducidos.
- GPU de datacenter: A100 40/80 GB, H100, L40S; sobrado para cargar el modelo en precision completa (BF16 del modelo base) o cuantizaciones altas.
- Opciones de despliegue: Ollama (`ollama run hf.co/LaertesAI/Telemach-7B-GGUF:Q4_K_M`), llama.cpp (`llama-cli -hf LaertesAI/Telemach-7B-GGUF:Q4_K_M`), LM Studio (busqueda por nombre del repo), y servidores compatibles con la API de OpenAI. Para throughput maximo en produccion, vLLM o TGI sobre el modelo BF16 original (`LaertesAI/Telemach-7B`).
- Latencia y throughput: no se han publicado cifras concretas en la informacion disponible. En GPUs consumer con Q4_K_M y llama.cpp suele esperarse una generacion del orden de decenas de tokens por segundo, pero no es un dato verificado en las fuentes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Telemach-7B-GGUF | 7,6B | 32K | Apache 2.0 | HF: LaertesAI/Telemach-7B-GGUF |
| Qwen2.5-Coder-7B (base directa) | 7,6B | 32K | Apache 2.0 (fuente: no verificada en esta ficha) | HF: Qwen/Qwen2.5-Coder-7B |
| Telemach-1.5B | 1,5B (aprox.) | no disponible | Apache 2.0 | HF: LaertesAI/Telemach-1.5B y GGUF |
| Nostos-0.6B | 0,6B | no disponible | Apache 2.0 | HF: LaertesAI/Nostos-0.6B |

La comparativa directa mas relevante es frente a Qwen2.5-Coder-7B, dado que Telemach-7B parte de el y añade un ciclo de RLVR/GRPO. Las cifras de rendimiento de esa mejora no estan publicadas en la informacion disponible, por lo que no se puede cuantificar. Telemach-1.5B y Nostos-0.6B son variantes mas pequeñas de la misma familia, utiles para entornos con menos VRAM, pero sin datos comparativos de benchmarks accesibles.

## Limitaciones y advertencias

- No hay benchmarks publicados en las fuentes consultadas, por lo que no es posible verificar la mejora frente al modelo base ni comparar con otros modelos de codigo de 7B.
- Idiomas limitados a ingles y aleman segun los metadatos; no hay confirmacion de calidad en castellano, catalan o euskera.
- Riesgo de alucinacion de APIs y librerias: como cualquier modelo de codigo, puede inventar funciones o firmas; conviene validar siempre con ejecucion de tests.
- Sesgos: no se documentan analisis de sesgo. Al heredar del preentrenamiento de Qwen2.5-Coder, se asumen los sesgos tipicos del modelo original, no cuantificados.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion, con las obligaciones habituales de attribution y de mantener el aviso de licencia.
- Cantidades de cuantizacion limitadas a tres niveles (Q4_K_M, Q6_K, Q8_0); no hay Q2, Q3, Q5 ni IQ dynamic, por lo que el despliegue en GPUs de menos de 4 GB no esta soportado.
- El ecosistema (harness Penelope de LaertesAI, demo de Nostos en Spaces) no esta plenamente documentado en las fuentes, y su madurez para produccion no esta verificada.
- El modelo base se entrena en BF16; las cuantizaciones Q4_K_M introducen perdida de precision no medida en las fuentes.

## Enlaces

- Repositorio GGUF: https://huggingface.co/LaertesAI/Telemach-7B-GGUF
- Modelo base BF16: https://huggingface.co/LaertesAI/Telemach-7B
- Modelo Hermano Telemach-1.5B: https://huggingface.co/LaertesAI/Telemach-1.5B
- Modelo Hermano Telemach-1.5B-GGUF: https://huggingface.co/LaertesAI/Telemach-1.5B-GGUF
- Modelo Hermano Nostos-0.6B: https://huggingface.co/LaertesAI/Nostos-0.6B
- Modelo Hermano Nostos-0.6B-GGUF: https://huggingface.co/LaertesAI/Nostos-0.6B-GGUF
- Demo en vivo (Nostos-0.6B Tool Calling): https://huggingface.co/spaces/LaertesAI/Nostos-0.6B-Tool-Calling-Demo
- Harness en Rust (Penelope): https://github.com/LaertesAI/Penelope
- Ficha en llm-explorer: https://llm-explorer.com/model/LaertesAI%2FTelemach-7B,xUtfCIM830FHzGtcjwuVm
- Ficha en Hugging Peers: https://huggingpeers.co/models/LaertesAI/Telemach-7B-GGUF
- Estadisticas en OpenModelStats: https://openmodelstats.com/models/laertesai/telemach-7b-gguf
