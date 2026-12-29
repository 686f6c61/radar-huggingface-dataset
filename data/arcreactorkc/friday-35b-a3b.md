# ArcReactorKC/Friday-35B-A3B

## Resumen

Friday-35B-A3B es un adaptador LoRA publicado por ArcReactorKC sobre el modelo base OpenUncensored/Qwen4-35B-A3B-Uncensored, que a su vez deriva de Qwen/Qwen4-35B-A3B (Apache-2.0). El adaptador convierte el modelo en "Friday", un asistente orientado a agentes Hermes para tareas de infraestructura, automatizacion industrial, software y home-lab, con el objetivo de que elija y ejecute la herramienta correcta en lugar de limitarse a describir lo que habria que hacer.

El entrenamiento se realizo con LoRA SFT (r=32, alpha=64, dropout 0) sobre 731 secuencias y 2,58 millones de tokens extraidos de 381 sesiones reales de Hermes, con 5.345 llamadas a herramientas y 22 herramientas distintas. Solo se entrenaron 38,3 millones de parametros, el 0,068 % de los 56.000 millones del modelo base. El adaptador pesa 0,2 GB y se distribuye en formato safetensors bajo licencia Apache-2.0.

Es relevante porque demuestra que un ajuste fino pequeno y muy especifico de dominio puede mejorar de forma medible la decision de "actuar frente a responder" en un modelo MoE grande: la concordancia de tipo de accion sube del 65,0 % al 80,0 % en bf16 y del 65,0 % al 83,3 % en GGUF Q4_K_M, con significacion estadistica en ambos casos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer MoE con atencion completa y atencion lineal; torre de vision congelada |
| Parametros totales | 56,0B en el modelo base; adaptador LoRA de 38,3M (0,068 %) |
| Parametros activos | No disponible de forma explicita; el sufijo A3B del base indica aproximadamente 3B activos (dato inferido del nombre, no confirmado en la ficha) |
| Longitud de contexto | Entrenamiento con seq-len 4096; longitud de contexto nativa del base no disponible |
| Tipos de cuantizacion | bf16 (adaptador y base); GGUF Q4_K_M y shards BF16 en el repo ArcReactorKC/Friday-35B-A3B-GGUF |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adapter_model.safetensors + adapter_config.json); GGUF en repo separado |

## Arquitectura y entrenamiento

El adaptador se aplica sobre un modelo base MoE de Qwen con dos tipos de atencion: atencion completa y atencion lineal. Los modulos objetivo del LoRA son q/k/v/o de la atencion completa, in_proj_qkv, in_proj_z y out_proj de la atencion lineal, y gate/up/down de los shared experts. Los expertos enrutados, el router y la torre de vision permanecen congelados. El metodo es LoRA SFT con r=32, alpha=64 y dropout 0.

El dataset procede de 381 sesiones reales de Hermes (731 secuencias, 2,58M tokens, 5.345 llamadas a herramientas, 22 herramientas), con particion de validacion separada por sesion para evitar fuga de datos. Solo se supervisan los turnos del asistente, renderizados con Qwen4ChatEncoder.render_tokens_and_labels, y las salidas de herramientas se recortan a 3000 caracteres. Se entrenaron 2 epocas, 183 pasos de optimizador, batch efectivo de 8 secuencias, secuencia de 4096 tokens, learning rate 1e-4 con warmup de 10 pasos y decaimiento lineal, optimizador AdamW. El entrenamiento se ejecuto en una H200 de 141 GB en bf16 con gradient checkpointing, durante 92 minutos a unos 935 tok/s. La perdida de entrenamiento paso de 1,03 de media (pasos 1-23) a 0,76 (pasos 161-183).

## Capacidades

- Generacion de texto y razonamiento en el contexto de un asistente de agente.
- Seleccion y ejecucion de herramientas (tool calling / function calling) con 22 herramientas del entorno Hermes.
- Razonamiento multi-paso en sesiones de agente con historial de conversacion y resultados de herramientas.
- Emision de llamadas a herramientas con marcado tipo function=NAME, parseable por el runtime.
- Modo sin razonamiento visible (no-thinking): el adaptador aprende a saltar el razonamiento previo y actuar directamente.
- Flujos de infraestructura y automatizacion: terminal, ejecucion de codigo, busqueda de ficheros y busqueda web.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente de operaciones de home-lab: el adaptador prioriza llamar a terminal, execute_code y search_files frente a responder en prosa, lo que encaja con tareas de Unraid, Docker y Home Assistant donde el usuario espera una accion ejecutada.
- Automatizacion industrial y monitorizacion: las sesiones de entrenamiento incluyen monitorizacion industrial, por lo que el modelo puede encadenar consultas a herramientas de telemetria y decidir cuando escalar a texto.
- Agente de mantenimiento de software: con execute_code y terminal como herramientas principales, sirve para diagnosticar y aplicar cambios en entornos de desarrollo sobre una ventana de 4096 tokens.
- Orquestacion de agentes Hermes en produccion: se integra como capa de decision en un runtime Hermes que exige aprobaciones y sandboxing antes de ejecutar cada llamada.
- Clasificacion de intencion accion-versus-respuesta: puede usarse como router previo en un pipeline de agentes para decidir si un turno requiere herramienta, con un 80,0 % de acierto en el conjunto de evaluacion.
- Despliegue en local con cuantizacion 4 bits: la variante Q4_K_M mantiene la mejora (83,3 % de concordancia de tipo de accion), lo que permite ejecutarlo en una GPU de consumo como la RTX 5090.
- Evaluacion de adaptadores LoRA en modelos MoE: el repo incluye scripts de entrenamiento y benchmark (train_lora.py, bench.py) reutilizables como plantilla para otros dominios.

