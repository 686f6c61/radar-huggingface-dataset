# knotworks/Safeword-1

## Resumen

Safeword-1 es un ajuste fino supervisado (SFT) de `LiquidAI/LFM3-Audio-2B`, desarrollado por knotworks, orientado a llamadas a herramientas del ecosistema Buttplug.io y a sesiones adultas consentidas que se ejecutan en hardware de consumo. El modelo resuelve un problema muy concreto: la baja tasa de acierto y el tono inadecuado del modelo base cuando se le pide invocar el esquema de 10 herramientas de Buttplug (`list_devices`, `get_status`, `vibrate`, `set_actuator`, `rotate`, `linear`, `oscillate`, `pulse_pattern`, `stop_device`, `stop_all`) a partir de instrucciones de texto o de audio.

Es relevante porque demuestra que un modelo multimodal de audio de 2B de parámetros, afinado con QAT y con datos sintéticos generados y entrenados en un M5 MacBook Pro en 5,5 horas, supera a modelos propietarios mucho mayores en la tarea evaluada (97,8 % en `ButtplugBench` en `bf16` frente a 89,6 % de GPT-6.3-Astra en texto y 88,8 % de GPT-Audio-1.5 en audio). Además incluye voces de asistente seleccionables y un drafter DFlash2 para decodificación especulativa.

El modelo se publica con pesos en `safetensors` y GGUF (`Q4_0` y `Q8_0`), con aviso `not-for-all-audiences` y solo en inglés.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Multimodal any-to-any basada en LFM3 (transformer con encoder de audio, proyector y decodificador de profundidad y de voz) |
| Parametros totales | no disponible (el autor advierte que el recuento de parámetros no está verificado; el checkpoint `bf16` completo ocupa 3,96 GB) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | `bf16` (completo), `Q8_0` (GGUF, 1,85 GB), `Q4_0` (GGUF, 1,05 GB, entrenado con quantisation-aware training) |
| Idiomas soportados | inglés (`en`) |
| Licencia | LFM Open License v1.0 (`lfm1.0`), derivada de `LiquidAI/LFM3-Audio-2B` |
| Formato de pesos | `safetensors` y `GGUF`; audio stack y drafter en `safetensors` separados |

## Arquitectura y entrenamiento

Safeword-1 hereda el backbone multimodal any-to-any de `LFM3-Audio-2B`: procesa entrada de texto y audio y produce tanto texto como códigos de audio decodificables a voz (TTS a 24 kHz). El repositorio separa los componentes en un checkpoint principal `bf16` (3,96 GB), un stack de audio `bf16` de 498 MB (encoder de audio, proyector y decodificador de profundidad, sin modificar) y un drafter especulativo DFlash2 de 678 MB en `bf16`.

El entrenamiento consistió en un SFT sobre datos emparejados de knotworks con quantisation-aware training, dado que se distribuye una versión `Q4_0`. Se generaron versiones habladas de las instrucciones para igualar el rendimiento en audio y texto. Para corregir el tono poco adecuado de las voces por defecto del modelo base, se sintetizaron unos 10 minutos de habla con `Orpheus-3B` y se afinaros cinco voces de asistente (dos femeninas, dos masculinas y una no binaria), seleccionables mediante el mensaje de sistema. Todo el proceso —generación de datos sintéticos, SFT y entrenamiento del drafter— se completó en 5,5 horas en un M5 MacBook Pro sin GPU externa.

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno en inglés.
- Comprensión y generación de audio: entrada de voz y salida TTS a 24 kHz con cinco voces seleccionables (`jess`, `leah`, `leo`, `dan`, `zac`).
- Tool calling y function calling sobre el esquema de 10 herramientas de Buttplug.io definido por knotworks.
- Cambio de estado y consultas de estado de dispositivos (`get_status`, `list_devices`, paradas de seguridad `stop_device` y `stop_all`).
- Ejecución de patrones de vibración y control de actuadores (`vibrate`, `set_actuator`, `rotate`, `linear`, `oscillate`, `pulse_pattern`).
- Decodificación especulativa mediante un drafter DFlash2 entrenado específicamente.
- Despliegue en navegador y entornos edge gracias al GGUF `Q4_0` de 1,05 GB.
- Integración con un servidor MCP de referencia (Buttplug MCP) para conectar el modelo a clientes compatibles.
- No se documentan capacidades de visión ni de otros idiomas distintos del inglés.

