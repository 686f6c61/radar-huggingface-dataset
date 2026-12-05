# loom-fun/lmstudio-community-Ornith-1.0-35B-loom

## Resumen

Ornith-1.0-35B-loom es un paquete de despliegue en formato Loom para el checkpoint GGUF sin modificar `lmstudio-community/Ornith-1.0-35B-GGUF` (variante Q4_K_M), empaquetado por el usuario loom-fun. No se trata de un modelo nuevo: es una distribucion optimizada del modelo Ornith-1.0-35B de ornith-ai orientada a su ejecucion sobre GPUs AMD, concretamente el Ryzen AI Max+ 395 "Strix Halo" (gfx1151) y la Radeon AI PRO R9700 (gfx1201, 32 GB). El paquete incluye programas `.loom` y una tarjeta `model.json` generados con el flujo de trabajo loom-skills.

El interes del paquete reside en el motor de inferencia Loom (hrx-loom 0.3.0), que segun las mediciones del autor supera a llama.cpp en ROCm y Vulkan sobre Strix Halo: hasta un 102 % mas de velocidad de prefill en documentos de 8k tokens y un 8 % mas de decodificacion en prompts cortos. El modelo subyacente es multimodal (image-text-to-text) y, por los datos de rendimiento, de arquitectura mixta de expertos (MoE).

La relevancia actual es doble: por un lado, ofrece una via practica de servir un modelo de 35B multimodal en hardware AMD de consumo y estaciones de trabajo; por otro, documenta con metodologia reproducible (runners DevLab, medianas de sesiones) el rendimiento comparado frente a llama.cpp, algo poco habitual en paquetes de despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | transformer multimodal (image-text-to-text); el autor menciona "mixture-of-experts" en la metodologia de roofline, sin detallar configuracion |
| Parametros totales | 35B (segun nombre del modelo) |
| Parametros activos | no disponible |
| Longitud de contexto | 65 536 tokens en la configuracion ROCm de llama.cpp comparada; el preset Loom no especifica valor propio |
| Tipos de cuantizacion | Q4_K_M (GGUF empaquetado) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF dentro de paquete Loom (`.loom` + `model.json`) |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo base Ornith-1.0-35B: no se detallan numero de capas, dimensiones, mecanismo de atencion ni composicion del dataset de entrenamiento. El nombre y el tamano indican un modelo de 35B parametros, y la referencia a "este modelo de mezcla de expertos" en la seccion de roofline sugiere una arquitectura MoE, aunque no se confirma el numero de expertos ni los parametros activos por token.

Lo que si esta documentado es la capa de despliegue: el paquete Loom incluye presets de memoria (`--pool_backing=fixed` reserva el pool de memoria por adelantado) y configuracion de espera activa de finalizacion en GPU (`completion_spin_ns=4294967295`). El paquete no incluye cabecera MTP ni drafter para decodificacion especulativa, por lo que esta tecnica no esta disponible. El checkpoint GGUF es el original de lmstudio-community, sin modificaciones.

## Capacidades

- Generacion de texto y conversacion multi-turno via API compatible con OpenAI (`/v1/chat/completions`).
- Procesamiento de imagen y texto (pipeline image-text-to-text): acepta entradas visuales junto a prompts de texto.
- Modo de razonamiento opcional, controlable mediante `chat_template_kwargs` con `enable_thinking` (por defecto desactivado en los ejemplos).
- Servicio concurrente: el paquete esta medido con 4 streams en paralelo.
- Contexto largo: soporta prompts de hasta 32k tokens en las pruebas publicadas (configuracion de 65 536 tokens en ROCm).
- Despliegue en hardware AMD via Loom, con integracion en Lemonade (`lemonade pull`).
- No se documentan capacidades de tool calling, function calling ni agentes multi-paso en la informacion disponible.

## Casos de uso

- Asistente conversacional local en estacion de trabajo AMD: con 71,9 tok/s de decodificacion a 2k de contexto en Strix Halo, es viable para chat interactivo multi-turno sin depender de la nube.
- Analisis de documentos largos: el prefill de 2 564 tok/s en documentos de 2k y 2 119 tok/s en 32k permite procesar informes extensos y responder preguntas sobre ellos en segundos.
- Descripcion y analisis de imagenes: al ser image-text-to-text, puede emplearse para extraer texto de capturas, describir diagramas tecnicos o clasificar imagenes con una explicacion en lenguaje natural.
- Servicio multi-usuario ligero: con 172,7 tok/s agregados en 4 streams, un unico nodo Strix Halo puede atender a un pequeno equipo interno mediante la API compatible con OpenAI.
- Prototipado de aplicaciones con razonamiento opcional: activando el modo thinking solo en consultas complejas y desactivandolo en el resto, se equilibra calidad y latencia en pipelines de agentes.
- Evaluacion de hardware AMD para IA: el paquete sirve como referencia reproducible para medir el rendimiento real de Strix Halo o R9700 antes de adquirir equipos.
- Despliegue en estacion R9700 de 32 GB: el preset `chat-r9700` permite servir el modelo Q4_K_M en una GPU profesional de 32 GB para entornos de desarrollo con requisitos de privacidad.

