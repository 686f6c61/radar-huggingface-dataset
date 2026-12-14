# Asteromorph/rngd-kernel-agent-qwen3.8-27b

## Resumen

RNGD Kernel Agent Qwen3.8-27B es un modelo de lenguaje especializado en la escritura, verificacion y optimizacion de kernels para RNGD, la NPU de inferencia de FuriosaAI basada en la arquitectura Tensor Contraction Processor (TCP). Lo desarrolla Asteromorph Inc. con apoyo de FuriosaAI, y parte del modelo base Qwen/Qwen3.8-27B, sobre el que se aplica un ajuste fino supervisado (SFT) y aprendizaje por refuerzo (RL) empleando `furiosa-opt`, el compilador y biblioteca estandar de FuriosaAI para sus NPUs. El modelo resuelve un problema de nicho pero costoso: la sintonizacion manual de kernels para aceleradores especificos, tarea que tradicionalmente solo podian asumir grandes empresas.

El modelo tiene 27.781.427.952 parametros (aproximadamente 27,8 mil millones) en formato safetensors, con un tamano de repositorio de 55,6 GB, lo que sugiere pesos en precision de 16 bits. Se distribuye bajo licencia Apache 2.0 y esta disenado para desplegarse como subagente de optimizacion autoalojado junto a un agente comercial de codigo, de modo que el agente principal planifica y este modelo implementa, depura y optimiza los kernels sobre la tarjeta RNGD del usuario.

