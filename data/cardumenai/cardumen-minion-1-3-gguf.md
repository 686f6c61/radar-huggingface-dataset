# cardumenai/Cardumen-Minion-1.3-GGUF

## Resumen

Cardumen-Minion 1.3 es un modelo de lenguaje especializado en la ejecucion de ediciones de codigo, desarrollado por Cardumen AI. Se construye a partir de Qwen4-35B-A3B, un modelo de mezcla de expertos (MoE) del que se podan de forma no uniforme el 81 % de los expertos (se conservan 1.920 de 10.240, con un perfil en U de 85 → 28 → 85 expertos por capa) y se reentrena con LoRA sobre 5.013 tareas destiladas de edicion de codigo. El resultado es un modelo de aproximadamente 29.300 millones de parametros totales que cabe en una GPU de 8 GB.

El modelo no es un asistente conversacional: esta disenado como el "minion" (ejecutor) de un enjambre de agentes donde un modelo planificador divide el trabajo y el minion aplica cada cambio atomico como bloques `SEARCH/REPLACE` que se compilan y prueban antes de aceptarse. Sin su system prompt especifico degenera, y no esta pensado para uso general ni como agente autonomo.

Su relevancia radica en demostrar que la poda agresiva de expertos con un reentrenamiento de "curacion" (healing) permite conservar casi todo el rendimiento de un MoE grande en una tarea estrecha, con un coste de inferencia muy reducido (unos 6,45 GB de VRAM en una RTX 4060 Ti). La ficha se basa exclusivamente en la informacion publicada en el repositorio de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con poda de expertos no uniforme y LoRA fusionado (base Qwen4-35B-A3B) |
| Parametros totales | 29.328.569.472 (segun safetensors); 1.920 de 10.240 expertos conservados |
| Parametros activos | no disponible (el modelo base es MoE; el numero activo tras la poda no se publica) |
| Longitud de contexto | 32.768 tokens en la configuracion de servicio (4 slots × 8.192) |
| Tipos de cuantizacion | GGUF Q4_K_M (unico publicado en el repo) |
| Idiomas soportados | es, en |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (17,1 GB de repo); incluye tabla n-gram `per_layer_token_embd` de 11 GB |

## Arquitectura y entrenamiento

El modelo parte de Qwen4-35B-A3B, un transformer de mezcla de expertos. La intervencion principal es una poda de expertos no uniforme: los expertos se ordenan por peso de enrutamiento acumulado sobre 2.500 filas de entrenamiento y se aplica un presupuesto por capa, conservando 85 expertos en las capas iniciales y finales y solo 28 en las intermedias (perfil en U). En total se mantienen 1.920 de 10.240 expertos (el 18,75 %).

Tras la poda se realiza un proceso de curacion (healing): se entrena un adaptador LoRA que cubre atencion, expertos y enrutador durante una epoca sobre 5.013 tareas de edicion de codigo generadas por un modelo profesor y filtradas por compilacion, y despues se fusiona. El dataset no se publica. La arquitectura de inferencia requiere un parche especifico de llama.cpp (`llamacpp-expertos-por-capa.patch`) que permite leer el numero de expertos por capa, ya que el modelo no carga en llama.cpp estandar. La cabeza MTP (`blk.40`) se elimino, por lo que no hay decodificacion especulativa. Se realizo una comprobacion de memorizacion comparando solapamiento verbatim en ficheros de entrenamiento frente a ficheros no vistos (mediana 15 vs 16 caracteres; maximo 155 vs 117; n = 120 por conjunto).

## Capacidades

- Edicion de codigo mediante bloques `SEARCH/REPLACE` que se compilan y prueban antes de aceptarse.
- Aplicacion de cambios atomicos y localizados en ficheros, guiada por un planificador externo.
- Cumplimiento estricto del contrato de formato de salida (100 % en tareas de intencion).
- Ejecucion como worker de un enjambre multi-agente (planner + minion).
- Soporte de idiomas espanol e ingles.
- Inferencia local con contexto de 32.768 tokens repartido en 4 slots.
- No soporta tool calling de forma fiable sin system prompt; no pasa la certificacion de Cardumen para sesiones tipo Claude Code / Codex.
- Sin vision, audio ni modo de razonamiento explicito (se recomienda `enable_thinking: false`).

## Casos de uso

