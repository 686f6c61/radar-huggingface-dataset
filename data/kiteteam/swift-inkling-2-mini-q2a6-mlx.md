# kiteteam/Swift-Inkling-2-Mini-q2a6-MLX

## Resumen

Swift-Inkling-2-Mini-q2a6-MLX es una cuantizacion mixta de precision del modelo Swift Inkling 2 Mini de UkisAI, publicada por el usuario kiteteam, destinada a Macs con Apple Silicon de 16 o 24 GB de memoria unificada. El modelo original es un mixture of experts de 26,4B parametros con 3,4B activos por token y una arquitectura con 12 capas nucleares (6-17) que se ejecutan tres veces por token, lo que lo hace especialmente sensible a la cuantizacion en esas capas.

El checkpoint reduce la descarga de 19,60 GB a 9,13 GB (2,6 bits por peso de transformer) manteniendo un 90,0% de acuerdo top-1 con el modelo BF16 y una divergencia KL media de 0,0851 sobre 511 posiciones retenidas. Esta pensado para ejecutarse con un drafter especulativo dentro del presupuesto de GPU de un Mac de 16 GB (chat de 64K tokens) o de 24 GB (chat de 128K tokens).

Es relevante porque demuestra que un MoE de 26,4B puede caber en hardware de consumo Apple con cuantizacion agresiva pero selectiva por capa, y porque incluye evaluaciones detalladas de agentes multi-paso (190 tareas) y de rendimiento en chats largos, datos poco frecuentes en cuantizaciones comunitarias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of experts (MoE) tipo transformer con 12 capas nucleares reejecutadas tres veces por token (loop) y torre de vision |
| Parametros totales | 26,4B (segun la model card del autor) |
| Parametros activos | 3,4B por token |
| Longitud de contexto | 64K tokens en presupuesto de 16 GB; 128K tokens en presupuesto de 24 GB (con drafter y KV cache de 4 bits) |
| Tipos de cuantizacion | 2-bit, 3-bit, 6-bit y 8-bit en formato affine de MLX; grupos de 64 pesos salvo indicacion (grupos de 128 en expertos) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (libreria mlx) |
| Tamano del repo | 9,1 GB |
| Modelo base | ukisai/Swift-Inkling-2-Mini-MLX-bf16 (revision 4a41df66) |
| Pipeline | image-text-to-text |
| Fecha de creacion | 2026-12-15 |

## Arquitectura y entrenamiento

El modelo base es un mixture of experts de 26,4B parametros con 3,4B activos, con una arquitectura de bucle en la que las capas 6 a 17 se ejecutan tres veces por token. El checkpoint BF16 de partida ya almacenaba los expertos enrutados en NVFP4 (capas 0-19) y MXFP8 (capas 20-23), con solo los pesos densos en BF16. La cuantizacion q2a6 aplica precisiones distintas segun la funcion de cada tensor: los expertos gate/up y las proyecciones down de las capas exteriores (0-5 y 18-23) pasan a affine 2-bit con grupos de 128; las proyecciones down de las capas nucleares (6-17) conservan 3-bit porque sus errores se acumulan al reejecutarse; atencion, proyecciones de convolucion corta y cabeza de salida usan 6-bit; embeddings 3-bit; torre de vision 8-bit; y router y puertas de bucle mantienen su precision original.

El proceso de cuantizacion usa GPTQ contra hessianas de activacion, con minimos cuadrados alternos para refinar escala y offset de cada grupo y pasadas de descenso por coordenadas en las capas nucleares. Los embeddings se ajustan contra una matriz de importancia de activacion. La calibracion mezcla prosa en ingles, codigo TypeScript y Swift y transcripciones de chat, con el texto de test KL retenido. Las proyecciones de atencion comparten una misma precision para que el runtime pueda fusionarlas. Todos los tensores son formato MLX estandar (affine o precision original), sin kernels personalizados. El tokenizer y la plantilla de chat no cambian respecto al modelo base.

## Capacidades

- Generacion de texto conversacional multi-turno con contexto largo (hasta 64K tokens en 16 GB y 128K en 24 GB con KV cache de 4 bits).
- Entrada de imagen y texto (pipeline image-text-to-text), con torre de vision cuantizada a 8-bit.
- Tool calling / function calling: evaluado en tareas de uso de herramientas con un tiempo medio de 2,75 s por llamada.
- Razonamiento agente multi-paso: 190 tareas de evaluacion con archivos, agenda, mensajes, correo, historial, documentos, codigo, escritura y seguridad.
- Generacion de codigo en TypeScript y Swift (presentes en la calibracion) y codigo en general.
- Decodificacion especulativa compatible con el drafter DFlash 2 de Inco AI (cuantizado a 4 bits en carga).
- Capacidad de recall de hechos plantados en contexto largo: 6 de 6 hechos recuperados en chats de 64K y 128K tokens.
- Soporte de etiquetas think y modo de razonamiento de bajo esfuerzo (usado en la evaluacion de agentes a temperatura 1).

