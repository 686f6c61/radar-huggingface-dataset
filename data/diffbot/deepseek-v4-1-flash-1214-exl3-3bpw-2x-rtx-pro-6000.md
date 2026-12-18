# diffbot/DeepSeek-V4.1-Flash-1214-EXL3-3bpw-2x-RTX-PRO-6000

## Resumen

DeepSeek-V4.1-Flash-1214-EXL3-3bpw-2x-RTX-PRO-6000 es un empaquetado de cuantizacion publicado por el usuario diffbot sobre el modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214, un modelo MoE multimodal de DeepSeek. El repositorio no contiene un modelo nuevo, sino una distribucion optimizada para servir el modelo original en dos tarjetas RTX PRO 6000 Blackwell (sm_120, 96 GB cada una) manteniendo la ventana de contexto completa de 1M de tokens.

La propuesta tecnica combina expertos enrutados cuantizados en EXL3 de 3 bits (metodo calibrado de coolbho3k), el resto de tensores en FP8 original de DeepSeek, tablas Engram en int4 y un drafter DSpark con expertos EXL3. Un tercio de los expertos enrutados permanece en RAM del host y se computa con un runtime CPU AVX-512, y se anade un nivel de cache KV en RAM fijada (32 GiB por tarjeta) para reutilizar turnos previos sin rehacer prefill.

