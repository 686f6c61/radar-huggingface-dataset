# hermitdave/Agnes-3.0-Qwen-RCO-2.56bpw

## Resumen

Agnes-3.0-Qwen RCO 2.56bpw es una cuantizacion mixta de precision del modelo multimodal Agnes-3.0-Qwen, desarrollado por Agnes-AI y distribuido en formato MLX por el usuario hermitdave. Se trata de un modelo de razonamiento multimodal construido sobre la arquitectura experimental `qwen4_exp`, con 180.000 millones de parametros totales, atencion hibrida (36 capas Gated-DeltaNet de atencion lineal alternadas con 12 capas de atencion completa) y 512 expertos enrutados con top-10. El checkpoint pesa 76,8 GB en disco y esta pensado para ejecutarse en Apple Silicon mediante MLX.

El modelo resuelve el problema de desplegar un modelo de 180B en hardware de consumo con memoria unificada: la cuantizacion mixta asigna 2 bits a todos los expertos enrutados y 4 bits al resto de componentes (atencion, expertos compartidos, routers, cabezas MTP y tabla PLE), logrando un bitwidth real medido de 2,5562 bits por peso. Incluye vision tower original, cabeza de prediccion multi-token (MTP) para decodificacion especulativa y una tabla de embeddings n-gram (PLE) que puede mapearse desde SSD para no residente en memoria.

Es relevante ahora porque demuestra que un MoE de 180B con capacidades multimodales puede ejecutarse en un Apple M3 Max de 64 GB con ventana de contexto verificada de 131.072 tokens, a unos 35 tokens por segundo en decodificacion, manteniendo una precision media del 85,88% en tareas zero-shot. La licencia es Qwen Community 1.0, con las restricciones comerciales que ello implica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido MoE con atencion lineal Gated-DeltaNet y atencion completa (`qwen4_exp`) |
| Parametros totales | 179.999.981.459 (180B) |
| Parametros activos | no disponible (top-10 de 512 expertos enrutados, sin cifra exacta publicada) |
| Longitud de contexto | 131.072 tokens verificados (build 2.56bpw) |
| Tipos de cuantizacion | Mixta: 2 bits (expertos enrutados), 4 bits (atencion, expertos compartidos, routers, MTP, tabla PLE); group size 64 (32 para PLE); affine |
| Idiomas soportados | no disponible |
| Licencia | Qwen Community 1.0 (`qwen-community-1.0`) |
| Formato de pesos | safetensors MLX (U32-packed), shards separados para tabla PLE |

## Arquitectura y entrenamiento

El modelo base es Agnes-3.0-Qwen, un transformer multimodal con 48 capas que alterna 36 capas de atencion lineal Gated-DeltaNet con 12 capas de atencion completa (una de cada cuatro). Incorpora 512 expertos enrutados con enrutamiento top-10, una tabla de embeddings n-gram de busqueda paralela (PLE) en la capa 1, una cabeza de prediccion multi-token (MTP) para decodificacion especulativa y el vision tower original del modelo. Esta ficha describe la cuantizacion, no el entrenamiento upstream: no se dispone de datos sobre volumen de tokens, composicion del dataset ni si hubo RLHF o DPO en la informacion proporcionada.

La cuantizacion la realiza la herramienta `rco-mlx` mediante asignacion de precision mixta guiada por sensibilidad, con RTN (round-to-nearest) y busqueda de clip por grupo, sin imatrix. El resultado medido es de 2,0562 bpw en pesos empaquetados mas 0,5 bpw en escalas y sesgos BF16 por grupo, lo que da un total real de 2,5562 bpw. La tabla PLE se almacena en 22 shards independientes para permitir memory-mapping desde SSD (opcion `qwen4_ple_ssd_offload: true` en oMLX). El autor documenta que el asignador original tenia un bug en el objetivo DP que, al corregirse, reduciria el error de reconstruccion en torno a un 6% a igual coste real, aunque los pesos distribuidos no se regeneraron.

## Capacidades

- Generacion de texto y razonamiento multimodal: el pipeline declarado es `image-text-to-text`, con vision tower original conservado.
- Razonamiento multi-paso con modo thinking (etiquetas think), desactivable en evaluacion.
- Generacion de codigo y matematicas: capacidades inferidas del modelo base Qwen subyacente; no se publican benchmarks especificos de codigo en esta ficha.
- Decodificacion especulativa mediante cabeza MTP, que acelera la generacion aceptando tokens predichos.
- Contexto largo verificado de 131.072 tokens, con coste KV de aproximadamente 32,6 KB por token.
- Soporte de tool calling y function calling: no confirmado explicitamente en la informacion disponible.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Ejecucion en Apple Silicon via MLX y servidor oMLX, con offload de la tabla PLE a SSD.

## Casos de uso

