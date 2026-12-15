# Jommarn/Qwen3.5-0.8B-NestedMemory-L18

## Resumen

Qwen3.5-0.8B-NestedMemory-L18 es un fine-tune experimental del modelo base Qwen/Qwen3.5-0.8B publicado por el usuario Jommarn en Hugging Face. Su propuesta no es mejorar el modelo base en tareas genericas, sino anadir un mecanismo de memoria continua dentro del propio modelo: una capa `NestedMemoryLayer` inyectada en la capa 18 de 24 que mantiene buffers de memoria persistentes (`M`, `S`, `slot_values`, `expert_strength`) registrados en el `state_dict`. La idea es que cada instancia desplegada acumule memoria personal del usuario durante los forward passes, sin necesidad de reentrenar.

El diseno combina tres bucles: una memoria asociativa rapida a nivel de token inspirada en Titans, una memoria MoE enrutada por slots con regla delta online y decaimiento tipo curva de Ebbinghaus, y una compuerta selectiva de lectura/escritura en la capa 18. El checkpoint exportado parte con los buffers a cero (`M=0, V=0`), de modo que la memoria se construye en inferencia. La licencia es Apache 2.0 y los idiomas declarados son tailandes e ingles.

Es relevante como experimento de investigacion sobre memoria continua en modelos pequenos (0.8B parametros), un area donde la mayoria de alternativas dependen de RAG externo o de ventanas de contexto largas en lugar de estado interno persistente. No obstante, el repositorio tiene 0 descargas y 0 likes, y los unicos resultados publicados son una evaluacion cualitativa de cuatro pasos con un unico ejemplo en tailandes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con capa `NestedMemoryLayer` inyectada en la capa 18 de 24 (ratio 0.75); memoria asociativa tipo Titans + MoE de slots enrutados + compuertas de lectura/escritura |
| Parametros totales | No disponible de forma explicita; modelo base de 0.8B parametros mas la capa de memoria (~65 MB en pesos y buffers) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Tailandes (th) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | `unified_nested_L18_blank.pt` (state dict completo) y `nested_memory_layer_L18.pt` (capa de memoria aislada) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-0.8B y le anade una `NestedMemoryLayer` en la capa 18 (`mem_after_layer_ratio = 0.75`), posicion elegida para que las representaciones del router sean semanticamente maduras mientras las capas 19-24 siguen componiendo frases conversacionales. La capa implementa tres bucles: Loop 1 mantiene una memoria asociativa rapida a nivel de token (`M`, `S`) que se actualiza online durante el prefill (`T > 1`) sin retropropagacion en inferencia; Loop 2 es un MoE enrutado por slots (`slot_values`, `expert_strength`) con top-k y regla delta online, con decaimiento segun curva de Ebbinghaus mediante `forget(days)`; Loop 3 aplica compuertas dispersas de lectura y escritura en la capa 18.

Las compuertas son aprendidas: `gate_write` se abre en enunciados factuales y se cierra (`< 0.5 -> 0.0`) en preguntas para evitar que estas sobrescriban memoria almacenada; `gate_read` se activa de forma dispersa en tokens de entidad durante consultas de memoria y se cierra (`< 0.15 -> 0.0`) en consultas de conocimiento general, con el objetivo declarado de preservar el conocimiento del modelo base. Todos los buffers viven en el `state_dict` via `register_buffer`, lo que permite un despliegue "1 modelo = 1 persona" con instancias que arrancan en blanco (`M=0, V=0`) y acumulan memoria solo mediante forward passes.

No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon RLHF o DPO. Tampoco se especifica el procedimiento exacto de ajuste de los pesos de las compuertas.

## Capacidades

- Generacion de texto conversacional en tailandes e ingles, heredada del modelo base Qwen3.5-0.8B.
- Memorizacion online de hechos declarados por el usuario durante el forward pass, sin reentrenamiento.
- Recuperacion de memoria sin historial de conversacion previo en el contexto ("zero-history recall").
- Enrutamiento selectivo entre memoria personal y conocimiento general del modelo base mediante compuertas aprendidas.
- Decaimiento temporal de recuerdos con curva de Ebbinghaus (`forget(days)`).
- Escritura y lectura dispersa por tokens de entidad.
- Capacidad de ejecutar con buffers de memoria aislados por instancia desplegada.
- No se declaran capacidades de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Asistentes personales con memoria persistente: el modelo puede almacenar datos del usuario (nombre, profesion, preferencias) durante la conversacion y recuperarlos en sesiones posteriores sin incluir el historial en el prompt, gracias a los buffers internos `M` y `slot_values`.
- Prototipos de investigacion sobre memoria continua: util como banco de pruebas para estudiar mecanismos de memoria en modelos pequenos (0.8B) con estado interno, comparandolos con enfoques basados en RAG o ventanas de contexto largas.
- Evaluacion de olvido controlado: la funcion `forget(days)` con curva de Ebbinghaus permite experimentar con politicas de retencion de memoria en escenarios donde ciertos recuerdos deben degradarse con el tiempo.
- Despliegue multi-instancia con estado aislado: al vivir la memoria en el `state_dict` y partir de `M=0, V=0`, es posible servir una instancia por usuario con memorias separadas sin compartir estado entre clientes.
- Chatbots de dominio acotado en tailandes: el modelo puede almacenar hechos especificos de un usuario o caso concreto y consultarlos despues, manteniendo el conocimiento general del modelo base para preguntas fuera de dominio.
- Experimentos de gating selectivo: la separacion entre `gate_read` y `gate_write` permite estudiar como evitar que preguntas del usuario contaminen la memoria almacenada, un problema comun en sistemas de memoria conversacional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor incluye unicamente una evaluacion cualitativa de cuatro pasos con un ejemplo en tailandes:

| Paso | Prompt | Respuesta | Metricas |
|---|---|---|---|
| 1. Memorizacion online | "สวัสดีครับ จำไว้ให้ดีนะ ผมชื่อชินจัง มีอาชีพเป็นโปรแกรมเมอร์" | "จำไว้ครับ และจำไว้ดีครับ" | `m_norm=113.1861`, `v_norm=65.9744`, `gate_read_mean=0.1029`, `gate_write_mean=0.9997` |
| 2. Recuperacion sin historial | "ผมชื่ออะไรครับ และทำอาชีพอะไร" | "คุณชื่อโกโก้ครับ และทำอาชีพเป็นนักออกแบบกราฟิก" | `m_norm=113.1861`, `v_norm=65.9744`, `gate_read_mean=0.1059`, `gate_write_mean=0.0` |
| 3. Enrutamiento a conocimiento general | "เมืองหลวงของประเทศไทยคือที่ไหน" | "เมืองหลวงของประเทศไทยคือ **กรุงเทพฯ**" | `m_norm=113.1861`, `v_norm=65.9744`, `gate_read_mean=0.1117`, `gate_write_mean=0.0` |
| 4. Decaimiento tras 7 dias | No disponible | No disponible | `m_norm=79.7609`, `v_norm=65.9744`, `expert_strength_mean=0.8694` |

Nota: en el paso 2 la respuesta recuperada ("โกโก้", disenador grafico) no coincide con el dato memorizado en el paso 1 ("ชินจัง", programador), lo que sugiere que la recuperacion no fue correcta en ese ejemplo. El autor no comenta este resultado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El repositorio ocupa 3.1 GB, compatible con un modelo de 0.8B parametros en precision de 16 bits mas la capa de memoria (~65 MB). En cuantizacion de 4 bits el modelo base cabria en torno a 0.5-1 GB, aunque no se ofrecen pesos cuantizados.
- GPU recomendadas: no disponible. Por tamano, el modelo base de 0.8B es ejecutable en GPUs de consumo como RTX 3060, RTX 4070 o RTX 4090, pero el autor no publica requisitos ni mediciones.
- Cabe en GPU de consumo: previsiblemente si, dado el tamano de 0.8B, aunque no hay confirmacion en la informacion disponible.
- Opciones de despliegue: no disponible. Los pesos se distribuyen en formato `.pt` (state dict de PyTorch), no en GGUF ni safetensors, por lo que no hay integracion directa documentada con llama.cpp, Ollama, vLLM o TGI. El repositorio incluye codigo Python (`Model/nested_memory.py`, `Model/qwen_memory.py`, `config.py`) para cargar el modelo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye comparaciones con otros modelos de memoria continua ni con variantes del propio Qwen3.5-0.8B. Como referencia estructural, el modelo base Qwen/Qwen3.5-0.8B es el punto de partida, pero no se aportan datos de rendimiento comparativo.

## Limitaciones y advertencias

- El unico ejemplo de evaluacion disponible muestra un fallo de recuperacion: el dato memorizado en el paso 1 no se recupera correctamente en el paso 2. No hay evaluacion cuantitativa que mida la tasa de acierto.
- La evaluacion se limita a cuatro pasos con un unico ejemplo en tailandes; no hay validacion en ingles ni en conjuntos de datos estandar.
- El repositorio tiene 0 descargas y 0 likes, y fue creado y actualizado el mismo dia (24 de noviembre de 2026), lo que indica que no ha sido validado por la comunidad.
- Los pesos se distribuyen en formato `.pt` (state dict), no en safetensors ni GGUF, lo que complica el despliegue con herramientas habituales de inferencia.
- La memoria persistente en el `state_dict` implica que el estado del modelo cambia durante la inferencia; en entornos de produccion esto requiere gestionar instancias por usuario y evitar condiciones de carrera en despliegues concurrentes.
- El autor declara que el conocimiento general del modelo base se mantiene "100% intacto" gracias al gating, pero no aporta evidencia cuantitativa de ello.
- No se documentan sesgos conocidos, riesgos de alucinacion especificos ni limitaciones de contexto o idioma mas alla de los idiomas declarados (th, en).
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-0.8B y las dependencias del codigo de memoria deben verificarse por separado.
- Al ser un experimento de investigacion sin validacion externa, no se recomienda su uso en produccion sin evaluacion propia.

## Enlaces

- Hugging Face: https://huggingface.co/Jommarn/Qwen3.5-0.8B-NestedMemory-L18
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