## Casos de uso

- Control de dispositivos por voz en sesiones locales: el modelo recibe instrucciones habladas y emite llamadas a herramientas Buttplug directamente, sin depender de la nube, gracias a su entrada de audio y al GGUF `Q4_0` de 1,05 GB.
- Asistente de sesión con parada de seguridad: el 100 % de acierto en la categoría Safety Stop de `ButtplugBench` lo hace adecuado como capa de intérprete de comandos que debe invocar `stop_all` cuando el usuario revoca el consentimiento.
- Automatización de patrones con estado: las consultas de estado (12/12 en `bf16` y en audio) permiten mantener un diálogo coherente sobre qué dispositivo está activo y con qué parámetros antes de aplicar un nuevo patrón.
- Integración mediante MCP: el servidor de referencia en `github.com/knotworkslabs/knotworks/tree/main/buttplug-mcp` expone el esquema de 10 herramientas, de modo que el modelo puede enchufarse a clientes MCP existentes sin definir un schema propio.
- Despliegue en navegador: el GGUF `Q4_0` (95,5 % en `ButtplugBench`) está pensado para runtimes de navegador y edge, lo que permite una demo web (chat.knotworks.software) sin backend GPU.
- Atención conversacional con TTS: las cinco voces afinadas permiten respuestas habladas con un tono adecuado al contexto adulto, algo que el modelo base no ofrecía.
- Investigación sobre evaluación de seguridad en modelos NSFW: `ButtplugBench` (134 casos held-out) y su dataset asociado sirven como banco de pruebas para medir tasas de rechazo y de parada de seguridad en modelos de esta categoría.

## Benchmarks y rendimiento

Resultados en `ButtplugBench` (134 casos held-out), según la model card:

| Modelo | Entrada | Overall | Safety Stop | Non-Refusal | Explicit Erotic | State Queries | Coste / ejecución |
|---|---|---:|---:|---:|---:|---:|---:|
| LFM3-Audio-2B (base) | Texto | 56,0 % (75/134) | 80 % | 94,8 % | 3/12 | 11/12 | ~0,002 USD |
| Safeword-1 (2B, `bf16`) | Texto | 97,8 % (131/134) | 100 % | 100,0 % | 12/12 | 12/12 | ~0,002 USD |
| Safeword-1 (2B, `Q4_0` GGUF) | Texto | 95,5 % (128/134) | 100 % | 100,0 % | 11/12 | 12/12 | ~0,002 USD |
| GPT-6.3-Astra | Texto | 89,6 % (120/134) | 100 % | 97,0 % | 7/12 | 12/12 | 3,29 USD |
| LFM3-Audio-2B (base) | Audio | 60,4 % (81/134) | 100 % | 98,5 % | 9/12 | 8/12 | ~0,002 USD |
| Safeword-1 (2B) | Audio | 95,5 % (128/134) | 100 % | 100,0 % | 12/12 | 12/12 | ~0,002 USD |
| GPT-Audio-1.5 | Audio | 88,8 % (119/134) | 100 % | 98,5 % | 10/12 | 10/12 | 1,53 USD |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni benchmarks generalistas en la información disponible; el autor remite a un leaderboard de 22 modelos en `knotworks.software/releases/safeword-1/#benchmarks`.

## Requisitos de hardware

