# albert1041/Qwen4-35B-A3B-QuinaryLUT-v14

## Resumen

Qwen4-35B-A3B-QuinaryLUT-v14 es una cuantización extrema del modelo base Qwen/Qwen4-35B-A3B, publicada por el usuario albert1041. Se trata de una conversión de pesos a un formato propietario denominado QuinaryLUT, basado en trellis quantization de 2 bits con codebook gaussiano compartido, que reduce los 105,8 GiB en BF16 del modelo original a 10,904 GiB de pesos en GPU. El objetivo declarado es ejecutar un modelo MoE de gran tamaño en GPUs de consumo de 12 GB, como la RTX 3060 o la RTX 4070.

La ficha del autor reporta métricas de calidad (perplejidad en WikiText-2 de 7,564 con cabeza Q4 frente a 7,739 del BF16 nativo) y de velocidad (52,9 tok/s en L4, 98,6 tok/s en L40S), obtenidas mediante un motor de inferencia propio llamado V14EngineQwen4 con kernels CUDA personalizados. La relevancia del artefacto reside en la técnica de cuantización aplicada a las capas MoE enrutadas, manteniendo en BF16 exacto los componentes sensibles (Hyper-Connections y QSA) tras detectar que cuantizar estos últimos a 4 bits colapsa la perplejidad a 25,126.

No obstante, conviene señalar que el repositorio no incluye información verificable sobre el modelo base Qwen4-35B-A3B, que no aparece publicado por Qwen en Hugging Face, y que el número de parámetros reportado en safetensors (3.455.540.387) no coincide con las cifras que maneja la model card (57B totales, 32,21B enrutados). El modelo registra 0 descargas y 0 likes en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer (Qwen4) con capas Hyper-Connections de 4 flujos, QSA y DeltaNet; cuantizacion trellis QuinaryLUT |
| Parametros totales | 3.455.540.387 segun safetensors; la model card declara 57B totales y 32,21B enrutados (dato no coincidente) |
| Parametros activos | 3B segun el sufijo A3B del nombre; no confirmado en la informacion disponible |
| Longitud de contexto | Hasta 134.936 tokens Q4-KV en VRAM en 12 GB; contexto nativo del modelo base no disponible |
| Tipos de cuantizacion | Routed MoE a ~2,28 BPW (tasas mixtas de 1,50 a 3,00 BPW); DeltaNet y lm_head a Q4-g128; Hyper-Connections y QSA en BF16 exacto |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (sharded, sin pickle) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE con 40 capas y 256 expertos por capa, junto con un mecanismo de Hyper-Connections de 4 flujos (0,34B parametros) y QSA (0,50 GiB), ademas de capas DeltaNet. La cuantizacion QuinaryLUT sustituye los pesos de los expertos enrutados por una representacion trellis de pares alternos con un codebook gaussiano compartido de 2 KB (Q=10) en memoria compartida, aplicando una asignacion de tasas de 1,50 a 3,00 BPW segun la masa de enrutamiento y la curvatura Hessiana de cada experto y canal. Los componentes sensibles se mantienen en BF16 tras comprobar que su cuantizacion a 4 bits provoca un colapso de perplejidad de +17,46 puntos.

El proceso de ajuste posterior es un PTQ sin entrenamiento (0-train) con 12 pasos efectivos de destilacion KL Top-64 desde un profesor BF16 sobre un conjunto de calibracion balanceado y sin fuga (WikiText-TR, MBPP-TR y GSM8K-TR), mas un pulido de escala y norma. No se menciona RLHF ni DPO. La innovacion tecnica principal es el kernel fusionado `qlut_v14_moe.cu`, que ejecuta las 40 capas de 256 expertos en 2,33 ms sobre L40S, junto con la fusion offline de `W_down` y la permutacion de neuronas intermedias.

## Capacidades

- Generacion de texto autoregresiva con pipeline text-generation.
- Razonamiento matematico: la model card reporta 29/30 en GSM8K en ejecucion real.
- Generacion de codigo: 30/30 en HumanEval con ejecucion real de Python.
- Modo greedy con CUDA Graph y batch 1; la model card indica ausencia de etiquetas think en las pruebas.
- Soporte de contexto largo mediante KV cache cuantizada a Q4 (5,08 KB/token), con hasta 134.936 tokens en 12 GB de VRAM.
- Capacidades multilingues: no disponibles.
- Tool calling y function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Vision y audio: no disponibles.

## Casos de uso

- Despliegue local en GPU de consumo: el modelo cabe en 11,026 GiB de VRAM tras el grafo CUDA, por lo que puede ejecutarse en una RTX 3060 de 12 GB o una RTX 4070, permitiendo inferencia de un MoE grande sin servidor dedicado.
- Generacion de codigo en estaciones de trabajo: los 30/30 en HumanEval con ejecucion real sugieren utilidad para autocompletado y generacion de funciones Python en entornos sin GPU de datacenter.
- Asistencia matematica y resolucion de problemas: los 29/30 en GSM8K permiten usar el modelo para tutoria o verificacion de calculos en aplicaciones educativas.
- Procesamiento de documentos largos: con 134.936 tokens Q4-KV en VRAM, es adecuado para resumir o consultar manuales, contratos o bases de codigo extensas en una sola pasada.
- Prototipado de agentes conversacionales: la ventana de contexto amplia y el formato safetensors facilitan integraciones en pipelines de investigacion, aunque el soporte de tool calling no esta documentado.
- Evaluacion de tecnicas de cuantizacion: el repositorio sirve como referencia para investigadores que quieran reproducir el esquema QuinaryLUT o comparar el impacto de cuantizar componentes residuales frente a expertos.
- Inferencia de bajo consumo energetico: la L4 de 72 W alcanza 52,9 tok/s, lo que permite desplegar el modelo en nodos de borde o servidores de baja potencia.

