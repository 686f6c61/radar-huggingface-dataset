# AkinaAoi/Qwen3-0.6B-LogiX-LoRA-Lab21

## Resumen

Qwen3-0.6B-LogiX-LoRA-Lab21 es un adaptador LoRA de ajuste fino supervisado (SFT) sobre el modelo base Qwen/Qwen3-0.6B, desarrollado por Vu Tri Dung (Track 3, LAB 21) y publicado en Hugging Face por el usuario AkinaAoi. El adaptador esta especializado en un contrato de tool calling sintetico denominado LogiX-VN, un asistente de operaciones logisticas que ejecuta flujos multi-paso sobre un entorno SQLite simulado con seis herramientas: `get_shipment`, `find_vehicles`, `assign_vehicle`, `update_status`, `notify_customer` y `create_ticket`.

El repositorio contiene tanto el adaptador PEFT en safetensors como tres exportaciones GGUF fusionadas (f16, Q8_0 y Q4_K_M) generadas con llama.cpp b12977, con la plantilla de chat embebida. El modelo base Qwen3-0.6B es un transformer causal denso de aproximadamente 596 millones de parametros, con licencia Apache-2.0 y capacidades multilingues (vietnamita e ingles en este ajuste).

Su relevancia es fundamentalmente educativa y metodologica: sirve como referencia reproducible de ablacion para comparar LoRA SFT frente a few-shot prompting en un modelo de 0.6B, y demuestra tecnicas de enmascaramiento de perdida a nivel de decision (solo el 3,08 % de los tokens contribuyen al gradiente) y de sensibilidad a la plantilla de chat en el despliegue cuantizado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso (Qwen3) con adaptador LoRA SFT |
| Parametros totales | 596.049.920 (modelo base); 10.092.544 entrenables en el adaptador (1,67 %) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (configuracion de servicio recomendada con llama-server `-c 32768`) |
| Tipos de cuantizacion | f16 (1.198,2 MB), Q8_0 (639,4 MB), Q4_K_M (396,7 MB); adaptador LoRA en safetensors (38,6 MB) |
| Idiomas soportados | vietnamita (vi), ingles (en) |
| Licencia | Apache-2.0 (heredada de Qwen/Qwen3-0.6B) |
| Formato de pesos | safetensors (adaptador PEFT), GGUF (exportaciones fusionadas) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3-0.6B, un transformer causal denso. La configuracion LoRA emplea rango `r = 16`, `lora_alpha = 32`, `lora_dropout = 0.05` y `target_modules = all-linear`, lo que resulta en 10.092.544 parametros entrenables sobre 606.142.464 totales (1,67 %). El entrenamiento se ejecuto en bf16 sobre una unica GPU NVIDIA GeForce RTX 5050 Laptop (8 GB de VRAM), con AdamW, learning rate 2e-4, scheduler coseno, `warmup_steps = 10`, batch efectivo de 8 (batch 1 x acumulacion 8), una epoca y 130 pasos, con `max_length = 1536` y semilla 21. El tiempo de pared fue de 21,2 minutos (1.272,3 s) y la perdida paso de 0,6812 en el paso 5 a 0,0037 en el paso 130 (media 0,0636).

La innovacion tecnica principal es el enmascaramiento de perdida por desplazamiento de caracteres en modo `decision`: solo la decision final del asistente (`<tool_call>...</tool_call><|im_end|>`) recibe entropia cruzada, lo que supone 34.400 de 1.118.648 tokens (3,08 %). El prompt de sistema, los turnos de usuario, los turnos previos y todos los bloques `<tool_response>` se enmascaran con -100 para evitar la alucinacion de observaciones. Los datos proceden de un pool sintetico de 1.058 episodios, filtrados por el verificador SQLite final (782 PASS), deduplicados (727) y expandidos a una fila por decision del asistente (1.040 filas para el contrato `tool`), con particion estricta por `task_id` y verificacion de ausencia de fuga hacia el conjunto de desarrollo.

## Capacidades

- Ejecucion de flujos multi-paso de tool calling bajo las cinco reglas operativas del entorno sintetico LogiX-VN, en modo zero-shot con `enable_thinking=False`.
- Invocacion de seis herramientas concretas: `get_shipment`, `find_vehicles`, `assign_vehicle`, `update_status`, `notify_customer` y `create_ticket`.
- Generacion de llamadas a herramienta en formato estructurado (`<tool_call>...</tool_call>`) compatible con el parseo de llama.cpp con `--jinja`.
- Razonamiento encadenado sobre respuestas de herramienta (`<tool_response>`) dentro de una misma conversacion multi-turno.
- Capacidad multilingue limitada a vietnamita e ingles en el dominio de entrenamiento.
- Soporte de modo thinking del modelo base Qwen3, aunque el adaptador fue entrenado con el prefijo think vacio y su uso degrada el rendimiento.
- No se documentan capacidades de vision, audio ni generacion de codigo general fuera del contrato de herramientas.

## Casos de uso

