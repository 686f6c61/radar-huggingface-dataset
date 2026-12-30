# hstolte/DeepSeek-V4.1-Flash-1214-HTR-W1.1

## Resumen
DeepSeek-V4.1-Flash-1214-HTR-W1.1 es un checkpoint cuantizado de forma agresiva del modelo MoE DeepSeek-V4.1-Flash-1214 de DeepSeek, publicado por el usuario hstolte en Hugging Face. El modelo base cuenta con 549.000 millones de parametros en arquitectura Mixture-of-Experts (384 expertos enrutados, top-6 mas 1 compartido, en 40 capas) y un modulo Engram de 196.600 millones de parametros, lo que da un total aproximado de 745.600 millones de parametros.

La cuantizacion HTR-W1.1 aplica precision mixta de bit fraccional con trellis (1,00 / 1,25 / 1,50 / 2,00 / 2,50 bits por experto, media de 1,55 bits por peso) mediante un knapsack global sobre los 15.360 expertos enrutados, guiado por estadisticas de Fisher. El resultado pesa 105 GiB (108,55 GiB incluyendo el borrador especulativo DSpark-5), lo que permite mantener todos los pesos residentes en la memoria unificada de 128 GB de una AMD Strix Halo (gfx1151), sin offload a disco salvo las tablas Engram en NVMe.

