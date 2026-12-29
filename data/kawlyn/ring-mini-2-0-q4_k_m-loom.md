# Kawlyn/ring-mini-2.0-q4_k_m-loom

## Resumen

Ring-mini-2.0 es un modelo de razonamiento de tipo Mixture of Experts (MoE) desarrollado por Ant Group (inclusionAI), con 16 000 millones de parametros totales y solo 1400 millones activos por token. Emplea la arquitectura BailingMoE2 con 256 expertos, enrutamiento sigmoid+bias top-4 en 8 grupos, un experto compartido y una capa densa inicial, lo que permite ejecutar un modelo de 16B con el coste computacional de uno de 1.4B.

La ficha corresponde a un bundle de cuantizacion Q4_K_M en formato HRX Loom (v0.3.0) publicado por Kawlyn, orientado a servidores Lemonade Server sobre GPUs AMD RDNA4 (gfx1201) y RDNA3 (gfx1103). El bundle no almacena pesos GGUF propios: fija mediante `model.json.lock` el GGUF `Ring-mini-2.0-Q4_K_M.gguf` (9.23 GiB) del repositorio `inclusionAI/Ring-mini-2.0-GGUF`.

Su relevancia actual reside en que demuestra inferencia de un MoE de razonamiento de 16B en GPUs de consumo AMD con cuantizacion de 4 bits, con velocidades de decodificacion de 285-292 tok/s en una RX 9070 XT y 44 tok/s en la iGPU Radeon 780M.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BailingMoE2 (transformer MoE), partial RoPE 64/128, 256 expertos, top-4 en 8 grupos, 1 experto compartido, 1 capa densa inicial |
| Parametros totales | 16B |
| Parametros activos | 1.4B |
| Longitud de contexto | 32 768 tokens (perfil `chat-16gb`, rows=4); 8192 tokens (perfil `chat-8gb`, rows=1) |
| Tipos de cuantizacion | Q4_K_M (unica incluida en este bundle) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | HRX Loom (bundle con kernels `@rdna4` gfx12-generic y `@rdna3` gfx11-generic); pesos GGUF referenciados externamente (`Ring-mini-2.0-Q4_K_M.gguf`, 9.23 GiB) |

## Arquitectura y entrenamiento

Ring-mini-2.0 se basa en BailingMoE2, una arquitectura de mezcla de expertos con 256 expertos enrutados mediante sigmoid+bias top-4 sobre 8 grupos, un experto compartido y una capa densa inicial. El modelo activa 1.4B de sus 16B parametros por token, lo que reduce drasticamente el coste de inferencia frente a un transformer denso equivalente. Usa RoPE parcial con dimensiones 64/128 y esta orientado a tareas de razonamiento, segun indican las etiquetas `reasoning` y la variante "Thinking" del bundle.

El bundle publicado por Kawlyn no entrena el modelo: reempaqueta el GGUF Q4_K_M oficial de inclusionAI en el formato HRX Loom v0.3.0, con kernels especificos para RDNA4 y RDNA3 (Wave32) y dos perfiles de memoria (16 GB a 32K de contexto y 8 GB a 8K). No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, composicion del dataset ni si se aplico RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento en modo "thinking" (etiquetas think), orientado a problemas de varios pasos.
- Generacion de codigo, segun los benchmarks de decodificacion de "Code" publicados en el bundle.
- Razonamiento matematico y de logica, coherente con la categoria de modelo de razonamiento.
- Ejecucion en GPUs AMD de consumo mediante Lemonade Server y kernels Loom nativos para RDNA3 y RDNA4.
- Perfiles de contexto ajustables: 32K con 16 GB de VRAM o 8K con 8 GB.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Vision, audio u otras modalidades: no disponibles.

## Casos de uso

- Razonamiento local en estacion de trabajo con GPU AMD: el modelo puede resolver problemas de varios pasos en una RX 9070 XT con 12.18 GiB de VRAM pico y 285-292 tok/s de decodificacion, sin depender de la nube.
- Asistente de codigo en IDE sobre hardware de consumo: con 292.3 tok/s en decodificacion de codigo, es viable la generacion interactiva de funciones y parches en un flujo de desarrollo local.
- Prototipado de agentes de razonamiento en iGPU: el perfil `chat-8gb` a 8K de contexto permite ejecutar el modelo en una Radeon 780M a 44 tok/s, adecuado para pruebas de pipelines de razonamiento sin GPU dedicada.
- Procesamiento de documentos largos: el perfil de 32K de contexto permite resumir o analizar contratos, informes o articulos extensos en una sola pasada.
- Servidor de inferencia privado en infraestructura AMD: con Lemonade Server y kernels Loom, se puede desplegar un endpoint interno de generacion de texto con 14 320-16 976 tok/s de prefill a 1K/8K.
- Evaluacion de modelos MoE en entornos de investigacion: la combinacion de 16B totales y 1.4B activos permite estudiar el comportamiento de enrutamiento y razonamiento con requisitos de memoria de 9.23 GiB en disco y 12.18 GiB de VRAM.
- Generacion de texto por lotes con eficiencia energetica: en Vulkan sobre RX 9070 XT se alcanzan 2.804 tok/s/W a 89.1 W, util para cargas sostenidas en entornos con restricciones de consumo.

## Benchmarks y rendimiento

