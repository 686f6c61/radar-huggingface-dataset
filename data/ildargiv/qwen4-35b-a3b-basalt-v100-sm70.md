# ildargiv/Qwen4-35B-A3B-Basalt-v100-sm70

## Resumen

Qwen4-35B-A3B-Basalt-v100-sm70 es un artefacto de inferencia empaquetado en formato `.basalt` para el modelo Qwen4-35B-A3B, un transformer de tipo mixture-of-experts (MoE) desarrollado originalmente por el equipo Qwen. El pack lo publica el usuario ildargiv y su proposito no es ofrecer un modelo nuevo, sino un artefacto listo para ejecutar el modelo base sobre GPUs NVIDIA Tesla V100 (arquitectura Volta, `sm_70`), que no estan soportadas por los motores de inferencia modernos habituales.

El modelo base Qwen4-35B-A3B cuenta con 35 mil millones de parametros totales y aproximadamente 3 mil millones activos por token, lo que lo situa en la categoria de MoE eficientes. El pack parte de la cuantizacion `UD-IQ4_XS` del repositorio `unsloth/Qwen4-35B-A3B-GGUF` y la convierte al formato propietario de Basalt mediante la herramienta `convert.py` del fork `lapilli-v100`, con correcciones especificas para la geometria de Qwen4 (division de las conexiones hiperconectadas fusionadas).

La relevancia de este artefacto es practica: permite ejecutar un modelo de 35B con cuantizacion agresiva en una unica V100 de 16 GB, apoyandose en `mmap` de expertos desde SSD. El autor reporta velocidades de decodificacion de 78-82 tok/s y prefill de 2652-3212 tok/s en su hardware de referencia, con una tasa de acierto de cache de expertos del 98,7 %.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mixture-of-experts (MoE); detalles internos del modelo base no disponibles en la informacion proporcionada |
| Parametros totales | 35B (segun el nombre del modelo) |
| Parametros activos | 3B (segun el nombre del modelo) |
| Longitud de contexto | 8192 tokens en la configuracion de ejemplo; 16384 con `--prefill 4096`; 32768 no cabe en V100 de 16 GB |
| Tipos de cuantizacion | UD-IQ4_XS (unica incluida en el pack) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (pesos); motor Basalt/lapilli-v100 bajo licencia MIT |
| Formato de pesos | `.basalt` (30,94 GiB); origen GGUF `UD-IQ4_XS` |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con capas mixture-of-experts: 35B parametros totales con aproximadamente 3B activos por token, lo que reduce el coste computacional por token a costa de requerir almacenar todos los expertos en memoria o en disco. La model card del pack menciona correcciones de geometria especificas de Qwen4 en el conversor, en concreto la division de las conexiones hiperconectadas fusionadas (`hc_*_down_inject` -> down + inject), lo que sugiere que el modelo base incorpora algun tipo de conexion residual o hiperconexion fusionada en sus capas.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base; estos datos no aparecen en la informacion proporcionada. El pack en si no introduce entrenamiento adicional: es una conversion de pesos. La innovacion tecnica del artefacto es la compatibilidad con Volta (`sm_70`), incluyendo cuantizacion KV a int8, `mmap` de expertos desde SSD con reserva de VRAM configurable y soporte de prefill por bloques (`--prefill 4096`) para prompts largos en GPUs de 16 GB. No incluye drafter MTP, por lo que la decodificacion especulativa no esta disponible en este fichero.

## Capacidades

- Generacion de texto en modo conversacional, estructurado y prosa, segun las pruebas de rendimiento del autor (decode conv, decode struct, decode prose).
- Razonamiento y generacion de codigo: capacidades heredadas del modelo base Qwen4-35B-A3B; no se detallan en la informacion proporcionada.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Capacidades especiales (modo thinking, vision, audio): el conversor se ejecuta con `--no-vision`, lo que indica que el pack descarta la torre de vision del modelo base; no se confirman otras capacidades especiales.
- Inferencia local en GPUs Volta con `mmap` de expertos y KV cache en int8.

## Casos de uso

- Despliegue de un LLM de 35B en infraestructura Volta existente: organizaciones con servidores V100 que no pueden migrar a Ampere o Hopper pueden ejecutar Qwen4-35B-A3B con este pack sin cambiar de hardware, aprovechando el soporte `sm_70` del motor lapilli-v100.
- Generacion de texto por lotes en modo estructurado: la velocidad de decode en modo struct (81 tok/s) permite procesar salidas JSON o formatos tabulares en pipelines de extraccion de datos sobre documentos.
- Asistentes conversacionales con contexto medio: con 8192 tokens de contexto y KV en int8, el modelo puede mantener conversaciones multi-turno en aplicaciones de atencion interna o herramientas de soporte, siempre que el prompt quepa en la VRAM disponible.
- Prototipado e investigacion en entornos con una sola GPU de 16 GB: el uso de `mmap-experts` con una tasa de acierto del 98,7 % hace viable experimentar con un MoE de 35B en una estacion de trabajo con 74 GB de RAM y SSD rapido.
- Procesamiento de documentos largos por bloques: con `--prefill 4096` y contexto de hasta 16384 tokens, se pueden resumir o analizar documentos extensos dividiendolos en fragmentos, aunque un prompt unico de 32K no cabe en 16 GB.
- Sustitucion de APIs en entornos con requisitos de privacidad: al ejecutarse localmente con pesos Apache-2.0, el pack permite procesar datos sensibles sin enviarlos a servicios externos, a coste de throughput inferior al de GPUs modernas.

