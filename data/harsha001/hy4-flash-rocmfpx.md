# Harsha001/Hy4-flash-ROCmFPX

## Resumen
Hy4-flash-ROCmFPX es una coleccion de cuantizaciones GGUF del modelo tencent/Hy4-flash, publicada por el usuario Harsha001 y optimizada para GPUs AMD con memoria unificada (especialmente Strix Halo, Strix Point y portatiles Ryzen AI 300). El modelo base es un transformer MoE de 220.000 millones de parametros totales, con 12.000 millones activos por token, 42 capas y 512 expertos con enrutamiento top-16; de esos 220B, 64B corresponden a una tabla de busqueda Engram que se lee fila a fila desde SSD o CPU y no consume VRAM.

El aporte principal de esta ficha es la familia de formatos ROCmIQ y ROCmFPX, que permiten ejecutar el modelo en configuraciones de 32, 64, 96 y 128 GB de memoria unificada, algo impensable con cuantizaciones convencionales de un modelo de este tamano. La cuantizacion mas agresiva (IQ1_S_ROCMIQ-E328) necesita 25,81 GB de memoria, mientras que la variante de mayor calidad (Q4_0_STRIX) requiere 84,7 GiB. El modelo esta orientado a cargas agenticas: llamadas a herramientas, function calling, tareas de shell y bases de datos, con una importance matrix construida a partir de conversaciones agenticas en ingles.

Es relevante ahora porque demuestra que un MoE de 220B puede desplegarse en hardware de consumo AMD de gama alta (128 GB unificados) o incluso en equipos de 32 GB con perdida controlada de calidad, algo que hasta hace poco requeria infraestructura de centro de datos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (arquitectura `hy_v4_flash`), 42 capas, 512 expertos, top-16 routing |
| Parametros totales | 220B (165.519.624.724 segun metadatos del Hub); 64B corresponden a la tabla Engram |
| Parametros activos | 12B por token |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | ROCmIQ1_S (1,56 bit), ROCmIQ2_XXS (2,06 bit), Q4_0_ROCMFP4, Q4_0_ROCMFP4_FAST, Q8_0_ROCMFPX |
| Idiomas soportados | No disponibles (el autor indica "English first" para la importance matrix) |
| Licencia | tencent-hy-license (license: other) |
| Formato de pesos | GGUF dividido en partes de hasta 45 GB |
| Tamano del repo | 391,9 GB |
| Modelo base | tencent/Hy4-flash |
| Vision | No incluida (el encoder de vision y el drafter DFly2 no estan presentes) |

## Arquitectura y entrenamiento
El modelo base es un transformer de mezcla de expertos con 42 capas y 512 expertos por capa, de los cuales se activan 16 por token. La peculiaridad estructural mas destacable es la tabla Engram de 64B de parametros: se consulta mediante lookups por fila (una fila por token), de modo que puede residir en SSD o CPU sin ocupar memoria de GPU. El autor indica que el modelo base fue entrenado por Tencent y que la configuracion actualizada del 26 de noviembre de 2026 elimina el redondeo fp8 de la tabla Engram y actualiza la plantilla de chat, aunque los pesos son los mismos.

Las cuantizaciones de esta ficha se generan con los formatos ROCmFPX y ROCmIQ del fork de llama.cpp mantenido por HV3002. La importance matrix se construye con texto agentico: ejecuciones de agentes de codigo, tool calls, function calling y tareas de shell y bases de datos, renderizadas con la plantilla de chat del propio modelo (incluyendo los esquemas de herramientas). Los formatos ROCmIQ2_XXS y ROCmIQ1_S son cuantizaciones con codebook y escala por tensor, decodificadas sin las grandes rejillas de busqueda de los tipos IQ estandar. La variante de 32 GB elimina los expertos menos usados por capa segun la puntuacion REAP (activacion de experto ponderada por router) sobre el mismo texto agentico: conserva 328 de 512 expertos por capa, el 80,4% del peso de enrutamiento, con la lista en el directorio `keep/`.

