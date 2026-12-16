# Harsha001/Hy4-flash-ROCmFPX

## Resumen

Hy4-flash ROCmFPX es una coleccion de cuantizaciones GGUF de baja precision del modelo tencent/Hy4-flash, desarrollada por el usuario Harsha001 y orientada especificamente a GPUs AMD con memoria unificada (Strix Halo, Strix Point y portatiles Ryzen AI 300). El modelo base es un transformer MoE de 220B parametros totales, de los cuales 64B corresponden a una tabla de lookup Engram, con 12B parametros activos por token, 42 capas, 512 expertos y enrutamiento top-16.

El aporte principal de esta publicacion es hacer viable la ejecucion de un modelo de 220B en maquinas con 32, 64, 96 o 128 GB de memoria unificada mediante formatos propietarios de cuantizacion (ROCmFPX y ROCmIQ) disenados para AMD, junto con una estrategia de offload de la tabla Engram a SSD. La relevancia actual radica en que permite desplegar localmente un modelo pensado para tareas agenticas y tool calling en hardware de consumo o semi-profesional AMD, sin necesidad de GPUs de datacenter.

La informacion disponible corresponde a la model card del repositorio de cuantizacion; no se incluyen datos del modelo base original mas alla de los parametros arquitectonicos citados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (arquitectura `hy_v4_flash`), 42 capas, 512 expertos, top-16 routing |
| Parametros totales | 220B (165.519.624.724 parametros en metadatos del Hub; 64B corresponden a la tabla Engram) |
| Parametros activos | 12B por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | ROCmIQ1_S (1.56 bit), ROCmIQ2_XXS (2.06 bit), Q4_0_ROCMFP4, Q4_0_ROCMFP4_FAST, Q8_0_ROCMFPX, Q4_0 (Engram) |
| Idiomas soportados | no disponible (la model card indica "English first" para la importance matrix) |
| Licencia | tencent-hy-license (licencia "other") |
| Formato de pesos | GGUF dividido en shards de hasta 45 GB |

## Arquitectura y entrenamiento

El modelo base Hy4-flash emplea una arquitectura MoE con 42 capas, 512 expertos por capa y enrutamiento top-16, con 12B parametros activos sobre un total de 220B. Una parte sustancial del modelo (64B) es una tabla de lookup Engram que se consulta por filas (una fila por token) y que, en estas cuantizaciones, se mantiene en SSD o CPU sin ocupar memoria de GPU. El modelo base incluye tambien un encoder de vision y un drafter DFly2, aunque esta publicacion es solo texto y no los incluye.

Las cuantizaciones se generaron con una importance matrix derivada de texto agentico (ejecuciones de agentes de codigo, tool calls, function calling, tareas de shell y bases de datos) renderizado con la plantilla de chat del propio modelo, incluyendo esquemas de herramientas. Se aplicaron escalas de tensor ROCmFPX y se mantuvo el token embedding en Q8_0. Para la build de 32 GB se eliminaron los expertos menos usados por capa segun la puntuacion REAP (activacion de experto ponderada por router), conservando 328 de 512 expertos por capa (80,4% del peso de enrutamiento). Los formatos ROCmIQ2_XXS y ROCmIQ1_S son cuantizaciones por codebook con escala por tensor, decodificadas sin las grandes rejillas de lookup de los tipos IQ estandar. No se dispone de informacion sobre el entrenamiento del modelo base (tokens, composicion del dataset, RLHF/DPO).

## Capacidades

