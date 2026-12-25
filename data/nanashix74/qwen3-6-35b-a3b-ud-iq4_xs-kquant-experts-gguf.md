# nanashix74/Qwen3.6-35B-A3B-UD-IQ4_XS-Kquant-experts-GGUF

## Resumen

Qwen3.6-35B-A3B-UD-IQ4_XS-Kquant-experts-GGUF es una cuantizacion GGUF derivada del modelo Qwen3.6-35B-A3B, publicada por el usuario nanashix74. Se basa en la version UD-IQ4_XS de unsloth/Qwen3.6-35B-A3B-GGUF y modifica unicamente los tensores de expertos enrutados, sustituyendo los formatos IQ (IQ3_S en gate/up) por cuantizaciones K (Q3_K en gate/up, Q4_K en down) para aprovechar los kernels AVX2 rapidos en CPU. El modelo tiene 35.505.251.456 parametros totales, arquitectura MoE y una ventana de contexto operable de hasta 65534 tokens segun la configuracion recomendada por el autor.

El problema que resuelve es concreto: en despliegues con GPU pequena (8 GB) y MoE descargado a RAM del sistema mediante `--n-cpu-moe`, la decodificacion en CPU es el cuello de botella, y los formatos IQ se decodifican con tablas de consulta lentas en x86. Con K-quants, el autor reporta subidas de velocidad del orden del 20% en la prueba aislada y de hasta 54,7 tok/s en escritura y 90 tok/s en edicion de codigo con la configuracion completa en un portatil con RTX 4060 Laptop, i7-13650HX y 24 GB de DDR5. Ademas, la calidad medida con llama-perplexity se mantiene practicamente identica (perplejidad 4,049 frente a 4,053, divergencia KL 0,046 y 92,5% de coincidencia en el token top-1).

Es relevante ahora porque permite ejecutar un modelo MoE de ~35,5 B parametros en un portatil consumer con 8 GB de VRAM y 24 GB de RAM, con contexto de 64K, con el modelo base publicado en diciembre de 2026 y con el repositorio actualizado el 24 de diciembre de 2026. Su licencia Apache 2.0 y su compatibilidad con llama.cpp lo hacen directamente desplegable en entornos de desarrollo local. No es una tanda de pesos oficial: es un reempaquetado creado por un tercero sobre el trabajo de Unsloth.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), segun la etiqueta `moe` y el nombre del modelo base |
| Parametros totales | 35.505.251.456 |
| Parametros activos | "A3B" en el nombre del modelo base (3B activos, segun la nomenclatura Qwen); no confirmado en la model card |
| Longitud de contexto | Hasta 65534 tokens en la configuracion recomendada por el autor (`-c 65534`); 64K de contexto en todas las pruebas publicadas |
| Tipos de cuantizacion | IQ4_XS para el archivo global; tensores de expertos: Q3_K (ffn_gate_exps, ffn_up_exps, 78 tensores) y Q4_K (ffn_down_exps); KV cache en q8_0 en la config recomendada |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo unico `Qwen3.6-35B-A3B-UD-IQ4_XS-q3k-q4kdown.gguf`, 18,51 GB / 17,24 GiB) |

## Arquitectura y entrenamiento

La arquitectura es un transformer con mezcla de expertos (MoE) del modelo Qwen3.6-35B-A3B, segun las etiquetas `moe`, el nombre del modelo base y las referencias explicitas a tensores de expertos enrutados (`ffn_gate_exps`, `ffn_up_exps`, `ffn_down_exps`) y a su descarga selectiva a CPU (`--n-cpu-moe`). El autor no detalla el numero de expertos, el mecanismo de enrutamiento ni la atencion; solo indica que los expertos enrutados son los tensores modificados. La modificacion consiste en tres cambios: los 78 tensores de `ffn_gate_exps` y `ffn_up_exps` pasan de IQ3_S a Q3_K; los tensores de `ffn_down_exps` pasan a Q4_K; y el resto de tensores se copia sin cambios del archivo de Unsloth.