## Benchmarks y rendimiento

| Metrica | Resultado | Referencia |
|---|---|---|
| WikiText-2 TEST PPL (32x512, cabeza Q4) | 7,564 | BF16 nativo: 7,739 |
| WikiText-2 TEST PPL (32x512, cabeza BF16) | 7,399 | BF16 nativo: 7,739 |
| HumanEval ejecutable (30 tareas) | 30/30 (100,0%) | Greedy, B=1, CUDA Graph |
| GSM8K test (30 tareas) | 29/30 (96,7%) | Coincidencia numerica exacta |
| HumanEval Code-PPL / GSM8K Math-PPL | 1,459 / 1,973 | Calibracion sin fuga |
| Delta PPL Q4-KV vs BF16-KV (8x512) | -0,037 | KV 3,94x mas pequena |
| Velocidad B=1 en NVIDIA L4 (300 GB/s) | 52,9 tok/s (18,45 ms/step) | Proxy de consumo |
| Velocidad B=1 en NVIDIA L40S (864 GB/s) | 98,6 tok/s (9,76 ms/step) | Proxy de estacion de trabajo |

No se han publicado resultados de benchmarks estandar (MMLU, MMLU-Pro, MT-Bench) en la informacion disponible. Las cifras anteriores proceden exclusivamente de la model card del autor y no han sido verificadas de forma independiente.

## Requisitos de hardware

- VRAM de inferencia: 11,026 GiB activos tras el grafo CUDA, con 10,904 GiB de pesos en GPU.
- GPU de consumo compatibles: RTX 3060 12 GB (360 GB/s, ~60+ tok/s estimados), RTX 4070 y 4070 Super 12 GB (504 GB/s, ~75-85 tok/s estimados), RTX 4060 Ti 16 GB (288 GB/s, ~50 tok/s estimados).
- GPU de datacenter y estacion de trabajo: L4 (52,9 tok/s medidos), L40S (98,6 tok/s medidos), RTX 4090 (clase 1008 GB/s, sin medicion directa).
- Cabe en GPU de consumo de 12 GB; no cabe en GPUs de 8 GB sin offload a CPU.
- Opciones de despliegue: exclusivamente el motor propietario V14EngineQwen4 con kernels CUDA `qlut_v14_moe.cu`; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia: 9,76 ms/step en L40S y 18,45 ms/step en L4 para B=1.
- La model card anuncia para la version v14.5 decodificacion especulativa MTP con 250-350+ tok/s en L40S y 110-180+ tok/s en GPUs de consumo, ademas de Hyper-Connections y QSA en INT8 fusionado con un ahorro de 0,75 GiB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-QuinaryLUT-v14 | 3,46B en safetensors (57B declarados) | 134.936 tokens Q4-KV en 12 GB | Apache-2.0 | safetensors QuinaryLUT | 0 descargas, motor propietario |
| Qwen/Qwen4-35B-A3B (base) | 57B totales, 3B activos | No disponible | Apache-2.0 | BF16 | Referenciado pero no localizado en HF |
| Alternativas de cuantizacion 2-bit de MoE (p. ej. GGUF Q2_K) | Variable | Limitado por VRAM | Segun modelo base | GGUF | Amplia, con llama.cpp |

No se dispone de datos verificables de rendimiento de las alternativas en la informacion proporcionada, por lo que la comparacion cuantitativa queda como no disponible.

## Limitaciones y advertencias

- El modelo base Qwen/Qwen4-35B-A3B no se ha localizado en Hugging Face, lo que impide verificar la procedencia y las capacidades reales del artefacto.
- Existe una discrepancia entre los 3.455.540.387 parametros de safetensors y los 57B totales que declara la model card; conviene tratarla como no resuelta.
- Los benchmarks proceden unicamente del autor, con muestras muy reducidas (30 tareas en HumanEval y GSM8K) y sin validacion independiente.
- El repositorio registra 0 descargas y 0 likes, lo que indica ausencia de uso comunitario y de validacion externa.
- La inferencia requiere un motor propietario (V14EngineQwen4) y kernels CUDA especificos; no hay integracion con ecosistemas estandar como vLLM, llama.cpp u Ollama.
- La cuantizacion a ~2,28 BPW puede degradar tareas distintas de las evaluadas (razonamiento multilingue, tool calling, instrucciones largas), no cubiertas en la model card.
- La licencia Apache-2.0 se hereda del modelo base declarado, pero la ausencia de ese modelo base impide confirmar la cadena de licencias.
- Riesgo de alucinacion y sesgos: no documentados por el autor.
- Idiomas soportados: no disponibles, lo que impide garantizar un rendimiento adecuado en castellano.
- El contexto maximo real depende del motor y de la KV cache Q4; no se especifica el limite nativo del transformer.

## Enlaces

- Repositorio del modelo: https://huggingface.co/albert1041/Qwen4-35B-A3B-QuinaryLUT-v14
- Modelo base declarado: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Codigo, runtime y kernels CUDA: https://github.com/AlbertCodex/quinarylut
