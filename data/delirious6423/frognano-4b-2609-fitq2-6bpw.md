# delirious6423/FrogNano-4B-2609-FITQ2-6bpw

## Resumen

FrogNano-4B-2609-FITQ2-6bpw es un checkpoint cuantizado con el formato propietario FITQ 2.0 (6,21 bits por peso efectivos) del modelo microsoft/FrogNano-4B-2609, publicado por el usuario delirious6423 el 30 de diciembre de 2026 bajo licencia MIT. La cuantizacion reduce el peso en GPU a 3,965 GiB (4,257 GB), lo que permite ejecutar un modelo de la familia de 4.000 millones de parametros en GPU de consumo con un impacto medido en calidad muy bajo: KLD directa agrupada de 0,00193 y una coincidencia top-1 del 98,29 % frente al modelo original sin cuantizar.

El modelo base pertenece al linaje qwen3_5 (etiqueta presente en los metadatos del Hub) y esta orientado a generacion de texto conversacional. El checkpoint conserva la torre de vision y el borrador MTP integrado del modelo original, cuantizados a fq6, por lo que mantiene las capacidades multimodales y de decodificacion especulativa sin necesidad de reconvertir la arquitectura. La verificacion de integridad (`fitq verify`, `reader2` y `tensorfold verify --audit-weights`) pasa en los 971 tensores y 10 ficheros de origen.

Su relevancia inmediata es practica: ofrece una alternativa de 4,3 GB en disco para desplegar un 4B multimodal en entornos con VRAM limitada manteniendo compatibilidad con tensor parallelism nativo (TP=1 a TP=8) y activaciones A8 dinamicas por bloque de 128. Es, sin embargo, un repositorio recien creado, con 0 descargas y 0 likes en el momento de la consulta, y con informacion tecnica limitada a la model card del cuantizador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (linaje qwen3_5) con torre de vision y borrador MTP integrado; no disponible el detalle de capas y dimensiones |
| Parametros totales | 1.834.315.664 segun metadatos del Hub (no disponible el recuento nominal de parametros del modelo base de 4B) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FITQ 2.0 (v2) a 6,21 bpw efectivos: fq6 (6,00 bpw, 270 tensores, 91,9 % del peso) y plain8 (8,00 bpw, 37 tensores, 8,1 %); activaciones A8 dinamicas por bloque de 128 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (FITQ 2.0, 1 shard, `rot_in_max = 128`) |

## Arquitectura y entrenamiento

El checkpoint es una cuantizacion post-entrenamiento del modelo microsoft/FrogNano-4B-2609, no un entrenamiento nuevo. La arquitectura base corresponde a la familia qwen3_5, segun la etiqueta `qwen3_5` de los metadatos del Hub, e incluye dos componentes adicionales al decodificador de texto: una torre de vision, que evidencia capacidades multimodales, y un borrador MTP (multi-token prediction), que habilita decodificacion especulativa. Ambos se cuantizaron con el codigo fq6, igual que la mayor parte de los tensores del modelo principal.

La cuantizacion se realizo con la herramienta FITQ (commit `d39814ecbb72ffe7cfaeb223f8dd32cb801e76e8`), que aplica rotaciones de entrada (`rot_in_max = 128`) y un esquema mixto de 6 y 8 bits por peso, con activaciones cuantizadas a 8 bits en bloques de 128. Se ejecuto tambien el proceso `fitq heal`, pero el guard mantuvo la variante B0 por no observar regresion (0,00 %). No hay informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni si el modelo base recibio RLHF o DPO.

## Capacidades

- Generacion de texto conversacional multi-turno, segun el pipeline `text-generation` y la etiqueta `conversational`.
- Procesamiento de vision: el checkpoint incluye una torre de vision cuantizada a fq6, aunque la model card del cuantizador no describe que tareas visuales soporta.
- Decodificacion especulativa mediante el borrador MTP integrado del modelo base.
- Compatibilidad con tensor parallelism nativo en configuraciones TP=1, TP=2, TP=4 y TP=8.
- El dominio `agentic` figura en el corpus de evaluacion del cuantizador, lo que sugiere uso previsto en flujos de agentes, aunque no se documenta soporte explicito de tool calling.
- Razonamiento sobre codigo y STEM: los dominios `code` y `stem` del corpus de evaluacion presentan los KLD mas bajos (0,00144 y 0,00099 respectivamente).
- Capacidades multilingues: existe un dominio `multilingual` en la evaluacion, pero no se enumeran los idiomas soportados.
- No se documentan capacidad de audio, modo de razonamiento explicito ni etiquetas think en la informacion disponible.