Es relevante porque demuestra que un MoE de 549B puede ejecutarse integramente en un APU de consumo profesional con un runtime propio (HTR-Loom-Serve-DeepSeek, C++20, sin Python ni PyTorch). No es compatible con llama.cpp, vLLM ni Transformers: requiere el runtime especifico del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture-of-Experts) con backbone denso K5/K4 y modulo Engram |
| Parametros totales | 549B MoE (modelo base) + 196,6B Engram |
| Parametros activos | top-6 de 384 expertos enrutados + 1 experto compartido por capa (dato exacto de activos por token no disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | HTR-W1.1 con precision mixta de bit fraccional (1,00 / 1,25 / 1,50 / 2,00 / 2,50 bpw), media 1,55 bpw; backbone denso K5/K4; borrador DSpark-5 en K2.00; tablas Engram en lm4 |
| Idiomas soportados | ingles, chino y multilingue (segun tags y model card) |
| Licencia | MIT |
| Formato de pesos | safetensors empaquetados con formato HTR (no GGUF, no BF16/FP8 estandar) |

Datos adicionales: tamano del repositorio 269,7 GB; descargas 372; likes 2; creado el 18 de diciembre de 2026 y actualizado el 27 de diciembre de 2026.

## Arquitectura y entrenamiento
El modelo base es un transformer MoE de 40 capas con 384 expertos enrutados por capa (top-6 + 1 compartido) y un componente Engram de tablas de n-gramas de 196,6B parametros. La cuantizacion HTR-W1.1 asigna bits de forma no uniforme entre expertos: un knapsack global sobre 15.360 expertos decide cuantos bits recibe cada uno, usando estadisticas de Fisher bilaterales para preservar los pesos mas sensibles. Los expertos se empaquetan en slabs Wave32-SoA de GPU y el backbone denso y la cabeza de salida usan cuantizacion K5/K4.

El stack de inferencia incluye un borrador especulativo DSpark-5 de 3 capas (K2.00) y un emparejador de sufijos Dual-SAM, con un FSM de tool calls DSML y arboles dinamicos de especulacion (T entre 2 y 6). La model card no detalla el dataset de entrenamiento del modelo base original, aunque si indica que la cuantizacion se evaluo con KL sobre un conjunto congelado de 196.608 tokens en 6 dominios contra el profesor oficial FP8/FP4.

## Capacidades
- Generacion de imagen-texto y conversacion multimodal (pipeline image-text-to-text).
- Razonamiento y generacion de texto general en ingles y chino.
- Soporte de tool calling mediante DSML (function calling) en el servidor OpenAI-compatible del runtime HTR-Loom.
- Soporte de agentes y razonamiento multi-paso (inferido de la arquitectura y las herramientas de tool calls; no detallado de forma explicita en la model card).
- Decodificacion especulativa con DSpark-5 y recuperacion de memoria por tablas Engram en NVMe.
- Multilingue (el modelo base tiene etiqueta multilingual; cobertura exacta no disponible).
- Prefijo y cache de contexto en el servidor HTTP/SSE del runtime.

## Casos de uso
- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno en ingles y chino con la ventana de contexto disponible (longitud no especificada) y tool calling DSML para integraciones con CRM.
- Generacion de codigo en produccion: soporta tool calling y puede integrarse en pipelines de CI/CD para autocompletado y revision de codigo siempre que se ejecute en hardware Strix Halo con el runtime dedicado.
- Razonamiento multimodal: al ser un modelo image-text-to-text, sirve para analisis de imagenes combinado con texto (por ejemplo, extraccion de informacion de capturas o diagramas), aunque la resolucion y capacidades visuales no se detallan en la model card.
- Laboratorio de cuantizacion extrema: sirve como referencia para investigar la viabilidad de MoEs de 549B a ~1,55 bits con trellis y knapsack guiado por Fisher, con scripts de evaluacion publicados.
- Inferencia local de alta capacidad en un solo nodo: investigacion y desarrollo en una maquina con 128 GB de memoria unificada sin necesidad de GPUs de datacenter.
- Evaluacion de runtimes alternativos: comparacion de servidores OpenAI-compatible propios frente a vLLM o llama.cpp (no aplica aqui, ya que esos no cargan los pesos HTR).
- Servidores on-prem con restricciones de nube: despliegue de un endpoint OpenAI-compatible en una maquina Strix Halo con requisitos de privacidad, ejecutando sin Python ni PyTorch en el path de serving.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card si reporta metricas de fidelidad y rendimiento de cuantizacion:

| Metrica | Valor | Notas |
|---|---|---|
| KL media frente al profesor FP8/FP4 | -27,5 % | vs mejor EXL3 de la comunidad a 1,55 bpw |
| Conjunto de evaluacion | 196.608 tokens | 6 dominios, congelado, KL fp64 de vocabulario completo |
| Throughput de generacion | 53,1 tok/s | HTTP Python en vivo, prefill incluido, v0.0.6 |
| Prefill | 1.223 tok/s | prompt de 4K, Engram activado |
| Memoria residente | 108,55 GiB | incluye DSpark-5; 105,00 GiB solo pesos |
| Engram en NVMe | 103,00 GiB | en formato lm4, con cache W-TinyLFU de 12,30M filas (2 GiB) |

## Requisitos de hardware
- VRAM estimada: 105 GiB de pesos objetivo y 108,55 GiB con el borrador DSpark-5, sobre memoria unificada de 128 GB en AMD Strix Halo.
- Hardware recomendado: AMD Strix Halo con Radeon 8060s / gfx1151 y 128 GB de memoria unificada; opcionalmente NPU XDNA2. No hay soporte indicado para NVIDIA (A100, H100, RTX 4090) ni Apple Silicon.
- Cabe en GPU de consumo: si, en un APU Radeon 8060s con 128 GB; no en RTX 4090 ni GPUs con 16-32 GB. Requiere Linux con glibc 2.38 o superior (Ubuntu 24.04) y almacenamiento NVMe para 103 GiB de Engram.
- Opciones de despliegue: exclusivamente HTR-Loom-Serve-DeepSeek (C++20, libreria libhrx.so), con servidor HTTP/SSE OpenAI-compatible. No compatible con vLLM, llama.cpp, Ollama, TGI ni Transformers.
- Latencia y throughput: 53,1 tok/s en generacion (prefill incluido) y 1.223 tok/s en prefill con prompt de 4K y Engram activado, segun datos del autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214 (base) | 549B MoE + 196,6B Engram | no disponible | Referencia (profesor FP8/FP4) | MIT (segun checkpoint HTR) | Hugging Face |
| HTR-W1.1 1,55 bpw (este) | 549B MoE + 196,6B Engram | no disponible | -27,5 % KL vs EXL3 1,55 bpw | MIT | Hugging Face, runtime HTR-Loom |
| HTR-1.65BPW | 549B MoE | no disponible | 14 capas calientes reajustadas por Fisher | MIT | Hugging Face |
| HTR-K3Plus 3.125BPW | 549B MoE | no disponible | "casi sin perdida" segun el autor | MIT | Hugging Face |
| EXL3 comunitario 1,55 bpw | 549B MoE | no disponible | peor KL que HTR-W1.1 | no disponible | no disponible |

## Limitaciones y advertencias
- Solo carga en el runtime HTR-Loom-Serve-DeepSeek; no funciona con llama.cpp, vLLM, Transformers ni ningun runtime estandar, lo que implica un coste alto de integracion.
- Hardware extremadamente especifico: AMD Strix Halo con 128 GB de memoria unificada y Linux con glibc 2.38+. El modelo no esta pensado para GPUs discretas.
- La cuantizacion a 1,55 bits introduce degradacion potencial frente al modelo original; aunque el autor reporta -27,5 % de KL frente al mejor EXL3 a la misma tasa, no hay evaluaciones independientes.
- No hay datos de contexto, sesgos, datos de entrenamiento ni evaluaciones de alucinacion publicadas para el modelo base en la informacion disponible.
- Las tablas Engram en NVMe (103 GiB) implican requisitos de almacenamiento y latencia que pueden afectar al rendimiento en usos mas alla de los benchmarks del autor.
- La licencia MIT es permisiva, pero la distribucion de los pesos depende de un runtime de terceros cuyo soporte y mantenimiento no estan garantizados.
- La model card esta muy centrada en la cuantizacion y en el runtime; no detalla calidad en tareas concretas (matematicas, codigo, vision) ni limites de idioma fuera de ingles y chino.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/hstolte/DeepSeek-V4.1-Flash-1214-HTR-W1.1
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Runtime HTR-Loom-Serve-DeepSeek: https://github.com/HawgAuto/HTR-Loom-Serve-DeepSeek
- Release v0.0.1: https://github.com/HawgAuto/HTR-Loom-Serve-DeepSeek/releases/tag/v0.0.1
- Release v0.0.6: https://github.com/HawgAuto/HTR-Loom-Serve-DeepSeek/releases/tag/v0.0.6
- Evaluacion HTR vs EXL3: https://github.com/HawgAuto/Deepseek-1214-HTR-vs-EXL3
- Checkpoint HTR-1.65BPW: https://huggingface.co/hstolte/DeepSeek-V4.1-Flash-1214-HTR-1.65BPW
- Checkpoint HTR-K3Plus 3.125BPW: https://huggingface.co/hstolte/DeepSeek-V4.1-Flash-1214-HTR-3.125BPW
