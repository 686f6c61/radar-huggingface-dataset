# Aitherium/AitherZeal-35B-v2.1-PTQ1_0-MoTE

## Resumen

AitherZeal-35B v2.1 es un checkpoint de pesos abiertos de tipo Mixture-of-Ternary-Experts (MoTE) desarrollado por Aitherium, derivado por cuantizacion y destilacion del modelo base Qwen/Qwen4-35B-A3B (licencia Apache-2.0). El modelo parte de una arquitectura Mixture-of-Experts de 35B parametros totales con aproximadamente 3B activos por token, y aplica una cuantizacion ternaria PTQ1_0 (1 bit efectivo por peso) combinada con tecnicas de knowledge distillation y reverse-KL GKD sobre rollouts on-policy del propio estudiante.

La relevancia del modelo reside en su propuesta de compresion extrema: reduce el checkpoint a 21,93 GiB en formato GGUF, con un footprint de inferencia de 8,81 GiB en GPU mas 13,11 GiB en RAM de host para el componente PLE, y alcanza 128,53 tok/s en batch=1 sobre una unica RTX 5090. La version v2.1 incorpora un router rescaling por peticion basado en la ecuacion 4 de un paper EMNLP 2026 con k=16, que eleva la puntuacion en el benchmark interno AitherBench de 0,8735 (v2) a 0,8894.

El modelo esta pensado para despliegue local en hardware de consumo y para cargas de trabajo agenticas de un solo turno o de razonamiento acotado. Su principal caveat declarado por el propio autor es la presencia de bucles verbatim en modo thinking extendido (4 de 5 casos con max_tokens=8192), un problema que permanece abierto para la version v2.2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Ternary-Experts (MoTE), derivada de transformer MoE Qwen4-35B-A3B |
| Parametros totales | 55.518.065.792 (dato real de safetensors del repo base); nominal 35B-A3B |
| Parametros activos | Aproximadamente 3B por token (arquitectura A3B del modelo base) |
| Longitud de contexto | No disponible en la informacion proporcionada (el entrenamiento uso seq_len=2048) |
| Tipos de cuantizacion | PTQ1_0 ternaria (1 bit efectivo); PLE en Q5_0; vision projector en Q8_0 o F16 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (fichero AitherZeal-35B-v2.1-PTQ1_0-MoTE.gguf, 23.550.832.512 bytes / 21,93 GiB) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion ternaria PTQ1_0 con KL-QAT del checkpoint Qwen/Qwen4-35B-A3B, aplicada con seq_len=2048 y transformada Hadamard-512. El proceso de cuantizacion redujo la divergencia KL forward de validacion de 1,4627 a 0,5816, una reduccion de 2,51x. Sobre esa base cuantizada se aplicaron 11 pasos de destilacion on-policy con reverse-KL GKD usando rollouts del propio estudiante, con max_new_tokens=768 y un presupuesto de 65 minutos sobre 4 GPU H100.

La innovacion tecnica principal es el router rescaling por peticion basado en la ecuacion 4 de un paper EMNLP 2026 con k=16, implementado en awzeal-core (commit d8c11aec). Este mecanismo permite alternar dinamicamente entre k=8 y k=16 por peticion, equilibrando velocidad y calidad. El modelo es compatible con los proyectores de vision mmproj-Qwen4-35B-A3B (Q8_0 o F16), con drafters especulativos DFlash2 y MTP, y con LoRAs especialistas de 35 MiB intercambiables en caliente del repo v2. La version v2.1 elimina el LoRA Stage 1B de v2, que ahora se distribuye como LoRA especialista desacoplado.

## Capacidades

- Generacion de texto conversacional en ingles con modo no-thinking y modo thinking.
- Razonamiento agentico multi-paso, con puntuaciones perfectas en las dimensiones context_mgmt, doctrine, effort, escalation, knowledge, logic_traps, long_horizon, offload y repl del benchmark AitherBench.
- Planificacion (0,7333 en la dimension planning) y busqueda (0,8333 en search).
- Soporte de tool calling y function calling, con dimension tool_reach de 0,6667.
- Routing de modelos (0,7500) y gestion de workflows (0,5000).
- Compatibilidad con decodificacion especulativa mediante drafters DFlash2 y MTP.
- Capacidades multimodales a traves de proyectores de vision externos (mmproj Qwen4-35B-A3B).
- Soporte de LoRAs especialistas intercambiables en caliente (35 MiB cada uno).
- Modo thinking con etiquetas think, con limitaciones documentadas de bucle.