## Benchmarks y rendimiento

Evaluacion sobre 36 ventanas de conversacion retenidas de sesiones no vistas en entrenamiento, en bf16 sobre H200, con el adaptador activado o desactivado y ambos modelos en modo sin razonamiento.

Perdida de tokens de asistente (teacher forcing, 47.691 tokens puntuados):

| Modelo | Loss | Perplexity |
|---|---|---|
| Base | 1,001 | 2,72 |
| Friday LoRA | 0,801 | 2,23 (-18 %) |

Concordancia de siguiente accion (120 turnos muestreados, greedy, 64 tokens nuevos):

| Metrica | Base | Friday LoRA | McNemar exacto pareado |
|---|---|---|---|
| Tipo de accion coincide (herramienta frente a texto), n=120 | 65,0 % | 80,0 % | p = 0,006 (29 frente a 11 discordantes) |
| Misma herramienta que la referencia, en turnos con herramienta, n=93 | 52,7 % | 62,4 % | p = 0,14 (19 frente a 10), no significativo |
| Responde en texto cuando la referencia lo hizo, n=27 | 51,9 % | 40,7 % | p = 0,45, no significativo |

GGUF Q4_K_M en Ollama sobre RTX 5090, mismos 120 turnos:

| Metrica | Upstream Q4_K_M | Friday Q4_K_M | McNemar exacto pareado |
|---|---|---|---|
| Tipo de accion coincide, n=120 | 65,0 % | 83,3 % | p = 0,0007 (31 frente a 9) |
| Misma herramienta que la referencia, n=93 | 51,6 % | 60,2 % | p = 0,15 (16 frente a 8), no significativo |
| Respuesta en texto cuando la referencia lo hizo, n=27 | 51,9 % | 51,9 % | p = 1,0 |

Cada modelo Q4_K_M coincidio con su propia version bf16 en 103 de 120 turnos, de modo que la mejora sobrevive a la fusion del adaptador y a la cuantizacion de 4 bits. Los errores residuales del adaptador son confusiones entre herramientas solapadas (search_files frente a terminal, execute_code frente a terminal) y una tendencia a llamar a una herramienta cuando la referencia respondia en texto.

## Requisitos de hardware

- El base en bf16 necesita aproximadamente 105 GB de VRAM segun la model card; el adaptador anade 0,2 GB.
- GPU de referencia usada en el desarrollo: H200 de 141 GB para entrenamiento e inferencia bf16. Para inferencia bf16 de 56B se requiere un nodo con al menos 105 GB, como H100/H200 de 80 GB en configuracion multi-GPU o una B200.
- La version GGUF Q4_K_M cabe en una RTX 5090 y fue la configuracion usada en el benchmark cuantizado con Ollama.
- Opciones de despliegue: PEFT + transformers (bf16), Ollama con el Modelfile del repo GGUF, llama.cpp con GGUF Q4_K_M. Opciones como vLLM o TGI no se mencionan en la informacion disponible.
- Throughput de entrenamiento: unos 935 tok/s en H200 con gradient checkpointing. Latencia de inferencia no disponible.
- Es necesario usar el tokenizer y el codigo de encoder del repo base (tokenization_qwen4.py, encoding_qwen4.py).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Friday-35B-A3B (este) | 56,0B base, 38,3M adaptador | 4096 en entrenamiento | 80,0 % concordancia de tipo de accion (bf16), 83,3 % (Q4_K_M) | Apache-2.0 | Hugging Face, 0 descargas, 0 likes |
| Qwen/Qwen4-35B-A3B | 35B (nombre) / 56,0B segun adaptador | No disponible | Linea base upstream | Apache-2.0 | Hugging Face |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | 56,0B base | No disponible | Base sin censura, sin datos propios | No disponible | Hugging Face |

No se dispone de datos de benchmarks frente a otros adaptadores de agentes o modelos de tamano comparable, aparte de la comparacion directa base frente a adaptador presentada mas arriba.

## Limitaciones y advertencias

- Entrenado sobre los flujos de trabajo de un unico usuario (Home Assistant, Unraid/Docker, monitorizacion industrial, herramientas Python): replicara sus habitos y preferencias de herramienta.
- El modelo base es una derivacion sin censura; el adaptador no anade ajuste de seguridad. Es imprescindible controlar la ejecucion de herramientas en el runtime del agente con aprobaciones y sandboxing.
- Las secuencias se truncaron a 4096 tokens, por lo que el comportamiento de agente con contexto largo no fue entrenado.
- Sesgo hacia el uso de herramientas: a veces invoca terminal o web_search donde la referencia respondia en texto.
- La metrica de concordancia con una unica trayectoria de referencia es un proxy; no mide exito end-to-end de tareas.
- La mejora en eleccion concreta de herramienta (62,4 % frente a 52,7 %) no alcanza significacion estadistica con n=93.
- Licencia Apache-2.0 en el adaptador; el modelo base declarado tambien es Apache-2.0, pero la model card no detalla condiciones adicionales de la derivacion sin censura.
- Repositorio sin descargas ni likes en el momento de la consulta: no hay validacion de la comunidad.

## Enlaces

- Repositorio Hugging Face del adaptador: https://huggingface.co/ArcReactorKC/Friday-35B-A3B
- Modelo base directo: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Modelo original de Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Builds GGUF: ArcReactorKC/Friday-35B-A3B-GGUF
- Hermes Agent: https://hermes-agent.nousresearch.com/
- Informe completo de benchmarks: bench/RESULTS.md (dentro del repositorio)
