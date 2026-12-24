# KestriqAi/Kestriq-Unity-Lite-GGUF

## Resumen

Kestriq-Unity-Lite-GGUF es la distribucion en formato GGUF de Kestriq-Unity-Lite (4B), un asistente de ingenieria para Unity derivado por fine-tuning de `Qwen/Qwen3-4B` y publicado por KestriqAi bajo licencia Apache 2.0. El modelo esta orientado a la generacion de llamadas a herramientas (tool calling) dentro del editor de Unity, con soporte declarado para Unity 6 y Unity 2022.3, y se distribuye cuantizado en Q4_K_M con matriz de importancia (imatrix).

El objetivo es ofrecer inferencia 100% offline en portatiles y GPU de gama de entrada (6-8 GB de VRAM o 16 GB de RAM en CPU/iGPU) manteniendo el contrato de llamadas a herramientas en JSON. El autor declara respuestas rapidas por defecto mediante el modo sin razonamiento (`/no_think`) y una huella de 2,33 GB de descarga con 4.282 MB de VRAM usando cache KV `q8_0` a 16k de contexto.

Su relevancia actual es de nicho pero concreta: frente al modelo base sin ajustar, el autor reporta 84,4% (27/32) en Kestriq Benchmark v1, frente al 28,1% de `qwen3:4b`, con validacion de JSON de herramientas del 100% y latencia media de 1.923 ms en un host con NVIDIA A100. No obstante, la ficha debe leerse con cautela: el benchmark es propio del autor, el modelo tiene 0 descargas y 0 likes en el momento de la consulta, y no hay evaluaciones independientes disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen3-4B (no disponible el detalle de capas/cabezas en la informacion proporcionada) |
| Parametros totales | 4B (heredados de Qwen/Qwen3-4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8192 o 16384 recomendados por el autor; contexto nativo del modelo base no especificado en la informacion proporcionada |
| Tipos de cuantizacion | Q4_K_M con imatrix (unico artefacto publicado); cache KV `q8_0` recomendada |
| Idiomas soportados | Ingles y ruso (contratos de UI y herramientas al 100% en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`kestriq-unity-lite-q4_k_m.gguf`, 2.497.286.912 bytes / 2,33 GB) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3-4B` (Alibaba Cloud, Apache 2.0) y se somete a un fine-tuning especifico para tareas de ingenieria en Unity: generacion de llamadas a herramientas con esquemas JSON, operaciones por lotes sobre el editor y codigo C# validado con Roslyn. La informacion disponible no detalla el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO; tampoco se documenta el metodo de cuantizacion mas alla de Q4_K_M con imatrix.

La innovacion declarada es de caracter aplicado, no arquitectonico: el autor reporta compatibilidad con el XML inline de herramientas de Qwen3, un adaptador propio para Ollama que activa `think: false` y `num_ctx` adaptativo, y una validacion "Dual-Pass Roslyn" del codigo C# generado. Tambien advierte de un problema de orden alfabetico de claves GBNF en Ollama 0.40.x para esquemas de operaciones por lotes, que su adaptador evita.

## Capacidades

- Generacion de texto tecnico en ingles y ruso, orientada a documentacion y explicaciones de ingenieria en Unity.
- Tool calling / function calling con esquemas JSON; el autor declara 100% de validez en JSON de herramientas sobre su benchmark.
- Operaciones por lotes sobre el editor (multi-operacion en un mismo esquema), con la salvedad del adaptador de Ollama.
- Generacion y verificacion de codigo C# para Unity, con validacion Dual-Pass Roslyn reportada al 90%.
- Modo de respuesta rapida sin razonamiento (`/no_think`) por defecto, pensado para reducir latencia en llamadas a herramientas.
- Ejecucion local y offline mediante Ollama, llama.cpp y LM Studio.
- Compatibilidad declarada con Unity 6 (probado en vivo en Unity 6000.5.10f1) y Unity 2022.3.
- Capacidades multilingues limitadas al par ingles-ruso; sin vision, audio ni modalidades adicionales.

## Casos de uso

- Asistente dentro del editor de Unity: un plugin local envia al modelo el estado de la escena o del proyecto y recibe llamadas a herramientas para crear objetos, ajustar componentes o modificar assets, con la ventaja de ejecutarse sin conexion en el portatil del desarrollador.
- Automatizacion de tareas repetitivas de editor: generacion de scripts de editor que aplican cambios masivos (renombrado de assets, ajuste de import settings, creacion de prefabs) mediante esquemas JSON con varias operaciones por lotes.
- Generacion de codigo C# con verificacion: el modelo produce scripts de `MonoBehaviour` o herramientas de editor y la capa de validacion Roslyn descarta errores de compilacion antes de aplicarlos, lo que reduce la supervision manual.
- Soporte tecnico interno de un estudio: respuestas sobre API de Unity, convenciones del proyecto y migraciones entre Unity 2022.3 y Unity 6, desplegable en un equipo sin GPU dedicada con 16 GB de RAM.
- Documentacion de proyectos y changelogs: redaccion de notas de version y descripciones de clases a partir de fragmentos de codigo, con contexto de hasta 8k-16k tokens.
- Entornos con requisitos de privacidad o air-gapped: estudios que no pueden enviar codigo propietario a servicios en la nube gestionan el modelo en local via Ollama o llama.cpp con la cache KV en `q8_0`.
- Prototipado de agentes de editor con varios pasos: el modelo encadena varias llamadas a herramientas sobre el estado del proyecto, aunque con la cautela de que su modo por defecto desactiva el razonamiento explicito.

## Benchmarks y rendimiento

Datos publicados por el autor en Kestriq Benchmark v1 (32 tareas). Proceden de la model card y no de una evaluacion independiente.

| Modelo | Overall | Tool JSON | Dual-Pass Roslyn | Latencia media | VRAM (16k q8_0) |
|---|---|---|---|---|---|
| `kestriqai/unity-12g:q6_k` | 100,0% (32/32) | 100% | 100% | 5.668 ms | 7.600 MB |
| `kestriqai/unity-12g:latest` (Q5_K_M) | 96,9% (31/32) | 96,2% | 100% | 4.993 ms | 6.846 MB |
| `kestriqai/unity-lite:latest` (Q4_K_M) | 84,4% (27/32) | 100% | 90% | 1.923 ms | 4.282 MB |
| `qwen3:14b` (base sin ajustar) | 53,1% (17/32) | 84,6% | 100% | 36.944 ms | 10.352 MB |
| `qwen3:8b` (base sin ajustar) | 40,6% (13/32) | 85,7% | 37,5% | 23.265 ms | 6.354 MB |
| `qwen3:4b` (base sin ajustar) | 28,1% (9/32) | 100% | 20% | 25.967 ms | ~3,3 GB est. |

Otros datos del autor: 11/11 PASS en una prueba en vivo sobre Unity `6000.5.10f1` (`-UnityLive` E2E) en 146,5 s; 84,9 tok/s en el host de referencia (NVIDIA A100); 1.923 ms de latencia media.

No se han publicado resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 4.282 MB con cuantizacion Q4_K_M y cache KV `q8_0` a 16k de contexto (dato del autor); el autor indica que es ejecutable con 6-8 GB de VRAM dedicada.
- Solo CPU o iGPU: el autor contempla un escenario de 16 GB de RAM con `OLLAMA_KV_CACHE_TYPE=q8_0` y `OLLAMA_FLASH_ATTENTION=1`, util por debajo de 6 GB de VRAM dedicada.
- GPU recomendadas: el host de referencia de los benchmarks es una NVIDIA A100, pero por tamano el modelo esta pensado para GPU de gama de entrada y portatiles; el autor no publica cifras para RTX 4090 ni otras consumer concretas.
- Latencia y throughput: 1.923 ms de latencia media y 84,9 tok/s en NVIDIA A100; no hay cifras publicadas para GPU consumer ni para CPU.
- Opciones de despliegue: Ollama (`ollama pull kestriqai/unity-lite`, con el adaptador propio de Kestriq AI), llama.cpp y LM Studio cargando `kestriq-unity-lite-q4_k_m.gguf` con contexto 8192 o 16384 y exponiendo `http://127.0.0.1:1234/v1`.
- Integracion: la aplicacion cliente Kestriq AI apunta al endpoint local; el autor recomienda su adaptador para Ollama 0.40.x por el problema de ordenacion alfabetica de claves GBNF.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kestriq-Unity-Lite (Q4_K_M) | 4B | 8k-16k recomendado | 84,4% en Kestriq Benchmark v1; 100% JSON de herramientas | Apache 2.0 | Hugging Face (GGUF) y Ollama Hub |
| `qwen3:4b` (base sin ajustar) | 4B | Contexto nativo de Qwen3 | 28,1% en el mismo benchmark | Apache 2.0 | Ollama y Hugging Face |
| `qwen3:8b` (base sin ajustar) | 8B | Contexto nativo de Qwen3 | 40,6% en el mismo benchmark | Apache 2.0 | Ollama y Hugging Face |
| `qwen3:14b` (base sin ajustar) | 14B | Contexto nativo de Qwen3 | 53,1% en el mismo benchmark | Apache 2.0 | Ollama y Hugging Face |
| Kestriq-Unity-12g (Q5_K_M / Q6_K) | No disponible en la informacion proporcionada | 8k-16k recomendado | 96,9% y 100,0% en el mismo benchmark | No disponible en la informacion proporcionada | Ollama Hub (`kestriqai/unity-12g`) |

La comparativa con bases sin ajustar es la unica disponible y procede del propio autor, por lo que debe tomarse como orientativa. No hay datos frente a otros asistentes especificos de Unity no disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Riesgo de alucinacion en API de Unity y nombres de componentes, especialmente en versiones distintas de Unity 6 o 2022.3; el propio autor recomienda validacion posterior del C# generado.
- La validacion Dual-Pass Roslyn reporta un 90%, es decir, un 10% de codigo no validado en el benchmark del autor.
- El benchmark Kestriq Benchmark v1 es propio del fabricante, con 32 tareas y sin evaluacion independiente; los resultados frente a `qwen3:14b` no equivalen a una comparacion general de capacidad.
- Rendimiento multilingue limitado a ingles y ruso; no hay garantias en castellano ni en otros idiomas. Los contratos de herramientas se documentan al 100% en ingles.
- El modo sin razonamiento (`/no_think`) es el predeterminado: puede degradar tareas que requieran encadenamiento complejo frente a un modelo con thinking activado.
- Compatibilidad de herramientas supeditada al adaptador de Kestriq AI en Ollama 0.40.x; fuera de ese adaptador puede haber fallos en esquemas JSON por lotes con claves desordenadas.
- El repositorio registra 0 descargas y 0 likes en la fecha de consulta, y el proyecto se ha publicado el mismo dia de consulta (24 de diciembre de 2026): no existe evidencia de uso en produccion ni de mantenimiento a largo plazo.
- Dependencia del modelo base `Qwen/Qwen3-4B`: las limitaciones y los sesgos conocidos del base se heredan, aunque no se detallan en la informacion proporcionada.
- Licencia Apache 2.0 sin restricciones declaradas para uso comercial, pero la informacion disponible no aclara los terminos de la aplicacion cliente Kestriq AI ni del adaptador de Ollama.

## Enlaces

- Hugging Face: https://huggingface.co/KestriqAi/Kestriq-Unity-Lite-GGUF
- Ollama Hub: `kestriqai/unity-lite` (etiqueta indicada en la model card)
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Adaptador y cliente Kestriq AI: no disponible en la informacion proporcionada
- Paper tecnico, blog y demos: no disponible en la informacion proporcionada