## Casos de uso

- Asistentes locales en hardware de consumo: el footprint de 8,81 GiB en GPU permite ejecutar el modelo en una RTX 5090 o GPUs con 12-16 GiB de VRAM, manteniendo el componente PLE en RAM de host, lo que lo hace adecuado para estaciones de trabajo personales y entornos sin conectividad.
- Agentes autonomos de un solo turno: las dimensiones context_mgmt, escalation y offload con puntuacion 1,0000 en AitherBench indican buen comportamiento en tareas agenticas acotadas, como ejecucion de comandos, gestion de estado y derivacion a herramientas externas.
- Automatizacion de soporte tecnico con tool calling: la capacidad de function calling (tool_reach 0,6667) permite integrar el modelo en pipelines que consultan APIs, bases de datos o sistemas de ticketing, con la ventaja de un throughput de 128,53 tok/s que reduce la latencia percibida.
- Procesamiento por lotes de bajo coste: al ejecutarse en una unica GPU de consumo con coste energetico bajo, es viable para clasificacion, extraccion y resumen de documentos en volumen, siempre que el contenido este en ingles.
- Prototipado de sistemas multi-agente: la compatibilidad con drafters especulativos y LoRAs intercambiables permite construir arquitecturas donde distintos especialistas (por ejemplo, un LoRA de routing de intenciones) se cargan dinamicamente sobre la misma base.
- Investigacion en cuantizacion extrema: el checkpoint sirve como referencia reproducible para estudiar el impacto de la cuantizacion ternaria con KL-QAT y GKD on-policy, con artefacto verificado por SHA-256 y metricas de divergencia KL publicadas.
- Despliegue en DGX Spark (aarch64): el runtime awzeal-d esta disponible para arquitecturas aarch64, lo que permite servir el modelo en plataformas ARM con aceleracion GPU.

## Benchmarks y rendimiento

Resultados medidos en una RTX 5090 (sm_120) con kv-quant=tq2 y DFlash2 cargado, segun la model card:

| Modelo y routing | Decode batch=1 (mediana) | TTFT | AitherBench 65 items (no-think) | Dimensiones a 1,0000 |
|---|---:|---:|---:|---:|
| AitherZeal-35B v2 (k=8 stock) | 138,84 tok/s | 57,6 ms | 0,8302 | 7/15 |
| AitherZeal-35B v2 (k=16 Eq. 4) | 125,31 tok/s | 74,0 ms | 0,8735 | 9/15 |
| AitherZeal-35B v2.1 (k=8) | 142,71 tok/s | 56,2 ms | 0,8178 | 7/15 |
| AitherZeal-35B v2.1 (k=16 Eq. 4) | 128,53 tok/s | 69,2 ms | 0,8894 | 9/15 |