## Benchmarks y rendimiento

Rendimiento del motor Loom frente a llama.cpp sobre el mismo GGUF en Strix Halo (gfx1151), medido por el autor:

| Metrica | Loom (tok/s) | Margen vs mejor llama.cpp | % del roofline |
|---|---|---|---|
| Decodificacion, prompt corto | 75,0 | +8 % | 69 % |
| Decodificacion, contexto 2k | 71,9 | +7 % | 67 % |
| Decodificacion, contexto 32k | 54,7 | +1 % | 67 % |
| Prefill, documento 1k | 2 306,6 | +82 % | 19 % |
| Prefill, documento 2k | 2 564,5 | +89 % | 22 % |
| Prefill, documento 8k | 2 747,1 | +102 % | 26 % |
| Prefill, documento 16k | 2 454,0 | +97 % | 26 % |
| Prefill, documento 32k | 2 119,2 | +100 % | 27 % |
| 4 streams, decodificacion agregada | 172,7 | +24 % | 40 % |
| Decodificacion especulativa | n/a | n/a | n/a |

No se han publicado resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Las cifras anteriores miden exclusivamente rendimiento del motor de inferencia.

## Requisitos de hardware

- VRAM estimada: un GGUF Q4_K_M de 35B ocupa aproximadamente 20-22 GB, lo que encaja en los 32 GB de la R9700; en Strix Halo se emplea memoria unificada (hasta 216 GB/s de ancho de banda segun el roofline del autor).
- GPUs soportadas oficialmente por el paquete: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) y AMD Radeon AI PRO R9700 (gfx1201, 32 GB).
- No se documenta soporte para GPUs NVIDIA ni para GPUs de consumo AMD distintas de las citadas.
- Despliegue: Loom (`loom-serve` via `pipx install "hrx-loom[hf]==0.3.0"`) o Lemonade (`lemonade pull loom-fun/lmstudio-community-Ornith-1.0-35B-loom`). El paquete esta comparado contra llama.cpp ROCm b1374 y Vulkan b12211, pero no se distribuye como GGUF suelto para otros motores.
- Rendimiento medido: 75 tok/s de decodificacion en prompt corto y 172,7 tok/s agregados con 4 streams en Strix Halo.
- El paquete incluye presets de memoria fija (`--pool_backing=fixed`) para evitar crecimiento elastico del pool.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Despliegue en AMD |
|---|---|---|---|---|---|
| Ornith-1.0-35B (este paquete, Q4_K_M) | 35B | hasta 65 536 (ROCm) | Si | MIT | Loom nativo; llama.cpp como alternativa |
| lmstudio-community/Ornith-1.0-35B-GGUF (base) | 35B | no disponible | Si | MIT | llama.cpp / LM Studio |
| llama.cpp ROCm b1374 (motor, mismo modelo) | 35B | 65 536 | Si | MIT | Referencia de comparacion |

No se dispone de datos de otros modelos de 35B comparables en la informacion proporcionada; la comparativa se limita al mismo checkpoint servido por motores distintos.

## Limitaciones y advertencias

- Paquete de despliegue, no modelo nuevo: cualquier limitacion del checkpoint Ornith-1.0-35B subyacente se hereda sin cambios.
- Sin datos de entrenamiento ni evaluacion de calidad publicados: no es posible estimar sesgos, tasas de alucinacion ni rendimiento en tareas especificas a partir de esta ficha.
- Idiomas soportados no documentados; el comportamiento multilingue es incierto.
- Soporte de hardware restringido a Strix Halo y R9700; no hay garantia de funcionamiento en otras GPUs AMD ni en NVIDIA.
- Las mediciones comparativas fueron realizadas en fechas distintas para Loom (2026-12-01) y llama.cpp (2026-11-13), con runners distintos aunque del mismo tipo; el propio autor advierte de que no se re-midio llama.cpp para este paquete.
- Sin decodificacion especulativa: no hay cabecera MTP en el GGUF ni drafter publicado, lo que limita el techo de latencia.
- El margen de +-3 % se considera empate por ruido del mismo runner; los margenes de decodificacion a 32k (+1 %) estan dentro de ese umbral.
- Licencia MIT permite uso comercial, pero conviene verificar la licencia del modelo base Ornith-1.0-35B de forma independiente.
- Repositorio de 0,0 GB en el momento de la consulta: el contenido real se descarga mediante `loom-fetch`, no esta alojado en el repo de Hugging Face.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/loom-fun/lmstudio-community-Ornith-1.0-35B-loom
- Checkpoint GGUF base: https://huggingface.co/lmstudio-community/Ornith-1.0-35B-GGUF
- Repositorio Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Flujo loom-skills: https://github.com/loom-fun/loom-skills
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
- Medicion Loom (DevLab run 46580269502): https://github.com/loom-fun/loom-skills/actions/runs/46580269502
- Medicion llama.cpp (DevLab run 43376548212): https://github.com/loom-fun/loom-skills/actions/runs/43376548212/job/131724300519
