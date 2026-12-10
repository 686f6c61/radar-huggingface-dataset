# Me-Daniel/Qwen4-35B-A3B-15GB-GGUF

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje de arquitectura mezcla de expertos (MoE) desarrollado por el equipo Qwen (Alibaba). El modelo original cuenta con 35 mil millones de parámetros totales y 3 mil millones de parámetros activos por token, lo que lo sitúa en la categoria de modelos eficientes para inferencia. Esta ficha describe la version cuantizada publicada por el usuario Me-Daniel bajo el identificador `Me-Daniel/Qwen4-35B-A3B-15GB-GGUF`, un conjunto de archivos GGUF optimizados para llama.cpp y orientados a equipos con memoria grafica limitada (GPUs de consumo y Apple Silicon).

La particularidad de esta cuantizacion, denominada DMix por el autor, reside en que incorpora una tabla de n-gramas de 20 mil millones de parametros (11,5 GB) que llama.cpp lee desde el SSD en lugar de cargarla en memoria, mientras que las 40 capas del transformer (14,3 GB en la variante de 15 GB) se mantienen en la GPU. El autor reporta que sus archivos quedan entre un 2,7 % y un 3,6 % mas cerca del modelo original (medido en divergencia KL sobre texto no visto) que las cuantizaciones equivalentes de Unsloth con el mismo consumo de memoria grafica.

La relevancia actual del artefacto es practica: permite ejecutar un modelo MoE de 35B en GPUs de 16 GB (RTX 4060 Ti, RTX 4070, etc.) o en Macs de 24 GB con contexto de 32K, algo que las cuantizaciones convencionales no logran con la misma fidelidad. El repositorio acumula 8.764 descargas y se publico en diciembre de 2026 bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion hibrida (cada 4ª capa de atencion dispersa, el resto atencion lineal) y tabla de n-gramas externa |
| Parametros totales | 56.376.690.560 (56,4B segun safetensors del modelo base); el autor describe el modelo como 35B + tabla n-gram de 20B |
| Parametros activos | 3B (aproximado, segun denominacion A3B) |
| Longitud de contexto | 32K por defecto; hasta 64K con la variante de 12,9 GB en GPU de 16 GB |
| Tipos de cuantizacion | GGUF DMix en cuatro tamanos: IQ1_S (9,7 GB), IQ2_XS (12,9 GB), IQ2_M (15 GB), IQ4_XS (20 GB); tabla n-gram compartida de 11,5 GB |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); dos archivos por tamano: pesos GPU + tabla n-gram |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura transformer de mezcla de expertos con atencion hibrida: de las 40 capas, una de cada cuatro utiliza atencion dispersa y las 30 restantes atencion lineal, una combinacion disenada para reducir el coste computacional del contexto largo. El modelo incorpora ademas una tabla de n-gramas de 20 mil millones de parametros que actua como memoria externa consultada durante la decodificacion; en esta cuantizacion, dicha tabla reside en el SSD y se mapea en memoria, de modo que no consume VRAM.

La cuantizacion DMix se construye a partir de los tensores ajustados de Unsloth y redistribuye los bits hacia los pesos donde el autor midio mayor impacto en la fidelidad. Los detalles concretos sobre el dataset de entrenamiento del modelo base (numero de tokens, composicion, uso de RLHF o DPO) no estan disponibles en la informacion proporcionada. El autor indica que la tabla de n-gramas es identica entre sus cuatro tamanos y los archivos de Unsloth, lo que permite reutilizarla entre descargas.

## Capacidades

- Generacion de texto conversacional con modo de razonamiento (thinking mode) activado por defecto; el autor recomienda muestreo con temperatura 1.0, top-p 0.95 y top-k 20.
- Razonamiento multi-paso y resolucion de problemas de codigo: el autor reporta un 67 % de acierto en problemas de dificultad media de LiveCodeBench con la variante de 15 GB (frente al 64 % del modelo original).
- Soporte de plantillas Jinja mediante `--jinja` en llama.cpp, lo que habilita tool calling y function calling segun el formato de chat del modelo base.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- No se mencionan capacidades de vision ni audio en la informacion disponible.

## Casos de uso

- Asistente de codigo en estacion de trabajo local: con la variante de 15 GB en una GPU de 16 GB, el modelo resuelve problemas de programacion de dificultad media con un 67 % de acierto en LiveCodeBench, adecuado para autocompletado, refactorizacion y explicacion de codigo sin depender de la nube.
- Agentes autonomos con tool calling: la integracion con llama.cpp mediante `--jinja` permite definir funciones y encadenar llamadas a herramientas en flujos multi-paso, con contexto de 32K para mantener el historial de acciones.
- Procesamiento de documentos largos en Mac: con 24 GB de memoria unificada y la variante de 12,9 GB, se pueden analizar documentos de hasta 64K tokens (informes, contratos, articulos) manteniendo la tabla n-gram en SSD.
- Atencion al cliente automatizada en local: el modo conversacional y el contexto de 32K permiten gestionar dialogos multi-turno con historial extenso en hardware de consumo, sin coste por token.
- Prototipado e investigacion en Apple Silicon: la variante de 9,7 GB cabe en Macs de 16 GB, lo que facilita experimentar con un MoE de 35B en portatiles sin GPU dedicada.
- Generacion de codigo en pipelines de CI/CD: el modelo puede desplegarse con llama-server y exponer una API compatible con OpenAI (`endpoints_compatible`), integrandose en revisiones automatizadas de codigo o generacion de tests en entornos con GPU de 16-24 GB.
- Educacion y analisis de textos en espanol: aunque los idiomas soportados no estan documentados, el modelo base Qwen es multilingue; conviene validar la calidad en castellano antes de usarlo en produccion.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son los del autor sobre LiveCodeBench y divergencia KL frente al modelo original BF16:

