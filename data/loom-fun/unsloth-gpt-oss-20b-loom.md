# loom-fun/unsloth-gpt-oss-20b-loom

## Resumen

`loom-fun/unsloth-gpt-oss-20b-loom` es un paquete de despliegue distribuido en formato Loom (programas `.loom` y una tarjeta `model.json`) que empaqueta el checkpoint GGUF sin modificar `unsloth/gpt-oss-20b-GGUF`, en su variante `gpt-oss-20b-Q4_K_M.gguf`. El modelo subyacente es gpt-oss-20b, un modelo abierto de OpenAI de tipo transformer con mezcla de expertos (MoE) y 20 mil millones de parametros, del que unsloth publica la cuantizacion GGUF. Este paquete lo adapta especificamente a las GPUs AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) y AMD Radeon AI PRO R9700 (gfx1201, 32 GB), y se genera con el flujo de trabajo loom-skills.

El objetivo del paquete no es reentrenar ni modificar el modelo, sino ofrecer un artefacto listo para servir con alto rendimiento en hardware AMD mediante el motor `loom-serve` (del proyecto ROCm/hrx-system). La model card documenta comparativas de throughput frente a llama.cpp en ROCm y Vulkan sobre Strix Halo, con mejoras notables en prefill (entre +50 % y +57 %) y paridad o mejora ligera en decode de contexto corto (+3 %) y en agregado de 4 streams (+19 %).

Es relevante para desarrolladores e investigadores que trabajen con hardware AMD de consumo o workstation y quieran ejecutar un modelo MoE de 20B en cuantizacion Q4_K_M con una ruta de despliegue optimizada, integrable con Lemonade y con la API compatible con OpenAI que expone `loom-serve`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), segun el modelo base gpt-oss-20b |
| Parametros totales | 20 mil millones (modelo base gpt-oss-20b) |
| Parametros activos | no disponible en la informacion proporcionada |
| Longitud de contexto | hasta 64k tokens en la configuracion de referencia de llama.cpp ROCm (`-c 65536`); el paquete Loom no declara un valor propio |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (Q4_K_M); el paquete se distribuye como programas `.loom` y `model.json` |

## Arquitectura y entrenamiento

El paquete no introduce cambios en los pesos: sirve el GGUF `gpt-oss-20b-Q4_K_M.gguf` de unsloth, que corresponde al modelo gpt-oss-20b de OpenAI. La arquitectura del modelo base es un transformer con mezcla de expertos (MoE) de 20B parametros totales; la model card de este paquete no detalla el numero de parametros activos, la composicion del dataset de entrenamiento, el numero de tokens vistos ni si hubo fases de RLHF o DPO. Tampoco se documentan innovaciones de atencion ni decodificacion especulativa propias del modelo.

La innovacion tecnica de este artefacto esta en el runtime: `loom-serve` ejecuta el GGUF sobre GPUs AMD mediante el backend `amdgpu://`, con opciones como `completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU) y `--pool_backing=fixed` (reserva fija del pool de memoria). La model card menciona que existe un modelo de drafting (`z-lab/gpt-oss-20b-DFlash`) pero que no hay GGUF cargable por llama.cpp aguas arriba, por lo que las mediciones se hicieron sin decodificacion especulativa.

## Capacidades

- Generacion de texto y conversacion multi-turno a traves de una API compatible con OpenAI (`/v1/chat/completions`).
- Parametro `reasoning_effort` (por ejemplo `low`) expuesto en la peticion, heredado de gpt-oss.
- Razonamiento y respuestas de tipo asistente, segun el comportamiento del modelo base gpt-oss-20b.
- Soporte de contexto largo: las pruebas de rendimiento cubren prompts de hasta 32k tokens y la configuracion de llama.cpp de referencia usa 64k.
- Servicio concurrente: la model card reporta mediciones agregadas con 4 streams paralelos.
- Integracion con Lemonade mediante `lemonade pull loom-fun/unsloth-gpt-oss-20b-loom`.
- Capacidades especificas de codigo, matematicas, tool calling, agentes, vision o audio: no disponibles en la informacion proporcionada para este paquete.

## Casos de uso

- Despliegue local en workstation AMD: servir el modelo con `loom-serve` sobre una Radeon AI PRO R9700 de 32 GB para prototipado y evaluacion de asistentes conversacionales, aprovechando que el GGUF Q4_K_M cabe en la VRAM de la tarjeta.
- Inferencia en equipos Strix Halo: ejecutar el modelo en un Ryzen AI Max+ 395 para entornos de desarrollo sin GPU dedicada, con un decode de aproximadamente 80 tok/s en contexto corto y 53,6 tok/s a 32k de contexto.
- Procesamiento de documentos largos: usar el prefill medido de 1.995 a 2.597 tok/s para indexar o resumir documentos de hasta 32k tokens en pipelines de recuperacion aumentada.
- Servicio multi-cliente ligero: con 4 streams el sistema alcanza 173,4 tok/s agregados, adecuado para un pequeno equipo interno que consulte el modelo de forma concurrente.
- Integracion en herramientas compatibles con OpenAI: cualquier cliente que hable el protocolo de chat completions puede apuntar a `http://127.0.0.1:8080/v1/chat/completions` sin adaptadores adicionales.
- Evaluacion comparativa de motores: usar el paquete como referencia reproducible para medir Loom frente a llama.cpp ROCm o Vulkan sobre el mismo GGUF y las mismas prompts.
- Distribucion via Lemonade: incorporar el modelo a un catalogo local con un solo comando, util para equipos que estandarizan su stack de inferencia en AMD.

## Benchmarks y rendimiento

Rendimiento en AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), Loom frente al mejor llama.cpp (ROCm o Vulkan), mismo GGUF y mismas prompts:

| Metrica | Loom (tok/s) | Margen vs mejor llama.cpp | % de roofline |
|---|---|---|---|
| Decode, prompt corto | 80,6 | +3 % | 87 % |
| Decode, contexto 2k | 75,6 | +0 % | 83 % |
| Decode, contexto 32k | 53,6 | -11 % | 77 % |
| Prefill, documento 1k | 2.322,6 | +51 % | 24 % |
| Prefill, documento 2k | 2.478,5 | +50 % | 26 % |
| Prefill, documento 8k | 2.597,0 | +57 % | 30 % |
| Prefill, documento 16k | 2.334,1 | +51 % | 30 % |
| Prefill, documento 32k | 1.995,8 | +53 % | 31 % |
| 4 streams, decode agregado | 173,4 | +19 % | 48 % |
| Decodificacion especulativa, tokens aceptados | n/a | n/a | n/a |

Notas de metodologia segun la model card: llama.cpp ROCm `llamacpp-rocm/b1374` y Vulkan `llamacpp-vulkan/b12211`, medidos el 2026-11-13; Loom medido el 2026-12-01 con hrx-loom 0.3.0; medianas de 3 sesiones (2 en el caso de 4 streams); sin barrido de tuning en ningun motor; sin drafting en ninguna de las filas. La seccion de rendimiento para Radeon AI PRO R9700 aparece truncada en la informacion disponible, por lo que no se incluyen cifras para esa GPU.

## Requisitos de hardware

- GPUs soportadas explicitamente: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) y AMD Radeon AI PRO R9700 (gfx1201, 32 GB).
- VRAM estimada: el GGUF Q4_K_M de un modelo de 20B ocupa del orden de 12-13 GB; la R9700 dispone de 32 GB, por lo que sobra margen para contexto largo y pool fijo. En Strix Halo la memoria es unificada y la model card cita 216 GB/s de ancho de banda y 59 TFLOP/s como techo de roofline.
- Cabe en GPU de consumo: si, en tarjetas con al menos 16 GB de VRAM para Q4_K_M; la model card solo certifica el rendimiento en las dos GPUs AMD indicadas.
- Opciones de despliegue: `loom-serve` (via `pipx install "hrx-loom[hf]==0.3.0"` y `loom-fetch`), Lemonade (`lemonade pull`), y llama.cpp ROCm o Vulkan como alternativas para cargar el mismo GGUF.
- Latencia y throughput: ver tabla de benchmarks; decode de 80,6 tok/s en contexto corto y prefill de hasta 2.597 tok/s en Strix Halo.
- Ajustes recomendados: `completion_spin_ns=4294967295` y `--pool_backing=fixed` para reproducir las mediciones de la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / despliegue | Notas |
|---|---|---|---|---|---|
| loom-fun/unsloth-gpt-oss-20b-loom | 20B (MoE) | hasta 64k en config de referencia | MIT | GGUF Q4_K_M + paquete Loom | Optimizado para Strix Halo y R9700 con loom-serve |
| unsloth/gpt-oss-20b-GGUF | 20B (MoE) | no disponible | MIT (heredada del base) | GGUF | Checkpoint origen, sin paquete de despliegue |
| gpt-oss-20b (OpenAI) | 20B (MoE) | no disponible | MIT | pesos originales | Modelo base sin cuantizar |

No se dispone en la informacion proporcionada de datos de benchmarks de modelos alternativos de la misma categoria para comparar rendimiento; las unicas cifras son las de Loom frente a llama.cpp sobre el mismo GGUF.

## Limitaciones y advertencias

- El paquete no modifica los pesos: hereda todos los sesgos, riesgos de alucinacion y limitaciones del modelo base gpt-oss-20b, que no se documentan en esta model card.
- La cuantizacion Q4_K_M introduce perdida de precision respecto a los pesos originales; no se han publicado evaluaciones de calidad para esta variante en la informacion disponible.
- Idiomas soportados no declarados; no se puede garantizar un comportamiento multilingue concreto.
- El rendimiento certificado se limita a Strix Halo y Radeon AI PRO R9700; en otras GPUs AMD o en NVIDIA no hay mediciones.
- El decode a 32k de contexto es un 11 % mas lento que el mejor llama.cpp, por lo que en cargas de contexto muy largo llama.cpp puede ser preferible.
- El paquete depende de versiones concretas (`hrx-loom[hf]==0.3.0`) y de un flujo de trabajo propio (loom-skills); la reproducibilidad futura no esta garantizada.
- El repositorio ocupa 0.0 GB segun los metadatos, lo que sugiere que los pesos se descargan aparte mediante `loom-fetch`; conviene verificar la integridad del GGUF antes de produccion.
- La licencia MIT permite uso comercial, pero conviene revisar las condiciones del modelo base gpt-oss-20b y del checkpoint de unsloth.
- Los resultados de busqueda web disponibles no son relevantes para este modelo (corresponden a la herramienta de grabacion de pantalla Loom), por lo que no aportan informacion adicional.

## Enlaces

- Hugging Face: https://huggingface.co/loom-fun/unsloth-gpt-oss-20b-loom
- Modelo base (GGUF): https://huggingface.co/unsloth/gpt-oss-20b-GGUF
- Repositorio Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Flujo loom-skills: https://github.com/loom-fun/loom-skills
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade (instalacion): https://lemonade-server.ai/docs/guide/install/
- Run de medicion Loom (DevLab Dispatch): https://github.com/loom-fun/loom-skills/actions/runs/46557006880
- Run de medicion llama.cpp (DevLab Dispatch): https://github.com/loom-fun/loom-skills/actions/runs/43392400146/job/131775276660
