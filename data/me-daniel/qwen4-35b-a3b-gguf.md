# Me-Daniel/Qwen4-35B-A3B-GGUF

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje de tipo mezcla de expertos (MoE) desarrollado por el equipo Qwen (Alibaba). Segun la model card del cuantizador, cuenta con 35B parametros totales, de los cuales 3B estan activos por token, e incorpora una tabla de n-gramas de 20B parametros que llama.cpp lee desde el SSD. El dato de safetensors del repositorio indica 56.376.690.560 parametros reales, cifra que incluye dicha tabla auxiliar. La ficha que nos ocupa es una cuantizacion GGUF publicada por el usuario Me-Daniel bajo el nombre DMix, pensada para ejecutarse en Macs con Apple Silicon y en GPUs NVIDIA de gama consumer.

El problema que resuelve esta publicacion concreta es el de hacer viable un modelo MoE de gran tamano en equipos con 10, 16, 24 o 32 GB de memoria grafica. Para ello ofrece cuatro tamanos (9,7 GB, 12,9 GB, 15 GB y 20 GB) que, segun el autor, igualan el consumo de memoria de las cuantizaciones equivalentes de Unsloth pero se mantienen entre un 2,7 % y un 3,6 % mas cerca del modelo original en texto reservado, medido por divergencia KL. La tabla de n-gramas (11,5 GB) se distribuye como archivo aparte e identica para todos los tamanos, y se mapea desde disco.

La relevancia actual radica en que permite desplegar localmente un modelo con modo de razonamiento (thinking) y contexto de hasta 64K en hardware de consumo, algo reservado hasta hace poco a GPUs profesionales. La licencia es Apache 2.0, lo que facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion hibrida (una capa de atencion dispersa cada cuatro, el resto atencion lineal) y tabla de n-gramas auxiliar de 20B parametros |
| Parametros totales | 56.376.690.560 (safetensors del repo; incluye la tabla de n-gramas de 20B) |
| Parametros activos | 3B por token |
| Longitud de contexto | 32K por defecto; 64K documentado en configuraciones de 12,9 GB y superiores |
| Tipos de cuantizacion | GGUF DMix-IQ1_S (9,7 GB), DMix-IQ2_XS (12,9 GB), DMix-IQ2_M (15 GB), DMix-IQ4_XS (20 GB); tabla de n-gramas en archivo aparte de 11,5 GB |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), con safetensors disponibles en el modelo base |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura de mezcla de expertos con 35B parametros totales y 3B activos. La model card del cuantizador describe 40 capas, de las cuales cada cuarta es de atencion dispersa y las otras 30 de atencion lineal, un diseno hibrido que reduce el coste computacional del mecanismo de atencion en contextos largos. La tabla de n-gramas de 20B parametros actua como componente auxiliar que llama.cpp lee desde el SSD mediante memory mapping, de modo que no ocupa VRAM de forma permanente.

Sobre el entrenamiento del modelo base no se proporciona informacion en la documentacion disponible: no se detallan el numero de tokens, la composicion del dataset ni si hubo fases de RLHF o DPO. La publicacion de Me-Daniel se limita a describir el proceso de cuantizacion: parte de los tensores ajustados de Unsloth y redistribuye los bits segun mediciones propias de impacto, una mezcla que denomina DMix. La innovacion tecnica destacable de esta ficha es la separacion entre pesos en GPU y tabla de n-gramas en disco, junto con la posibilidad de desplazar a CPU los expertos de las ultimas cuatro capas mediante el flag `-ot` para ahorrar entre 0,8 y 1,2 GiB de VRAM.

## Capacidades

- Generacion de texto conversacional en modo chat, con plantilla Jinja (`--jinja`) para el formateo de turnos.
- Modo de razonamiento (thinking) activado por defecto, con muestreo recomendado por Qwen: temperatura 1.0, top-p 0.95 y top-k 20.
- Razonamiento de varios pasos y resolucion de problemas de codigo: en LiveCodeBench, la version de 15 GB resuelve el 67 % de los problemas medios, frente al 64 % del original y el 51 % de la version de 9,7 GB.
- Contexto largo de hasta 32K por defecto y 64K en configuraciones con memoria suficiente.
- Soporte de tool calling y function calling a traves del servidor de llama.cpp con plantilla Jinja, segun los tags del repositorio (endpoints_compatible).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Vision y audio: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente de codigo en local para desarrolladores con GPU de 16 o 24 GB: el archivo DMix-IQ2_M de 15 GB ofrece un 67 % de acierto en problemas medios de LiveCodeBench, adecuado para autocompletado, revision de parches y explicacion de errores sin enviar codigo a servicios externos.
- Razonamiento sobre documentacion larga: con 32K de contexto y atencion lineal en la mayoria de capas, el modelo puede procesar manuales tecnicos o expedientes completos en una sola pasada, manteniendo el coste de atencion acotado.
- Despliegue en portatiles Apple Silicon de 16 o 24 GB: los archivos de 9,7 GB y 15 GB caben en la memoria unificada con el limite de GPU ajustado mediante `sysctl iogpu.wired_limit_mb`, lo que permite trabajar con el modelo sin conexion.
- Automatizacion de agentes con tool calling: el servidor de llama.cpp expone endpoints compatibles con la API de OpenAI, de modo que el modelo puede integrarse en pipelines de agentes que invocan funciones externas (busqueda, calculo, acceso a bases de datos).
- Generacion aumentada por recuperacion (RAG) en entornos con requisitos de privacidad: al ejecutarse integramente en local con licencia Apache 2.0, es apto para sectores regulados que no pueden usar APIs en la nube.
- Prototipado rapido en GPUs de 10 GB: el archivo DMix-IQ1_S con los expertos de las ultimas cuatro capas en CPU permite probar el modelo en una RTX 3080, aunque con menor fidelidad respecto al original.
- Educacion e investigacion: la separacion entre pesos y tabla de n-gramas en disco facilita experimentos sobre cuantizacion y sobre el impacto de la tabla auxiliar en la calidad, con metricas de divergencia KL publicadas.

