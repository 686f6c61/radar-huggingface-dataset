# loom-draft/unsloth-gemma-3-12b-it-loom

## Resumen

`loom-draft/unsloth-gemma-3-12b-it-loom` es un paquete de ejecución en formato Loom (`.loom` más una tarjeta `model.json`) para el checkpoint GGUF cuantizado `gemma-3-12b-it-UD-Q4_K_XL.gguf` de `unsloth/gemma-3-12b-it-GGUF`, es decir, la variante instruct de Gemma 3 de 12.000 millones de parámetros de Google. Lo publica el usuario `loom-draft` y no es un modelo nuevo: es una portabilidad del GGUF original a un runtime propietario de Loom orientado a GPUs AMD Strix Halo (APUs con memoria unificada), generada con la herramienta `loom-port` sin intervención de un LLM.

Su relevancia es acotada pero concreta: permite servir Gemma 3 12B cuantizado en Q4 sobre hardware AMD Strix Halo con un servidor compatible con la API OpenAI (`/v1/chat/completions`), con 40.960 tokens de contexto por petición y una concurrencia de una sola petición. El paquete se describe explícitamente como un runtime en borrador (draft runtime) que las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade todavía no pueden servir, por lo que requiere compilar `loom-serve` desde un commit concreto de `loom-port`.

El interés para desarrolladores e investigadores es limitado fuera de ese nicho: el repositorio tiene 98 descargas, 0 likes, tamaño de 0,0 GB y no incluye pesos ni evaluación de calidad de salida (las puertas de correctitud aparecen sin evidencia). Para uso general conviene acudir directamente al GGUF original de Unsloth o a Gemma 3 12B en otros formatos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Gemma 3 12B; detalles de capas y atención no disponibles en la información proporcionada) |
| Parametros totales | 12.000 millones (12B), según el nombre del checkpoint base |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 40.960 tokens por petición (límite del preset de Loom); el contexto nativo del modelo base no se detalla |
| Tipos de cuantizacion | Q4_K_XL (UD-Q4_K_XL, cuantización dinámica de Unsloth); no se listan otras variantes en este paquete |
| Idiomas soportados | No disponible en la información proporcionada |
| Licencia | MIT (según los metadatos del repositorio) |
| Formato de pesos | GGUF empaquetado como programa Loom (`.loom` + `model.json`); el GGUF subyacente es `gemma-3-12b-it-UD-Q4_K_XL.gguf` |

## Arquitectura y entrenamiento

El paquete no entrena ni modifica el modelo: es una recompilación del GGUF `gemma-3-12b-it-UD-Q4_K_XL.gguf` de Unsloth a programas `.loom` mediante `loom-port` (commit `85a695125d`), construidos contra `ROCm/hrx-system` (`cffb8e5e85`) con backports del runtime. La arquitectura subyacente es la de Gemma 3 12B instruct en su variante densa, con cuantización dinámica Q4_K_XL de Unsloth; no se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo original.

La innovación técnica relevante está en el runtime, no en el modelo: Loom sirve el GGUF con un pool de memoria de respaldo fijo (`--pool_backing=fixed`) y espera activa de finalizaciones de GPU (`completion_spin_ns=4294967295`), lo que consume CPU mientras hay trabajo en vuelo en la GPU. No hay decodificación especulativa disponible (el GGUF no incluye cabeza MTP y no hay drafter publicado para este modelo exacto).

## Capacidades

- Generación de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por petición, con un máximo de 4.096 tokens de salida según el preset (`max_tokens`).
- Concurrencia de 1 petición simultánea.
- Tool calling: no aplicable según la tabla de características del paquete.
- Razonamiento o modo thinking: no aplicable (no se exponen etiquetas think en este runtime).
- Decodificación especulativa: no aplicable.
- Entrada de imagen: no soportada por Loom, aunque el modelo Gemma 3 original sí la soporta.
- Entrada y salida de audio: no determinado.
- Muestreo (sampling): no determinado en la documentación del paquete.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Asistente conversacional local en APU AMD Strix Halo: servir Gemma 3 12B en Q4 con `loom-serve` y consumirlo desde un cliente compatible con OpenAI, aprovechando la memoria unificada de la APU para evitar una GPU dedicada.
- Procesamiento de documentos largos de hasta 40.960 tokens: resúmenes, extracción de datos o preguntas sobre contratos e informes en una sola petición, con el límite de 4.096 tokens de salida del preset.
- Evaluación comparativa de runtimes: usar el paquete como banco de pruebas para medir Loom frente a llama.cpp ROCm con el mismo GGUF y las mismas entradas, tal como hace el propio autor en sus benchmarks.
- Integración en Lemonade: `lemonade pull loom-draft/unsloth-gemma-3-12b-it-loom` para desplegar el modelo en el ecosistema Lemonade una vez que la versión publicada de `hrx-loom` incluya el commit requerido.
- Prototipado de agentes de un solo hilo: con concurrencia 1 y sin tool calling expuesto, encaja en flujos secuenciales de generación y revisión de texto, no en orquestaciones multiherramienta.
- Desarrollo de kernels y portabilidad a ROCm: el paquete sirve como artefacto de referencia para validar la generación de programas `.loom` con `loom-port` sobre un modelo conocido.

## Benchmarks y rendimiento

