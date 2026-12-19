# loom-draft/unsloth-Qwen3-VL-4B-Instruct-loom

## Resumen

`loom-draft/unsloth-Qwen3-VL-4B-Instruct-loom` es un paquete de despliegue para el runtime AMD Loom (parte del ecosistema ROCm/hrx-system) que empaqueta el checkpoint GGUF `Qwen3-VL-4B-Instruct-UD-Q4_K_XL.gguf` de Unsloth, derivado del modelo multimodal Qwen3-VL-4B-Instruct de Alibaba. No es un modelo nuevo: es una distribucion optimizada del mismo GGUF, con programas `.loom` y una tarjeta `model.json`, generada automaticamente con la herramienta `loom-port` (sin intervencion de un LLM en el proceso).

El paquete esta orientado a hardware AMD concreto: el APU Ryzen AI Max+ 395 ("Strix Halo", gfx1151) y GPUs Radeon de la clase gfx1201 con 16 GB de VRAM (RX 9070 XT y RX 9070). Su relevancia radica en que ofrece una via de ejecucion nativa en ROCm para un modelo de vision-lenguaje de 4B parametros cuantizado en Q4_K_XL, con mediciones de rendimiento publicadas frente a llama.cpp ROCm. El modelo base resuelve tareas de image-text-to-text (comprension de imagenes y generacion de texto), y el paquete anade la capa de serving especifica de Loom.

Se trata de un draft runtime: los programas se generaron contra una revision concreta de ROCm/hrx-system y requieren compilar `loom-serve` desde el mismo commit de loom-port, ya que las versiones publicadas de hrx-loom 0.3.0 y Lemonade todavia no pueden servirlos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible en la informacion proporcionada (modelo base Qwen3-VL, multimodal imagen-texto) |
| Parametros totales | 4B (segun el nombre del modelo base Qwen3-VL-4B-Instruct) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens nativos; el preset de 16 GB sirve hasta 76.800 tokens por peticion |
| Tipos de cuantizacion | GGUF UD-Q4_K_XL (unica incluida en el paquete) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF empaquetado como programas `.loom` + `model.json` |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base Qwen3-VL-4B-Instruct ni sus datos de entrenamiento (tokens, composicion del dataset, RLHF/DPO). Lo que si se especifica es el formato de distribucion: el paquete contiene el checkpoint GGUF sin modificar (`Qwen3-VL-4B-Instruct-UD-Q4_K_XL.gguf`) junto con programas `.loom` y una tarjeta `model.json`, generados por `loom-port` en el commit `c78994a957` contra ROCm/hrx-system `4804a0259e` con backports de runtime propios.

El elemento tecnico diferencial es el runtime Loom: un motor de serving para AMD que compila los programas del paquete y expone una API compatible con `/v1/chat/completions`. Incluye opciones como espera activa de finalizacion de GPU (`completion_spin_ns=4294967295`), pool de memoria de respaldo fijo (`--pool_backing=fixed`) y presupuestos de memoria explicitos (`--memory_bytes`, `--state_slab_bytes`, `--weight_slab_bytes`). No se menciona decodificacion especulativa: el GGUF no tiene cabeza MTP y no hay drafter publicado para este modelo exacto, por lo que las mediciones se tomaron sin drafting.

## Capacidades

- Generacion de texto y comprension de imagenes (pipeline `image-text-to-text`).
- Conversacion multi-turno via API compatible con OpenAI (`/v1/chat/completions`).
- Contexto nativo de 262.144 tokens (limitado a 76.800 tokens por peticion en el preset de 16 GB).
- Capacidades de razonamiento, codigo y matematicas del modelo base Qwen3-VL: no detalladas en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo thinking, vision adicional o audio: no disponible; unicamente se confirma la entrada de imagen y texto.

## Casos de uso

- **Analisis de documentos con imagenes en local**: el modelo puede procesar capturas, escaneos o diagramas junto con texto en una ventana de hasta 76.800 tokens (preset 16 GB), lo que permite resumir informes extensos con figuras en equipos AMD de escritorio sin depender de la nube.
- **Asistente de vision para desarrollo en GPU AMD**: al ejecutarse sobre Strix Halo o RX 9070 con ROCm, sirve como endpoint OpenAI local para prototipar aplicaciones de image-text-to-text en el mismo equipo donde se desarrollan.
- **Clasificacion y extraccion de informacion de imagenes**: conversion de capturas de pantalla, facturas o formularios en texto estructurado mediante peticiones a la API de chat, aprovechando la cuantizacion Q4_K_XL para caber en 16 GB de VRAM.
- **Chat multi-turno con contexto largo**: el preset de Strix Halo y el de 16 GB soportan conversaciones con decenas de miles de tokens, adecuado para asistencia tecnica sobre documentacion extensa acompanada de imagenes.
- **Evaluacion de motores de inferencia en AMD**: el paquete incluye mediciones frente a llama.cpp ROCm (decode y prefill a distintos tamanos de contexto), por lo que sirve como banco de pruebas reproducible para comparar runtimes en hardware gfx1151 y gfx1201.
- **Integracion en pipelines de CI/CD de modelos**: al exponer una API compatible con OpenAI y distribuirse como paquete versionado con `model.json`, se puede fijar una revision concreta del modelo y del runtime en pruebas automatizadas de calidad de respuestas multimodales.

## Benchmarks y rendimiento