## Casos de uso

- Despliegue en GPU de consumo: con 3,965 GiB de pesos en GPU y activaciones A8, cabe en tarjetas de 6-8 GB de VRAM, lo que permite ejecutar un modelo de 4B con vision en un portatil o en un servidor de gama media.
- Atencion al cliente automatizada: el modelo esta marcado como conversacional y su dominio `chat` mantiene un 97,26 % de coincidencia top-1 frente al original; se usaria como backend de chat multi-turno siempre que se valide la longitud de contexto, dato no publicado.
- Asistente multimodal en escritorio: la torre de vision cuantizada permite incluir consultas sobre imagenes en aplicaciones locales sin dependencia de la nube, con un consumo de disco de 4,3 GB.
- Generacion de codigo asistida: el dominio `code` obtiene el mejor comportamiento entre los dominios de chat (KLD 0,00144, top-1 99,26 %), por lo que es adecuado como autocompletado o explicador de codigo en editores, aunque sin tool calling documentado no hay que asumir ejecucion de herramientas.
- Servicio de inferencia con tensor parallelism: los pesos soportan TP=2, 4 y 8, de modo que pueden servirse en un nodo con varias GPU para repartir la carga en peticiones concurrentes.
- Procesamiento de documentos estructurados: el dominio `structured` tiene KLD 0,00099 y top-1 99,10 %, lo que lo hace apto para extraccion y transformacion de JSON, tablas o formularios en pipelines de datos.
- Aceleracion con decodificacion especulativa: el borrador MTP incluido permite usar tecnicas de speculative decoding en servidores de inferencia para reducir la latencia por token, siempre que el framework de despliegue lo soporte.
- Evaluacion de calidad de cuantizaciones: el repo publica `eval_report.json` con 84 documentos y 94.417 tokens puntuados, por lo que sirve como referencia reproducible para comparar el impacto de FITQ 2.0 frente a otros esquemas de cuantizacion.

## Benchmarks y rendimiento

La model card no publica MMLU, HumanEval ni GSM8K. En su lugar se incluye una evaluacion de fidelidad de la cuantizacion (`fitq eval`, A8 por bloque de 128) sobre un corpus disjunto de 8 dominios (84 documentos, 94.417 tokens), comparando frente al modelo sin cuantizar:

| Metrica | Valor |
|---|---:|
| KLD directa (media agrupada) | 0,00193 |
| KLD directa (media macro) | 0,00184 |
| KLD media geometrica por dominio | 0,00176 |
| KLD en razonamiento (`agentic`/`code`/`stem`) | 0,00135 |
| KLD directa p95 / p99 | 0,0078 / 0,0195 |
| KLD inversa (media agrupada) | 0,00193 |
| KLD inversa p95 / p99 | 0,0078 / 0,0197 |
| Coincidencia top-1 / top-5 | 98,29 % / 100,00 % |
| Cambios en alta confianza (p >= 0,90) | 0,0000 % (0 de 54.896) |
| Perplejidad (original -> cuantizado) | 3,221 -> 3,221 (+0,021 %) |

Desglose por dominio:

| Dominio | Docs | Tokens | KLD fwd media | KLD fwd p95 | Coincidencia top-1 |
|---|---:|---:|---:|---:|---:|
| `agentic` | 11 | 10.975 | 0,00189 | 0,0079 | 98,16 % |
| `chat` | 11 | 8.163 | 0,00260 | 0,0088 | 97,26 % |
| `code` | 10 | 7.580 | 0,00144 | 0,0062 | 99,26 % |
| `long_context` | 12 | 12.073 | 0,00189 | 0,0079 | 98,00 % |
| `multilingual` | 10 | 15.383 | 0,00234 | 0,0100 | 98,16 % |
| `raw_anchor` | 10 | 15.622 | 0,00294 | 0,0080 | 97,61 % |
| `stem` | 10 | 19.170 | 0,00099 | 0,0052 | 99,06 % |
| `structured` | 10 | 5.451 | 0,00099 | 0,0052 | 99,10 % |

