# loom-fun/Hy4.1-flash-SPARK-4Bit-loom

## Resumen

Hy4.1-flash-SPARK-4Bit-loom es un paquete de despliegue para el runtime AMD Loom (ficheros `.loom` y una tarjeta `model.json`) que empaqueta el checkpoint GGUF sin modificar `Hy4.1-flash-SPARK-4Bit.gguf`, procedente de `AngelSlim/Hy4.1-flash-GGUF`. Lo publica el usuario `loom-fun` y esta orientado a ejecutar el modelo Hy4.1-flash en GPUs integradas AMD Ryzen AI Max+ 395 ("Strix Halo") con memoria unificada, no en GPUs dedicadas con VRAM independiente.

El modelo subyacente es un transformer de tipo Mixture-of-Experts con decodificacion especulativa mediante MTP (multi-token prediction) y una tabla "Engram" de 67 GB que permanece en disco y se consulta durante la inferencia. El paquete incorpora un preset de servidor (`loom-serve`) con espera activa de finalizacion de GPU, profundidad de drafting 3 y API compatible con OpenAI.

Su relevancia es de infraestructura mas que de investigacion: demuestra que un modelo 4-bit de este tamano (repo del checkpoint base de 163 GB, con 120,832 parametros reportados en metadatos del Hub) puede servirse en una maquina Strix Halo de 128 GB con un rendimiento medido entre un 66 % y un 333 % superior a llama.cpp ROCm en el mismo hardware, lo que abre la ejecucion local de modelos MoE grandes sin GPU dedicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con prediccion multi-token (MTP); detalles de capas, atencion y dimensiones no disponibles |
| Parametros totales | 120,832 (metadatos del Hub para los pesos completos); el checkpoint base GGUF ocupa 163 GB en disco |
| Parametros activos | no disponible |
| Longitud de contexto | 36.864 tokens en la configuracion de referencia de llama.cpp (`-c 36864`); contextos medidos de hasta 32k en Loom |
| Tipos de cuantizacion | 4 bits (variante SPARK-4Bit); otras variantes del checkpoint base no disponibles |
| Idiomas soportados | no disponible (los metadatos del Hub no declaran idiomas) |
| Licencia | Tencent HY License (`other`, con `license_name: tencent-hy-license` y `license_link: LICENSE`) |
| Formato de pesos | GGUF empaquetado en una distribucion Loom (`.loom` + `model.json`); el GGUF original es `Hy4.1-flash-SPARK-4Bit.gguf` |

## Arquitectura y entrenamiento

La informacion disponible describe un transformer de tipo Mixture-of-Experts (MoE) con prediccion multi-token (MTP) como mecanismo de decodificacion especulativa, activada por defecto a profundidad 3. El paquete anade una "Engram table" de 67 GB que no se carga completa en memoria: permanece en disco y sus filas se leen durante la generacion, lo que introduce una dependencia directa del rendimiento de la unidad SSD (un disco lento penaliza especialmente el texto no visto previamente).

No se han publicado en la informacion disponible datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni el uso de RLHF, DPO o tecnicas de alineacion posteriores. Tampoco hay detalles de capas, dimension del modelo, numero de expertos, ni del mecanismo de atencion. La innovacion tecnica documentada es de inferencia, no de entrenamiento: el preset de Loom combina espera activa de finalizacion de GPU (`completion_spin_ns=4294967295`), presupuesto de memoria de 100 GiB, 8 workers, decodificacion especulativa MTP a profundidad 3 y una compuerta de drafting que decide por peticion si conviene aplicar el borrador.

## Capacidades

- Generacion de texto conversacional con API compatible con OpenAI (`/v1/chat/completions`).
- Modo de razonamiento activado por defecto, con control mediante `chat_template_kwargs: {"enable_thinking": false}` y parametro `reasoning_effort` con niveles `low`, `high` y `max` (por defecto `high`).
- Tool calling con esquema OpenAI (`tools` y `tool_calls`).
- Decodificacion especulativa MTP (profundidad 3) activada por defecto, con tasa de aceptacion medida del 62 % en un flujo de un solo stream.
- Servicio multi-stream: medido con 4 peticiones concurrentes, con aceptacion de drafting del 33 % bajo esa carga.
- Procesamiento de prompts largos: prefill medido hasta 32k tokens y decodificacion en contextos de 2k y 32k.
- Entrada de imagen: no disponible (la tabla de caracteristicas de la model card indica estado "`?`" para image input).
- Cobertura multilingue: no disponible.