Rendimiento medido en runners AMD DevLab Dispatch Strix Halo a 85 W de límite de potencia, comparado con llama.cpp ROCm `llamacpp-rocm/b1413` usando el mismo GGUF y las mismas entradas:

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 26,3 | -1 % |
| Decode tok/s, contexto de 2k | 25,1 | +6 % |
| Decode tok/s, contexto de 32k | 20,6 | +10 % |
| Prefill tok/s, documento de 1k | 372,1 | -47 % |
| Prefill tok/s, documento de 2k | 391,2 | -48 % |
| Prefill tok/s, documento de 8k | 382,2 | -51 % |
| Prefill tok/s, documento de 16k | 375,3 | -51 % |
| Prefill tok/s, documento de 32k | 353,9 | -51 % |
| 4 streams, decode agregado tok/s | No medido | No medido |
| Decodificación especulativa, tokens aceptados | No aplica | No aplica |

Metodología: mediana de 3 sesiones (cada sesión, mediana de sus muestras: 4 muestras para decode_2k y 1 muestra para el resto), sin ajuste fino en ninguno de los dos motores, con `-ngl 99 -cram 0 -c 65536 -np 1` en llama.cpp. Un margen dentro de ±3 % se considera empate. El techo roofline no se calculó. Medición del 20 de diciembre de 2026 en un runner Strix Halo X2-LA03-S04-D06 con Linux.

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible. Las puertas de correctitud del paquete (`kernel_tests`, `golden`, `compare`, `kl`) aparecen sin evidencia.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el GGUF en Q4_K_XL de 12B ocupa del orden de 7-8 GB de pesos, pero el paquete no publica el consumo de memoria del preset.
- GPU recomendadas: AMD Strix Halo (APU con memoria unificada), único hardware con mediciones publicadas.
- Cabe en GPU de consumo: no hay datos para RTX 4090 u otras GPUs NVIDIA; el runtime está orientado a `amdgpu://` sobre ROCm.
- Opciones de despliegue: `loom-serve` compilado desde el commit `85a695125d` de `loom-port` (`bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`), o Lemonade mediante `lemonade pull loom-draft/unsloth-gemma-3-12b-it-loom` cuando la versión publicada lo soporte.
- Latencia y throughput: 26,3 tok/s en decode con prompt corto y 20,6 tok/s con 32k de contexto; prefill entre 353,9 y 391,2 tok/s según longitud del documento, medidos a 85 W en Strix Halo.
- Nota operativa: la espera activa (`completion_spin_ns=4294967295`) consume CPU mientras la GPU trabaja; `--pool_backing=fixed` reserva el pool de memoria por adelantado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `loom-draft/unsloth-gemma-3-12b-it-loom` | 12B denso | 40.960 tokens (preset Loom) | 26,3 tok/s decode en Strix Halo; sin benchmarks de calidad publicados | MIT | Paquete Loom en borrador; requiere `loom-serve` compilado |
| `unsloth/gemma-3-12b-it-GGUF` | 12B denso | Contexto nativo de Gemma 3 12B (no detallado aquí) | Referencia de llama.cpp en las mismas mediciones | Según el modelo base (no detallada aquí) | GGUF estándar, ampliamente soportado |
| Gemma 3 12B instruct (formato original de Google) | 12B denso | No disponible en la información proporcionada | No disponible en la información proporcionada | No disponible en la información proporcionada | Pesos originales del modelo base |

La comparativa se limita al mismo modelo en distintos empaquetados; no se dispone de datos de alternativas de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- Runtime en borrador: las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade no pueden servir estos programas; hay que compilar `loom-serve` desde el commit indicado.
- Sin evidencia de correctitud: las puertas `kernel_tests`, `golden`, `compare` y `kl` figuran como "no evidence", por lo que no hay garantía publicada de que las salidas coincidan con la referencia de llama.cpp.
- Concurrencia limitada a 1 petición simultánea y salida máxima de 4.096 tokens por preset.
- Sin tool calling ni modo de razonamiento expuesto; la entrada de imagen del modelo original no está soportada por Loom.
- El prefill es entre un 47 % y un 51 % más lento que llama.cpp en todas las longitudes medidas, lo que penaliza cargas con documentos largos.
- Sesgos y riesgo de alucinación: no se documentan en la información proporcionada; son los inherentes al modelo Gemma 3 12B instruct subyacente.
- Idiomas soportados no disponibles en la información proporcionada.
- Licencia MIT declarada en los metadatos del paquete; conviene verificar las condiciones del modelo base de Google antes de uso comercial.
- El repositorio tiene 0,0 GB de tamaño y 98 descargas: no hay evidencia de mantenimiento ni de comunidad.
- Medidas de rendimiento tomadas en runners DevLab concretos que varían entre sesiones; no son extrapolables sin recalibrar.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/unsloth-gemma-3-12b-it-loom
- Modelo base GGUF: https://huggingface.co/unsloth/gemma-3-12b-it-GGUF
- Generador `loom-port`: https://github.com/loom-fun/loom-port
- Commit de `loom-port` usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Runtime `ROCm/hrx-system`: https://github.com/ROCm/hrx-system
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecución de benchmark (DevLab Dispatch): https://github.com/loom-fun/loom-port/actions/runs/50659470267
