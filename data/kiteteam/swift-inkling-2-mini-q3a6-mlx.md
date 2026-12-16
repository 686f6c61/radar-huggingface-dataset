# kiteteam/Swift-Inkling-2-Mini-q3a6-MLX

## Resumen

Swift-Inkling-2-Mini-q3a6-MLX es una cuantizacion en precision mixta del modelo Swift Inkling 2 Mini de UkisAI, publicada por kiteteam y orientada a Macs con Apple Silicon. El modelo base es un mixto de expertos (MoE) de 26,4 mil millones de parametros totales con 3,4 mil millones activos por token, con capacidad de entrada imagen-texto y una arquitectura que repite sus 12 capas centrales tres veces por token (mecanismo de bucle o "loop"). Esta version cuantizada reduce la descarga de 19,60 GB a 13,62 GB (3,93 bits por peso del transformer) manteniendo una concordancia del 94,5% en el token de mayor probabilidad respecto al modelo BF16.

La relevancia de esta ficha radica en que demuestra una estrategia de cuantizacion selectiva: en lugar de cuantizar agresivamente todas las capas, deja intactos los expertos de las capas centrales (que se ejecutan tres veces y acumulan errores) y concentra el ahorro en las ocho capas externas de una sola pasada. El resultado permite ejecutar conversaciones de 128K tokens dentro del presupuesto de memoria de un Mac de 32 GB (o de 24 GB con cache KV de 4 bits), algo que el modelo BF16 no consigue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con capas en bucle (inkling2_loop); 12 capas centrales ejecutadas 3 veces por token |
| Parametros totales | 26,4B (segun model card del modelo base) |
| Parametros activos | 3,4B por token |
| Longitud de contexto | 128K tokens (verificado con chat lleno de 125K tokens) |
| Tipos de cuantizacion | Mixta: affine 2-bit, 4-bit, 6-bit y 8-bit; expertos centrales en NVFP4; capas de salida en affine 4-bit; grupos affine de 64 pesos |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (tensores estandar MLX: affine, NVFP4 o precision original) |

## Arquitectura y entrenamiento

El modelo base es un MoE de 26,4B parametros con 3,4B activos por token. Su rasgo distintivo es el mecanismo de bucle: las capas 6 a 17 (12 capas centrales) se ejecutan tres veces por cada token, lo que amplifica la profundidad efectiva sin aumentar el numero de parametros. El checkpoint BF16 de partida ya almacenaba los expertos enrutados en NVFP4 (capas 0-19) y MXFP8 (capas 20-23), con solo los pesos densos en BF16.

La cuantizacion de esta build se hizo con GPTQ contra matrices Hessian de activacion, refinando escalas y offsets de cada grupo mediante minimos cuadrados alternos. La calibracion mezclo prosa en ingles, codigo TypeScript y Swift, y transcripciones de chat; el texto de prueba KL quedo reservado. Las capas 0-5 y 18-19 pasan a affine 2-bit, las capas 20-23 a affine 4-bit, las proyecciones de atencion, convolucion corta y cabeza de salida a affine 6-bit, y los embeddings y la torre de vision (138 proyecciones lineales) a affine 8-bit. El router y las puertas de bucle mantienen su precision original. Las proyecciones de atencion comparten una misma precision para permitir fusion en tiempo de ejecucion.

## Capacidades

- Generacion de texto conversacional multi-turno con contexto largo (hasta 128K tokens).
- Entrada imagen-texto (pipeline image-text-to-text) mediante torre de vision integrada.
- Razonamiento multi-paso y uso de herramientas (tool calling / function calling), evaluado en tareas de agente.
- Seleccion de acciones en navegador web (browser steps) sobre paginas reales.
- Soporte de decodificacion especulativa mediante el drafter DFlash 2 de Inco AI (cuantizado a 4 bits al cargar).
- Capacidad de razonamiento con esfuerzo configurable (la evaluacion de agente usa "low reasoning effort").
- Multilingue limitado: solo ingles declarado.

## Casos de uso

- Atencion al cliente automatizada: el modelo sostiene conversaciones multi-turno de hasta 128K tokens con recuperacion de hechos plantados (6 de 6 en la prueba de 125K tokens), lo que permite mantener historial completo de cliente sin truncar.
- Agentes de escritorio en macOS: con 71,7% de exito en 190 tareas multi-paso de herramientas (archivos, calendario, mensajes, correo), es adecuado para asistentes locales que operan sobre el sistema.
- Automatizacion de navegador: la evaluacion de 407 pasos reales de navegador indica que puede elegir la siguiente accion en una pagina web, util para RPA local.
- Generacion y edicion de codigo asistida: la calibracion incluye TypeScript y Swift, y el modelo soporta tool calling, por lo que encaja en flujos de edicion de codigo en IDE local.
- Procesamiento de documentos con imagenes: al aceptar imagen-texto, puede extraer y razonar sobre capturas, PDF renderizados o diagramas dentro de un flujo conversacional.
- Asistente personal offline en Mac: al caber en 24-32 GB de memoria unificada con cache KV de 4-8 bits, permite privacidad total sin llamadas a la nube.
- Analisis de historiales largos: chats de 30K tokens decodifican a 75,9 tokens/s con 0,46 s hasta el primer token en el segundo turno, adecuado para resumen y consulta sobre conversaciones extensas.

## Benchmarks y rendimiento