Sobre el entrenamiento no hay informacion en la ficha: no se indican tokens de entrenamiento, composicion del dataset, RLHF/DPO ni innovaciones de entrenamiento. La unica tecnica destacable documentada en este repositorio es la optimizacion de inferencia: conversion a K-quants para kernels AVX2, decodificacion especulativa MTP (hasta 3 tokens de borrador) combinada con n-gram drafting, jobs de muestreo en GPU (`--backend-sampling`), gestor de contexto con slots compartidos (`-np 2 -kvu`), cache en RAM desactivada (`--cache-ram 0`), balanceo de MoE en CPU para procesadores hibridos mediante un parche no fusionado de llama.cpp (PR #34600) y carga de memoria privada (`--load-mode none`). El autor advierte que el parche de balanceo solo afecta a CPUs con dos tipos de nucleo (Intel 12a-14a gen y Core Ultra), debe el mismo resultado bit a bit y aporto entre un 9% y un 12% de mejora en la version b12651 y un 29-31% en la version b13598.

## Capacidades

- Generacion de texto conversacional en ingles y otros idiomas no especificados (`pipeline_tag: text-generation`, tag `conversational`).
- Razonamiento y redaccion: el autor mide tareas de escritura ("writing") y de edicion de codigo en archivos, por lo que hay evidencia practica de generacion de codigo editable.
- Lectura de prompts largos: pruebas con prompts de 12K y 53K tokens, con velocidades de prefill de 1.159 a 1.480 tok/s en el portatil de pruebas.
- Vision: el modelo soporta entrada de imagenes mediante el proyector `Qwen3.6-35B-A3B-mmproj-F16.gguf` (0,9 GB, disponible en el repositorio de Unsloth) y llama-server con `--image-max-tokens 512`. El autor reporto 6/6 respuestas correctas sobre tres capturas de pantalla en 11-16 s por imagen.
- Decodificacion especulativa MTP (multi-token prediction) y n-gram drafting; el autor indica que MTP no altera la salida.
- Conversaciones multi-slot: con `-np 2 -kvu` se comparten slots de KV para agentes de codigo, reduciendo de 8,4 s a 0,4 s el tiempo de reanudacion de la conversacion principal.
- Etiquetas think: la model card mencionada no las detalla; no hay evidencia especifica en la informacion disponible.
- Tool calling y function calling: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente de codigo en local sobre portatil: usar llama-server con `--jinja` y el archivo GGUF permite editar archivos de codigo a 90 tok/s en el portatil de referencia, un perfil suficiente para un agente de edicion interactivo sin enviar codigo a la nube.
- Agente de codigo con conversacion larga: la configuracion `-np 2 -kvu` con dos slots compartiendo la misma KV pool evita que las peticiones secundarias del agente expulsen la conversacion principal de la cache, con un coste de reanudacion de 0,4 s en lugar de 8,4 s.
- Analisis asistido de capturas de pantalla: con el proyector `mmproj` en CPU y `--image-max-tokens 512`, el modelo lee capturas de interfaz en 11-16 s por imagen, apto para revisar errores de UI o documentar pantallas sin subir datos a servicios externos.
- Procesamiento de documentos largos en local: la ventana de 64K tokens y el prefill de 1.350-1.480 tok/s en 12K permiten resumir o consultar ficheros extensos, por ejemplo contratos o registros de codigo, en equipos sin GPU de datacenter.
- Entorno de desarrollo sin conexion o con datos sensibles: licencia Apache 2.0 y ejecucion en local permiten integrar el modelo en herramientas internas de empresas que no pueden enviar codigo propietario a APIs externas.
- Prototipado rapido de aplicaciones text-generation con llama.cpp: el archivo unico de 18,5 GB y el soporte de `endpoints_compatible` permiten arrancar un endpoint compatible con la API de chat de llama-server para pruebas de integracion en CI o demos internas.
- Evaluacion comparativa de cuantizaciones: el autor documenta la metodologia con llama-perplexity sobre 16x512 tokens y 92,5% de coincidencia top-1, util como referencia para validar cuantizaciones equivalentes antes de pasar a produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor publica en su lugar metricas de calidad aproximada y de rendimiento de inferencia, que se recogen a continuacion.

| Variante | Decodificacion | KL vs original | Top-1 identico | Perplejidad |
|---|---|---|---|---|
| Q3_K gate/up | 29,3 tok/s | 0,042 | 92,9% | 4,050 frente a 4,053 |
| + Q4_K down (este archivo) | 31,1 tok/s | 0,046 | 92,5% | 4,049 |
| + MTP drafting (2 tokens) | 42,0 tok/s | igual | igual | igual |

Rendimiento por configuracion en el portatil de pruebas (RTX 4060 Laptop 8 GB, i7-13650HX, 24 GB DDR5-4800, Windows 11, llama-server con 64K de contexto):

| Configuracion | Escritura | Edicion de codigo | Lectura 12K |
|---|---|---|---|
| Unsloth original, valores por defecto | 26,4 tok/s | 26,6 tok/s | 376 tok/s |
| + este archivo (expertos K-quant) | 35,8 tok/s | 36,6 tok/s | 379 tok/s |
| + MTP drafting (2 tokens) | 41,5 tok/s | 49,3 tok/s | 370 tok/s |
| + `-ub 2048 -b 2048` y sampling en GPU | 45,5 tok/s | 54,0 tok/s | 980 tok/s |
| + balanceo MoE en CPU (PR #34600) | 49,5 tok/s | 60,4 tok/s | 970 tok/s |
| + `-ub 3072 -b 3072`, KV q8_0 | 50,2 tok/s | 60,9 tok/s | 1.224 tok/s |
| + MTP 3 tokens y n-gram | 44,5 tok/s | 75,8 tok/s | 1.200 tok/s |
| + memoria privada (`--load-mode none`) | 50,8 tok/s | 74,5 tok/s | 1.287 tok/s |

Con llama.cpp b13598 (22 de diciembre):

| Configuracion | Escritura | Edicion de codigo | Lectura 12K |
|---|---|---|---|
| b13598 stock, `--n-cpu-moe 36` | 40,9 tok/s | 65 tok/s | 1.280-1.440 tok/s |
| b12651 + parche, `--n-cpu-moe 36` | 50,8 tok/s | 70 tok/s | 1.250-1.410 tok/s |
| b13598 + parche, `--n-cpu-moe 36` | 52,6 tok/s | 85 tok/s | 1.280-1.480 tok/s |
| b13598 + parche, `--n-cpu-moe 34` | 54,7 tok/s | 90 tok/s | 1.350-1.380 tok/s |

Notas del autor: con un prompt de 53K tokens, la configuracion `--n-cpu-moe 34` cupo en 6,95 GB de VRAM y escribio a 41,0 tok/s tras leer el prompt a 1.159 tok/s. La cache MoE nativa `--moe-cache-fit` resulto bastante mas lenta (31,7 tok/s). El muestreo en GPU por si solo y el uso de los 14 nucleos no produjeron diferencias medibles.

## Requisitos de hardware

- VRAM: 6,95 GB con `--n-cpu-moe 34`, contexto de 53K y KV cache q8_0, segun la medicion del autor; el repositorio ocupa 18,5 GB en disco y el resto de expertos reside en RAM del sistema (24 GB en el equipo de pruebas).
- GPU probada: RTX 4060 Laptop de 8 GB. El autor no proporciona pruebas con A100, H100 ni RTX 4090; la configuracion esta disenada para GPUs consumer pequenas.
- Encaje en consumer GPU: si, en el rango de 8 GB o mas de VRAM, siempre que el sistema tenga al menos 24 GB de RAM para descargar expertos (el autor advierte de que la cache de prompts en RAM por defecto de 8 GB puede tirar el servidor con un navegador abierto en 24 GB, por lo que recomienda `--cache-ram 0`).
- CPU recomendada: i7-13650HX (6P+8E) probado; con CPUs hibridas se recomienda el parche PR #34600 de llama.cpp, no fusionado aun en la fecha de la ficha, para que los nucleos rapidos asuman mas trabajo de expertos.
- Despliegue: llama.cpp / llama-server (version b13598 del 22 de diciembre de 2026 o posterior para `--n-cpu-moe 34`; usar 36 en versiones anteriores). No hay informacion sobre vLLM, Ollama o TGI para este archivo.
- Vision: proyector `Qwen3.6-35B-A3B-mmproj-F16.gguf` (0,9 GB) cargado en CPU con `--no-mmproj-offload`.
- Latencia y throughput: 54,7 tok/s de escritura, 90 tok/s de edicion de codigo y 1.350-1.380 tok/s de lectura de 12K con la configuracion final recomendada; 11-16 s por imagen con el tope de 512 tokens de imagen.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Este repositorio (Qwen3.6-35B-A3B-UD-IQ4_XS-Kquant-experts) | 35,5 B totales, A3B | 64K (config. del autor) | Apache 2.0 | GGUF en Hugging Face, llama.cpp | Expertos K-quant, optimizado para descarga MoE a CPU; 1.497 descargas |
| unsloth/Qwen3.6-35B-A3B-GGUF (UD-IQ4_XS) | 35,5 B totales, A3B | no disponible | Apache 2.0 (heredada) | GGUF en Hugging Face | Archivo de origen; mas lento en CPU con expertos en RAM segun las pruebas del autor (26,4 frente a 35,8 tok/s en escritura) |
| Qwen/Qwen3.6-35B-A3B (modelo base) | 35,5 B totales | no disponible | Apache 2.0 | Pesos originales en Hugging Face | Es el modelo de referencia; sin cuantizacion GGUF ni modificaciones de expertos |

El autor no publica comparativas con modelos de otras familias de tamano equivalente; los datos disponibles solo permiten comparar con el archivo de origen de Unsloth y con el modelo base de Qwen.

## Limitaciones y advertencias

- Perdida de calidad por cuantizacion: divergencia KL de 0,046 frente al original, 92,5% de coincidencia en el token top-1 y perplejidad 4,049 frente a 4,053. Es una cuantizacion de 4 bits con expertos en 3 y 4 bits, no un modelo de precision completa.
- Riesgo de alucinacion: no hay evaluacion especifica publicada; la cuantizacion y la falta de benchmarks no permiten cuantificarlo.
- Idiomas: la model card no declara lista de idiomas; no se puede asumir cobertura multilingue fuera de lo indicado por el modelo base.
- Dependencia de version de llama.cpp: `--n-cpu-moe 34` requiere b13598 o posterior; en versiones anteriores hay que usar 36, con menor rendimiento.
- Parche de balanceo no fusionado: el PR #34600 solo esta disponible en una rama de desarrollo; sin el, el rendimiento en CPUs hibridas cae aproximadamente un 29% en escritura y un 31% en edicion de codigo segun el autor en b13598.
- Vision limitada por VRAM: el proyector debe ejecutarse en CPU y las imagenes se truncan a 512 tokens; el autor solo probo tres capturas.
- Memoria del sistema: con 24 GB de RAM, la cache de prompts por defecto de 8 GB puede provocar caidas del servidor; usar `--cache-ram 0`.
- Repositorio de terceros: no es una publicacion oficial de Qwen ni de Unsloth; los benchmarks son mediciones del autor en un unico portatil y no han sido replicados de forma independiente.
- Licencia: Apache 2.0, sin restricciones de uso comercial conocidas; se hereda del modelo base y la model card no anade clausulas adicionales.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/nanashix74/Qwen3.6-35B-A3B-UD-IQ4_XS-Kquant-experts-GGUF
- Modelo de origen (Unsloth): https://huggingface.co/unsloth/Qwen3.6-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- PR de balanceo de MoE en CPU para CPUs hibridas: https://github.com/ggml-org/llama.cpp/pull/34600