- Benchmark educativo de LoRA SFT frente a few-shot prompting: el adaptador sirve como referencia reproducible para comparar ambas estrategias sobre el mismo modelo base de 0.6B en tareas de tool calling, con metricas `pass^3` documentadas.
- Ablacion de modulos objetivo LoRA: permite reproducir la comparacion entre `all-linear` y solo atencion (`q_proj,v_proj`) para medir el impacto en la precision de invocacion de herramientas.
- Estudio de sensibilidad a la plantilla de chat: util para demostrar empiricamente como un desajuste de prefijo (pasar o no `enable_thinking=False`) hace caer `pass^3` de 0,93-1,00 a 0,20-0,30.
- Evaluacion de cuantizacion GGUF: los tres builds (f16, Q8_0, Q4_K_M) permiten medir la perdida de precision por cuantizacion en tareas de function calling, con Q8_0 recomendado para perdida cero a ~639 MB.
- Prototipado local de asistentes de operaciones: despliegue con `llama-server --jinja` en hardware modesto (cabe en 8 GB de VRAM e incluso en CPU) para validar contratos de herramientas antes de escalar a modelos mayores.
- Docencia de ajuste fino eficiente: el registro completo de hiperparametros, tiempos (21,2 min en una RTX 5050 Laptop) y tamanos de artefacto lo convierte en un caso de estudio practico de PEFT con presupuesto minimo.
- Regresion de contratos text-to-SQL: el conjunto de desarrollo `sql` (60 tareas, contrato no entrenado) sirve para comprobar que el ajuste en `tool` no degrada otras capacidades del modelo base.

## Benchmarks y rendimiento

Los resultados disponibles se limitan al conjunto de desarrollo LogiX-VN (60 tareas por contrato, `k = 3`, `temperature = 0.7`), medidos como `pass^3`.

| Metrica | Resultado |
|---|---|
| `pass^3` con plantilla correcta (`enable_thinking=False`) | 0,93 - 1,00 |
| `pass^3` con desajuste de plantilla (sin `enable_thinking=False`) | 0,20 - 0,30 |
| Perdida de entrenamiento (paso 5) | 0,6812 |
| Perdida de entrenamiento (paso 130) | 0,0037 |
| Perdida media de entrenamiento | 0,0636 |
| Tokens con perdida / tokens totales | 34.400 / 1.118.648 (3,08 %) |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia del adaptador PEFT en bf16: aproximadamente 1,2 GB para los pesos del modelo base mas 38,6 MB del adaptador; con overhead de activaciones y cache KV, cabe holgadamente en GPUs de 4 GB o superiores.
- GGUF Q4_K_M: 396,7 MB en disco, apto para CPU y GPUs integradas; Q8_0: 639,4 MB; f16: 1.198,2 MB.
- GPU recomendadas: cualquier GPU consumer moderna con 4-8 GB basta; el propio entrenamiento se realizo en una RTX 5050 Laptop de 8 GB. Para servicio con contexto completo de 32.768 tokens y `-np 4`, se recomienda al menos 8-12 GB de VRAM.
- Cabe en GPU consumer: si, incluidas RTX 3060, RTX 4060, RTX 4090 y equivalentes; tambien en modo CPU puro con llama.cpp.
- Opciones de despliegue: PEFT + Transformers, llama.cpp `llama-server --jinja` (build b12977), y por extension cualquier runtime compatible con GGUF (Ollama, llama-cpp-python). No se documenta soporte verificado de vLLM ni TGI.
- Latencia y throughput: no disponible en la informacion proporcionada; el unico dato temporal es el entrenamiento (21,2 minutos, 130 pasos).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-0.6B-LogiX-LoRA-Lab21 | 596 M (10 M entrenables) | 32.768 | LoRA SFT para tool calling sintetico | Apache-2.0 | Hugging Face (0 descargas, 0 likes) |
| Qwen/Qwen3-0.6B (base) | 596 M | 32.768 | Modelo generalista sin ajuste | Apache-2.0 | Hugging Face (ampliamente usado) |
| Qwen3-1.7B | 1.700 M aprox. | 32.768 | Modelo generalista de mayor tamano | Apache-2.0 | Hugging Face |
| Qwen2.5-0.5B | 494 M aprox. | 32.768 | Modelo generalista de generacion anterior | Apache-2.0 | Hugging Face |

No se dispone de datos de benchmarks comparativos entre estos modelos en la informacion proporcionada; la comparacion se limita a parametros, contexto y licencia.

## Limitaciones y advertencias

- Entrenado sobre trayectorias sinteticas de LogiX-VN con una unica semilla (`seed = 21`) y evaluado en 60 tareas de desarrollo por contrato; la generalizacion fuera de ese dominio no esta validada.
- La regresion se midio sobre text-to-SQL del propio entorno LogiX-VN, no sobre benchmarks generales fuera de dominio.
- Sensibilidad critica a la plantilla: servir el GGUF sin `chat_template_kwargs={"enable_thinking": false}` provoca un desajuste de prefijo entre entrenamiento e inferencia y hunde `pass^3` de 0,93-1,00 a 0,20-0,30.
- Riesgo de alucinacion de observaciones mitigado solo parcialmente mediante el enmascaramiento de los bloques `<tool_response>`; no se documentan tasas de alucinacion fuera de dominio.
- Uso fuera de alcance explicito: despliegues de logistica real o de seguridad critica, ya que todas las entidades, envios y politicas de LogiX-VN son sinteticos.
- Razonamiento abierto general o tareas fuera del esquema de herramientas LogiX-VN requieren evaluacion adicional.
- Con cuantizacion Q4_K_M se recomienda revalidar sobre una porcion de tareas reservadas antes de su uso.
- Licencia Apache-2.0 permite uso comercial, pero el autor desaconseja explicitamente el despliegue en produccion de logistica.
- Modelo con 0 descargas y 0 likes en el momento de la ficha; sin validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AkinaAoi/Qwen3-0.6B-LogiX-LoRA-Lab21
- Repositorio del autor: https://github.com/VuTriDung1123/K5-L3A-Track3-Day21-VuTriDung-202603478-LoRASFT
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