Evaluado en Apple M4 Pro (GPU de 20 nucleos, 48 GB) con macOS 27.2 frente al modelo Swift BF16 en la misma revision.

| Metrica | Swift BF16 | q3a6 |
|---|---:|---:|
| Descarga (sin drafter) | 19,60 GB | 13,62 GB |
| Divergencia KL media vs. BF16 (511 posiciones) | 0 | 0,0216 |
| Concordancia top-1 con BF16 | 100% | 94,5% |
| Prompt 4K: prefill / decode (tokens/s) | 820 / 36,8 | 841 / 53,7 |
| Prompt 4K, memoria pico | 19.476 MB | 13.822 MB |
| Carga del modelo (s) | 1,35 | 0,66 |
| Prefill chat 4K / 16K / 30K (tokens/s) | 770 / 746 / 635 | 853 / 823 / 730 |
| Decode en chat de 30K (tokens/s) | 48,2 | 75,9 |
| Segundo turno de chat 30K, tiempo al primer token (s) | 0,55 | 0,46 |
| Tool call (s) | 3,55 | 2,15 |
| Chat 128K, presupuesto 32 GB: pico / hechos / tokens/s | No cabe | 22,55 GB / 6 de 6 / 37,0 |
| Chat 128K, presupuesto 24 GB: pico / hechos / tokens/s | No cabe | 17,61 GB / 6 de 6 / 37,1 |

Evaluacion de agente (190 tareas multi-paso, 310 ejecuciones, temperatura 1, esfuerzo de razonamiento bajo):

| Suite | Swift BF16 | q3a6 |
|---|---:|---:|
| Todas las tareas | 66,7% / 79,9 | 71,7% / 82,8 |
| Tool-heavy (93 tareas) | 79,6% / 87,2 | 84,1% / 89,4 |
| Escritura (8 tareas) | 75,0% / 87,7 | 75,0% / 87,5 |
| Tokens de salida por tarea superada | 709 | 683 |

## Requisitos de hardware

- VRAM/memoria unificada: 13,62 GB de pesos; pico de 13.822 MB con prompt de 4K; 22,55 GB en chat de 128K con cache KV de 8 bits (presupuesto 32 GB); 17,61 GB en chat de 128K con cache KV de 4 bits (presupuesto 24 GB).
- GPU recomendadas: Apple Silicon con memoria unificada de 32 GB o mas (build principal); compatible con Macs de 24 GB usando cache KV de 4 bits.
- No cabe en GPU consumer NVIDIA de 16 GB sin cuantizacion adicional; el formato MLX esta pensado para Apple Silicon.
- Opciones de despliegue: runtime MLX (libreria mlx); no se indica soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: decode de 53,7 tokens/s con prompt de 4K; 75,9 tokens/s en chat de 30K; 37,0-37,1 tokens/s en chat de 128K; carga en 0,66 s.
- Decodificacion especulativa: soportada con el drafter DFlash 2 (4 bits), con aceleracion dependiente de la tasa de aceptacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Swift-Inkling-2-Mini-q3a6-MLX (esta build) | 26,4B totales / 3,4B activos | 128K | 71,7% en evaluacion de agente; 94,5% concordancia vs. BF16 | Apache 2.0 | Hugging Face (MLX) |
| Swift-Inkling-2-Mini-MLX-bf16 (base) | 26,4B / 3,4B activos | 128K (no cabe en 32 GB con cache) | 66,7% en evaluacion de agente | Apache 2.0 | Hugging Face (MLX) |
| Swift-Inkling-2-Mini-q2a6-MLX | 26,4B / 3,4B activos | 128K | No disponible en la informacion | Apache 2.0 | Hugging Face (MLX) |

## Limitaciones y advertencias

- Solo ingles declarado; no hay soporte multilingue verificado.
- La concordancia del 94,5% con BF16 implica un 5,5% de posiciones donde el token top-1 difiere, con divergencia KL media de 0,0216.
- En la evaluacion de agente, ocho ejecuciones de q3a6 y dos de BF16 agotaron el tiempo y contaron como cero; diferencias de pocos puntos estan dentro del ruido.
- Requiere hardware Apple Silicon con runtime MLX; no es desplegable directamente en GPUs NVIDIA ni en entornos CUDA.
- La cuantizacion a 2 bits en capas externas puede degradar tareas fuera del dominio de calibracion (prosa inglesa, TypeScript, Swift y chat).
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y el drafter DFlash 2 tienen sus propias condiciones que deben verificarse.
- El modelo base ya almacenaba expertos en NVFP4/MXFP8, por lo que la etiqueta "BF16" no describe la precision real de todos los pesos.
- Riesgo de alucinacion no cuantificado en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kiteteam/Swift-Inkling-2-Mini-q3a6-MLX
- Modelo base (Swift Inkling 2 Mini MLX bf16): https://huggingface.co/ukisai/Swift-Inkling-2-Mini-MLX-bf16
- Revision del modelo base: https://huggingface.co/ukisai/Swift-Inkling-2-Mini-MLX-bf16/tree/4a41df66a41f7b99f54e68e5995cbad17c678a8e
- Build alternativa q2a6: https://huggingface.co/kiteteam/Swift-Inkling-2-Mini-q2a6-MLX
- Drafter DFlash 2: https://huggingface.co/incoai/Inkling-2-Mini-DFlash2
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