## Casos de uso

- Asistente conversacional local en Mac de 16 GB: el modelo cabe con un chat de 64K tokens lleno (pico de 11,81 GB con KV cache de 4 bits y drafter), lo que permite mantener conversaciones largas sin salir del presupuesto de GPU.
- Agente de escritorio con herramientas: la evaluacion de 190 tareas multi-paso (archivos, agenda, correo, mensajes) con 68,0% de tasa de aprobacion y 80,8 de puntuacion media lo hace adecuado para automatizar flujos de trabajo en local sin conexion a la nube.
- Analisis de documentos extensos con imagenes: la combinacion de ventana de 128K tokens en 24 GB y torre de vision permite procesar informes, capturas o PDFs escaneados junto con texto largo en una sola sesion.
- Generacion y revision de codigo Swift y TypeScript: la calibracion incluye ambos lenguajes y el modelo mantiene tool calling, util para integrarse en editores o pipelines de CI/CD locales en macOS.
- Chat de soporte con memoria de contexto: el recall de 6 de 6 hechos plantados en contexto largo y la latencia de 0,43 s hasta el primer token en el segundo turno de un chat de 30K lo hacen viable para atencion al cliente multi-turno.
- Prototipado de agentes en Apple Silicon: al ser un checkpoint MLX estandar sin kernels personalizados, se puede cargar directamente con la libreria mlx para experimentar con bucles de razonamiento y decodificacion especulativa.
- Evaluacion comparativa de cuantizaciones: el modelo sirve como referencia para medir el impacto de la cuantizacion mixta (KL de 0,0851, 90,0% de acuerdo top-1) frente al BF16 en tareas de agente y chats largos.

## Benchmarks y rendimiento

Datos de la model card, medidos en Apple M4 Pro (GPU de 20 nucleos, 48 GB) con macOS 27.2 frente a Swift BF16 en la misma revision. Los presupuestos de 16 GB y 24 GB se simulan limitando el working set de GPU a 11,63 GB y 18,08 GB respectivamente.

| Metrica | Swift BF16 | q2a6 |
|---|---:|---:|
| Descarga (sin drafter) | 19,60 GB | 9,13 GB |
| Divergencia KL media vs. BF16 (511 posiciones) | 0 | 0,0851 |
| Acuerdo top-1 con BF16 | 100% | 90,0% |
| Prompt de 4K: prefill / decode simple (tokens/s) | 820 / 36,8 | 878 / 53,7 |
| Prompt de 4K, memoria pico simple | 19.476 MB | 9.536 MB |
| Carga del modelo (s) | 1,35 | 0,45 |
| Prefill de chat a 4K / 16K / 30K (tokens/s) | 770 / 746 / 635 | 850 / 832 / 742 |
| Decode en chat de 30K (tokens/s) | 48,2 | 62,7 |
| Segundo turno de chat de 30K, tiempo hasta primer token (s) | 0,55 | 0,43 |
| Llamada a herramienta (s) | 3,55 | 2,75 |
| Chat de 64K en presupuesto de 16 GB: pico / hechos recuperados / tokens/s segundo turno | No cabe | 11,81 GB / 6 de 6 / 38,9 |
| Chat de 128K en presupuesto de 24 GB: pico / hechos recuperados / tokens/s segundo turno | No cabe | 13,10 GB / 6 de 6 / 35,5 |

Evaluacion de agentes (190 tareas multi-paso, temperatura 1, bajo esfuerzo de razonamiento, sin drafter):

| Suite | Swift BF16 | q2a6 |
|---|---:|---:|
| Todas las tareas (190 tareas, 310 ejecuciones) | 66,7% / 79,9 | 68,0% / 80,8 |
| Tool-heavy (93 tareas, 137 ejecuciones) | 79,6% / 87,2 | 81,4% / 87,6 |
| Writing (8 tareas, 32 ejecuciones) | 75,0% / 87,7 | 72,5% / 83,0 |
| Tokens de salida por tarea aprobada | 709 | 730 |