## Capacidades
- Generacion de texto en ingles principalmente, con soporte multilingue no documentado.
- Razonamiento y generacion de codigo, con cuantizaciones afinadas especificamente para trabajo agentico y de programacion.
- Tool calling y function calling: la importance matrix se construyo con esquemas de herramientas incluidos en la plantilla de chat.
- Soporte de agentes y razonamiento multi-paso: el autor describe el modelo como "agentic" y las cuantizaciones estan optimizadas para ese uso.
- Tareas de shell y de bases de datos, segun la composicion del texto usado para calibrar la importance matrix.
- Capacidad de ejecucion con memoria muy limitada gracias a la tabla Engram en SSD y a los formatos ROCmIQ de bajo bit.
- No incluye vision ni audio (el encoder de vision y el drafter DFly2 no estan integrados en esta publicacion).

## Casos de uso
- Agentes de codigo en local: el modelo puede gestionar ciclos de generacion y ejecucion de codigo con tool calling nativo, gracias a que las cuantizaciones se calibraron con ejecuciones de agentes de programacion y esquemas de herramientas.
- Automatizacion de tareas de shell y operaciones en bases de datos: las cuantizaciones ROCmIQ se construyeron con texto de tareas de shell y bases de datos, lo que las hace adecuadas para agentes que orquestan comandos y consultas en entornos controlados.
- Despliegue en estaciones de trabajo AMD Strix Halo de 128 GB: con Q4_0_STRIX (84,7 GiB) o Q4_0_STRIXFAST (80,4 GiB) se obtiene la mayor calidad disponible en un equipo de escritorio con memoria unificada, sin GPU de centro de datos.
- Experimentacion en portatiles Ryzen AI 300 de 32 GB: la variante IQ1_S_ROCMIQ-E328 (25,81 GB) permite ejecutar un MoE de 220B en un portatil, con KL divergence de 0,18494 frente al Q8_0 de referencia, adecuado para prototipos y pruebas de concepto.
- Servidores de inferencia en mini-PC de 64 GB o 96 GB: IQ2_XXS_ROCMIQ (45,33 GB) deja margen para contexto largo y ofrece un KL divergence de 0,10291, aceptable para cargas de agentes en produccion interna.
- Evaluacion comparativa de cuantizaciones: la tabla de calidad (KL divergence, coincidencia de top token y perplejidad) permite escoger el compromiso memoria-calidad segun el hardware disponible.
- Investigacion en formatos de cuantizacion de bajo bit: los formatos ROCmIQ y ROCmFPX, con codebook y escala por tensor, sirven como referencia para estudiar el impacto de la cuantizacion en modelos MoE de gran escala.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor si publica metricas de calidad de las cuantizaciones frente a un Q8_0 del mismo modelo, sobre conversaciones agenticas de validacion (solo tokens del asistente):

| Carpeta | KL divergence | Mismo top token | Perplejidad |
|---|---|---|---|
| IQ2_XXS_ROCMIQ (64 GB) | 0,10291 | 94,50% | 1,7852 |
| IQ1_S_ROCMIQ-E328 (32 GB) | 0,18494 | 92,02% | 1,7495 |
| IQ1_S_ROCMIQ-E360 (no publicado, comparacion) | 0,18969 | 91,25% | 1,8034 |

El autor advierte que el propio Q8_0 esta cerca del BF16 original pero no es identico, porque Hy4-flash es sensible al redondeo. La variante de 32 GB es claramente mas debil que la de 64 GB, ya que debe eliminar expertos para caber.

## Requisitos de hardware
- Memoria necesaria segun variante (memoria unificada, excluyendo la tabla Engram que se lee desde SSD o CPU):
  - IQ1_S_ROCMIQ-E328: 25,81 GB, para equipos de 32 GB.
  - IQ2_XXS_ROCMIQ: 45,33 GB, para equipos de 64 GB y 96 GB.
  - Q4_0_STRIX: 84,7 GiB, para equipos de 128 GB (recomendada).
  - Q4_0_STRIXFAST: 80,4 GiB, para equipos de 128 GB (opcion rapida).
