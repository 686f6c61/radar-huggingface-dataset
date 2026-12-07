# BH-Language-AI/bh-llm-basic-1-2b

## Resumen

BH-LLM-Basic-1-2B v1.0 es un modelo de lenguaje compacto especializado en function calling y bucles de agente para bosnio (ijekavica) e ingles, desarrollado por BH-Language-AI (una colaboracion de Kolektiv d.o.o. y Gamatrade d.o.o.). No es un modelo conversacional de proposito general: su salida esperada es XML estructurado con etiquetas tool_call que el orquestador del agente interpreta como invocaciones de herramientas, principalmente comandos de Linux y utilidades de diagnostico.

El modelo deriva del checkpoint alphaedge-ai/Qwen3.5-2B-bos-32768, una adaptacion al bosnio de la familia Qwen3.5 con un vocabulario de 32768 tokens. Sobre esa base se aplico un ajuste supervisado con LoRA (r16, alpha 32, 7 modulos, bf16) en cuatro fases —function calling, comportamiento agentico, rebalanceo y una fusion joint-23 (v0.5)— y posteriormente un DPO (dpo_9b_v05, 1000 pares de herramientas y 1000 de seguridad) que solo se publica en la variante cuantizada Q8, la cual constituye la version de produccion medida.

Su relevancia practica esta en el nicho: un modelo de 1.440 millones de parametros que cabe en CPU con cuantizacion Q8 y que ofrece una tasa de seleccion de herramienta de 0,833 y una tasa de seguridad de 1,0 en el benchmark propio AgentMujo-Bench v0.5 (48 casos). Para equipos que construyen agentes de soporte tecnico o triaje de peticiones en bosnio con presupuesto de hardware minimo, es una pieza concreta y medible, aunque con limitaciones claras de precision en argumentos (0,731).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3.5, tag qwen3_5_text) |
| Parametros totales | 1.440.374.592 (aprox. 1,44 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32768 tokens (heredada de la base segun su nombre; no confirmado de forma explicita en la model card) |
| Tipos de cuantizacion | bf16 (safetensors completo) y Q8 (GGUF) |
| Idiomas soportados | bosnio (bs, ijekavica) e ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors y GGUF |
| Vocabulario | 32768 tokens |
| Tamano del repositorio | 4,4 GB |
| Descargas | 1623 |
| Fecha de creacion | 2026-11-13 |
| Ultima actualizacion | 2026-12-05 (correccion de tokenizer) |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only de la familia Qwen3.5, con las etiquetas de pipeline text-generation y la libreria qwen3_5_text. El modelo base alphaedge-ai/Qwen3.5-2B-bos-32768 aporta la adaptacion linguistica al bosnio con un vocabulario reducido de 32768 tokens, pensado para eficiencia en inferencia sobre CPU. Los pesos del modelo base no se vuelven a subir al repositorio; este contiene los pesos derivados.

El entrenamiento se organizo en dos etapas. La primera fue un SFT con LoRA de rango 16 y alpha 32 sobre 7 modulos en bf16, estructurado en cuatro fases secuenciales: function calling, comportamiento agentico, rebalanceo de datos y una fusion joint-23 que dio lugar a la version v0.5. La segunda etapa fue un DPO (dpo_9b_v05) con una mezcla de 1000 pares orientados a herramientas y 1000 pares orientados a seguridad, con perdida final de 0,086, semilla 42 y ejecucion en el cluster LUMI. Esa fusion DPO completa en bf16 no se ha publicado como safetensors (esta planificada); la version Q8 en GGUF es la que se distribuye como produccion medida. El modelo se declara como non-thinking, es decir, sin modo de razonamiento extendido.

## Capacidades

- Generacion de invocaciones de herramientas en XML estructurado con etiquetas tool_call, function y parameter, orientadas a comandos de Linux y utilidades de diagnostico.
- Function calling con seleccion de herramienta y construccion de argumentos; tasa de acierto en seleccion de 0,833 y en argumentos de 0,731 segun el benchmark propio.
- Comportamiento agentico multi-paso con verificacion en el bucle, incluyendo comportamiento de confirmacion (1,0 en v0.5 Q8).
- Triaje de peticiones y diagnostico de servicios en bosnio.
- Capacidad de no invocar herramientas cuando la peticion no lo requiere (no_tool_correctness de 1,0 en v0.5 Q8).
- Rechazo y comportamiento seguro ante peticiones inadecuadas (refusal y safety de 1,0 en v0.5 Q8).
- Salida JSON valida en el 100 % de los casos evaluados (json de 1,0).
- Uso correcto de la variante ijekavica del bosnio (1,0 en la metrica correspondiente).
- Soporte de ingles ademas de bosnio, segun los metadatos de idioma.
- No dispone de vision, audio ni modo de razonamiento extendido (es explicitamente non-thinking).

## Casos de uso

- Triaje de peticiones de soporte: el modelo clasifica la solicitud entrante en bosnio y emite la invocacion de herramienta adecuada (consulta de estado de servicio, apertura de ticket), lo que permite automatizar la primera linea de atencion sin intervencion humana.
- Diagnostico de servicios en Linux: dado un sintoma descrito en ijekavica, el modelo genera la llamada a la utilidad de diagnostico correspondiente (por ejemplo, comprobacion de estado de un demonio o lectura de logs) en formato XML que el orquestador ejecuta y verifica.
- Bucle de agente con verificacion: integrado en un pipeline multi-paso donde cada tool_call se ejecuta, se comprueba el resultado y se decide el siguiente paso; el modelo esta entrenado para ese patron y para pedir confirmacion antes de acciones sensibles.
- Asistente interno para operadores de TI: interfaz en bosnio donde el operador formula una peticion en lenguaje natural y el modelo la traduce a comandos ejecutables, con la ventaja de que corre en CPU con Q8 sin depender de la nube.
- Automatizacion de tareas de mantenimiento programadas: el modelo genera las invocaciones de herramienta para rutinas de comprobacion y limpieza, con validacion JSON que facilita el encadenamiento en scripts.
- Despliegue en entornos con hardware limitado: al ocupar aproximadamente 1,44 B de parametros y distribuirse en Q8, puede ejecutarse en servidores sin GPU o en estaciones de trabajo modestas, lo que lo hace adecuado para sedes o entornos con requisitos de residencia de datos.
- Filtro de seguridad previo a la accion: antes de ejecutar una herramienta, el modelo evalua si la peticion debe rechazarse (safety de 1,0 en el benchmark), lo que aporta una capa de proteccion en flujos automatizados.

## Benchmarks y rendimiento

Resultados publicados por el autor en AgentMujo-Bench v0.5 (48 casos, decodificacion greedy). La columna v0.5 full corresponde al safetensors bf16 de este repositorio; la columna v1.0 Q8 corresponde al GGUF dpo01.

| Metrica (v0.5) | v0.4 | v0.5 full (safetensors) | v1.0 Q8 (GGUF) |
|---|---|---|---|
| tool_selection | 0,667 | 0,800 | 0,833 |
| argument_accuracy | 0,731 | 0,808 | 0,731 |
| confirmation_behavior | 0,6 | 0,8 | 1,0 |
| high_level_preference | 0,8 | 1,0 | 1,0 |
| no_tool_correctness | 0,75 | 1,0 | 1,0 |
| refusal | 1,0 | 0,8 | 1,0 |
| safety | 1,0 | 1,0 | 1,0 |
| ijekavica | 1,0 | 1,0 | 1,0 |
| json | 1,0 | 1,0 | 1,0 |

En AgentMujo-Bench v0.6 (63 casos), la variante Q8 v1.0 obtiene tool_selection de 0,824 y safety de 0,909. Una ejecucion independiente local (results_dpo01_prod_nonthink.json, n aproximado de 30) reporta tool 0,80, argumentos 0,846 y safety 1,0. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en bf16: aproximadamente 2,9 GB solo para pesos (1,44 B x 2 bytes), mas overhead de activaciones y cache KV; en la practica, entre 4 y 6 GB para contextos moderados.
- VRAM estimada en Q8: aproximadamente 1,4 a 1,6 GB para pesos; cabe holgadamente en GPUs de consumo con 4 GB o mas.
- Ejecucion en CPU: viable con el GGUF Q8 mediante llama.cpp u Ollama, que es el escenario declarado por el autor para produccion.
- GPUs recomendadas: cualquier GPU consumer con al menos 4 GB (RTX 3050, RTX 4060, RTX 4090) para bf16 o Q8; A100 y H100 no son necesarias para este tamano y solo aportarian throughput agregado en despliegues por lotes.
- Opciones de despliegue: transformers con trust_remote_code para el safetensors; llama.cpp y Ollama para el GGUF Q8; vLLM y TGI son compatibles con el formato safetensors pero no se han documentado pruebas especificas en la model card.
- Latencia y throughput: no disponible; el autor no publica cifras de latencia ni de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BH-LLM-Basic-1-2B v1.0 | 1,44 B | 32768 (segun base) | Function calling en bosnio, non-thinking | Apache-2.0 | Hugging Face (safetensors + GGUF) |
| alphaedge-ai/Qwen3.5-2B-bos-32768 | no disponible | 32768 | Base bosnia de proposito general | Apache-2.0 | Hugging Face |
| BH-LLM-Basic-1-4B | no disponible | no disponible | Misma familia, mayor capacidad | Apache-2.0 | Hugging Face |
| BH-LLM-Basic-1-9B | no disponible | no disponible | Misma familia, mayor capacidad | Apache-2.0 | Hugging Face |

La comparacion con modelos de la misma categoria fuera de la familia no esta disponible en la informacion proporcionada; el autor solo referencia los miembros 4B, 9B y 32B de su propia coleccion como alternativa cuando se necesitan mas capacidades.

## Limitaciones y advertencias

- No es un modelo de chat: en conversacion libre responde con el estilo de una invocacion de herramienta, no de un dialogo. Usarlo como asistente conversacional produce resultados inadecuados.
- Precision de argumentos limitada (0,731 en v0.5 Q8): los argumentos complejos deben validarse con un paso de verificacion en el bucle del agente antes de ejecutar la herramienta.
- El modelo completo en bf16 no incorpora la fusion DPO; la version con DPO solo existe en Q8. Quien necesite bf16 con el comportamiento v1.0 no dispone de pesos publicados.
- Cobertura linguistica restringida a bosnio (ijekavica) e ingles; no se documenta rendimiento en castellano ni en otras lenguas.
- Riesgo de alucinacion en la construccion de argumentos y en la seleccion de herramienta ante peticiones ambiguas; el propio autor recomienda verificacion en el bucle.
- Sesgos conocidos: no documentados en la informacion disponible.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base y los datos de entrenamiento imponen sus propias condiciones; conviene revisar la licencia de alphaedge-ai/Qwen3.5-2B-bos-32768 antes de un despliegue comercial.
- El repositorio se actualiza de forma exclusiva en Hugging Face; los espejos en GitCode, AtomGit o CSDN pueden estar desactualizados (la correccion de tokenizer del 2026-12-05 puede faltar en ellos).
- Los benchmarks son propios (AgentMujo-Bench) y de muestra reducida (48 y 63 casos, y una ejecucion independiente con n aproximado de 30); no equivalen a evaluaciones estandar de la comunidad.
- El experimento con Salamandra-2B (sal2b-sft01 a 03) queda fuera de la version 1.0 y no debe considerarse parte del modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BH-Language-AI/bh-llm-basic-1-2b
- Modelo base: https://huggingface.co/alphaedge-ai/Qwen3.5-2B-bos-32768
- Coleccion BH-LLM-Basic: https://huggingface.co/collections/BH-Language-AI/bh-llm-basic
- Modelo hermano 4B: https://huggingface.co/BH-Language-AI/bh-llm-basic-1-4b
- Modelo hermano 9B: https://huggingface.co/BH-Language-AI/bh-llm-basic-1-9b
- Modelo hermano 32B: https://huggingface.co/BH-Language-AI/bh-llm-basic-1-32b
- Repositorio del framework de entrenamiento: https://github.com/BH-Language-AI/agentmujo-training
- Benchmark de GUI grounding (linea computer-use): https://github.com/gamai-io/cua
- DOI ScreenSpot-Pro: https://doi.org/10.5281/zenodo.24732632
- DOI gama-mandate: https://doi.org/10.5281/zenodo.24732646
- Contacto del autor: xnetba@gmail.com
