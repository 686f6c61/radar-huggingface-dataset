# Comapanero/Qwen2.5-0.5B-Instruct-GGUF

## Resumen

Repositorio de cuantizaciones GGUF del modelo Qwen2.5-0.5B-Instruct, publicado por el usuario Comapanero como parte de una practica academica de Fundamentos de IA Generativa. Contiene dos ficheros: Q8_0 y Q4_K_M, generados a partir de los pesos originales en safetensors BF16 mediante llama.cpp (build b13548) y sin reentrenamiento ni ajuste fino posterior.

El modelo base, Qwen/Qwen2.5-0.5B-Instruct, es un transformer de 494 millones de parametros (0,5B) desarrollado por Alibaba Qwen, con 32.768 tokens de contexto y licencia Apache 2.0. Esta version GGUF facilita su despliegue en entornos con recursos muy limitados: CPU sin GPU, portatiles, Raspberry Pi o contenedores ligeros.

Su relevancia practica es acotada: sirve como modelo de juguete para aprender el flujo de conversion y cuantizacion, para prototipar pipelines con llama.cpp/LM Studio y para tareas triviales de generacion y clasificacion. No esta pensado para produccion seria ni para tareas que exijan razonamiento complejo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2) |
| Parametros totales | 494.032.768 (0,5B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | Q8_0 y Q4_K_M (ambas incluidas en el repo) |
| Idiomas soportados | Espanol e ingles (segun tags del repo) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (incluye tokenizador y plantilla de chat Qwen) |

Detalles adicionales de los ficheros:

| Fichero | Tipo | Tamano | Bits por peso efectivos | Tensores |
|---|---|---|---|---|
| qwen05-Q8_0.gguf | Q8_0 | 506,5 MiB (531,1 MB) | 8,50 | 290 |
| qwen05-Q4_K_M.gguf | Q4_K_M | 379,4 MiB (397,8 MB) | 6,35 | 290 |

## Arquitectura y entrenamiento

Arquitectura transformer decoder-only de la familia Qwen2, con tamano oculto de 896 y 290 tensores en el fichero GGUF. El modelo original Qwen2.5-0.5B-Instruct se entrena con datos multilingues (con enfasis en chino e ingles) y pasa por un proceso de instruccion y alineacion con preferencias humanas; la model card del repositorio no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se empleo RLHF o DPO en concreto.

La contribucion de este repositorio es exclusivamente de formato: conversion de safetensors BF16 a GGUF F16 con `convert_hf_to_gguf.py` y posterior cuantizacion con `llama-quantize` directamente desde el F16 (no desde otro cuantizado). No hay modificacion de pesos, destilacion ni fine-tuning.

Un detalle tecnico relevante: como el tamano oculto (896) no es multiplo de 256, la cuantizacion Q4_K_M requiere tensores de respaldo Q5_0 y Q8_0 en 144 de los 290 tensores. El resultado es que Q4_K_M queda en 6,35 bits por peso efectivos en lugar de los ~4,89 habituales, y solo ahorra un 25 % respecto a Q8_0. Composicion de tensores:

| Tipo de tensor | Q8_0 | Q4_K_M |
|---|---|---|
| Q8_0 | 169 | 13 |
| Q6_K | - | 12 |
| Q5_0 | - | 132 |
| Q4_K | - | 12 |
| F32 (sesgos y normalizaciones) | 121 | 121 |

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla de chat Qwen incluida en el GGUF.
- Instrucciones basicas en espanol e ingles.
- Operaciones aritmeticas simples y preguntas de cultura general (verificado en la bateria de pruebas del autor: 7/8 aciertos).
- Generacion y correccion basica de codigo Python (con fallos observados en instrucciones estrictas).
- Produccion de JSON y estructuras sencillas.
- Traduccion basica entre espanol e ingles.
- Resumen de textos cortos.
- Soporte de tool calling, agentes y modo thinking: no disponible en la informacion proporcionada (el modelo base Qwen2.5-0.5B-Instruct tiene soporte limitado de function calling, pero este repositorio no lo documenta ni lo valida).
- Capacidades de vision o audio: no disponibles (modelo solo texto).

## Casos de uso

- Aprendizaje del flujo de cuantizacion GGUF: el repositorio documenta paso a paso los comandos (`hf download`, `convert_hf_to_gguf.py`, `llama-quantize`) y la inspeccion con la libreria `gguf`, por lo que sirve como material didactico reproducible.
- Prototipado local en CPU sin GPU: con 379 MiB en disco y 40,6 tokens/s en un Intel Core Ultra 7 255H, permite levantar un endpoint compatible con OpenAI via `llama-server` o LM Studio en cualquier portatil.
- Clasificacion y etiquetado de textos cortos: tareas de enrutado simple, deteccion de intencion o extraccion de campos en JSON, donde el contexto de 32k no se aprovecha pero la latencia es minima.
- Generacion de respuestas en asistentes de bajo coste: bots internos o demos academicas donde el coste por token importa mas que la calidad.
- Traduccion y resumen de parrafos breves en espanol-ingles: util como primer paso en pipelines de preprocesado antes de pasar a un modelo mayor.
- Pruebas de integracion de servidores de inferencia: validar `llama.cpp`, LM Studio o un contenedor con `llama-server` antes de desplegar modelos de mayor tamano en produccion.
- Educacion y talleres: ilustrar diferencias reales entre Q8_0 y Q4_K_M en tamano, velocidad y calidad con un caso reproducible y barato.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor aporta una bateria propia de ocho preguntas ejecutada en CPU (Intel Core Ultra 7 255H, 32 GB RAM, Windows 10 Pro, LM Studio, temperatura 0, maximo 200 tokens):

| Version | Tamano en disco | Aciertos | Velocidad media | RAM ocupada |
|---|---|---|---|---|
| Q8_0 | 506,5 MiB | 7/8 | 35,5 tokens/s | No medida |
| Q4_K_M | 379,4 MiB | 7/8 | 40,6 tokens/s | No medida |

Prueba aislada con la pregunta "¿Cuanto es 5 x 5?":

| Version | Respuesta | Velocidad |
|---|---|---|
| Q8_0 | Correcta (25) | 48,23 tokens/s |
| Q4_K_M | Correcta (25) | 53,82 tokens/s |

Ambas versiones fallaron la pregunta de correccion de codigo: Q8_0 devolvio `def area` y Q4_K_M `def calcular_area` en lugar de conservar el nombre `area` solicitado. El autor advierte que la bateria comprueba palabras esperadas y no evalua semanticamente, que se hizo una sola ejecucion por version y en un unico equipo con CPU, por lo que los datos son orientativos y no concluyentes.

## Requisitos de hardware

- VRAM estimada para inferencia: no requiere GPU; en CPU basta con ~1 GB de RAM libre para Q8_0 y ~0,8 GB para Q4_K_M, mas el overhead del runtime.
- GPU recomendadas: no aplica; cualquier GPU consumer con >= 1 GB de VRAM puede cargarlo, pero el modelo es tan pequeno que la ganancia frente a CPU es marginal.
- Cabe en cualquier GPU consumer (GTX 1050, RTX 3050, integradas Intel/AMD) y en dispositivos tipo Raspberry Pi 4/5 con 2 GB o mas de RAM.
- Opciones de despliegue: llama.cpp (`llama-server -m qwen05-Q4_K_M.gguf`), LM Studio (`lms import` + `lms load` + `lms server start`), Ollama (importando el GGUF), y cualquier runtime compatible con GGUF (koboldcpp, text-generation-webui).
- Latencia y throughput estimados: 35,5-48,2 tokens/s en Q8_0 y 40,6-53,8 tokens/s en Q4_K_M sobre Intel Core Ultra 7 255H en CPU; no hay mediciones en GPU ni en red.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Comapanero/Qwen2.5-0.5B-Instruct-GGUF (este) | 0,5B | 32.768 | Apache 2.0 | GGUF (Q8_0, Q4_K_M) | Cuantizacion academica de Qwen2.5-0.5B-Instruct |
| Qwen/Qwen2.5-0.5B-Instruct | 0,5B | 32.768 | Apache 2.0 | safetensors (BF16) | Modelo base oficial, sin cuantizar |
| Qwen/Qwen2.5-0.5B-Instruct-GGUF (oficial) | 0,5B | 32.768 | Apache 2.0 | GGUF (multiples cuantizaciones) | Version oficial con mas opciones de cuantizacion |
| Llama 3.2 1B Instruct | 1,2B | 128.000 | Llama 3.2 Community License | GGUF, safetensors | Mas capacidad pero licencia restrictiva y mayor tamano |
| SmolLM2-135M-Instruct | 0,135B | 8.192 | Apache 2.0 | GGUF, safetensors | Alternativa aun mas ligera, menor calidad |

## Limitaciones y advertencias

- Con 0,5B de parametros, el modelo alucina con frecuencia, falla en calculos y codigo, y no sigue bien instrucciones complejas; el propio autor lo advierte y senala que ocurre tambien con el modelo sin cuantizar.
- La cuantizacion Q4_K_M no es una Q4_K_M tipica: por el tamano oculto de 896 necesita tensores Q5_0 y Q8_0 de respaldo, lo que eleva su tamano a 6,35 bits por peso efectivos y reduce el ahorro frente a Q8_0 a un ~25 %.
- Las pruebas de rendimiento son muy limitadas: una sola ejecucion por version, un unico equipo, solo CPU y una bateria de ocho preguntas. No sirven para estimar rendimiento en produccion, en GPU ni con concurrencia.
- El repo no documenta el proceso de entrenamiento del modelo base, ni datos de sesgo, ni evaluaciones de seguridad.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte; es un trabajo academico sin mantenimiento declarado.
- La fecha de creacion del repo (2026-12-21) y el contexto de practica academica sugieren que no habra actualizaciones; el modelo base Qwen2.5 esta congelado en su version original.
- El soporte multilingue se limita a espanol e ingles segun los tags; no hay evidencia de calidad en otros idiomas.
- No se ha validado tool calling ni comportamiento agentico; no debe asumirse que funcione en esos escenarios.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Comapanero/Qwen2.5-0.5B-Instruct-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- LM Studio: https://lmstudio.ai/
- Documentacion de Qwen2.5: https://qwen.readthedocs.io/