- GPU objetivo: AMD Strix Halo (128 GB), Strix Point y portatiles Ryzen AI 300 (32/64 GB), y otras GPUs AMD con soporte ROCm/HIP o Vulkan.
- No esta pensado para GPU de consumo NVIDIA; el soporte de la arquitectura `hy_v4_flash` y de los tipos ROCmIQ/ROCmFPX esta en el fork ROCmFPX de llama.cpp (main).
- Opciones de despliegue: llama.cpp del fork ROCmFPX (compilado con `-DGGML_VULKAN=ON` o con ROCm/HIP), ejecutando `llama-server` sobre el primer archivo `-00001-of-` de cada carpeta; descarga con `hf download`.
- La tabla Engram (33 GiB en la variante Q4_0) se lee fila a fila desde SSD/CPU, por lo que no cuenta contra la memoria de GPU.
- Latencia y throughput estimados: no disponibles; el autor solicita a los usuarios que reporten resultados de `llama-bench` (pp512 / tg128) en la pestana de comunidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Hy4-flash-ROCmFPX (esta ficha) | 220B totales, 12B activos (MoE) | No disponible | tencent-hy-license | GGUF en HF, llama.cpp fork ROCmFPX | Cuantizaciones para 32-128 GB de memoria unificada AMD |
| tencent/Hy4-flash (base) | 220B totales, 12B activos | No disponible | tencent-hy-license | Pesos originales en HF | Incluye vision y drafter DFly2; requiere hardware de centro de datos |
| DeepSeek-V4.1-Flash-1214 (Strix Halo GGUF, mismo autor) | No disponible | No disponible | No disponible | GGUF en HF | Mencionado en la model card como alternativa reciente para 128 GB, sin probar aun en GPU Strix Halo |

No se dispone de datos suficientes en la informacion proporcionada para comparar rendimiento numerico con modelos de la misma categoria.

## Limitaciones y advertencias
- La cuantizacion de 32 GB elimina 184 de 512 expertos por capa y es notablemente inferior en calidad a la de 64 GB; el autor recomienda usar la variante mas grande que soporte el equipo.
- El modelo base es sensible al redondeo, segun el autor; incluso el Q8_0 de referencia difiere del BF16 original.
- La importance matrix se construyo con texto agentico en ingles; el rendimiento en otros idiomas y en tareas no agenticas (redaccion, ensayos) no esta garantizado.
- No incluye encoder de vision ni drafter DFly2, por lo que no hay capacidades multimodales ni decodificacion especulativa en esta publicacion.
- Licencia tencent-hy-license: es necesario revisar sus terminos antes de cualquier uso comercial; no es una licencia permisiva estandar.
- Requiere un fork especifico de llama.cpp (ROCmFPX) para soportar la arquitectura `hy_v4_flash` y los tipos ROCmIQ/ROCmFPX; no funciona con builds estandar de llama.cpp.
- La tabla Engram debe residir en SSD o CPU y se lee fila a fila; el rendimiento dependera de la velocidad del almacenamiento.
- Riesgo de alucinacion no cuantificado en la informacion disponible; no hay benchmarks publicados de fidelidad factual.
- El modelo es de tipo base conversacional con plantilla de chat actualizada el 26 de noviembre de 2026; mezclar plantillas antiguas puede degradar el comportamiento.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/Harsha001/Hy4-flash-ROCmFPX
- Modelo base: https://huggingface.co/tencent/Hy4-flash
- Fork ROCmFPX de llama.cpp: https://github.com/HV3002/ROCmFPX
- Pestana de comunidad (feedback y resultados de llama-bench): https://huggingface.co/Harsha001/Hy4-flash-ROCmFPX/discussions
- DeepSeek-V4.1-Flash-1214 para Strix Halo (mencionado en la model card): https://huggingface.co/Harsha001/DeepSeek-V4.1-Flash-1214-Uncensored-1-DGX-StrixHalo-GGUF