## Casos de uso

- Asistente de razonamiento local en estacion Strix Halo: un flujo de chat con `reasoning_effort` en `high` y modo thinking activado permite resolver tareas de analisis paso a paso sin depender de API externa, aprovechando los 36.864 tokens de contexto.
- Procesamiento de documentos largos en local: el prefill medido (911 tok/s con documento de 2k y ~1000 tok/s con 16k y 32k) hace viable ingestas de documentos extensos y posteriores preguntas sobre ellos en la misma maquina.
- Automatizacion de llamadas a herramientas: el soporte de `tools`/`tool_calls` con esquema OpenAI permite integrar el modelo en pipelines agenticos que invocan APIs internas, ejecutan comandos o consultan bases de datos.
- Servidor multi-usuario de baja concurrencia: 4 streams simultaneos con 48,6 tok/s agregados lo hacen adecuado para equipos pequenos que comparten una unica estacion de trabajo.
- Generacion de codigo asistida en IDE con backend local: la ventana de 36k cubre ficheros y contexto de repositorio medio, y el endpoint OpenAI permite conectar extensiones que ya hablan ese protocolo.
- Evaluacion comparativa de runtimes AMD: el propio paquete sirve como banco de pruebas reproducible contra llama.cpp ROCm, con metricas de decode, prefill, streams y aceptacion de drafting.

## Benchmarks y rendimiento

No hay resultados de benchmarks academicos (MMLU, HumanEval, GSM8K y similares) en la informacion disponible. Si existen mediciones de rendimiento de inferencia en AMD Ryzen AI Max+ 395 (Radeon 8060S), a 85 W, frente a llama.cpp ROCm b1416:

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 27,6 | +66 % |
| Decode tok/s, contexto 2k | 27,1 | +69 % |
| Decode tok/s, contexto 32k | 24,5 | +99 % |
| Prefill tok/s, documento 1k | 783,8 | +242 % |
| Prefill tok/s, documento 2k | 911,2 | +286 % |
| Prefill tok/s, documento 8k | 997,4 | +333 % |
| Prefill tok/s, documento 16k | 1003,0 | +330 % |
| Prefill tok/s, documento 32k | 1001,2 | +331 % |
| 4 streams, decode agregado | 48,6 | +21 % |
| Tokens de borrador aceptados | 62 % | n/a |

Condiciones de medida: mismos GGUF, mismo runner DevLab y mismos prompts; Loom con espera activa de GPU y MTP a profundidad 3; llama.cpp ROCm sin drafting (no soportaba MTP en b1416 con la configuracion probada). Para 4 streams, Loom aplico su compuerta de drafting (aceptacion del 33 %) y llama.cpp uso configuracion sin drafting. Mediana de 3 sesiones; ruido entre ejecuciones estimado en +-3 %. Fecha de medida: 2026-12-26.

## Requisitos de hardware

- Memoria: estacion Strix Halo con 128 GB de memoria unificada y practicamente sin otros procesos. El limite GTT debe ampliarse a 100 GiB (por defecto Linux no lo permite) con `sudo amd-ttm --set 100` (paquete `amd-debug-tools`) y reinicio. Verificable con `cat /sys/class/drm/card*/device/mem_info_gtt_total`. El preset de servicio usa `--memory_bytes=107000000000` y `--memory_prewarm_bytes=7gib`.
- Disco: 163 GB para el GGUF, en SSD rapido. La tabla Engram (67 GB) reside en disco y se lee durante la generacion, por lo que la latencia del almacenamiento afecta directamente a la velocidad.
- GPU recomendada: AMD Ryzen AI Max+ 395 con Radeon 8060S (memoria unificada). No se documenta soporte en A100, H100 ni RTX 4090.
- GPU de consumo: no cabe en GPUs de consumo con VRAM dedicada como RTX 4090; esta pensado para memoria unificada de 128 GB.
- Despliegue: `hrx-loom` 0.3.0 (`pipx install "hrx-loom[hf]==0.3.0"`), descarga con `loom-fetch`, servicio con `loom-serve` y `--workers=8`; comparado contra llama.cpp ROCm b1416 y Vulkan. No se documenta soporte de vLLM, Ollama ni TGI.
- Rendimiento esperado: 27,6 tok/s de decode en contexto corto, 24,5 tok/s a 32k de contexto, ~1000 tok/s de prefill en documentos largos y 48,6 tok/s agregados con 4 streams, a 85 W de limite de potencia.