- Generacion de texto en ingles prioritariamente, orientada a tareas agenticas.
- Tool calling y function calling, con importance matrix calibrada sobre esquemas de herramientas.
- Razonamiento multi-paso y flujos de agente (coding agents, tareas de shell y bases de datos).
- Generacion de codigo en contexto de pipelines agenticos.
- Ejecucion en memoria unificada AMD con offload de la tabla Engram a SSD.
- No incluye vision ni audio en esta publicacion (el encoder de vision y el drafter DFly2 no estan incluidos).
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Agentes de codigo locales: el modelo puede ejecutar bucles de tool calling sobre repositorios y terminales en una maquina Strix Halo de 64 o 128 GB, aprovechando la calibracion de la importance matrix sobre trazas de coding agents.
- Asistentes de shell en estaciones de trabajo AMD: con la build IQ2_XXS_ROCMIQ (45,33 GB) cabe en 64 GB y permite automatizar tareas de administracion y scripting sin salida a la nube.
- Automatizacion de consultas a bases de datos: el soporte de function calling y la calibracion sobre tareas de base de datos lo hacen adecuado para agentes que generan y ejecutan SQL en local.
- Orquestacion multi-paso en portatiles Ryzen AI 300 de 32 GB: la build IQ1_S_ROCMIQ-E328 (25,81 GB) permite ejecutar un MoE de 220B en hardware de consumo, con calidad reducida pero funcional para tareas de agente.
- Prototipado de agentes sin GPU de datacenter: util para investigadores que necesitan evaluar comportamiento agentico de un modelo grande antes de mover cargas a infraestructura mayor.
- Servidor local compatible con endpoints: la etiqueta `endpoints_compatible` y el uso de `llama-server` permiten exponer el modelo como API local para integrarlo en herramientas de desarrollo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card si publica metricas de calidad de cuantizacion frente a un Q8_0 del mismo modelo:

| Carpeta | Divergencia KL | Mismo token top | Perplejidad |
|---|---|---|---|
| IQ2_XXS_ROCMIQ (64 GB) | 0.10291 | 94.50% | 1.7852 |
| IQ1_S_ROCMIQ-E328 (32 GB) | 0.18494 | 92.02% | 1.7495 |
| IQ1_S_ROCMIQ-E360 (no subida) | 0.18969 | 91.25% | 1.8034 |

El autor indica que el Q8_0 esta cerca del BF16 original pero no es identico, y que la build de 32 GB es claramente mas debil que la de 64 GB porque debe descartar expertos.

## Requisitos de hardware

- Memoria necesaria por build: 25,81 GB (IQ1_S_ROCMIQ-E328, 32 GB), 45,33 GB (IQ2_XXS_ROCMIQ, 64/96 GB), 84,7 GiB (Q4_0_STRIX, 128 GB) y 80,4 GiB (Q4_0_STRIXFAST, 128 GB).
- La tabla Engram (Q4_0, 33 GiB en las builds de 128 GB) se lee por filas desde SSD o CPU y no cuenta contra la memoria de GPU.
- GPUs objetivo: AMD Strix Halo (32/64/96/128 GB), Strix Point y portatiles Ryzen AI 300; el autor menciona tambien "cualquier otra GPU AMD".
- No hay datos de compatibilidad con GPUs NVIDIA ni de VRAM dedicada convencional.
- Despliegue: fork ROCmFPX de llama.cpp (rama `main`), compilado con Vulkan o ROCm/HIP; uso de `llama-server` con `-ngl 99` y `-lm mmap`.
- Latencia y throughput: no disponibles; el autor solicita a los usuarios reportar `llama-bench` pp512 / tg128.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye comparaciones con otros modelos de la misma categoria, aunque el propio autor menciona otra publicacion suya (DeepSeek-V4.1-Flash-1214 para Strix Halo de 128 GB) que podria servir como referencia alternativa.

## Limitaciones y advertencias

- Solo texto: no incluye encoder de vision ni drafter DFly2.
- Ingles prioritario; capacidades multilingues no documentadas.
- La build de 32 GB elimina expertos y es notablemente inferior en calidad a la de 64 GB; el autor recomienda usar la build mas grande que permita el equipo.
- El modelo base es sensible al redondeo, segun la model card.
- Licencia tencent-hy-license: es necesario revisar sus terminos antes de uso comercial.
- Requiere un fork especifico de llama.cpp (ROCmFPX) con soporte para `hy_v4_flash` y los tipos ROCmIQ; no funciona con builds estandar.
- La tabla Engram depende de lecturas desde SSD, lo que puede introducir latencia adicional.
- Riesgo de alucinacion y sesgos: no documentado en la informacion disponible.
- Las builds de 32 y 64 GB son recientes y el autor pide feedback; su robustez en produccion no esta validada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Harsha001/Hy4-flash-ROCmFPX
- Modelo base: https://huggingface.co/tencent/Hy4-flash
- Fork ROCmFPX de llama.cpp: https://github.com/HarshaVardhan3002/ROCmFPX
- Discusiones / feedback: https://huggingface.co/Harsha001/Hy4-flash-ROCmFPX/discussions
- Publicacion relacionada del autor: https://huggingface.co/Harsha001/DeepSeek-V4.1-Flash-1214-Uncensored-1-DGX-StrixHalo-GGUF