Nota del autor: siete ejecuciones de q2a6 y dos de Swift BF16 agotaron el tiempo y cuentan como cero; las diferencias de pocos puntos estan dentro del ruido.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 9,13 GB de pesos; memoria pico de 9.536 MB en prompt de 4K sin drafter; 11,81 GB en chat de 64K con KV cache de 4 bits y drafter (presupuesto de 16 GB); 13,10 GB en chat de 128K (presupuesto de 24 GB).
- GPU recomendadas: Apple Silicon con 16 GB o 24 GB de memoria unificada (M-series); el autor indica que es el build que Kite ejecuta en Macs de 16 y 24 GB. Para Macs de 32 GB o mas recomienda la variante q3a6.
- Cabe en GPU de consumo: si, en Macs Apple Silicon de 16 GB o superiores; no esta pensado para GPUs NVIDIA (formato MLX).
- Opciones de despliegue: libreria MLX (formato nativo), runtime de Kite con drafter DFlash 2 cuantizado a 4 bits en carga. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: 878 tokens/s de prefill y 53,7 tokens/s de decode simple con prompt de 4K; 742 tokens/s de prefill y 62,7 tokens/s de decode en chat de 30K; 38,9 tokens/s en segundo turno de chat de 64K (16 GB) y 35,5 tokens/s en chat de 128K (24 GB); 0,43 s hasta primer token en segundo turno de chat de 30K; 2,75 s por llamada a herramienta. En uso sostenido a 64K, 55-65 tokens/s con drafter y 42 sin drafter.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Swift-Inkling-2-Mini-q2a6-MLX | 26,4B totales / 3,4B activos | 64K en 16 GB; 128K en 24 GB | Apache 2.0 | MLX safetensors | Hugging Face (kiteteam) |
| Swift-Inkling-2-Mini-MLX-bf16 | 26,4B totales / 3,4B activos | No disponible | Apache 2.0 | MLX safetensors | Hugging Face (ukisai) |
| Swift-Inkling-2-Mini-q3a6-MLX | 26,4B totales / 3,4B activos | No disponible | Apache 2.0 | MLX safetensors | Hugging Face (kiteteam), para Macs de 32 GB o mas |
| Inkling-2-Mini-DFlash2 | Drafter especulativo | No aplica | No disponible | No disponible | Hugging Face (incoai) |

Frente al BF16, q2a6 reduce la descarga un 53,4% (de 19,60 GB a 9,13 GB), mejora el throughput de decode simple de 36,8 a 53,7 tokens/s y permite chats de 64K y 128K que el BF16 no puede cargar en presupuestos de 16 y 24 GB. El coste es una divergencia KL de 0,0851 y un acuerdo top-1 del 90,0%. Frente a q3a6, q2a6 sacrifica precision en las capas nucleares para caber en 16 GB. No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles; no hay evaluacion multilingue.
- La cuantizacion a 2 bits en la mayoria de los expertos introduce una divergencia KL de 0,0851 frente al BF16 y un 10% de desacuerdo top-1, con riesgo de degradacion en tareas sensibles a la precision.
- En la suite de escritura (Writing), q2a6 obtiene 72,5% / 83,0 frente a 75,0% / 87,7 del BF16, y consume mas tokens de salida por tarea aprobada (730 frente a 709).
- Siete ejecuciones de la evaluacion de agentes agotaron el tiempo y contaron como cero; las diferencias de pocos puntos estan dentro del ruido.
- Los datos de 16 GB y 24 GB se obtuvieron simulando el presupuesto de GPU en un Mac de 48 GB, no en hardware real de 16 o 24 GB.
- El rendimiento con decodificacion especulativa depende de la tasa de aceptacion de tokens del drafter; sin drafter el decode a 64K baja a 42 tokens/s.
- Formato MLX exclusivo para Apple Silicon; no es directamente desplegable en GPUs NVIDIA ni en runtimes estandar como vLLM o llama.cpp.
- El modelo base ya almacenaba expertos en NVFP4 y MXFP8, por lo que la comparacion con "BF16" no es contra un modelo totalmente en BF16.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base y del drafter DFlash 2 (licencia no disponible en la informacion proporcionada).
- Al ser un modelo con torre de vision, puede heredar sesgos de los datos de entrenamiento del modelo base; no se documentan sesgos especificos.
- El recuento de parametros no esta verificado por la plataforma y no debe usarse para inferir tamano de pesos o VRAM.

## Enlaces

- Hugging Face: https://huggingface.co/kiteteam/Swift-Inkling-2-Mini-q2a6-MLX
- Modelo base: https://huggingface.co/ukisai/Swift-Inkling-2-Mini-MLX-bf16
- Revision del modelo base: https://huggingface.co/ukisai/Swift-Inkling-2-Mini-MLX-bf16/tree/4a41df66a41f7b99f54e68e5995cbad17c678a8e
- Variante q3a6: https://huggingface.co/kiteteam/Swift-Inkling-2-Mini-q3a6-MLX
- Drafter DFlash 2: https://huggingface.co/incoai/Inkling-2-Mini-DFlash2
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