Es relevante porque demuestra que un modelo de 218.691.507.682 parametros de pesos completos puede servirse con contexto de 1M en hardware de estacion de trabajo de gama alta, con cifras reportadas de 334,5 tokens/s en codigo agentico de un solo flujo y 24.075 tokens/s de prefill fresco a 40K tokens, con una perdida de calidad medida en KL de 0,0068 nats en texto agentico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (deepseek_v41), multimodal image-text-to-text |
| Parametros totales | 218.691.507.682 (pesos completos segun metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | 1.000.000 tokens (ventana completa; cache KV FP8 de 1,07M tokens en 2,81 GiB por tarjeta mas 32 GiB de nivel en RAM por tarjeta) |
| Tipos de cuantizacion | EXL3 3 bits calibrado en expertos enrutados, FP8 original en el resto de tensores, int4 en tablas Engram, EXL3 3 bits en el drafter DSpark |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (48 shards, 332 GB de repo) |
| Modelo base | deepseek-ai/DeepSeek-V4.1-Flash-1214 |
| Pipeline | image-text-to-text |
| Hardware objetivo | 2x RTX PRO 6000 Blackwell (sm_120, 96 GB), CUDA 13, host x86_64 con AVX-512 (VNNI, VBMI, VBMI2) |
| Servidor | vLLM con tensor-parallel 2, API compatible con OpenAI en el puerto 8000, nombre de modelo deepseek-v4.1-flash |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer de tipo Mixture-of-Experts de DeepSeek (arquitectura deepseek_v41) con capacidad multimodal de entrada de imagen y texto. Este repositorio no entrena ni afina el modelo: parte de deepseek-ai/DeepSeek-V4.1-Flash-1214 y aplica una cuantizacion post-entrenamiento. Los expertos enrutados se cuantizan a EXL3 de 3 bits con calibracion propia; el resto de tensores conserva el FP8 de DeepSeek; las tablas Engram se almacenan en int4; y el drafter DSpark (para decodificacion especulativa) lleva tambien expertos EXL3 de 3 bits. El tokenizer, `encoding/`, `inference/` y la licencia provienen del release original de DeepSeek.

La innovacion principal es el reparto de memoria: un tercio de los expertos enrutados se queda en RAM fijada del host y se ejecuta en una CPU AVX-512 junto a sus pesos, lo que permite encajar el modelo en 2x 96 GB. Ademas, los bloques de cache KV expulsados de VRAM pasan a 32 GiB de RAM fijada por tarjeta, de modo que una sesion que vuelve carga sus turnos anteriores en lugar de rehacer el prefill. El plan de expertos en host esta ajustado a dos tarjetas de 96 GB y a cargas de codigo agentico de turnos largos. Dos piezas del prefill son con perdida (all-reduce de 8 bits y kernel int8 decode-once) y el salto de enrutamiento de filas de borrador no es bit-exacto (se desactiva con `DS41_N216=`).

## Capacidades

- Generacion de texto y razonamiento en contexto muy largo, hasta 1M de tokens, con prueba de aguja (needle) superada a 1.032.034 tokens.
- Codigo y tareas agenticas multi-turno con llamadas a herramientas: el paquete incluye la codificacion de prompt de la version 1214, incluida su nueva regla para anclar tokens en argumentos de tool-call.
- Entrada multimodal imagen-texto (pipeline image-text-to-text), aunque el autor solo la ha verificado con una prueba de sondeo.
- Decodificacion especulativa mediante el drafter DSpark incluido en el paquete.
- Matematicas y razonamiento de sentido comun evaluados en GSM8K-200 (98,5%) y generacion de codigo en HumanEval (98,2%), con modo thinking desactivado y decodificacion greedy.
- Reutilizacion de sesiones: el nivel de cache KV en RAM del host permite retomar conversaciones previas sin rehacer el prefill.
- Idiomas soportados: no disponible en la informacion proporcionada.

## Casos de uso

- Asistentes de codigo agentico de turnos largos: con 1M de contexto y tool calling, el modelo puede mantener sesiones de decenas de turnos con definiciones de herramientas y hasta 1.024 tokens de salida por turno; el autor reporta 334,5 tokens/s en un flujo y 516,3 tokens/s agregados con cuatro sesiones que retoman.
- Revision de repositorios completos: un prompt de 46K tokens se decodifica a 256,5 tokens/s, lo que permite analizar ficheros o diffs extensos sin trocear el contexto.
- Analisis de documentos masivos (contratos, informes, expedientes): el prefill de 1M tokens tarda 48,8 s y la aguja se encuentra, asi que es viable preguntar sobre corpus que no caben en modelos de 128K.
- Automatizacion de atencion al cliente con historial persistente: el nivel de cache KV en RAM del host recarga turnos anteriores en lugar de rehacer el prefill, reduciendo el coste de conversaciones recurrentes.
- Procesamiento de imagenes con texto asociado: el pipeline image-text-to-text permite describir o extraer informacion de imagenes acompanadas de instrucciones, aunque la verificacion del autor es solo de sondeo.
- Evaluacion de cuantizaciones y despliegues en produccion: el paquete incluye scripts de benchmark, KL y cuantizacion, util para comparar la perdida de calidad frente al checkpoint original antes de adoptar una cuantizacion de 3 bits.
- Servicio interno con API compatible con OpenAI: `serve/serve.sh` levanta un endpoint en el puerto 8000 con nombre de modelo deepseek-v4.1-flash, integrable en pipelines existentes.

## Benchmarks y rendimiento

Rendimiento de servicio reportado por el autor en 2x RTX PRO 6000 Blackwell Server Edition (600 W) con host AMD EPYC 9B45:

| Escenario | Resultado |
|---|---|
| Codigo agentico, 1 sesion | 334,5 tokens/s de salida |
| Codigo, 1 flujo con prompt de 46K tokens | 256,5 tokens/s |
| Prefill fresco a 40K tokens | 24.075 tokens/s |
| Agregado, 4 sesiones agenticas que retoman | 516,3 tokens/s |
| Agregado, 4 sesiones agenticas nuevas | 244,9 tokens/s |
| Agregado, cuatro flujos de 46K | 585,4 tokens/s |
| Prompt de 1.032.034 tokens | prefill en 48,8 s, aguja encontrada; pico de 91.555 MiB de 97.887 MiB por tarjeta |

Calidad frente al original 1214 (KL medio en nats y acuerdo top-1 con top-512 logprobs):

| Metrica | Original 1214 (segunda pasada) | Este paquete |
|---|---|---|
| KL, texto neutro | 0,0056 · 97,49% | 0,0380 · 93,67% |
| KL, codigo | 0,0041 · 98,40% | 0,0253 · 96,05% |
| KL, agentico | 0,0026 · 99,03% | 0,0068 · 98,34% |
| GSM8K-200 | no disponible | 98,5% |
| HumanEval | no disponible | 98,2% |

GSM8K-200 y HumanEval se midieron con thinking desactivado y decodificacion greedy. El autor advierte de que la evidencia de calidad es esta tabla de KL mas las pruebas de tool-call y needle, no una suite completa de benchmarks.

## Requisitos de hardware

- VRAM: 2x RTX PRO 6000 Blackwell (sm_120) de 96 GB cada una; en la prueba de 1M tokens las tarjetas alcanzan 91.555 MiB de 97.887 MiB.
- GPU recomendadas: exclusivamente sm_120 con driver CUDA 13; los kernels GPU se distribuyen precompilados. No se documenta soporte para A100, H100 ni RTX 4090.
- RAM del host: unos 300 GiB libres, con CPU x86_64 AVX-512 (VNNI, VBMI, VBMI2) y muchos nucleos y canales de memoria, porque un tercio de los expertos enrutados se ejecuta en CPU.
- Disco: 340 GB.
- Despliegue: vLLM con tensor-parallel 2 dentro de Docker con NVIDIA container toolkit; el runtime CPU de expertos en host se compila para la CPU concreta (unos minutos). No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: los reportados en la seccion de benchmarks; el prefill de 1M tokens tarda 48,8 s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este paquete (diffbot, EXL3 3bpw) | 218.691.507.682 | 1M | EXL3 3 bits + FP8 + int4 Engram | MIT | Hugging Face, 758 descargas, 19 likes |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 (original) | no disponible | 1M (segun el paquete) | FP8 | MIT (segun el paquete) | Hugging Face (modelo base) |
| Alternativas de terceros | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Cuantizacion con perdida: el KL en texto neutro sube de 0,0056 a 0,0380 nats y el acuerdo top-1 baja de 97,49% a 93,67%; en codigo baja de 98,40% a 96,05%. En texto agentico la perdida es menor (0,0068 nats, 98,34%).
- Dos cambios de prefill son con perdida (all-reduce de 8 bits y kernel int8 decode-once) y el salto de enrutamiento de filas de borrador no es bit-exacto; se puede desactivar con `DS41_N216=`.
- Evidencia de calidad limitada: KL, GSM8K-200, HumanEval, tool-call y needle; no hay suite completa de benchmarks y la entrada de imagen solo esta comprobada con sondeo.
- El plan de expertos en host asume dos tarjetas de 96 GB y esta ajustado a codigo agentico de turnos largos; cargas con otro patron de enrutamiento usan mas expertos en host y rendiran peor.
- El runtime CPU exige una CPU AVX-512 grande con VNNI, VBMI y VBMI2; sin ella el despliegue no es viable.
- Requisitos de infraestructura muy altos: 300 GiB de RAM de host, 340 GB de disco, Docker con NVIDIA container toolkit y CUDA 13.
- Licencia MIT, por lo que no hay restricciones de uso comercial conocidas, pero el modelo base y los componentes de DeepSeek conservan su propia licencia en el repositorio.
- Idiomas soportados no disponibles; no se puede asumir cobertura multilingue concreta.
- Riesgo de alucinacion no cuantificado en la informacion proporcionada; como cualquier modelo generativo, requiere validacion en produccion.
- El nombre de la imagen Docker es historico (`dsv41-flash-1017-exl3-3bpw-sm120`) y no coincide con la fecha del modelo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/diffbot/DeepSeek-V4.1-Flash-1214-EXL3-3bpw-2x-RTX-PRO-6000
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Documentacion de layout del paquete: docs/HOW-IT-FITS.md (incluido en el repositorio)
- Resultados de mediciones: recipe/results/RESULTS.md (incluido en el repositorio)
- Scripts de KL: recipe/kl/README.md (incluido en el repositorio)
- Runtime CPU de expertos: recipe/cpuexp/README.md (incluido en el repositorio)
- Plan de expertos en host: recipe/plans/README.md (incluido en el repositorio)
- Kernels GPU: recipe/kernels/README.md (incluido en el repositorio)
