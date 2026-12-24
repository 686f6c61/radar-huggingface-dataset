# JackAgentLead/Jack-v.3-Sub-Agent-MTP-GGUF

## Resumen

Jack-v.3-Sub-Agent-MTP-GGUF es una cuantizacion GGUF publicada por JackAgentLead (Jonathan Michael Langford, investigador independiente y arquitecto del proyecto Jack Kernel) sobre el modelo base `prism-ml/Ternary-Bonsai-2.5-27B-GGUF`. El pipeline declarado es `image-text-to-text`, por lo que se presenta como un modelo vision-language conversacional orientado a flujos agenticos con soporte de tool calling y capa MTP (multi-token prediction) para decodificacion especulativa.

El artefacto principal reportado en la model card es `Jack-v.3-Sub-Agent-MTP.gguf` (probado como `Jack-LeanTemplate.gguf`), con 7,37 GiB, 866 tensores, 49 pares KV y 1 capa MTP. El trabajo tecnico del autor se centra en estabilizar la ejecucion en bucle cerrado de un modelo de razonamiento cuantizado de forma agresiva (2,25 bits por peso en la proyeccion de salida), reduciendo bucles de auto-duda y fallos de protocolo en llamadas a herramientas mediante una plantilla de chat sin etiquetas literales de razonamiento y un ajuste fino de escalas de bloque FP16 en 14 de 248.320 filas de `output.weight`.

Su relevancia radica en que aborda un problema practico poco documentado: los modelos de razonamiento cuantizados a 2 bits mantienen metricas teacher-forced razonables pero degradan su comportamiento agentico en generacion libre. La ficha se basa exclusivamente en la informacion publicada en el repositorio; el recuento de parametros no esta verificado y no se infiere tamano de pesos ni VRAM a partir de el.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con capa MTP (multi-token prediction); modelo base `prism-ml/Ternary-Bonsai-2.5-27B-GGUF` |
| Parametros totales | no disponible (el nombre del modelo base indica 27B, dato no verificado en este repo) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la model card menciona pruebas a 256.000 tokens de limite de contexto) |
| Tipos de cuantizacion | GGUF cuantizado; el autor reporta 2,25 bits por peso en la proyeccion de salida y ajuste de escalas de bloque FP16 en `output.weight` |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (libreria llama.cpp) |
| Tamano del repo | 8,8 GB |
| Tensores | 866 |
| Pares KV | 49 |
| Capas MTP | 1 |
| Pipeline | image-text-to-text (vision-language) |

## Arquitectura y entrenamiento

El modelo es una adaptacion GGUF del base `prism-ml/Ternary-Bonsai-2.5-27B-GGUF`, con arquitectura transformer a la que se anade una capa MTP (multi-token prediction) que actua como cabezal de borrador para decodificacion especulativa. El autor indica que `output.weight` se comparte con `blk.64.nextn.shared_head_norm.weight`, lo que condiciona cualquier modificacion del binario. El artefacto validado tiene 866 tensores, 49 pares KV y 1 capa MTP, con un peso de 7,37 GiB.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO. La model card si describe que el modelo base fue sometido a post-entrenamiento con RL de razonamiento, y que ese proceso concentra poder causal en menos del 1% del vocabulario: tokens de bifurcacion de flujo de control como "Wait", "Actually", "Let", "Hmm" y delimitadores estructurales. La innovacion tecnica del autor consiste en editar en sitio la cabecera del GGUF (cambios de longitud de bytes exactos) y aplicar ajustes no acumulativos de escalas de bloque FP16 en 14 de 248.320 filas (0,0056%) de `output.weight`, preservando todos los offsets de tensores y la alineacion del cabezal MTP sin coste en tiempo de ejecucion en LM Studio, llama.cpp y Jan.ai. El autor reporta un 15/15 (100%) de tasa de exito en un protocolo de 5 brazos, 3 semillas (6, 523, 911), 15 ejecuciones por brazo, `top_k = 20` y `max_tokens = 32768`, con 49.972 tokens de razonamiento, 0 fugas de prosa en turnos de herramienta, 0 llamadas stub y 0 timeouts, frente a 14/15 del base y 13/15 de la plantilla lean sin filas ajustadas.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento con modo de pensamiento activable y desactivable (etiquetas think), segun la model card.
- Soporte de tool calling y function calling, con protocolos multi-turno de herramientas y MCP.
- Uso agentico con subagentes y orquestacion de varios pasos; el autor reporta 20 concurrencias a 256.000 tokens de contexto con Q4 KV cache en 16 GB de VRAM.
- Vision-language: pipeline `image-text-to-text`, con codificador visual y proyector multimodal incluidos que deben cargarse para disponer de la capacidad VL completa.
- Decodificacion especulativa mediante capa MTP (parametros recomendados: MTP Max 2, MTP Min 0).
- Capacidades multilingues: no disponible.

## Casos de uso