## Benchmarks y rendimiento

El autor publica mediciones del motor (`basalt-bench`) sobre una Tesla V100-SXM2-16GB con Ryzen 5 5600G, 74 GB de RAM, Ubuntu 22.04, CUDA 12.9 y driver 580.178.04, con configuracion `--kv int8 --mmap-experts --vram-reserve-mib 700 --ram-reserve-mib 4096 --spec 0`:

| Prueba | tok/s |
|---|---:|
| Decode conversacional | 78 |
| Decode estructurado | 81 |
| Decode prosa | 82 |
| Prefill 4096 | 2652 |
| Prefill 8192 | 2996 |
| Prefill 16384 (`--prefill 4096`) | 3212 |
| Prefill 4096 con `--resident-experts` | 2803 |

Durante el decode, la colocacion de expertos fue de aproximadamente 12,4 GiB en VRAM (76 % del total) y 3,9 GiB en fichero (SSD), con una tasa de acierto del 98,7 %. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 12,4 GiB en uso durante decode en el hardware medido, con reserva de 700 MiB configurada; el fichero de pesos ocupa 30,94 GiB y parte de los expertos se leen desde SSD.
- GPU recomendadas: NVIDIA Tesla V100-SXM2 de 16 GB (referencia medida) y V100 de 32 GB (el autor mantiene un flight log especifico). El motor esta compilado para `sm_70`; no se indica compatibilidad con Ampere, Hopper ni GPUs consumer.
- GPU consumer: no se confirma soporte; el artefacto esta orientado a Volta y el motor es un fork especifico para `sm_70`.
- RAM del sistema: 74 GB en el host de referencia; se reservan 4096 MiB para RAM en la configuracion de ejemplo.
- Almacenamiento: SSD recomendado, dado que el decode lee expertos desde fichero (3,9 GiB durante la prueba).
- Opciones de despliegue: motor Basalt (fork `ildargiv/lapilli-v100`) con el comando `bin/basalt serve`; no se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: 78-82 tok/s en decode y 2652-3212 tok/s en prefill, segun las mediciones del autor; el propio autor advierte que el pack autoconvertido es mas lento que las releases oficiales `.basalt`.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-Basalt-v100-sm70 | 35B | 3B | 8K-16K en V100 16 GB | `.basalt` | Apache-2.0 | Pack para Volta; 78-82 tok/s en decode |
| Qwen4-35B-A3B-GGUF (unsloth) | 35B | 3B | no disponible | GGUF | Apache-2.0 | Fuente del pack; requiere motor GGUF compatible |
| Modelos MoE de ~30-40B con ~3B activos de otros fabricantes | no disponible | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

No se dispone de datos de benchmarks de calidad que permitan comparar el rendimiento del modelo base frente a alternativas de la misma categoria.

## Limitaciones y advertencias

- El pack no incluye drafter MTP: la decodificacion especulativa no esta disponible, lo que limita el throughput frente a releases oficiales.
- Un prompt de 32K no cabe en una V100 de 16 GB; el prefill de 16K requiere `--prefill 4096`.
- El autor reconoce que el pack autoconvertido es mas lento que las releases oficiales `.basalt`.
- El conversor descarta la torre de vision (`--no-vision`), por lo que no hay capacidades multimodales.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es un artefacto reciente sin validacion comunitaria.
- No es una release oficial de Qwen ni de Basalt; la calidad de la conversion depende del fork `lapilli-v100` y de las correcciones de geometria aplicadas.
- No hay informacion sobre sesgos, tasas de alucinacion ni comportamiento multilingue del modelo base en la informacion proporcionada.
- La licencia Apache-2.0 permite uso comercial de los pesos, pero el motor Basalt/lapilli-v100 se distribuye bajo MIT; conviene revisar ambas licencias antes de desplegar en produccion.
- El rendimiento medido corresponde a un unico host y configuracion; no se garantiza que se reproduzca en otros sistemas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ildargiv/Qwen4-35B-A3B-Basalt-v100-sm70
- Modelo base GGUF: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Motor Basalt / lapilli-v100 (fork para Volta): https://github.com/ildargiv/lapilli-v100
- Flight log V100 16 GB: https://github.com/ildargiv/ai-flight-log-v100-16gb
- Flight log V100 32 GB: https://github.com/ildargiv/ai-flight-log-v100
