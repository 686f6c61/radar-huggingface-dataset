# AkinaAoi/Qwen3-0.6B-LogiX-LoRA-Lab21

## Resumen

Qwen3-0.6B-LogiX-LoRA-Lab21 es un adaptador LoRA de ajuste supervisado (SFT) sobre el modelo base Qwen/Qwen3-0.6B, desarrollado por Vu Tri Dung (publicado en Hugging Face por el usuario AkinaAoi) en el marco del programa LAB 21, Track 3, Day 21. El adaptador esta especializado en un contrato de tool calling sintetico denominado LogiX-VN, orientado a un asistente de operaciones logisticas que debe invocar funciones como `get_shipment`, `find_vehicles`, `assign_vehicle`, `update_status`, `notify_customer` y `create_ticket` sobre un entorno SQLite simulado.

El modelo resuelve un problema acotado pero relevante para la investigacion aplicada: demostrar que un modelo de solo 0,6 mil millones de parametros puede ejecutar flujos multi-paso de llamadas a herramientas en modo zero-shot, sin ejemplos en el prompt, cuando se le aplica un ajuste fino con enmascaramiento de perdida a nivel de decision. El repositorio incluye tanto el adaptador PEFT en safetensors como tres exportaciones GGUF fusionadas (f16, Q8_0 y Q4_K_M) listas para servir con llama.cpp.

La relevancia actual reside en su caracter de referencia educativa y de ablacion: compara LoRA SFT frente a few-shot prompting sobre el mismo modelo base, y documenta con detalle la sensibilidad a la plantilla de chat, un fenomeno critico al desplegar modelos pequenos con modos de razonamiento desactivados. El contexto nativo del modelo base Qwen3-0.6B es de 32.768 tokens, aunque el entrenamiento se realizo con `max_length = 1536`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal decoder-only (Qwen3) con adaptador LoRA sobre todas las capas lineales |
| Parametros totales | 596.049.920 (modelo fusionado); 10.092.544 parametros entrenables en el adaptador (1,67 %) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens en el modelo base; 1.536 tokens de longitud maxima durante el entrenamiento |
| Tipos de cuantizacion | f16 (1.198,2 MB), Q8_0 (639,4 MB), Q4_K_M (396,7 MB); adaptador en bf16 safetensors |
| Idiomas soportados | vietnamita (vi), ingles (en) |
| Licencia | Apache-2.0 (heredada de Qwen/Qwen3-0.6B) |
| Formato de pesos | safetensors (adaptador PEFT), GGUF (exportaciones fusionadas) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3-0.6B, un transformer causal decoder-only de la familia Qwen3. La configuracion LoRA emplea rango `r = 16`, `lora_alpha = 32`, `lora_dropout = 0.05` y `target_modules = all-linear`, lo que supone 10.092.544 parametros entrenables sobre un total de 606.142.464 (1,67 %). El entrenamiento se ejecuto en bf16 sobre una unica GPU NVIDIA GeForce RTX 5050 Laptop con 8 GB de VRAM, con AdamW, tasa de aprendizaje `2e-4`, scheduler coseno, `warmup_steps = 10`, batch efectivo de 8 (batch 1 con acumulacion de 8), una epoca y 130 pasos, semilla 21. El tiempo de pared fue de 21,2 minutos y la perdida descendio de 0,6812 en el paso 5 a 0,0037 en el paso 130 (media 0,0636).

La innovacion tecnica principal es el enmascaramiento de perdida por desplazamiento de caracteres en `mode = decision`: solo la decision final del asistente (`<tool_call>…</tool_call><|im_end|>`) contribuye a la entropia cruzada, lo que representa 34.400 de 1.118.648 tokens (3,08 %). El prompt de sistema, los turnos de usuario, los turnos previos y todos los bloques `<tool_response>` se enmascaran con `-100` para evitar que el modelo alucine observaciones. Los datos proceden de un pool sintetico de 1.058 episodios, filtrados por el verificador SQLite final (782 PASS), deduplicados (727) y expandidos a una fila por decision del asistente (1.040 filas para el contrato `tool`), con particion estricta por `task_id` y verificacion de ausencia de fuga hacia el conjunto de desarrollo.

## Capacidades

- Generacion de texto conversacional y ejecucion de flujos multi-paso de tool calling en modo zero-shot.
- Invocacion de las funciones del contrato LogiX-VN: `get_shipment`, `find_vehicles`, `assign_vehicle`, `update_status`, `notify_customer` y `create_ticket`.
- Cumplimiento de cinco reglas operativas del entorno SQLite sintetico LogiX-VN.
- Soporte de function calling mediante etiquetas de llamada a herramienta y plantilla de chat embebida en los GGUF (4.168 caracteres).
- Capacidad multilingue limitada a vietnamita e ingles.
- Modo de razonamiento desactivado (`enable_thinking=False`) como configuracion de entrenamiento e inferencia; el prefijo de etiquetas think queda vacio.
- No dispone de vision, audio ni otras modalidades.

## Casos de uso

