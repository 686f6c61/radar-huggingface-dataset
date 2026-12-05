# loom-fun/bartowski-Nanbeige4.3-33B-loom

## Resumen

`loom-fun/bartowski-Nanbeige4.3-33B-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) para el checkpoint GGUF `Nanbeige_Nanbeige4.3-33B-Q4_K_M.gguf`, publicado por bartowski. El modelo subyacente es Nanbeige4.3-33B, un modelo de lenguaje de 33.000 millones de parametros desarrollado por Nanbeige, distribuido en cuantizacion Q4_K_M. El autor del paquete, loom-fun, no entrena ni modifica los pesos: empaqueta el GGUF sin cambios para su ejecucion en GPUs AMD.

El interes del paquete es de infraestructura, no de modelado: proporciona presets optimizados para dos aceleradores AMD concretos, el Ryzen AI Max+ 395 "Strix Halo" (gfx1151) y la Radeon AI PRO R9700 (gfx1201, 32 GB), y se ejecuta con el runtime `loom-serve` (paquete `hrx-loom[hf]==0.3.0`). Segun la model card, supera a llama.cpp en prefill entre un 33 % y un 47 % en documentos de 2k a 32k tokens en Strix Halo, y ofrece una decodificacion comparable o ligeramente superior.

La relevancia actual esta en el soporte de primera clase para hardware AMD de consumo y profesional con ROCm, un ecosistema donde las opciones de inferencia optimizadas son mas escasas que en CUDA. La licencia MIT y el formato GGUF facilitan su adopcion, aunque la documentacion publica sobre el modelo base (idiomas, contexto, benchmarks de calidad) es practicamente inexistente en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Nanbeige4.3-33B; el paquete no documenta la arquitectura interna) |
| Parametros totales | 33B (segun el nombre del modelo) |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 65.536 tokens configurados en llama.cpp ROCm; 32k medidos en pruebas de prefill; contexto nativo del modelo base no disponible |
| Tipos de cuantizacion | Q4_K_M (checkpoint empaquetado); otras cuantizaciones del base disponibles en el repositorio de bartowski, no listadas aqui |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (Q4_K_M), empaquetado como programa Loom (`.loom`) con tarjeta `model.json` |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura del modelo base Nanbeige4.3-33B en la documentacion proporcionada: no se especifica si es un transformer denso, un Mixture of Experts o una arquitectura hibrida, ni el numero de capas, dimensiones ocultas o cabezas de atencion. Tampoco hay datos sobre el corpus de entrenamiento, el numero de tokens, la composicion del dataset ni si se aplicaron tecnicas de alineacion como RLHF o DPO.

Lo que si documenta la model card es la capa de despliegue. El paquete Loom incluye presets de memoria (`--pool_backing=fixed`) que reservan el pool de memoria de forma anticipada en lugar de crecer de forma elastica, y un parametro `completion_spin_ns=4294967295` que activa la espera activa de las finalizaciones de GPU (consume CPU mientras hay trabajo en vuelo en la GPU). Las mediciones de rendimiento de la tarjeta usan esta configuracion. No hay cabecera MTP (multi-token prediction) en el GGUF ni drafter publicado para este modelo exacto, por lo que la decodificacion especulativa no esta disponible en ninguna de las dos engines comparadas.

## Capacidades

- Generacion de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`), con soporte de plantilla de chat y parametro `enable_thinking` para activar o desactivar el modo de razonamiento opcional.
- Modo de razonamiento ("thinking") opcional, desactivado por defecto en el ejemplo de la tarjeta; las etiquetas think se gestionan a traves de `chat_template_kwargs`.
- Servicio multi-stream: la tarjeta reporta pruebas con 4 peticiones paralelas y decodificacion agregada de 42,8 tok/s en Strix Halo.
- Capacidades especificas del modelo base (codigo, matematicas, tool calling, vision, audio, multilingue): no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local en estacion de trabajo AMD: el paquete permite levantar un endpoint compatible con OpenAI en una Ryzen AI Max+ 395 o una Radeon AI PRO R9700 con un solo comando (`loom-serve`), adecuado para prototipos de chat sin depender de servicios en la nube.
- Procesamiento de documentos largos en local: con prefill de 270 a 431 tok/s en documentos de 1k a 32k tokens, el modelo puede ingerir contratos, informes o transcripciones extensas en plazos razonables dentro de una GPU de 32 GB.
- Evaluacion de modelos de 33B en hardware AMD: util para equipos que quieran medir calidad y latencia de un modelo de esta escala en ROCm antes de comprometerse con infraestructura de produccion.
- Backend de chat para herramientas internas: la compatibilidad con la API de OpenAI permite conectarlo a frameworks de agentes o interfaces tipo Open WebUI sin adaptadores adicionales.
- Servicio multi-usuario ligero: los 42,8 tok/s agregados con 4 streams lo hacen viable para un equipo pequeno con cargas conversacionales moderadas.
- Laboratorio de cuantizacion: al ser un GGUF Q4_K_M sin modificar, sirve para comparar el efecto de la cuantizacion de 4 bits en la calidad de salida frente a otras variantes del mismo modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La model card unicamente reporta rendimiento de inferencia frente a llama.cpp en Strix Halo (gfx1151):