- Aplicacion automatica de parches de codigo en un pipeline de agente: un modelo planificador genera el plan y Cardumen-Minion 1.3 emite los bloques `SEARCH/REPLACE` que se compilan y prueban antes de integrarse, reduciendo errores en produccion.
- Correccion de bugs de una sola linea o de un solo fichero: con 91,8 % en el banco H4 de tareas de fichero unico, es adecuado para arreglos localizados dentro de un flujo de CI.
- Refactorizacion atomica supervisada: cada cambio se valida por compilacion antes de aceptarse, lo que encaja en procesos de integracion continua con test automatizados.
- Ejecucion local en estaciones de trabajo con GPU de 8 GB: permite desplegar un ejecutor de codigo en una RTX 4060 Ti sin depender de la nube, con unos 6,45 GB de VRAM.
- Servicio concurrente de bajo coste: con 172 tokens/s en cuatro peticiones concurrentes, puede atender varios slots de un enjambre en una sola GPU consumer.
- Migracion o adaptacion de codigo en repositorios internos: el modelo se entreno con tareas de repositorios propios filtradas por compilacion, por lo que es util para tareas de edicion repetitivas y bien delimitadas.
- Prototipado de sistemas multi-agente: sirve como executor de referencia para evaluar arquitecturas planner-minion con validacion por compilacion.

## Benchmarks y rendimiento

Resultados medidos con el arnes propio de Cardumen (mismo system prompt, contrato `SEARCH/REPLACE` y comprobacion de compilacion y test). Banco de intencion: 60 correcciones reales. Banco H4: 402 tareas de fichero unico.

| Modelo | intent 0-shot | H4 0-shot |
|---|---|---|
| Qwen4-35B-A3B completo (techo) | 20/60 | 95,8 % |
| Cardumen-Minion 1.3 | 19/60 | 91,8 % |
| Podado sin reentrenar | 13/60 | 84,3 % |
| Cardumen-Minion 1.2 (4B) | 12/60 | 90,0 % |

Rendimiento en RTX 4060 Ti (8 GB): aproximadamente 6,45 GB de VRAM con 4 slots × 8.192 de contexto, 66 tokens/s en una peticion y 172 tokens/s en cuatro peticiones concurrentes. El contrato de formato de salida se cumple en el 100 % de las tareas de intencion.

## Requisitos de hardware

- VRAM estimada: unos 6,45 GB en la configuracion de referencia (4 slots × 8.192 de contexto, Q4_K_M).
- GPU recomendadas: RTX 4060 Ti de 8 GB (medida por el autor); cabe en GPU consumer de 8 GB o superior.
- Solo unos 5 GB de pesos van a la GPU; la tabla n-gram `per_layer_token_embd` de 11 GB permanece en RAM mediante mmap.
- Despliegue: no carga en LM Studio, Ollama ni llama.cpp estandar. Requiere llama.cpp en el commit `7f6ead10de4fdc3ddd5028db4de6d1dd3d8694b2` mas el parche `llamacpp-expertos-por-capa.patch`, o bien el motor propio de Cardumen.
- Comando de referencia: `llama-server -m Cardumen-Minion-1.3-Q4_K_M.gguf -ngl 99 -fa on --jinja -np 4 -c 32768 -ot per_layer_token_embd=CPU --load-mode mmap --lazy-mode on`.
- Latencia y throughput: 66 tokens/s en una peticion y 172 tokens/s en cuatro concurrentes (RTX 4060 Ti).
- Enviar peticiones con `chat_template_kwargs: {"enable_thinking": false}`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | H4 0-shot | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cardumen-Minion 1.3 | 29,3 B totales (MoE podado) | 32.768 | 91,8 % | Apache-2.0 | GGUF en HF; requiere llama.cpp parcheado |
| Qwen4-35B-A3B completo | MoE sin podar (10.240 expertos) | no disponible | 95,8 % | Apache-2.0 | Modelo base en HF |
| Cardumen-Minion 1.2 | 4 B | no disponible | 90,0 % | no disponible | no disponible |
| Podado sin reentrenar | 29,3 B totales (MoE podado) | no disponible | 84,3 % | no disponible | no disponible |

## Limitaciones y advertencias

- Fuera de dominio sin el system prompt del minion (`system_prompt.txt`): degenera si no se usa.
- Los ejemplos few-shot no ayudan.
- El banco de intencion tiene n = 60, por lo que diferencias de 2-3 tareas son ruido estadistico.
- Sin cabeza MTP (`blk.40`): no hay decodificacion especulativa.
- No es un agente general: dado un tool y sin system prompt a veces responde en lugar de llamar a la herramienta, y no pasa la certificacion de Cardumen para sesiones tipo Claude Code / Codex.
- No carga en LM Studio, Ollama ni llama.cpp estandar; requiere parche y commit especificos.
- El dataset de entrenamiento no se publica, lo que limita la reproducibilidad.
- Riesgo de alucinacion en codigo fuera de las tareas de edicion para las que fue entrenado.
- Licencia Apache-2.0, igual que el modelo base, permite uso comercial con las condiciones de la licencia.
- Idiomas limitados a espanol e ingles.

## Enlaces

- Hugging Face: https://huggingface.co/cardumenai/Cardumen-Minion-1.3-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Sitio de Cardumen: https://cardumen.ai