Datos publicados en el bundle (Lemonade Server 2026.51.5, cuantizacion Q4_K_M):

| Metrica | RX 9070 XT · Loom v0.3.0 | RX 9070 XT · ROCm b12973 | RX 9070 XT · Vulkan0 | Radeon 780M iGPU · Vulkan1 |
|---|---:|---:|---:|---:|
| Carga en frio | 1.67 s | 5.83 s | 6.03 s | 8.94 s |
| Decodificacion ensayo / codigo | 285.6 / 292.3 tok/s | 197.3 / 229.4 tok/s | 258.9 / 261.2 tok/s | 44.0 / 44.7 tok/s |
| Prefill 1K / 8K | 14 320 / 16 976 tok/s | 9 922 / 10 277 tok/s | 7 051 / 8 477 tok/s | 1173 tok/s (1K) |
| Eficiencia energetica | 1.218 tok/s/W (218.6 W) | 1.289 tok/s/W (163.4 W) | 2.804 tok/s/W (89.1 W) | no disponible (APU) |
| VRAM pico | 12.18 GiB | 12.50 GiB | 12.11 GiB | no disponible (GTT+UMA) |

No se han publicado en la informacion disponible resultados de benchmarks academicos (MMLU, HumanEval, GSM8K u otros) para el modelo base.

## Requisitos de hardware

- VRAM estimada: 12.18 GiB pico en el perfil `chat-16gb` (32K de contexto, rows=4) con Q4_K_M; el perfil `chat-8gb` (8K de contexto, rows=1) esta pensado para GPUs de 8 GB.
- Pesos en disco: 9.23 GiB para el GGUF Q4_K_M referenciado.
- GPU recomendadas: AMD Radeon RX 9070 XT (RDNA4, gfx1201) para el perfil de 16 GB; GPUs RDNA3 (gfx1103) con al menos 8-16 GB segun perfil.
- iGPU: Radeon 780M con Vulkan funciona a 44 tok/s de decodificacion y 1173 tok/s de prefill a 1K, usando GTT+UMA.
- Opciones de despliegue: Lemonade Server (`lemonade pull Kawlyn/ring-mini-2.0-q4_k_m-loom`), con kernels Loom v0.3.0 para RDNA4 y RDNA3; el GGUF subyacente es compatible con llama.cpp y servidores GGUF, aunque los kernels Loom son especificos de AMD.
- Latencia y throughput: carga en frio de 1.67 s en RX 9070 XT con Loom; 285.6 tok/s en ensayo y 292.3 tok/s en codigo; prefill de 14 320-16 976 tok/s.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Ring-mini-2.0 (Q4_K_M, bundle Loom) | 16B / 1.4B | 32K (perfil 16 GB) o 8K (perfil 8 GB) | MIT | Hugging Face (bundle Kawlyn y GGUF inclusionAI) |
| inclusionAI/Ring-mini-2.0 (base) | 16B / 1.4B | no disponible en esta ficha | MIT | Hugging Face |
| Modelos MoE de ~16B con ~1-2B activos (familia Qwen MoE, Mixtral 8x7B, etc.) | 14-47B / 1-13B | 32K-128K segun modelo | variable (Apache 2.0, MIT, etc.) | Hugging Face |

No se dispone en la informacion proporcionada de datos comparativos de rendimiento frente a alternativas concretas; la comparativa se limita a parametros, contexto, licencia y disponibilidad.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; al ser un modelo de Ant Group entrenado con datos no especificados, cabe esperar sesgos linguisticos y culturales no documentados.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; los modelos de razonamiento con modo thinking pueden generar cadenas de razonamiento plausibles pero incorrectas.
- Limitaciones de contexto: el contexto maximo documentado en el bundle es de 32K tokens en el perfil de 16 GB y 8K en el de 8 GB; superar esos limites degrada el rendimiento o falla.
- Idiomas: no se documenta la lista de idiomas soportados, por lo que no se garantiza un rendimiento uniforme fuera del chino y el ingles.
- Restricciones de licencia: MIT, permisiva para uso comercial, pero el bundle depende del GGUF de inclusionAI y de kernels Loom; conviene verificar las licencias de esos componentes.
- Dependencia de hardware AMD: los kernels Loom son especificos de RDNA3 y RDNA4; en otras GPUs habria que usar el GGUF directamente con llama.cpp u otro runtime.
- El repositorio no contiene pesos: requiere descargar el GGUF externo fijado por `model.json.lock` (commit `e058bacd93ac6566889f6cc810f35cdbc2500e3a`), lo que introduce una dependencia de disponibilidad de ese artefacto.
- Adopcion muy baja (19 descargas, 0 likes en el momento de la consulta): el bundle es reciente y no cuenta con validacion comunitaria extensa.

## Enlaces

- Bundle en Hugging Face: https://huggingface.co/Kawlyn/ring-mini-2.0-q4_k_m-loom
- Modelo base: https://huggingface.co/inclusionAI/Ring-mini-2.0
- GGUF referenciado: https://huggingface.co/inclusionAI/Ring-mini-2.0-GGUF
- Dashboard de benchmarks RX 9070 XT: https://kawlyn.github.io/rx9070xt-loom-models/
- Comparativa multi-GPU / iGPU: https://kawlyn.github.io/rx9070xt-loom-models/multi-gpu.html
- Repositorio GitHub: https://github.com/kawlyn/rx9070xt-loom-models
