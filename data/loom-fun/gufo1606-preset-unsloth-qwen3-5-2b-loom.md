# loom-fun/gufo1606-preset-unsloth-Qwen3.5-2B-loom

## Resumen

`loom-fun/gufo1606-preset-unsloth-Qwen3.5-2B-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) que empaqueta el checkpoint GGUF sin modificar `Qwen3.5-2B-Q4_K_M.gguf` del repositorio `unsloth/Qwen3.5-2B-GGUF`. No se trata de un modelo entrenado por `loom-fun`, sino de una distribucion optimizada del modelo base Qwen3.5-2B de Alibaba para su ejecucion sobre GPUs AMD concretas: la APU Ryzen AI Max+ 395 "Strix Halo" (gfx1151) y la Radeon AI PRO R9700 (gfx1201, 32 GB).

El interes del paquete es de infraestructura mas que de modelado: proporciona un preset de servidor (`loom-serve`) con mediciones de rendimiento frente a llama.cpp en ROCm y Vulkan, mostrando mejoras de entre el 11 % y el 62 % en decodificacion y de hasta el 56 % en prefill sobre Strix Halo. El modelo subyacente es un transformer multimodal de 2 mil millones de parametros con capacidad de vision (pipeline `image-text-to-text`), pensado para tareas ligeras de generacion de texto e imagen-a-texto en hardware de consumo o estaciones de trabajo AMD.

La relevancia actual es acotada: se publico el 3 de diciembre de 2026, no registra descargas ni interacciones, y su utilidad practica depende de disponer de las GPUs AMD objetivo y del runtime `hrx-loom` 0.3.0. La licencia MIT facilita su reutilizacion, pero la informacion publica sobre el modelo base (idiomas, datos de entrenamiento, benchmarks de calidad) es practicamente inexistente en la documentacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text); detalles internos del modelo base no disponibles |
| Parametros totales | 2B (segun denominacion Qwen3.5-2B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 65.536 tokens (configuracion de llama.cpp en las pruebas); contexto maximo del modelo base no disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (Qwen3.5-2B-Q4_K_M.gguf) empaquetado como preset Loom (`.loom` + `model.json`) |

## Arquitectura y entrenamiento

El paquete no aporta informacion sobre la arquitectura interna, los datos de entrenamiento ni el proceso de alineacion del modelo base Qwen3.5-2B. Por los tags y el pipeline se deduce que es un transformer multimodal capaz de procesar imagenes y texto (image-text-to-text) con 2B de parametros, pero no se detallan numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF, DPO u otras tecnicas de alineacion.

La innovacion tecnica documentada es de despliegue, no de modelado. El preset Loom incluye dos opciones de ejecucion destacadas: `completion_spin_ns=4294967295`, que activa espera activa de las finalizaciones de GPU (consume CPU mientras hay trabajo en vuelo), y `--pool_backing=fixed`, que reserva por adelantado el pool de memoria del preset en lugar de crecer de forma elastica. Las mediciones indican que no se usa decodificacion especulativa (no hay cabecera MTP en el GGUF ni drafter publicado para este modelo exacto).

## Capacidades

- Generacion de texto conversacional multi-turno mediante API compatible con OpenAI (`/v1/chat/completions`).
- Procesamiento de imagen y texto (pipeline `image-text-to-text`), segun los tags del repositorio.
- Modo de razonamiento opcional controlado con `chat_template_kwargs.enable_thinking` (etiquetas think); en los ejemplos aparece desactivado.
- Servicio concurrente: el preset soporta al menos 4 streams paralelos con decodificacion agregada.
- Contexto largo de hasta 65.536 tokens en la configuracion medida.
- Capacidades de tool calling, agentes o multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local en estaciones de trabajo AMD: el preset se sirve con `loom-serve` y expone una API compatible con OpenAI, lo que permite conectar clientes existentes sin adaptadores y mantener los datos en local.
- Procesamiento de documentos extensos: con 65.536 tokens de contexto y un prefill de 5.432 a 6.672 tok/s en Strix Halo, resulta adecuado para resumir o extraer informacion de documentos de decenas de miles de palabras en una sola pasada.
- Descripcion y analisis de imagenes en flujos de trabajo locales: el pipeline image-text-to-text permite clasificar, describir o extraer texto de imagenes sin enviar datos a la nube, util en entornos con requisitos de privacidad.
- Servicio multiusuario ligero: los 489,6 tok/s agregados con 4 streams en Strix Halo permiten atender a varios usuarios concurrentes en una unica APU para tareas de baja latencia.
- Prototipado y evaluacion de modelos pequenos: al ser un GGUF Q4_K_M de 2B con licencia MIT, sirve para validar pipelines de RAG o de agentes antes de escalar a modelos mayores.
- Benchmarking de infraestructura AMD: el paquete incluye metodologia y cifras frente a llama.cpp ROCm y Vulkan, por lo que es util como referencia reproducible para medir el rendimiento de Strix Halo o R9700 en cargas de inferencia.

## Benchmarks y rendimiento

Rendimiento de inferencia medido por el autor (no son benchmarks de calidad del modelo):

| Metrica | Strix Halo (gfx1151) | Radeon AI PRO R9700 (gfx1201) |
|---|---|---|
| Decode tok/s, prompt corto | 138,1 (+11 % vs llama.cpp) | 327,1 (+39 %) |
| Decode tok/s, contexto 2k | 131,8 (+11 %) | 311,8 (+36 %) |
| Decode tok/s, contexto 32k | 104,6 (+11 %) | 257,6 (+31 %) |
| Prefill tok/s, documento 1k | 6.296,4 (+50 %) | no disponible |
| Prefill tok/s, documento 2k | 6.439,2 (+45 %) | no disponible |
| Prefill tok/s, documento 8k | 6.672,1 (+49 %) | no disponible |
| Prefill tok/s, documento 16k | 6.165,1 (+51 %) | no disponible |
| Prefill tok/s, documento 32k | 5.432,5 (+56 %) | no disponible |
| 4 streams, decode agregado | 489,6 (+62 %) | no disponible |
| Decodificacion especulativa | n/a | n/a |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- GPUs soportadas explicitamente: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) y AMD Radeon AI PRO R9700 (gfx1201, 32 GB).
- VRAM estimada: no disponible de forma explicita; un GGUF Q4_K_M de 2B ocupa del orden de 1,5-2 GB de pesos, mas el pool de memoria del preset. El autor no publica la cifra exacta.
- No se documenta compatibilidad con GPUs NVIDIA ni con GPUs AMD de consumo distintas de las listadas.
- Despliegue: runtime `hrx-loom` 0.3.0 (`pipx install "hrx-loom[hf]==0.3.0"`), descarga con `loom-fetch` y servicio con `loom-serve`. No se mencionan vLLM, llama.cpp, Ollama ni TGI como alternativas soportadas para este preset.
- Rendimiento: 138,1 tok/s de decodificacion en Strix Halo y 327,1 tok/s en R9700 con prompt corto; 81 % y 68 % del roofline respectivamente.
- El pool de memoria se reserva por adelantado con `--pool_backing=fixed`, lo que exige planificar la memoria disponible antes de arrancar el servicio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen3.5-2B (este preset Loom) | 2B | 65.536 (config. medida) | MIT | Paquete Loom para AMD Strix Halo y R9700 | Optimizado para `hrx-loom`; sin benchmarks de calidad publicados |
| unsloth/Qwen3.5-2B-GGUF (base) | 2B | no disponible | MIT (heredada) | GGUF en Hugging Face | Checkpoint original sin empaquetar; ejecutable en llama.cpp y otros runtimes GGUF |
| llama.cpp (ROCm/Vulkan) sobre el mismo GGUF | 2B | 65.536 (ROCm) / 36.864-147.456 (Vulkan) | MIT | Multiples GPUs y CPUs | Referencia de rendimiento del autor: Loom es un 11-62 % mas rapido segun la metrica |

No se dispone de datos para comparar con otros modelos de 2B de la misma categoria (por ejemplo, alternativas de otros fabricantes) en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos del modelo base: no documentados en la informacion disponible.
- Riesgo de alucinacion: propio de un modelo de 2B; no se han publicado evaluaciones de fidelidad.
- Cobertura idiomatica desconocida: no se indica que idiomas soporta el modelo base.
- El paquete esta atado al runtime `hrx-loom` 0.3.0 y a dos GPUs AMD concretas; no es un artefacto portable a otros entornos sin conversion.
- Las cifras de rendimiento las publica el propio autor y comparan contra mediciones de llama.cpp realizadas en fechas distintas (13 de noviembre de 2026 frente a 3 de diciembre de 2026) y en jobs distintos, no en la misma sesion.
- La configuracion `completion_spin_ns=4294967295` consume CPU de forma activa durante la inferencia, lo que puede degradar el rendimiento de otros procesos en el mismo equipo.
- Sin descargas ni validacion de la comunidad: no hay evidencia independiente de que el preset funcione correctamente mas alla de las pruebas del autor.
- La licencia MIT del paquete no exime de verificar las condiciones del modelo base Qwen3.5-2B para uso comercial.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/loom-fun/gufo1606-preset-unsloth-Qwen3.5-2B-loom
- Modelo base GGUF: https://huggingface.co/unsloth/Qwen3.5-2B-GGUF
- Runtime Loom (ROCm): https://github.com/ROCm/hrx-system
- Flujo de trabajo loom-skills: https://github.com/loom-fun/loom-skills
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Medicion Loom (DevLab Dispatch run 47161341529): https://github.com/loom-fun/loom-skills/actions/runs/47161341529
- Medicion llama.cpp (DevLab Dispatch run 43376548212): https://github.com/loom-fun/loom-skills/actions/runs/43376548212/job/131724300476