No hay datos de throughput ni de latencia publicados.

## Requisitos de hardware

- Pesos en GPU: 3,965 GiB (4,257 GB) segun la model card; con activaciones A8 por bloque de 128, la VRAM total sera algo superior, pero el dato exacto no esta publicado.
- Tamano en disco: 4,258 GB, en un unico shard safetensors.
- Cabe en GPU de consumo: con 3,965 GiB de pesos, es viable en tarjetas de 6 GB o mas (RTX 2060 6 GB, RTX 3060 12 GB, RTX 4060 Ti 8 GB/16 GB, RTX 4070, RTX 4090). El margen exacto depende de la longitud de contexto y del servidor de inferencia, que no se especifican.
- GPU de centro de datos recomendadas: A100 40/80 GB, H100, L40S o similares para despliegues concurrentes o con contexto largo; el repo declara compatibilidad con TP=2, TP=4 y TP=8, de modo que puede repartirse entre varias GPU.
- Opciones de despliegue: no hay informacion sobre frameworks compatibles. Al ser un formato FITQ 2.0 con safetensors y no GGUF, no se puede asumir soporte directo en llama.cpp u Ollama sin una conversion previa.
- Latencia y throughput estimados: no disponibles. El borrador MTP integrado permite en teoria decodificacion especulativa, pero no se publican cifras de acceleration.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion / tamano | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| delirious6423/FrogNano-4B-2609-FITQ2-6bpw | 1.834.315.664 segun el Hub (base de 4B) | no disponible | FITQ 2.0, 6,21 bpw, 4,3 GB en disco | MIT | Hub (0 descargas, 0 likes) |
| microsoft/FrogNano-4B-2609 | Modelo base, 4B nominales | no disponible | Sin cuantizar (referencia de KLD) | MIT segun el cuantizador | Hub |
| Alternativas de 4B en el Hub | no disponible | no disponible | no disponible | no disponible | no disponible |

En la informacion proporcionada no constan benchmarks comparativos frente a modelos de otros proveedores, por lo que no se puede establecer una comparativa de rendimiento frente a alternativas de la misma categoria. Lo unico comparable es la propia cuantizacion frente al modelo base, con la KLD y la coincidencia top-1 recogidas en la seccion anterior.

## Limitaciones y advertencias

- La model card solo documenta la cuantizacion; no hay informacion sobre datos de entrenamiento, sesgos, composicion del dataset ni evaluaciones de seguridad del modelo base.
- No se publica longitud de contexto, numero de idiomas ni listado de idiomas; el uso en escenarios de contexto largo debe validarse al despliegue.
- No hay datos de benchmarks de tareas (MMLU, HumanEval, GSM8K) que permitan estimar capacidades absolutas; las cifras publicadas miden unicamente la fidelidad al modelo sin cuantizar.
- No se documenta soporte de tool calling ni function calling; las conclusiones sobre uso agente deben tratarse como inferencias a partir del dominio `agentic` del corpus de evaluacion.
- La inferencia en frameworks habituales (vLLM, llama.cpp, Ollama, TGI) no esta confirmada; al usar el formato propietario FITQ 2.0 es necesario un runtime compatible o convertir los pesos.
- Riesgo de alucinacion inherente a un modelo de 4B: no dispone de evaluaciones de veracidad ni de proseguimiento de instrucciones.
- Aunque los cambios en tokens de alta confianza son nulos en la evaluacion, el p99 de KLD directa llega a 0,0195, lo que indica que existe una cola de documentos donde la cuantizacion introduce desviaciones apreciables.
- El repositorio es reciente y sin traccion (0 descargas, 0 likes) y proviene de un autor individual; no cuenta con el mantenimiento ni el respaldo del publicador del modelo base.
- La licencia MIT del checkpoint cubre los pesos cuantizados; conviene verificar que la licencia del modelo base permita uso comercial y redistribucion.

## Enlaces

- Checkpoint en Hugging Face: https://huggingface.co/delirious6423/FrogNano-4B-2609-FITQ2-6bpw
- Modelo base: https://huggingface.co/microsoft/FrogNano-4B-2609
- Repositorio de la herramienta FITQ: https://github.com/Morrowmake/fitq