Su relevancia actual radica en que demuestra que un modelo de 27B ejecutable en una sola GPU puede igualar en puntuacion global a Claude Sonnet 5.5 en tareas de kernel para RNGD y superarlo en tareas de optimizacion, ademas de generalizar a modelos no vistos durante el entrenamiento, como MiniCPM-V 4.7 y Gemma 4, que fueron portados para ejecutarse de extremo a extremo en RNGD.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.8-27B; detalles de atencion no disponibles) |
| Parametros totales | 27.781.427.952 (aprox. 27,8 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 131.072 tokens (configuracion recomendada de servicio con `--max-model-len 131072`) |
| Tipos de cuantizacion | no disponible (el repositorio contiene safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | ingles (en) y coreano (ko) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.8-27B, un transformer de aproximadamente 27,8 mil millones de parametros. Sobre esa base se aplica un proceso de ajuste fino supervisado (SFT) seguido de aprendizaje por refuerzo (RL) centrado en las versiones 0.8.1 y 0.9.0 de `furiosa-opt`. La innovacion principal del entrenamiento esta en la senal de recompensa: no se basa en preferencias humanas genericas, sino en la correccion del kernel y en los ciclos de reloj medidos sobre hardware RNGD real. Esto alinea el modelo con el objetivo practico de producir kernels correctos y rapidos para la NPU, en lugar de texto plausible.

El modelo esta etiquetado con el pipeline `image-text-to-text`, lo que indica capacidad de entrada multimodal imagen-texto heredada del modelo base, aunque la model card no detalla la arquitectura de vision ni la composicion exacta del dataset de entrenamiento (numero de tokens, mezcla de datos). El autor senala que para la version 0.10.0 de `furiosa-opt` conviene incluir ejemplos resueltos en el prompt, lo que sugiere que el modelo depende del contexto para adaptarse a versiones de API no vistas durante el entrenamiento.

## Capacidades

- Generacion de codigo en Rust especifico para `furiosa-opt`, gestionando manualmente memoria y planificacion del chip.
- Escritura de kernels correctos para operaciones dadas (tareas de implementacion).
- Optimizacion de kernels existentes para reducir ciclos de reloj en RNGD.
- Verificacion y depuracion de kernels, incluyendo compilacion y puntuacion sobre hardware real.
- Razonamiento agente multi-paso: el modelo esta pensado para bucles largos de implementacion, depuracion y optimizacion.
- Integracion como herramienta o subagente mediante MCP junto a agentes comerciales como Claude Sonnet 5.5.
- Capacidad multimodal imagen-texto heredada del modelo base (pipeline `image-text-to-text`).
- Soporte de etiquetas think para trazas de razonamiento, que deben mantenerse en contexto durante el servicio.
- Capacidades multilingues limitadas a ingles y coreano.
- No se documenta soporte explicito de function calling generico ni de otras capacidades fuera del dominio de kernels.

## Casos de uso

- Portado de modelos de vision a RNGD: el modelo puede implementar los kernels necesarios para ejecutar de extremo a extremo modelos como MiniCPM-V 4.7 o Gemma 4 sobre la NPU, como demuestra el autor con resultados equivalentes a los originales.
- Subagente de optimizacion en un pipeline agente: se despliega localmente junto a un agente comercial que planifica; este modelo implementa y depura los kernels, reduciendo el consumo de tokens del agente principal (41% menos en la evaluacion del autor).
- Optimizacion de rendimiento en produccion: dado un kernel existente, el modelo propone variantes y las puntua por ciclos de reloj en RNGD, lo que permite iterar sobre cuellos de botella sin depender de un modelo comercial en cada paso.
- Implementacion de operaciones de KernelBench: para operaciones grandes y complejas, el modelo genera kernels correctos siempre que se incluyan ejemplos resueltos de `furiosa-opt` en el prompt.
- Formacion y prototipado de ingenieros de compiladores: al ejecutarse en una sola GPU, permite bucles de experimentacion largos y de bajo coste para equipos que aprenden a programar la NPU.
- Automatizacion de tareas de CI para kernels: el modelo puede integrarse como paso de generacion y verificacion de kernels antes de medir su rendimiento en hardware RNGD.
- Migracion entre versiones de `furiosa-opt`: con ejemplos de la version objetivo en el prompt, el modelo adapta kernels existentes a APIs nuevas como la 0.10.0.

## Benchmarks y rendimiento

Evaluacion sobre 44 tareas en el mismo arnes de agente, con cada kernel compilado y puntuado en RNGD. Las tareas se dividen en implementacion (22), dificiles (10, operaciones grandes de KernelBench) y optimizacion (12). La puntuacion global incluye las tareas dificiles.

| Modelo | Global | Implementacion | Optimizacion | Coste API |
|---|---:|---:|---:|---:|
| Gemini 4 Neon | 1,878 | 1,978 | 2,593 | 42,89 $ |
| GPT-6.2 Sol | 1,808 | 1,849 | 2,406 | 10,69 $ |
| Kimi K3.1 Pro | 1,498 | 1,777 | 1,901 | 25,24 $ |
| Gemini 4 Hydrogen | 1,474 | 1,689 | 2,057 | 20,98 $ |
| GPT-6.1 Terra | 1,444 | 1,563 | 1,844 | 4,76 $ |
| Este modelo (27B) | 1,147 | 1,452 | 1,396 | autoalojado |
| Claude Sonnet 5.5 | 1,132 | 1,619 | 0,766 | 12,79 $ |
| Claude Haiku 5.5 | 0,957 | 1,538 | 0,687 | 2,41 $ |
| GPT-6 Luna | 0,845 | 1,316 | 0,686 | 1,25 $ |
| Qwen3.8-27B (base) | 0,832 | 1,227 | 0,801 | autoalojado |

Resultados adicionales reportados por el autor:

- Iguala a Claude Sonnet 5.5 en la puntuacion global.
- Supera a Claude Sonnet 5.5, Claude Haiku 5.5 y GPT-6 Luna en tareas de optimizacion.
- Como subagente MCP de Claude Sonnet 5.5, eleva la aceleracion en 3 tareas de optimizacion de 1,47x a 10,61x, con un 41% menos de tokens de salida por parte de Sonnet.
- Generaliza a modelos no vistos: porto MiniCPM-V 4.7 (1B) y Gemma 4 (12B) a RNGD con salidas equivalentes y redujo el tiempo por token de salida de MiniCPM-V un 6,8%.
- Con ejemplos resueltos de `furiosa-opt` 0.10.0 en el prompt, resolvio 27 de 40 intentos en tareas dificiles de KernelBench (frente a 4), usando un 40% menos de tokens.

## Requisitos de hardware

- VRAM estimada para inferencia: con 27,8 mil millones de parametros en 16 bits, se requieren aproximadamente 56 GB solo para pesos; el autor recomienda una GPU de 80 GB o mas para servir el modelo sin cuantizar.
- GPU recomendadas: A100 80 GB, H100 80 GB o similares con al menos 80 GB de memoria.
- Cabe en GPU de consumo: no en configuracion sin cuantizar; no se documentan variantes cuantizadas que permitan ejecutarlo en tarjetas de 24 GB.
- Opciones de despliegue: servidores compatibles con OpenAI como SGLang o vLLM; ejemplo del autor: `vllm serve Asteromorph/rngd-kernel-agent-qwen3.8-27b --max-model-len 131072`.
- Hardware adicional: la compilacion y puntuacion de kernels requiere una tarjeta RNGD con `furiosa-opt`; sin ella el modelo puede generar codigo, pero no verificarlo ni medir su rendimiento.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Parametros de muestreo recomendados: `temperature=1.0` y `top_p=1.0`, manteniendo las trazas think en contexto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Global (44 tareas) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RNGD Kernel Agent Qwen3.8-27B | 27,8 B | 131.072 | 1,147 | Apache 2.0 | Autoalojado en HF |
| Claude Sonnet 5.5 | no disponible | no disponible | 1,132 | propietaria | API comercial |
| Claude Haiku 5.5 | no disponible | no disponible | 0,957 | propietaria | API comercial |
| GPT-6 Luna | no disponible | no disponible | 0,845 | propietaria | API comercial |
| Qwen3.8-27B (base) | 27,8 B | no disponible | 0,832 | no disponible | Autoalojado en HF |

La comparacion se limita al dominio de kernels para RNGD; los modelos comerciales tienen capacidades generales mucho mas amplias, mientras que este modelo esta especializado y no esta pensado para instrucciones generales.

## Limitaciones y advertencias

- Sigue por detras de los modelos comerciales mas potentes en operaciones grandes y dificiles y en algunas tareas de optimizacion.
- Esta ajustado para trabajo de kernels, no para seguimiento general de instrucciones ni para explicaciones; su uso fuera de ese dominio dara resultados pobres.
- Requiere ejemplos resueltos de `furiosa-opt` en el prompt para cargas complejas (tensores grandes, convoluciones, GEMM con precision FP32) y para versiones de API no vistas, como la 0.10.0.
- La verificacion real de kernels exige una tarjeta RNGD con `furiosa-opt`; sin ese hardware no se puede cerrar el bucle de compilacion y medida.
- Idiomas limitados a ingles y coreano; el rendimiento en castellano no esta documentado.
- Riesgo de alucinacion en APIs de `furiosa-opt` no cubiertas durante el entrenamiento; conviene validar siempre el codigo generado contra el compilador.
- No es un producto oficial de FuriosaAI; el soporte corre a cargo de Asteromorph Inc.
- La licencia Apache 2.0 permite uso comercial, pero no se documentan garantias ni sesgos conocidos del modelo base.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que la validacion comunitaria es practicamente inexistente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Asteromorph/rngd-kernel-agent-qwen3.8-27b
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- RNGD (FuriosaAI): https://furiosa.ai/rngd
- Repositorio `furiosa-opt`: https://github.com/furiosa-ai/furiosa-opt
- Documentacion para desarrolladores de FuriosaAI: https://developer.furiosa.ai
- KernelBench: https://github.com/ScalingIntelligence/KernelBench
- SGLang: https://github.com/sgl-project/sglang
- vLLM: https://github.com/vllm-project/vllm