## Comparativa con modelos similares

| Aspecto | Hy4.1-flash-SPARK-4Bit-loom (Loom) | Hy4.1-flash-SPARK-4Bit (llama.cpp ROCm b1416) | Otras alternativas |
|---|---|---|---|
| Arquitectura | MoE + MTP (mismo modelo) | MoE + MTP (mismo modelo) | no disponible |
| Parametros totales | 120,832 (metadatos Hub), GGUF de 163 GB | Identico | no disponible |
| Contexto | 36.864 tokens (config. de referencia) | 36.864 tokens | no disponible |
| Drafting especulativo | Si, MTP profundidad 3 y compuerta adaptativa | No funcional en b1416 con este modelo | no disponible |
| Decode a 32k | 24,5 tok/s (+99 % vs baseline) | Referencia | no disponible |
| Prefill a 16k | 1003 tok/s (+330 % vs baseline) | Referencia | no disponible |
| Licencia | Tencent HY License | Tencent HY License | no disponible |
| Disponibilidad | Paquete Loom para Strix Halo | GGUF generico ejecutable en otros backends | no disponible |

La comparativa se limita al mismo modelo y cuantizacion sobre dos motores de inferencia; no se dispone de datos de modelos comparables de otros fabricantes.

## Limitaciones y advertencias

- Requiere una estacion AMD Strix Halo con 128 GB de memoria unificada y la GPU habilitada para usar 100 GiB de memoria de sistema; no es un despliegue generico.
- Depende de un SSD rapido: la tabla Engram (67 GB) se consulta desde disco en tiempo de ejecucion.
- Dependencia fuerte del backend y del preset: las ventajas medidas frente a llama.cpp se obtuvieron con modelos, runners y elecciones de drafting distintos en cada motor (MTP activo en Loom, sin drafting en llama.cpp), por lo que no es una comparacion de igual a igual.
- No se ha medido el soporte de entrada de imagen (estado desconocido en la tabla de caracteristicas).
- No se declaran idiomas soportados; no hay evidencia publicada de calidad multilingue.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no hay datos de alineacion ni de evaluacion de sesgos en la informacion disponible.
- La licencia Tencent HY License no es una licencia de codigo abierto estandar: es necesario revisar el texto de `LICENSE` antes de cualquier uso comercial o redistribucion, porque puede imponer condiciones adicionales.
- No hay validacion de terceros ni adopcion (0 descargas, 0 likes) en el momento de la ficha; el paquete esta recien creado (26-12-2026).
- El paquete solo documenta el flujo de servicio con `loom-serve` y la API de chat; no de integracion con otros servidores.

## Enlaces

- Hugging Face: https://huggingface.co/loom-fun/Hy4.1-flash-SPARK-4Bit-loom
- Modelo base: https://huggingface.co/AngelSlim/Hy4.1-flash-GGUF
- Repositorio del runtime Loom: https://github.com/ROCm/hrx-system
- Flujo de generacion loom-skills: https://github.com/loom-fun/loom-skills
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Ejecucion de benchmark (DevLab Dispatch 51874516322): https://github.com/pwilkin/llama.cpp/actions/runs/51874516322
- Ejecucion de benchmark de aceptacion de drafting (DevLab Dispatch 51874513312): https://github.com/pwilkin/llama.cpp/actions/runs/51874513312