| Metrica | DMix 9,7 GB | DMix 15 GB | Modelo original (BF16) |
|---|---|---|---|
| LiveCodeBench (problemas medios) | 51 % | 67 % | 64 % |
| Deriva KL vs. original (texto retenido) | ~2,6x la del archivo de 15 GB | referencia | 0 |
| Mejora KL vs. Unsloth equivalente | 3,2 % (vs. UD-IQ1_S) | 3,6 % (vs. UD-IQ2_M) | no aplica |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada a 32K de contexto: 9,9 GiB (9,7 GB), 13,1 GiB (12,9 GB), 15,1 GiB (15 GB), 20,0 GiB (20 GB), incluyendo pesos, cache KV y buffers.
- GPU recomendadas: RTX 3080 (10 GB) con la variante de 9,7 GB y las ultimas cuatro capas de expertos en CPU; RTX 4060 Ti / 4070 (16 GB) con 12,9 o 15 GB; RTX 4090 / A100 (24 GB+) con la variante de 20 GB.
- Apple Silicon: Mac de 16 GB con la variante de 9,7 GB; Mac de 24 GB con 12,9 o 15 GB; Mac de 32 GB con 20 GB. En Macs, el limite de memoria cableada de la GPU se puede ampliar con `sudo sysctl iogpu.wired_limit_mb=19456`.
- Despliegue: llama.cpp (version b12973 o posterior, con soporte Qwen4) mediante `llama-server`; el repositorio incluye comandos listos para cada tamano. La API es compatible con endpoints estilo OpenAI.
- Optimizaciones: flag `-ot` para mover expertos de las ultimas capas a CPU (ahorra 0,8-1,2 GiB con penalizacion de velocidad no medida); cache KV `q8_0` con `-fa on` (ahorra ~340 MiB a 32K); contexto de 16K en lugar de 32K (ahorra ~0,4 GiB).
- Latencia y throughput: no disponibles en la informacion proporcionada. El autor advierte que las primeras peticiones son mas lentas mientras el sistema cachea filas de la tabla desde el SSD.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (DMix, este repo) | 35B MoE / 3B activos + tabla 20B | 32K (64K con 12,9 GB) | Apache 2.0 | GGUF en HF | Cuantizacion optimizada para poca VRAM; +3,6 % de fidelidad KL frente a Unsloth |
| Qwen4-35B-A3B (Unsloth GGUF) | 35B MoE / 3B activos | 32K | Apache 2.0 | GGUF en HF | Referencia de comparacion del autor; misma tabla n-gram |
| Inkling 2 Mini (Me-Daniel, 8,9 GB) | no disponible | no disponible | no disponible | GGUF en HF | Alternativa recomendada por el autor para Macs de 16 GB |
| MiniCPM5-15B-A2.5B (Me-Daniel, 8,1 GB) | 15B MoE / 2,5B activos | 32K | no disponible | GGUF en HF | Alternativa recomendada para GPUs de 10 GB |

## Limitaciones y advertencias

- La variante de 9,7 GB se aleja unas 2,6 veces mas del modelo original que la de 15 GB y baja al 51 % en LiveCodeBench medio; no es adecuada para tareas de codigo exigentes.
- Las cuantizaciones de 1-2 bits pueden introducir degradaciones no medidas en tareas distintas a las evaluadas (codigo, libros, Wikipedia).
- El rendimiento con las ultimas capas de expertos en CPU no esta medido; la velocidad puede degradarse de forma significativa.
- La tabla n-gram requiere acceso a SSD y cachea filas en memoria; el arranque en frio es mas lento y `--no-mmap` cargaria los 11,5 GB en RAM.
- Los idiomas soportados no estan documentados; la calidad en castellano debe validarse antes de un despliegue en produccion.
- Riesgo de alucinacion inherente a los modelos de lenguaje, no cuantificado en la informacion disponible.
- Sesgos conocidos del modelo base: no disponibles en la informacion proporcionada.
- Licencia Apache 2.0 permite uso comercial, pero el autor de la cuantizacion no ofrece garantias sobre la fidelidad en dominios no evaluados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Me-Daniel/Qwen4-35B-A3B-15GB-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantizaciones de referencia (Unsloth): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Alternativa para Mac de 16 GB (Inkling 2 Mini): https://huggingface.co/Me-Daniel/Inkling-2-Mini-Metal-GGUF
- Alternativa para GPU de 10 GB (MiniCPM5-15B-A2.5B): https://huggingface.co/Me-Daniel/MiniCPM5-15B-A2.5B-8GB-GGUF