- Analisis de documentos largos con imagenes: la ventana de 131.072 tokens permite procesar informes, contratos o articulos extensos junto con figuras y tablas en una sola pasada, sin trocear el contexto.
- Asistente de investigacion local en Apple Silicon: un M3 Max de 64 GB puede mantener el modelo residente (pico de 47,5 GB con prompt de 65.536 tokens) y servir consultas con razonamiento multi-paso sin conexion a la nube.
- Procesamiento por lotes de imagenes y texto: el pipeline image-text-to-text admite clasificacion, descripcion y extraccion de informacion de capturas, diagramas o documentos escaneados.
- Prototipado de agentes con contexto largo: la decodificacion especulativa MTP y el prefill de hasta 590 tokens/s con prompts largos hacen viable iterar sobre flujos de agente en local antes de desplegar en servidor.
- Evaluacion de cuantizaciones y tecnicas de compresion: el par de builds 2,56bpw y 2,78bpw del mismo autor, con configuracion identica salvo la anchura de expertos, sirve como caso controlado para estudiar el impacto de la precision en MoE.
- Inferencia privada en estacion de trabajo: al ejecutarse enteramente en memoria unificada local, es adecuado para datos sensibles que no pueden salir del equipo, como historiales o documentacion interna.
- Generacion de codigo asistida con contexto de repositorio: el contexto de 131K tokens permite incluir varios ficheros fuente en el prompt para tareas de refactorizacion o revision, siempre que se valide la calidad real en codigo, no medida en esta ficha.

## Benchmarks y rendimiento

Precision zero-shot, 200 muestras por tarea, decodificacion greedy, thinking desactivado:

| Build | HellaSwag | ARC-Challenge | WinoGrande | MMLU | Media |
|---|---|---|---|---|---|
| agnes-2.78bpw | 92,00 | 94,50 | 73,00 | 85,50 | 86,25 |
| agnes-2.56bpw (este) | 92,00 | 93,50 | 75,50 | 82,50 | 85,88 |
| Suelo (2 bits uniformes en todos los modulos) | 15,50 | 28,00 | no alcanzado | no alcanzado | 21,75 |

Rendimiento medido en oMLX sobre Apple M3 Max (64 GB), un solo stream, generacion de 128 tokens:

| Prompt (tokens) | TTFT | TPOT | Decodificacion (tok/s) | Prefill (tok/s) | Memoria pico |
|---|---|---|---|---|---|
| 1.024 | 2,8 s | 28,1 ms | 35,8 | 371,1 | 44,72 GB |
| 8.192 | 18,7 s | 30,0 ms | 33,6 | 438,6 | 45,62 GB |
| 65.536 | 111,0 s | 27,9 ms | 36,1 | 590,4 | 47,49 GB |

No se midio la recuperacion frente a una referencia BF16 por no existir build MLX BF16 de este checkpoint.

## Requisitos de hardware

- VRAM o memoria unificada: aproximadamente 44,7 GB en reposo con prompt corto y hasta 47,5 GB con prompt de 65.536 tokens; el checkpoint en disco ocupa 76,8 GB.
- GPU recomendadas: Apple Silicon con al menos 64 GB de memoria unificada (M3 Max verificado). No hay datos de ejecucion en A100, H100 ni RTX 4090, ya que el formato es MLX y no CUDA.
- GPU de consumo: encaja en Apple M3 Max de 64 GB; no se dispone de datos para configuraciones menores. En GPUs NVIDIA no es directamente desplegable sin conversion de formato.
- Opciones de despliegue: servidor oMLX con MLX; con `qwen4_ple_ssd_offload: true` para paginar la tabla PLE desde SSD. No compatible de serie con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: TTFT de 2,8 s con 1.024 tokens de prompt y 111 s con 65.536; decodificacion estable en torno a 34-36 tok/s; prefill entre 371 y 590 tok/s segun longitud.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision media (zero-shot) | Licencia | Formato |
|---|---|---|---|---|---|
| Agnes-3.0-Qwen RCO 2.56bpw | 180B (MoE) | 131.072 | 85,88 | Qwen Community 1.0 | MLX safetensors |
| Agnes-3.0-Qwen RCO 2.78bpw | 180B (MoE) | 65.536 | 86,25 | Qwen Community 1.0 | MLX safetensors |
| Agnes-3.0-Qwen BF16 (upstream) | 180B (MoE) | no disponible | no disponible | Qwen Community 1.0 | safetensors HF (360 GB) |

No se dispone de datos de benchmarks de modelos de terceros comparables en la informacion proporcionada; la comparativa se limita a los builds del mismo autor.

## Limitaciones y advertencias

- La cuantizacion a 2 bits de todos los expertos enrutados degrada la precision frente al modelo BF16; no se ha medido la recuperacion exacta por falta de referencia MLX BF16.
- El suelo de 2 bits uniformes colapsa el modelo por debajo del azar (media 21,75), lo que evidencia que el margen de compresion es estrecho y cualquier reconfiguracion debe validarse empiricamente.
- Las diferencias entre los builds 2,56 y 2,78 bpw estan dentro del ruido de muestreo (±2,5 puntos por tarea con 200 muestras); no deben interpretarse como mejoras reales.
- La ventana de contexto verificada es de 131.072 tokens, pero el coste KV de 32,6 KB por token limita el contexto util segun la memoria disponible.
- El autor documenta un bug en el asignador de precision que no se corrigio en este artefacto; una reasignacion corregida reduciria el error de reconstruccion en torno a un 6%.
- Licencia Qwen Community 1.0: revisar las restricciones de uso comercial antes de desplegar en produccion.
- Solo ejecutable en Apple Silicon con MLX; no hay soporte CUDA ni integracion con los runners habituales (vLLM, llama.cpp, Ollama).
- Riesgo de alucinacion y sesgos del modelo base: no documentados en la informacion disponible.
- Idiomas soportados no declarados; no asumir cobertura multilingue sin validacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hermitdave/Agnes-3.0-Qwen-RCO-2.56bpw
- Modelo base upstream: https://huggingface.co/Agnes-AI/Agnes-3.0-Qwen
- Build hermano 2.78bpw: https://huggingface.co/hermitdave/Agnes-3.0-Qwen-RCO-2.78bpw