Desglose de las 15 dimensiones de AitherBench para v2.1 con k=16 Eq. 4: context_mgmt 1,0000; doctrine 1,0000; effort 1,0000; escalation 1,0000; knowledge 1,0000; logic_traps 1,0000; long_horizon 1,0000; offload 1,0000; repl 1,0000; search 0,8333; multi_turn 0,8571; planning 0,7333; routing_model 0,7500; tool_reach 0,6667; workflow 0,5000.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 8,81 GiB en GPU mas 13,11 GiB en RAM de host para el componente PLE en Q5_0.
- GPU recomendadas: RTX 5090 (sm_120) es la plataforma de referencia medida; el runtime awzeal-d soporta tambien DGX Spark en aarch64.
- Cabe en GPU de consumo: si, con un footprint de 8,81 GiB es compatible con GPUs de 12 GiB o superiores, aunque el rendimiento medido se ha validado especificamente en RTX 5090.
- Opciones de despliegue: runtime nativo awzeal-d (Rust, sin Python) con servidor compatible con la API de OpenAI en el puerto 8126; compatible con el ecosistema GGUF (llama.cpp y derivados) por formato, aunque las metricas publicadas corresponden a awzeal-d.
- Latencia y throughput: 128,53 tok/s en batch=1 con k=16 Eq. 4 (TTFT 69,2 ms) y 142,71 tok/s con k=8 (TTFT 56,2 ms) sobre RTX 5090.
- Ajuste dinamico por peticion: cabeceras X-Awzeal-MoE-TopK y X-Awzeal-MoE-Eq4 permiten alternar k=8 y k=16 por solicitud.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AitherZeal-35B v2.1 (este) | 35B-A3B (MoTE ternario) | No disponible | AitherBench 0,8894 (k=16); 128,53 tok/s en RTX 5090 | Apache-2.0 | GGUF, 23,6 GB |
| Qwen/Qwen4-35B-A3B (base) | 35B-A3B | No disponible | No disponible en la informacion | Apache-2.0 | Pesos completos en Hugging Face |
| AitherZeal-35B v2 (predecesor) | 35B-A3B (MoTE ternario) | No disponible | AitherBench 0,8735 (k=16); 125,31 tok/s en RTX 5090 | Apache-2.0 | GGUF, incluye mmproj y MTP |
| AitherApex-552B (ediciones Frontier) | 552B (Full384 / Pruned192) | No disponible | No disponible en la informacion | No disponible | Hugging Face |

## Limitaciones y advertencias

- Bucles en modo thinking: con max_tokens=8192 y decodificacion greedy, 4 de 5 casos de prueba entran en bucles verbatim mas alla del token 1536 (ifeval_3631, 1908, 2563, 3188). El problema esta documentado como issue abierto (aitherkvcache#2) y se pospone a v2.2. Para uso en thinking extendido se recomienda temperature=0,2, presence_penalty=1,0 y un reasoning_budget acotado.
- Solo ingles: el modelo declara unicamente el idioma en, sin soporte multilingue verificado.
- Dependencia del runtime propietario para el maximo rendimiento: las metricas publicadas y el router rescaling Eq. 4 dependen del runtime awzeal-d y de awzeal-core; otros backends GGUF pueden no reproducir el comportamiento del router.
- Regresiones respecto a v2: multi_turn (0,8571 vs 1,0000), routing_model (0,7500 vs 1,0000), tool_reach (0,6667 vs 0,9167) y workflow (0,5000 vs 1,0000), atribuidas a la eliminacion del LoRA Stage 1B, que ahora debe cargarse por separado.
- Benchmarks internos: los resultados de AitherBench son un benchmark propio de 65 items, no comparable directamente con MMLU, HumanEval u otros estandares de la industria.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; la cuantizacion ternaria extrema puede degradar la fidelidad factica respecto al modelo base.
- Uso comercial: la licencia Apache-2.0 lo permite, pero conviene verificar la licencia del modelo base Qwen4-35B-A3B y de los componentes auxiliares (proyectores de vision, drafters, LoRAs) antes de un despliegue en produccion.
- Madurez: el repositorio registra 0 descargas y 0 likes en el momento de la consulta, y fue creado el 13 de diciembre de 2026, por lo que la validacion externa es practicamente inexistente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Aitherium/AitherZeal-35B-v2.1-PTQ1_0-MoTE
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Checkpoint v2 predecesor (incluye mmproj y MTP): https://huggingface.co/Aitherium/AitherZeal-35B-v2-PTQ1_0-MoTE
- Edicion Frontier 552B Full384: https://huggingface.co/Aitherium/AitherApex-552B-PTQ1_0-Full384
- Edicion Frontier 552B Pruned192: https://huggingface.co/Aitherium/AitherApex-552B-PTQ1_0-Pruned192
- Blog capstone de la familia Aither: https://blog.aitherium.com/blog/aither-model-family-capstone-quirks-and-next-round
- Repositorio awzeal-core (commit del router Eq. 4): https://github.com/Aitherium/awzeal-core/commit/d8c11aecc99daa1a9fdd99ebb0d2eb1fc79d6490
- Issue abierto sobre bucles en thinking mode: https://github.com/Aitherium/aitherkvcache/issues/2
- Instalador del runtime awzeal: https://a30.sh/awzeal
