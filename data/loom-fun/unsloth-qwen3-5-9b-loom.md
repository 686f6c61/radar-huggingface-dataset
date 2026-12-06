# loom-fun/unsloth-Qwen3.5-9B-loom

## Resumen

`loom-fun/unsloth-Qwen3.5-9B-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) que envuelve el checkpoint GGUF sin modificar `unsloth/Qwen3.5-9B-GGUF` en cuantizacion Q4_K_M. El modelo subyacente es Qwen3.5-9B, un transformer de 9.000 millones de parametros con capacidad de vision (pipeline `image-text-to-text`), y el paquete lo adapta especificamente a las GPU AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) y AMD Radeon AI PRO R9700 (gfx1201, 32 GB) mediante el runtime `loom-serve` de la pila HRX/ROCm.

El problema que resuelve es de infraestructura, no de modelado: ofrece un artefacto listo para servir en hardware AMD con un preset de memoria fijo, decodificacion especulativa con DFlash y un servidor compatible con la API de chat completions de OpenAI. Segun la model card, el rendimiento supera al mejor backend de llama.cpp entre un 33 % y un 70 % segun la metrica (decode, prefill y agregado en 4 streams) en Strix Halo, con una tasa de aceptacion de tokens redactados del 73 % en decodificacion especulativa.

Es relevante ahora porque el ecosistema de inferencia en GPUs AMD de consumo y workstation carece de stacks tan optimizados como los de NVIDIA, y este paquete demuestra un camino reproducible (workflow `loom-skills`, runners DevLab) para servir modelos multimodales de 9B en hardware Radeon con cifras medidas y metodologia publicada. La licencia del paquete es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5-9B), multimodal image-text-to-text; paquete de despliegue Loom sobre GGUF |
| Parametros totales | 9.000 millones (9B, segun el nombre del checkpoint) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 65.536 tokens en la configuracion de llama.cpp ROCm del benchmark; 36.864 en Vulkan; el preset Loom sirve hasta 32k de contexto medido |
| Tipos de cuantizacion | Q4_K_M (checkpoint principal); Q8_0 para el modelo borrador DFlash |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (`Qwen3.5-9B-Q4_K_M.gguf`), empaquetado como programas `.loom` + `model.json` |

## Arquitectura y entrenamiento

El modelo base es Qwen3.5-9B en su variante multimodal (etiquetas `vision` e `image-text-to-text`), distribuido por Unsloth como GGUF. La model card del paquete no detalla la arquitectura interna ni el proceso de entrenamiento del modelo original: no se especifican numero de tokens de entrenamiento, composicion del dataset, ni si hubo RLHF, DPO o fases de alineacion. Lo que si se documenta es la capa de despliegue: Loom genera programas especificos por GPU a partir del workflow `loom-skills`, con un pool de memoria de respaldo fijo (`--pool_backing=fixed`) que reserva la memoria por adelantado en lugar de crecer de forma elastica.

La innovacion tecnica destacable es la decodificacion especulativa con DFlash: se empareja el modelo principal con el borrador `AtomicChat/Qwen3.5-9B-DFlash-GGUF` (Q8_0) y se ajusta la profundidad de borrador a 3 en Loom (frente a `--spec-draft-n-max 7` en llama.cpp). En las pruebas, el 73 % de los tokens redactados fueron aceptados. El servidor expone un endpoint compatible con `/v1/chat/completions` y admite el parametro `enable_thinking` en `chat_template_kwargs` para activar o desactivar el modo de razonamiento (etiquetas think).

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento opcional (etiquetas think), desactivable por peticion mediante `enable_thinking: false`.
- Procesamiento de imagen y texto (`image-text-to-text`): entrada multimodal con imagenes acompanando al prompt.
- Servidor con API compatible con OpenAI (`/v1/chat/completions`), lo que facilita integracion con clientes existentes.
- Decodificacion especulativa integrada con modelo borrador DFlash para reducir latencia en generacion token a token.
- Soporte de multiples streams concurrentes: el benchmark mide 4 peticiones paralelas con un agregado de 147,9 tok/s en Strix Halo.
- Contexto largo: prefill medido hasta 32k tokens de documento y decode medido tras 32k tokens de contexto.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Idiomas soportados: no disponible en la informacion proporcionada.

## Casos de uso

- Servicio de chat multimodal en hardware AMD: desplegar el paquete con `lemonade pull loom-fun/unsloth-Qwen3.5-9B-loom` o `loom-serve` permite exponer un endpoint compatible con OpenAI en una Radeon AI PRO R9700 o en un Ryzen AI Max+ 395, sin necesidad de recompilar ni convertir el GGUF.
- Procesamiento de documentos largos con imagenes: con prefill medido a 1.500-1.700 tok/s hasta 32k tokens, es adecuado para tareas de extraccion y resumen sobre documentos extensos acompanados de capturas o figuras.
- Analisis de imagenes en lote: el pipeline `image-text-to-text` permite clasificar, describir o extraer informacion de imagenes en pipelines automatizados, con la ventaja de que el modelo cabe en una GPU de 32 GB.
- Asistente de codigo y texto en estaciones de trabajo AMD: el modelo de 9B en Q4_K_M ocupa poco espacio y puede convivir con otras cargas en la misma GPU, sirviendo como asistente local para generacion y revision de texto.
- Prototipado de aplicaciones con API OpenAI: al exponer `/v1/chat/completions`, se puede apuntar cualquier SDK compatible con OpenAI al servidor local y validar flujos antes de migrar a infraestructura mayor.
- Evaluacion comparativa de motores de inferencia en AMD: el paquete incluye metodologia y cifras frente a llama.cpp ROCm y Vulkan, por lo que sirve como referencia reproducible para medir el rendimiento de un mismo GGUF en distintos backends.
- Despliegue con razonamiento controlado: activar o desactivar el modo de pensamiento por peticion permite usar el modelo tanto para respuestas rapidas como para tareas que requieren cadena de razonamiento, segun el coste de latencia aceptable.

## Benchmarks y rendimiento

Rendimiento medido en AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), Loom frente al mejor backend de llama.cpp (ROCm b1374 o Vulkan b12211), mismo GGUF y mismos prompts:

| Metrica | Loom | Margen vs mejor llama.cpp | % de roofline |
|---|---|---|---|
| Decode tok/s, prompt corto | 62,0 | +61 % | 60 % |
| Decode tok/s, contexto 2k | 56,3 | +52 % | 54 % |
| Decode tok/s, contexto 32k | 45,7 | +45 % | 55 % |
| Prefill tok/s, documento 1k | 1638,8 | +61 % | 52 % |
| Prefill tok/s, documento 2k | 1665,5 | +60 % | 53 % |
| Prefill tok/s, documento 8k | 1704,8 | +63 % | 56 % |
| Prefill tok/s, documento 16k | 1634,2 | +65 % | 56 % |
| Prefill tok/s, documento 32k | 1499,6 | +70 % | 55 % |
| 4 streams, decode agregado tok/s | 147,9 | +33 % | 83 % |
| Decodificacion especulativa, tokens aceptados | 73 % | n/a | n/a |

Metodologia resumida: valores medianos de 3 sesiones (2 en el caso de 4 streams); Loom medido el 2026-11-30 (run 46508704887) y llama.cpp el 2026-11-13 (run 43376548212), en runners DevLab del mismo tipo pero jobs distintos. En las filas de 1 stream se usa DFlash en ambos motores con profundidad de borrador propia (3 en Loom, 7 en llama.cpp); en 4 streams se desactiva el borrado. No se han publicado resultados de benchmarks del modelo base (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el checkpoint Q4_K_M de un modelo de 9B ronda los 5,5-6 GB de pesos; el paquete reserva un pool de memoria fijo que incluye pesos, cache KV para contexto largo y el borrador DFlash en Q8_0.
- GPU soportadas explicitamente: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) y AMD Radeon AI PRO R9700 (gfx1201, 32 GB).
- Cabe en GPU de consumo AMD con memoria unificada o dedicada suficiente; no se documenta soporte para GPUs NVIDIA en este paquete.
- Despliegue: `loom-serve` (via `pipx install "hrx-loom[hf]==0.3.0"`) o Lemonade (`lemonade pull loom-fun/unsloth-Qwen3.5-9B-loom`). El GGUF subyacente tambien puede servirse con llama.cpp ROCm o Vulkan, con rendimiento inferior segun el benchmark.
- Throughput medido en Strix Halo: 62,0 tok/s en decode con prompt corto, 45,7 tok/s a 32k de contexto, 147,9 tok/s agregados con 4 streams y 1.500-1.700 tok/s de prefill.
- Ajustes relevantes: `completion_spin_ns=4294967295` (espera activa de completaciones GPU, consume CPU) y `--pool_backing=fixed` (reserva de memoria por adelantado); las cifras del benchmark usan ambos.
- Latencia en Radeon AI PRO R9700: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen3.5-9B (este paquete Loom) | 9B | hasta 65k en la config del benchmark; 32k medido | MIT | GGUF + paquete Loom para AMD | Vision, decodificacion especulativa DFlash, servidor OpenAI-compatible |
| unsloth/Qwen3.5-9B-GGUF (base) | 9B | no disponible | no disponible | GGUF en Hugging Face | Mismo checkpoint sin el empaquetado ni los presets de Loom |
| llama.cpp ROCm / Vulkan sobre el mismo GGUF | 9B | 65k (ROCm) / 36k (Vulkan) en el benchmark | MIT (llama.cpp) | Multiplataforma | 33-70 % menos throughput que Loom en Strix Halo segun la model card |

No se dispone de datos de benchmarks del modelo base frente a alternativas de otros fabricantes (Llama, Gemma, Mistral) en la informacion proporcionada, por lo que la comparativa se limita al mismo checkpoint y a los motores de inferencia evaluados.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos, tasas de alucinacion ni evaluaciones de seguridad del modelo base.
- Idiomas soportados no especificados; no se garantiza un rendimiento uniforme fuera del ingles y el chino habituales en la familia Qwen.
- El soporte de tool calling, agentes y razonamiento multi-paso no esta documentado en la informacion disponible; conviene validarlo antes de usarlo en produccion.
- El paquete esta orientado exclusivamente a GPUs AMD concretas (gfx1151 y gfx1201); no hay garantia de funcionamiento en otras GPU o en NVIDIA.
- Las cifras de rendimiento proceden de runners DevLab con jobs distintos para Loom y llama.cpp (fechas diferentes, mismo tipo de runner), con un margen de ruido declarado de +-3 %; no es una comparacion en la misma sesion.
- El ajuste `completion_spin_ns=4294967295` usa CPU de forma activa mientras hay trabajo en GPU, lo que puede afectar al rendimiento de otras cargas en el mismo equipo.
- El contexto maximo practico depende del preset de memoria fijo; superar los 32k medidos puede requerir reconfiguracion y mas VRAM.
- El modelo base es un Q4_K_M, por lo que existe perdida de calidad frente a precisiones superiores; no se publican metricas de degradacion.
- La licencia MIT del paquete no exime de verificar la licencia del checkpoint base `unsloth/Qwen3.5-9B-GGUF`, que no se detalla en la informacion disponible.

## Enlaces

- Hugging Face del paquete: https://huggingface.co/loom-fun/unsloth-Qwen3.5-9B-loom
- Checkpoint base GGUF: https://huggingface.co/unsloth/Qwen3.5-9B-GGUF
- Modelo borrador DFlash: https://huggingface.co/AtomicChat/Qwen3.5-9B-DFlash-GGUF
- Repositorio HRX/ROCm: https://github.com/ROCm/hrx-system
- Workflow loom-skills: https://github.com/loom-fun/loom-skills
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
- Run de benchmark Loom (2026-11-30): https://github.com/loom-fun/loom-skills/actions/runs/46508704887
- Run de benchmark llama.cpp (2026-11-13): https://github.com/loom-fun/loom-skills/actions/runs/43376548212/job/131724300389