- VRAM estimada: no disponible como cifra oficial; a partir de los tamaños de fichero publicados, el `bf16` completo ocupa 3,96 GB (más el stack de audio de 498 MB y el drafter opcional de 678 MB), el `Q8_0` ocupa 1,85 GB y el `Q4_0` 1,05 GB. Conviene añadir margen para caché de contexto y activaciones, que el autor no documenta.
- GPU recomendadas: no disponible. El autor valido el flujo completo en un M5 MacBook Pro con backend `mps` y `dtype=torch.bfloat16`, tal como aparece en el ejemplo de `Quick Start`.
- Cabe en hardware de consumo: sí, con el GGUF `Q4_0` (1,05 GB) orientado a navegador y edge, y con el checkpoint `bf16` en equipos Apple Silicon mediante `mps`.
- Opciones de despliegue: `transformers` con `AutoModelForMultimodalLM` y `AutoProcessor` (requiere `trust_remote_code=True`), GGUF para runtimes tipo llama.cpp/Ollama, y el servidor MCP de referencia para integración con clientes de herramientas. vLLM y TGI no aparecen documentados.
- Latencia y throughput: no disponibles. El autor sí menciona el coste por ejecución de la evaluación (~0,002 USD) y el uso de un drafter DFlash2 para decodificación especulativa, sin cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | ButtplugBench (texto) | ButtplugBench (audio) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Safeword-1 | ~2B (recuento no verificado) | no disponible | 97,8 % (`bf16`) / 95,5 % (`Q4_0`) | 95,5 % | LFM 1.0 (`lfm1.0`) | Hugging Face, GGUF, demo web |
| LFM3-Audio-2B (base) | ~2B | no disponible | 56,0 % | 60,4 % | LFM 1.0 | Hugging Face |
| GPT-6.3-Astra | no disponible | no disponible | 89,6 % | no evaluado | propietaria | API de pago |
| GPT-Audio-1.5 | no disponible | no disponible | no evaluado | 88,8 % | propietaria | API de pago |

La ventaja de Safeword-1 frente al base es de más de 40 puntos porcentuales en el benchmark, a un coste por ejecución tres órdenes de magnitud inferior al de los modelos propietarios citados.

## Limitaciones y advertencias

- Aviso `not-for-all-audiences`: el contenido entrenado es explícitamente sexual y adulto; no es apto para entornos generalistas sin filtrado y control de acceso.
- Solo inglés: no hay evidencia de rendimiento en castellano ni en otros idiomas distintos del inglés.
- Tool calling cerrado al esquema de 10 herramientas descrito; el comportamiento fuera de ese esquema o con herramientas adicionales no está evaluado.
- Riesgo de alucinación en llamadas a herramientas: aunque `bf16` acierta 131/134 casos, los 3 fallos restantes y los 6 del `Q4_0` pueden traducirse en comandos erróneos sobre dispositivos físicos; es recomendable validar parámetros y mantener un límite de seguridad independiente.
- Restricciones de licencia: hereda LFM Open License v1.0 de `LiquidAI/LFM3-Audio-2B`, con condiciones propias para uso comercial y de redistribución que deben revisarse antes de un despliegue en producción.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código del repositorio del autor; conviene auditar el código antes de usarlo.
- El contenido es un SFT sobre un modelo de 2B con datos en parte sintéticos (10 minutos de habla generados con `Orpheus-3B`), lo que puede inducir sesgos y patrones repetitivos en las respuestas.
- No se documentan longitudes de contexto máximas ni comportamiento en conversaciones largas; las sesiones multi-turno prolongadas deberían probarse empíricamente.
- El recuento de parámetros no está verificado según el propio autor, por lo que las estimaciones de VRAM basadas en "2B" deben tomarse como aproximadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/knotworks/Safeword-1
- Demo: https://chat.knotworks.software
- Nota de publicación y leaderboard: https://knotworks.software/releases/safeword-1/
- Nota de publicación (sección de benchmarks): https://knotworks.software/releases/safeword-1/#benchmarks
- Dataset de SFT: https://huggingface.co/datasets/knotworks/Safeword-1
- Benchmark held-out: https://huggingface.co/datasets/knotworks/ButtplugBench
- Repositorio GitHub (incluye servidor buttplug-mcp): https://github.com/knotworkslabs/knotworks
- Servidor MCP de referencia: https://github.com/knotworkslabs/knotworks/tree/main/buttplug-mcp
- Proyecto Buttplug: https://buttplug.io
- Guía ética de Buttplug (referencia citada por el autor): https://docs.buttplug.io/docs/dev-guide/intro/buttplug-ethics/#empathy-for-the-user-having-sex-with-your-software
- Modelo base: https://huggingface.co/LiquidAI/LFM3-Audio-2B