| Metrica | Loom | Margen vs mejor llama.cpp | % del roofline |
|---|---|---|---|
| Decode tok/s, prompt corto | 11,2 | +5 % | 105 % |
| Decode tok/s, contexto 2k | 10,7 | +3 % | 102 % |
| Decode tok/s, contexto 32k | 8,0 | +3 % | 100 % |
| Prefill tok/s, documento 1k | 431,9 | +34 % | 46 % |
| Prefill tok/s, documento 2k | 430,4 | +33 % | 46 % |
| Prefill tok/s, documento 8k | 413,2 | +44 % | 47 % |
| Prefill tok/s, documento 16k | 359,0 | +47 % | 45 % |
| Prefill tok/s, documento 32k | 270,3 | +45 % | 39 % |
| 4 streams, decode agregado tok/s | 42,8 | +10 % | 102 % |
| Decodificacion especulativa, tokens aceptados | n/a | n/a | n/a |

Metodologia: comparacion contra llama.cpp ROCm `llamacpp-rocm/b1374` y llama.cpp Vulkan `llamacpp-vulkan/b12211`, mismo GGUF, mismo tipo de runner DevLab, mismos prompts, mediana de 3 sesiones (2 en el caso de 4 streams). Loom medido el 2026-12-01 (run 46561387630) y llama.cpp el 2026-11-13 (run 43376548212). Sin barrido de tuning en ninguna de las dos engines. El roofline se estima con 216 GB/s de ancho de banda efectivo y 59 TFLOP/s. Los valores marcados por encima del 100 % del roofline indican que la estimacion es conservadora.

## Requisitos de hardware

- VRAM estimada: el checkpoint Q4_K_M de un modelo de 33B ocupa aproximadamente 19-20 GB en disco y en memoria, aunque la tarjeta no desglosa el uso exacto.
- GPU soportadas segun la model card: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151, memoria unificada) y AMD Radeon AI PRO R9700 (gfx1201, 32 GB de VRAM).
- GPU de consumo: no se documenta soporte para GPUs de consumo AMD o NVIDIA en este paquete; el preset esta ligado a los dos aceleradores anteriores.
- Despliegue: `loom-serve` con `hrx-loom[hf]==0.3.0` (instalable con pipx) o Lemonade (`lemonade pull loom-fun/bartowski-Nanbeige4.3-33B-loom`). No se mencionan vLLM, TGI ni Ollama para este paquete.
- Throughput medido en Strix Halo: 11,2 tok/s de decodificacion en prompt corto, 8,0 tok/s a 32k de contexto, 431,9 tok/s de prefill en documento de 1k y 42,8 tok/s agregados con 4 streams.
- Latencia: no se reporta latencia por peticion (time-to-first-token) en la informacion disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de calidad ni comparaciones con otros modelos de 33B. La unica comparacion documentada es de rendimiento de inferencia frente a llama.cpp ROCm y Vulkan ejecutando el mismo GGUF, que es una comparacion de engines, no de modelos.

## Limitaciones y advertencias

- El paquete no modifica los pesos: cualquier sesgo, riesgo de alucinacion o limitacion linguistica del modelo Nanbeige4.3-33B base se hereda sin cambios, y la informacion disponible no documenta ninguno de estos aspectos.
- La model card no especifica idiomas soportados, contexto nativo del modelo ni comportamiento en tool calling; conviene validar estas capacidades antes de usarlo en produccion.
- El soporte esta restringido a dos GPUs AMD concretas (Strix Halo y R9700); no hay garantia de funcionamiento en otras GPUs, y el ecosistema ROCm puede presentar diferencias de comportamiento frente a CUDA.
- Sin decodificacion especulativa: no hay cabecera MTP en el GGUF ni drafter publicado, por lo que no se puede acelerar la decodificacion con esa tecnica.
- Las mediciones comparativas son de sesiones distintas (llama.cpp el 2026-11-13, Loom el 2026-12-01) y con runners potencialmente diferentes; los margenes dentro de +-3 % se consideran empate.
- La licencia MIT se aplica al paquete de despliegue; la licencia del modelo base Nanbeige4.3-33B debe verificarse por separado en su repositorio de origen antes de un uso comercial.
- El modelo base es una cuantizacion de 4 bits, con la perdida de calidad asociada frente a pesos completos; no se han publicado evaluaciones de esa perdida en la informacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/loom-fun/bartowski-Nanbeige4.3-33B-loom
- Modelo base GGUF: https://huggingface.co/bartowski/Nanbeige_Nanbeige4.3-33B-GGUF
- Repositorio del runtime Loom: https://github.com/ROCm/hrx-system
- Workflow loom-skills: https://github.com/loom-fun/loom-skills
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
- Run de medicion Loom (2026-12-01): https://github.com/loom-fun/loom-skills/actions/runs/46561387630
- Run de medicion llama.cpp (2026-11-13): https://github.com/loom-fun/loom-skills/actions/runs/43376548212/job/131724300420