## Benchmarks y rendimiento

| Metrica | DMix-IQ1_S (9,7 GB) | DMix-IQ2_M (15 GB) | Modelo original (BF16) |
|---|---|---|---|
| LiveCodeBench, problemas medios | 51 % | 67 % | 64 % |
| Divergencia KL frente al original | ~2,6 veces la del archivo de 15 GB | referencia de la comparativa | 0 |
| Mejora KL frente a Unsloth equivalente | 3,2 % menos | 3,6 % menos | no aplica |

El autor reporta ademas mejoras de divergencia KL del 3,2 % para el archivo de 12,9 GB frente a UD-IQ2_XS y del 2,7 % para el de 20 GB frente a UD-IQ4_XS, con intervalos de confianza del 95 %. No se han publicado resultados de MMLU, GSM8K ni HumanEval en la informacion disponible.

## Requisitos de hardware

- VRAM estimada a 32K de contexto: 9,9 GiB (9,7 GB), 13,1 GiB (12,9 GB), 15,1 GiB (15 GB) y 20,0 GiB (20 GB), incluyendo pesos, cache KV y buffers.
- GPUs recomendadas: RTX 3080 (10 GB) con el archivo de 9,7 GB y expertos en CPU; RTX 4080/4090 o equivalentes de 16 GB con los archivos de 12,9 o 15 GB; GPUs de 24 GB (RTX 3090/4090, A10G) con el archivo de 20 GB.
- Cabe en GPU consumer: si, en RTX 3080, 4080, 4090 y en Macs de 16, 24 y 32 GB de memoria unificada.
- Opciones de despliegue: llama.cpp (b12973 o posterior, imprescindible para soporte de Qwen4) mediante `llama-server`; no se mencionan vLLM, TGI ni Ollama en la informacion disponible.
- Ajustes de memoria: `-ot` para mover expertos a CPU (ahorra 0,8-1,2 GiB), contexto de 16K en lugar de 32K (ahorra 0,4 GiB) y cache KV `q8_0` con `-fa on -ctk q8_0 -ctv q8_0` (ahorra unos 340 MiB).
- Latencia y throughput: no disponibles; el autor indica que mover expertos a CPU ralentiza el modelo en una cantidad no medida y que las primeras peticiones son mas lentas mientras se cachean filas de la tabla desde el SSD.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (DMix, esta ficha) | 35B totales / 3B activos (+20B tabla) | 32K-64K | Apache 2.0 | GGUF en HF | Cuatro tamanos, tabla n-gramas en SSD |
| Qwen4-35B-A3B (Unsloth GGUF) | 35B totales / 3B activos | 32K-64K | Apache 2.0 | GGUF en HF | Referencia de comparacion; el autor reporta peor KL a igual memoria |
| Inkling 2 Mini (Me-Daniel) | no disponible | no disponible | no disponible | GGUF en HF | Alternativa de 8,9 GB para Macs de 16 GB |
| MiniCPM5-15B-A2.5B (Me-Daniel) | 15B totales / 2,5B activos | no disponible | no disponible | GGUF en HF | Alternativa de 8,1 GB para GPUs de 10 GB |

## Limitaciones y advertencias

- El archivo de 9,7 GB se aleja unas 2,6 veces mas del modelo original que el de 15 GB y baja al 51 % en LiveCodeBench medio; para tareas de codigo conviene usar el de 15 GB o superior si la memoria lo permite.
- Los tamanos de 15 GB y 20 GB dejan muy poco margen de VRAM en GPUs de 16 y 24 GB respectivamente, especialmente con varios monitores conectados.
- La tabla de n-gramas requiere acceso a disco y aumenta la latencia de las primeras peticiones mientras se cachea; desactivar el memory mapping (`--no-mmap`) cargaria los 11,5 GB en RAM.
- Mover expertos a CPU con `-ot` reduce la VRAM pero ralentiza la inferencia en una magnitud no cuantificada por el autor.
- No se dispone de informacion sobre sesgos, tasas de alucinacion ni cobertura idiomatica del modelo base.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y sus pesos originales deben verificarse por separado; esta ficha solo cubre la cuantizacion.
- Requiere llama.cpp b12973 o posterior; versiones anteriores no soportan Qwen4 y fallaran al cargar el modelo.
- El modo thinking esta activado por defecto y aumenta el consumo de tokens; debe considerarse en el dimensionamiento de la cache KV y en los costes de inferencia.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Me-Daniel/Qwen4-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantizaciones de referencia de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Alternativa para 16 GB Mac (Inkling 2 Mini): https://huggingface.co/Me-Daniel/Inkling-2-Mini-Metal-GGUF
- Alternativa para 10 GB GPU (MiniCPM5-15B-A2.5B): https://huggingface.co/Me-Daniel/MiniCPM5-15B-A2.5B-8GB-GGUF