- Asistente de operaciones logisticas sinteticas: el modelo ejecuta cadenas de llamadas como consultar un envio, buscar vehiculos disponibles y asignar uno, manteniendo el estado entre pasos gracias al enmascaramiento de observaciones que evita inventar respuestas de herramientas.
- Referencia de evaluacion para ajuste fino de modelos pequenos: sirve como linea base reproducible para comparar LoRA SFT frente a few-shot prompting sobre Qwen3-0.6B en tareas de tool calling.
- Despliegue local en hardware modesto: con `n21-Q4_K_M.gguf` (396,7 MB) puede servirse en un portatil o en una GPU de gama de entrada mediante `llama-server --jinja`, lo que facilita prototipos sin infraestructura cloud.
- Ablacion de configuraciones LoRA: el repositorio documenta variantes `all-linear` frente a solo atencion (`q_proj,v_proj`) y contrato unico frente a multi-contrato (`tool + sql`), util para estudiar el impacto del alcance del adaptador.
- Estudio de sensibilidad a plantillas de chat: permite medir como la omision de `chat_template_kwargs={"enable_thinking": false}` degrada el rendimiento de `pass^3` de 0,93-1,00 a 0,20-0,30, un caso practico de discrepancia entre entrenamiento e inferencia.
- Docencia y formacion en ingenieria de modelos: el flujo completo (filtrado por verificador, deduplicacion, enmascaramiento a nivel de decision, exportacion GGUF) constituye un ejemplo didactico de pipeline SFT extremo a extremo.
- Pruebas de regresion text-to-SQL: el contrato `sql` no entrenado se emplea como comprobacion de que el ajuste en tool calling no degrada otras capacidades del modelo base.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son las metricas internas de evaluacion sobre el conjunto de desarrollo LogiX-VN (60 tareas por contrato, k = 3, temperatura = 0,7):

| Metrica | Valor |
|---|---|
| `pass^3` en contrato `tool` (con plantilla correcta y `enable_thinking=False`) | 0,93-1,00 |
| `pass^3` con plantilla incorrecta o sin desactivar thinking | 0,20-0,30 |
| Perdida de entrenamiento (paso 5 a 130) | 0,6812 a 0,0037 (media 0,0636) |
| Tareas de desarrollo contrato `tool` | 60 |
| Tareas de desarrollo contrato `sql` (regresion) | 60 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo fusionado en bf16 requiere aproximadamente 1,2 GB de pesos; con Q8_0 baja a unos 640 MB y con Q4_K_M a unos 397 MB, mas el espacio de cache KV segun contexto.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM libre para las variantes cuantizadas; el entrenamiento se realizo en una RTX 5050 Laptop de 8 GB.
- Cabe en GPU de consumo: si, en tarjetas de gama de entrada y en portatiles con 8 GB, e incluso en CPU mediante llama.cpp.
- Opciones de despliegue: `llama-server --jinja` con los GGUF (comando documentado: `-c 32768 -np 4 -ngl 99`), PEFT + Transformers con el adaptador safetensors, y exportacion a otros runners compatibles con GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tool calling | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-0.6B-LogiX-LoRA-Lab21 | 596 M (10,1 M entrenables) | 32.768 (entreno 1.536) | Si, contrato LogiX-VN | Apache-2.0 | Hugging Face, GGUF incluidos |
| Qwen/Qwen3-0.6B (base) | 596 M | 32.768 | Si, generico | Apache-2.0 | Hugging Face |
| Qwen3-1.7B | 1.700 M aprox. | 32.768 | Si, generico | Apache-2.0 | Hugging Face |

La comparativa se limita al modelo base y a la variante mayor de la misma familia; no se dispone de datos de rendimiento de terceros en la informacion proporcionada para establecer comparaciones cuantitativas con alternativas.

## Limitaciones y advertencias

- Entrenado exclusivamente con datos sinteticos del entorno LogiX-VN (entidades, envios y politicas ficticias); no es apto para produccion logistica real ni para despliegues de seguridad critica.
- Entrenado con una unica semilla (`seed = 21`) y evaluado sobre 60 tareas de desarrollo por contrato, lo que limita la robustez estadistica de las conclusiones.
- Sensibilidad critica a la plantilla de chat: servir el GGUF sin `chat_template_kwargs={"enable_thinking": false}` provoca una discrepancia de prefijo entre entrenamiento e inferencia y reduce `pass^3` de 0,93-1,00 a 0,20-0,30.
- La evaluacion de regresion se midio sobre text-to-SQL del propio entorno LogiX-VN, no sobre benchmarks generales fuera de dominio.
- Riesgo de alucinacion en observaciones de herramientas si se modifica el enmascaramiento o se altera la estructura de los bloques `<tool_response>`.
- Cobertura multilingue limitada a vietnamita e ingles; no se ha validado su comportamiento en castellano.
- Al desplegar la cuantizacion Q4_K_M se recomienda revalidar sobre una porcion retenida de tareas antes de su uso.
- Licencia Apache-2.0 heredada, sin restricciones adicionales conocidas para uso comercial, aunque el caracter sintetico de los datos desaconseja su aplicacion directa en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AkinaAoi/Qwen3-0.6B-LogiX-LoRA-Lab21
- Repositorio GitHub: https://github.com/VuTriDung1123/K5-L3A-Track3-Day21-VuTriDung-202603478-LoRASFT
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