- Orquestacion de subagentes: el modelo esta disenado para tareas de subagente dentro de un sistema mayor, con decodificacion MTP y plantilla de chat sin etiquetas literales que reduce bucles de auto-duda en sesiones largas de razonamiento.
- Automatizacion de llamadas a herramientas en produccion: el ajuste de `output.weight` busca eliminar fugas de narracion antes de las llamadas y llamadas stub malformadas, lo que lo hace adecuado para pipelines donde un turno de herramienta mal formado rompe el flujo.
- Sesiones MCP de contexto largo: el autor reporta exito con 20 concurrencias y 256.000 tokens de contexto usando Q4 KV cache en 16 GB de VRAM, escenario tipico de agentes que mantienen historial extenso de herramientas.
- Analisis de imagenes en flujos conversacionales: al cargar el codificador visual y el proyector multimodal, puede procesar entradas image-text para tareas de descripcion, extraccion de informacion o preguntas sobre imagenes dentro de un dialogo.
- Despliegue local en GPU de consumo: el artefacto de 7,37 GiB en GGUF permite ejecutar un modelo de 27B cuantizado en equipos con 16 GB de VRAM mediante llama.cpp, LM Studio o Jan.ai.
- Evaluacion de tecnicas de calibracion de cuantizacion: el whitepaper incluido documenta metodologia reproducible (controles de solo lectura, aislamiento 2x2, semillas fijas) util para investigadores que estudien la degradacion agentica de modelos cuantizados.
- Integracion en pipelines CI/CD de agentes: el soporte de tool calling y la compatibilidad con endpoints (`endpoints_compatible`) permiten exponerlo como servicio compatible con APIs de chat para pruebas automatizadas de agentes.

## Benchmarks y rendimiento

| Metrica | Resultado reportado |
|---|---|
| "Trust Me, Bro" (metrica informal del autor) | 110% |
| Tasa de exito en protocolo agentico de 5 brazos (15 ejecuciones por brazo, semillas 6, 523, 911) | 15/15 (100,0%) |
| Tokens de razonamiento en el brazo ganador | 49.972 |
| Fugas de prosa en turnos de herramienta | 0 |
| Llamadas stub | 0 |
| Timeouts | 0 |
| Base xhigh de referencia | 14/15, 50.944 tokens de razonamiento, 10 fugas |
| Plantilla lean sin filas ajustadas | 13/15, 79.572 tokens de razonamiento, 0 fugas |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La metrica "Trust Me, Bro: 110%" es una etiqueta informal del autor sin metodologia descrita y no debe interpretarse como un benchmark comparable.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. El artefacto GGUF validado pesa 7,37 GiB; el autor reporta ejecucion exitosa con 20 concurrencias a 256.000 tokens de contexto y Q4 KV cache en 16 GB de VRAM, lo que sugiere que 16 GB es el minimo practico observado para ese escenario concreto.
- GPU recomendadas: no disponible. El autor menciona pruebas locales en GPU de consumo con 16 GB de VRAM; no se especifica modelo de GPU.
- Cabe en GPU de consumo: si, segun la observacion del autor con 16 GB de VRAM y Q4 KV cache.
- Opciones de despliegue: llama.cpp, LM Studio, Jan.ai y cualquier runtime compatible con GGUF. La etiqueta `endpoints_compatible` indica compatibilidad con endpoints de chat.
- Latencia y throughput: no disponible. La capa MTP con MTP Max 2 / MTP Min 0 esta pensada para decodificacion especulativa, pero no se publican cifras de tokens por segundo.
- Configuracion recomendada por el autor: Repeat Penalty 1.1, Top K 20, MTP Max 2, MTP Min 0, Q4 KV cache y carga del codificador visual y proyector multimodal.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Jack-v.3-Sub-Agent-MTP-GGUF | no disponible (base 27B segun nombre) | no disponible (pruebas a 256K) | 15/15 en protocolo agentico propio del autor | apache-2.0 | Hugging Face, GGUF |
| prism-ml/Ternary-Bonsai-2.5-27B-GGUF (base) | 27B segun nombre | no disponible | 14/15 en el mismo protocolo del autor | no disponible | Hugging Face, GGUF |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion suficiente para comparar con modelos alternativos de terceros; la unica comparacion documentada es contra el propio modelo base.

## Limitaciones y advertencias

- El recuento de parametros no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir del nombre del modelo.
- La cuantizacion agresiva (2,25 bits por peso en la proyeccion de salida) puede degradar el comportamiento en generacion libre aunque las metricas teacher-forced se mantengan; el propio autor documenta bucles de auto-duda y fallos de protocolo de herramientas en el base sin ajustar.
- El ajuste de `output.weight` modifica 14 filas de 248.320 con escalas FP16; es un cambio muy localizado y su generalizacion a otras cargas de trabajo, longitudes de contexto o runtimes no esta demostrada.
- La metrica "Trust Me, Bro: 110%" no tiene metodologia publicada y no es un benchmark valido.
- La evaluacion reportada usa 3 semillas y 15 ejecuciones por brazo en un protocolo propio del autor; no hay evaluacion independiente.
- La model card no documenta sesgos conocidos, riesgo de alucinacion ni limitaciones de idioma; los idiomas soportados figuran como no disponibles.
- La licencia apache-2.0 permite uso comercial, pero el modelo base tiene licencia no disponible en esta ficha, por lo que conviene verificar las condiciones del base antes de produccion.
- El modelo requiere cargar el codificador visual y el proyector multimodal para disponer de capacidad vision-language completa; sin ellos, la capacidad VL no esta operativa.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, sin validacion comunitaria.
- La model card incluye una capa de edicion binaria en sitio del GGUF; cualquier modificacion posterior del archivo debe preservar los offsets de tensores y la alineacion del cabezal MTP compartido.

## Enlaces

- Hugging Face: https://huggingface.co/JackAgentLead/Jack-v.3-Sub-Agent-MTP-GGUF
- Repositorio GitHub de Jack Kernel: https://github.com/mlangford75-lgtm/Jack-Kernel
- Modelo base: https://huggingface.co/prism-ml/Ternary-Bonsai-2.5-27B-GGUF
- Contacto del autor: mlangford75@protonmail.com
