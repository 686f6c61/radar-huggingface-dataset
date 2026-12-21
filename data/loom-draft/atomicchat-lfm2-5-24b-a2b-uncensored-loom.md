# loom-draft/AtomicChat-LFM2.5-24B-A2B-Uncensored-loom

## Resumen

`loom-draft/AtomicChat-LFM2.5-24B-A2B-Uncensored-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado automáticamente con la herramienta `loom-port` a partir del checkpoint GGUF `AtomicChat/LFM2.5-24B-A2B-Uncensored-GGUF`, en su variante `LFM2.5-24B-A2B-Uncensored-AD-Q4_K_M.gguf`. No es un modelo entrenado por `loom-draft`: es un artefacto de portabilidad que traduce los kernels de un GGUF ya existente al runtime Loom de ROCm/hrx-system para su ejecución sobre GPUs AMD.

El modelo subyacente pertenece a la familia LFM2.5 de LiquidAI, en configuración 24B-A2B (24.000 millones de parámetros totales con aproximadamente 2.000 millones activos, arquitectura MoE), en una variante "Uncensored" publicada por AtomicChat. El paquete está orientado específicamente a hardware AMD Strix Halo y se publica como borrador de runtime: requiere una compilación concreta de `loom-serve` desde el commit `85a695125d` de loom-port, ya que las versiones publicadas de hrx-loom 0.3.0 y Lemonade todavía no pueden servirlo.

Su relevancia es acotada pero técnica: demuestra la viabilidad de ejecutar un MoE de 24B cuantizado a Q4_K_M en un APU AMD Strix Halo con un rendimiento de decodificación de 91,3 tok/s en prompt corto, un 9 % por encima del mejor backend de llama.cpp ROCm/Vulkan en la misma máquina, aunque con prefill entre un 3 % y un 21 % por debajo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (familia LFM2.5 de LiquidAI); detalles internos no disponibles en la informacion proporcionada |
| Parametros totales | 24B (segun el nombre del checkpoint base) |
| Parametros activos | A2B, aproximadamente 2B activos (segun el nombre del checkpoint base) |
| Longitud de contexto | 40.960 tokens por peticion (limite del preset Loom); el GGUF base se sirve con `-c 65536` en las pruebas comparativas |
| Tipos de cuantizacion | Q4_K_M (variante `AD-Q4_K_M` del checkpoint base) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint base) empaquetado como programas `.loom` + `model.json` |

## Arquitectura y entrenamiento

El paquete no incluye informacion sobre el entrenamiento del modelo base. Por el nombre del checkpoint (`LFM2.5-24B-A2B`) se trata de un modelo de la familia LFM2.5 de LiquidAI con arquitectura Mixture-of-Experts de 24B parámetros totales y unos 2B activos por token, lo que explica el rendimiento de decodificación observado en un APU: el coste por token generado depende de los parámetros activos, no de los totales. La variante "Uncensored" procede de AtomicChat y presumiblemente elimina o relaja los filtros de rechazo del modelo original, aunque no se documenta la metodología de ese ajuste.

La innovación técnica de este repositorio no está en el modelo sino en el runtime: `loom-port` genera, sin intervención de un LLM en el bucle, kernels y programas Loom a partir del GGUF sin modificar, dirigidos a ROCm/hrx-system. El paquete fija dos parámetros de ejecución relevantes: `completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU, que consume CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed` (reserva por adelantado el pool de memoria del preset en lugar de crecimiento elástico). Las mediciones publicadas se hicieron con esa configuración.

## Capacidades

- Generacion de texto conversacional a traves de una API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por peticion en el preset Loom, con salida maxima de 4.096 tokens.
- Concurrencia limitada a 1 peticion simultanea en el preset publicado.
- Tool calling: no determinado en la model card.
- Razonamiento / modo thinking: no determinado en la model card.
- Razonamiento con esfuerzo configurable: no aplicable segun la model card.
- Decodificacion especulativa: no aplicable (el GGUF no incluye cabeza MTP y no hay drafter publicado para este modelo exacto).
- Entrada de imagen: no aplicable.
- Entrada o salida de audio: no aplicable.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Inferencia local en APUs AMD Strix Halo: el paquete existe precisamente para servir un MoE de 24B en Q4_K_M sobre GPU integrada AMD con el runtime Loom, con 91,3 tok/s de decodificacion en prompt corto y 61,5 tok/s tras 32k tokens de contexto, lo que permite asistentes locales con ventanas largas sin GPU dedicada.
- Procesado de documentos largos en local: con 40.960 tokens de contexto y un prefill de 2.469 tok/s en documentos de 8k y 1.728 tok/s en 32k, es viable resumir, extraer datos o responder preguntas sobre contratos, informes o expedientes de decenas de miles de tokens en una sola pasada.
- Evaluacion comparativa de runtimes: el paquete incluye una metodologia reproducible frente a llama.cpp ROCm (`llamacpp-rocm/b1412`) con los mismos prompts, el mismo GGUF y la misma maquina, por lo que sirve como banco de pruebas para medir el estado de madurez de Loom frente a llama.cpp en hardware AMD.
- Desarrollo de kernels y portabilidad de GGUF: al generarse con `loom-port` sin modificar el checkpoint, es un caso de referencia para quien quiera portar otros GGUF a Loom o validar la generacion automatica de kernels.
- Chat de proposito general sin filtros de rechazo: la variante Uncensored de AtomicChat esta pensada para escenarios donde se requiere que el modelo no decline peticiones por politicas de contenido, por ejemplo generacion creativa sin restricciones editoriales o investigacion sobre comportamiento de modelos sin alineamiento.
- Prototipado de agentes conversacionales de un solo hilo: la API compatible con OpenAI y el limite de 1 peticion concurrente lo hacen adecuado para demos y prototipos de agentes secuenciales, no para servicios con trafico paralelo.

## Benchmarks y rendimiento

Rendimiento medido en runners AMD DevLab Dispatch Strix Halo a 85 W, comparado con llama.cpp ROCm `llamacpp-rocm/b1412` sobre el mismo GGUF, misma maquina y mismos prompts. Medianas de 3 sesiones.

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 91,3 | +9 % |
| Decode tok/s, contexto de 2k | 88,9 | +8 % |
| Decode tok/s, contexto de 32k | 61,5 | -7 % |
| Prefill tok/s, documento de 1k | 1.906,9 | -21 % |
| Prefill tok/s, documento de 2k | 2.196,8 | -5 % |
| Prefill tok/s, documento de 8k | 2.469,4 | -3 % |
| Prefill tok/s, documento de 16k | 2.110,6 | -7 % |
| Prefill tok/s, documento de 32k | 1.728,2 | -15 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificacion especulativa, tokens aceptados | no aplicable | no aplicable |

No se han publicado resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Las puertas de correccion del paquete (`kernel_tests`, `golden`, `compare`, `kl`) figuran como "sin evidencia" en la model card, es decir, no hay validacion publicada de que la salida de Loom coincida token a token con la referencia de llama.cpp.

## Requisitos de hardware

- Hardware objetivo: AMD Strix Halo (APU con memoria unificada), con el backend `amdgpu://` de hrx-system. Las mediciones se hicieron en runners AMD DevLab Dispatch a 85 W.
- VRAM/memoria estimada: no disponible de forma explicita. Un GGUF Q4_K_M de un modelo de 24B ocupa del orden de 13-15 GB de pesos, mas el pool de memoria del preset, que con `--pool_backing=fixed` se reserva por adelantado; el contexto de 40.960 tokens anade la cache KV correspondiente.
- GPU recomendadas: AMD Strix Halo es el unico hardware soportado y medido en la informacion disponible. No se documenta soporte para A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: si, en APUs AMD Strix Halo con memoria unificada suficiente; no hay datos para GPUs de consumo NVIDIA.
- Opciones de despliegue: `loom-serve` compilado desde el commit `85a695125d` de loom-port con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`; `loom-fetch` para descargar el paquete; Lemonade como cliente de descarga (`lemonade pull`), aunque la model card advierte de que las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servir estos programas todavia.
- Latencia y throughput: 91,3 tok/s de decode en prompt corto, 88,9 tok/s a 2k de contexto y 61,5 tok/s a 32k; prefill entre 1.728 y 2.469 tok/s segun la longitud del documento. El roofline no se calculo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este paquete (LFM2.5-24B-A2B Uncensored, Q4_K_M, Loom) | 24B totales / ~2B activos | 40.960 tokens en el preset | 91,3 tok/s decode corto; 1.906-2.469 tok/s prefill en Strix Halo | MIT | Hugging Face, runtime en borrador |
| Mismo GGUF en llama.cpp ROCm b1412 | 24B totales / ~2B activos | 65.536 tokens (`-c 65536`) | Base de comparacion: Loom le saca +9 % en decode corto pero pierde hasta 21 % en prefill de 1k | MIT (hereda) | Ampliamente disponible |
| AtomicChat/LFM2.5-24B-A2B-Uncensored-GGUF | 24B totales / ~2B activos | no disponible | no disponible | MIT | Hugging Face, checkpoint base |
| Modelos MoE de ~24B en Q4_K_M (categoria generica) | ~24B totales | variable | no disponible | variable | no disponible |

La comparativa con otros modelos de la misma categoria no esta documentada en la informacion proporcionada; la unica comparacion publicada es contra llama.cpp sobre el mismo checkpoint y la misma maquina.

## Limitaciones y advertencias

- Runtime en estado de borrador: los programas se generaron contra una revision concreta de ROCm/hrx-system (`cffb8e5e85`) y no funcionan con hrx-loom 0.3.0 ni con Lemonade publicados; es necesario compilar `loom-serve` desde el commit indicado.
- Sin validacion de correccion publicada: las puertas `kernel_tests`, `golden`, `compare` y `kl` figuran como "sin evidencia", por lo que no hay garantia documentada de que las salidas coincidan con la referencia de llama.cpp.
- Concurrencia de 1 peticion: el preset solo admite una peticion simultanea, lo que descarta usos con trafico paralelo sin cambios en el preset.
- Salida maxima de 4.096 tokens por peticion, por debajo de lo habitual en tareas de generacion larga.
- La espera activa (`completion_spin_ns=4294967295`) consume CPU mientras hay trabajo en la GPU; en maquinas compartidas puede ser un problema.
- Variante "Uncensored": al haberse relajado los filtros de rechazo, el riesgo de generar contenido inapropiado o danino es mayor; no se documenta la metodologia del ajuste ni sus sesgos.
- Riesgo de alucinacion: no hay evaluaciones publicadas de fidelidad ni de tasas de alucinacion.
- Idiomas soportados no disponibles: no se puede asumir un buen rendimiento en castellano sin evaluacion propia.
- Licencia MIT: permisiva para uso comercial, pero el modelo base y el checkpoint de AtomicChat pueden tener condiciones adicionales no reflejadas en este paquete; conviene revisar la licencia del checkpoint original.
- Rendimiento inferior a llama.cpp en prefill de contextos cortos (-21 % en 1k) y en contextos muy largos (-15 % en 32k y -7 % en decode a 32k), lo que penaliza cargas de trabajo con prompts largos.
- Hardware restringido a AMD Strix Halo; no hay soporte documentado para otras GPU.

## Enlaces

- Hugging Face: https://huggingface.co/loom-draft/AtomicChat-LFM2.5-24B-A2B-Uncensored-loom
- Checkpoint base: https://huggingface.co/AtomicChat/LFM2.5-24B-A2B-Uncensored-GGUF
- Repositorio ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecucion de benchmarks (DevLab Dispatch): https://github.com/loom-fun/loom-port/actions/runs/50516761253