Mediciones publicadas en la model card para Strix Halo (gfx1151), en runners AMD DevLab Dispatch a 85 W, comparando Loom frente a llama.cpp ROCm `llamacpp-rocm/b1411` con el mismo GGUF y los mismos prompts:

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 72,9 | +1 % |
| Decode tok/s, contexto 2k | 65,3 | +1 % |
| Decode tok/s, contexto 32k | 26,9 | -7 % |
| Prefill tok/s, documento 1k | 679,7 | -69 % |
| Prefill tok/s, documento 2k | 408,6 | -81 % |
| Prefill tok/s, documento 8k | 121,6 | -93 % |
| Prefill tok/s, documento 16k | 58,8 | -96 % |
| Prefill tok/s, documento 32k | 28,6 | -97 % |
| 4 streams, decode agregado | no registrado | no registrado |
| Decodificacion especulativa, tokens aceptados | n/a | n/a |

Metodologia: mediana de 3 sesiones (mediana de muestras por sesion: 4 muestras para decode_2k, 1 muestra para el resto); Loom cronometrado por el cliente y llama.cpp por su servidor; sin drafting en ninguno de los dos motores; argumentos de llama.cpp ROCm: `-ngl 99 -cram 0 -c 65536 -np 1`. Un margen dentro de +-3 % se considera empate. Medicion del 2026-12-18 en runner X2-LA05-S01-D01, Linux, hrx-loom desde loom-port `c78994a957` (hrx-system `4804a02`).

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- **VRAM estimada**: el preset de 16 GB fija `--memory_bytes=15000000000` (15 GB) para GPUs gfx1201 de 16 GB; el preset de Strix Halo usa `--pool_backing=fixed` sin cifra explicita en la informacion disponible.
- **GPU objetivo**: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) y AMD Radeon gfx1201 de 16 GB (RX 9070 XT, RX 9070).
- **Consumer GPU**: si, en las GPUs AMD citadas; no se menciona soporte para NVIDIA ni para GPUs AMD con menos de 16 GB.
- **Despliegue**: runtime Loom (`loom-serve`), con `loom-fetch` para descargar el paquete; tambien via Lemonade (`lemonade pull`), aunque las versiones publicadas de Lemonade y hrx-loom 0.3.0 no pueden servir estos programas todavia y hay que compilar `loom-serve` desde el commit `c78994a957` de loom-port.
- **Latencia y throughput**: en Strix Halo, 72,9 tok/s de decode con prompt corto, 26,9 tok/s con contexto de 32k y prefill de 679,7 tok/s para 1k hasta 28,6 tok/s para 32k (ver tabla de benchmarks). Para gfx1201 no hay cifras publicadas en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-VL-4B-Instruct (este paquete, GGUF Q4_K_XL) | 4B | 262.144 nativos; 76.800 por peticion en preset 16 GB | 72,9 tok/s decode corto en Strix Halo; prefill 679,7 tok/s a 1k | MIT | Hugging Face, runtime Loom (draft) |
| unsloth/Qwen3-VL-4B-Instruct-GGUF | 4B | no disponible | no disponible | no disponible | Hugging Face |
| llama.cpp ROCm (mismo GGUF, b1411) | 4B | 65.536 configurado en la comparativa | Decode similar (+-1 % en corto y 2k); prefill hasta 97 % mas rapido a 32k | MIT (llama.cpp) | Disponible |

El paquete de Loom comparte pesos con el GGUF de Unsloth, por lo que la comparativa relevante es de motor de ejecucion: Loom iguala el decode de llama.cpp ROCm en contextos cortos y medios, pero queda muy por detras en prefill a partir de 8k tokens. No se dispone de datos de otros modelos comparables de 4B multimodales en la informacion proporcionada.

## Limitaciones y advertencias

- **Runtime en estado draft**: los programas requieren `loom-serve` compilado desde el commit `c78994a957` de loom-port; hrx-loom 0.3.0 publicado y Lemonade no pueden servirlos todavia.
- **Solo cuantizacion Q4_K_XL**: el paquete no incluye otras cuantizaciones; la perdida de calidad respecto al modelo en precision completa no esta documentada.
- **Prefill lento en contextos largos**: a 8k, 16k y 32k tokens el prefill es entre un 93 % y un 97 % mas lento que llama.cpp ROCm, lo que penaliza cargas con documentos extensos.
- **Sin decodificacion especulativa**: el GGUF no tiene cabeza MTP y no hay drafter publicado para este modelo exacto.
- **Contexto efectivo reducido en 16 GB**: aunque el contexto nativo es 262.144, el preset de 16 GB limita a 76.800 tokens por peticion.
- **Hardware restringido**: solo se documenta soporte para Strix Halo (gfx1151) y gfx1201 de 16 GB; no hay datos para otras GPUs.
- **Idiomas y sesgos**: no se especifican idiomas soportados ni sesgos conocidos en la informacion disponible; al ser un modelo de 4B, es esperable mayor riesgo de alucinacion que modelos mayores, aunque no hay mediciones publicadas.
- **Licencia MIT**: permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3-VL y del GGUF de Unsloth, no detalladas aqui.
- **Enlaces de la busqueda web no relacionados**: los resultados de busqueda obtenidos corresponden a Loom (la herramienta de grabacion de pantalla) y a la marca de ropa Loom, no al runtime AMD Loom; no deben usarse como referencia tecnica.

## Enlaces

- Hugging Face: https://huggingface.co/loom-draft/unsloth-Qwen3-VL-4B-Instruct-loom
- Modelo base GGUF: https://huggingface.co/unsloth/Qwen3-VL-4B-Instruct-GGUF
- ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Run de mediciones DevLab Dispatch: https://github.com/loom-fun/loom-port/actions/runs/50331188824
