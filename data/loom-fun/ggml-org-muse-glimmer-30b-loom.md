# loom-fun/ggml-org-Muse-Glimmer-30B-loom

## Resumen

Muse-Glimmer-30B-loom es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) para el checkpoint GGUF sin modificar `ggml-org/Muse-Glimmer-30B-GGUF`, concretamente la cuantizacion `Muse-Glimmer-30B-Q4_K_M.gguf`. Lo publica el usuario `loom-fun` dentro del ecosistema Loom, un stack de inferencia para GPUs AMD que compite con llama.cpp en hardware consumer y de estacion de trabajo. No es un modelo nuevo ni un fine-tune de pesos: el modelo subyacente pertenece a ggml-org y este repositorio solo aporta los artefactos necesarios para servirlo con `loom-serve` y Lemonade.

El modelo base es multimodal (pipeline `image-text-to-text`), con 30.000 millones de parametros nominales segun el nombre del checkpoint, aunque la model card no detalla la arquitectura interna, el numero de tokens de entrenamiento ni la composicion del dataset. La propuesta de valor del repositorio es el rendimiento del motor: segun las mediciones del autor, Loom supera a llama.cpp ROCm y Vulkan entre un 11 % y un 42 % en decodificacion y prefill sobre un Ryzen AI Max+ 395 "Strix Halo", alcanzando el 84 % del roofline teorico en decodificacion de contexto corto.

Es relevante ahora porque demuestra que el hardware AMD integrado (APUs con memoria unificada) y las GPU Radeon de estacion de trabajo pueden servir modelos de 30B en Q4_K_M con decodificacion especulativa y vision, sin depender de CUDA. La licencia MIT del paquete facilita su adopcion comercial, aunque conviene verificar la licencia del checkpoint original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (checkpoint GGUF multimodal de 30B; detalles internos no publicados en la model card) |
| Parametros totales | 30B (segun el nombre del checkpoint) |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 65536 tokens en la configuracion de llama.cpp ROCm citada; 36864 en Vulkan; contexto nativo del modelo no disponible |
| Tipos de cuantizacion | Q4_K_M (unica incluida en el paquete); otros tipos del GGUF base no detallados |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF empaquetado en formato Loom (`.loom` + `model.json`) |
| Modelo base | ggml-org/Muse-Glimmer-30B-GGUF |
| Decodificacion especulativa | DFlash (z-lab/Muse-Glimmer-30B-DFlash2-GGUF, Q4_K_M), profundidad 3 en Loom |
| Hardware objetivo | AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) y AMD Radeon AI PRO R9700 (gfx1201, 32 GB) |
| Version de runtime | hrx-loom 0.3.0 |

## Arquitectura y entrenamiento

La informacion proporcionada no describe la arquitectura interna del modelo base: no se especifica si es un transformer denso, un MoE o una arquitectura hibrida, ni se detallan capas, dimensiones ocultas o mecanismo de atencion. El pipeline declarado es `image-text-to-text`, lo que confirma capacidad de entrada de imagen y salida de texto, pero la model card no documenta el codificador visual ni el proceso de alineacion multimodal.

Tampoco hay datos sobre el entrenamiento: numero de tokens, composicion del corpus, uso de RLHF o DPO, o tecnicas de post-entrenamiento. Lo unico documentado tecnicamente es el stack de inferencia. El paquete integra decodificacion especulativa mediante un modelo borrador DFlash (variante de decodificacion especulativa con cabezas de borrador), con una tasa de aceptacion del 72 % de tokens propuestos en las pruebas del autor. En Loom se configura con profundidad de borrador 3, mientras que en llama.cpp se usa `--spec-draft-n-max 15`. El motor emplea espera activa de finalizaciones de GPU (`completion_spin_ns=4294967295`) y un pool de memoria de respaldo fijo (`--pool_backing=fixed`), decisiones que explican parte de la ventaja medida frente a llama.cpp.

## Capacidades

- Generacion de texto conversacional en formato chat, servido mediante una API compatible con OpenAI (`/v1/chat/completions`).
- Procesamiento de imagen y texto combinados (pipeline `image-text-to-text`), segun la etiqueta `vision` del repositorio.
- Decodificacion especulativa con modelo borrador DFlash para acelerar la generacion token a token.
- Servicio multi-stream: el autor mide 4 peticiones paralelas con decodificacion agregada de 49,3 tok/s en Strix Halo.
- Contexto largo en prefill: procesa documentos de hasta 32k tokens manteniendo unos 495 tok/s de prefill.
- Soporte de tool calling, agentes, modo thinking o audio: no disponible en la informacion proporcionada.
- Cobertura multilingue: no disponible; no se declaran idiomas en los metadatos.

## Casos de uso

- Asistente conversacional local en estacion de trabajo AMD: el modelo se sirve con `loom-serve` sobre una Radeon AI PRO R9700 de 32 GB y expone una API compatible con OpenAI, lo que permite integrarlo en herramientas de chat existentes sin adaptadores.
- Procesamiento de documentos largos en local: con 32k tokens de contexto y un prefill sostenido de unos 495 tok/s, es adecuado para resumir o extraer informacion de informes extensos en entornos con requisitos de privacidad.
- Analisis de imagenes y texto en flujos de inspeccion: al aceptar entradas image-text, puede emplearse para describir capturas, extraer texto de imagenes o responder preguntas sobre diagramas tecnicos.
- Servicio multiusuario ligero: los 4 streams paralelos con 49,3 tok/s agregados permiten atender a un pequeno equipo de desarrollo con un unico nodo Strix Halo.
- Aceleracion de pipelines de generacion en produccion interna: la decodificacion especulativa DFlash con 72 % de aceptacion reduce el coste por token en tareas de generacion repetitiva como clasificacion o extraccion estructurada.
- Evaluacion de motores de inferencia AMD: el paquete incluye mediciones reproducibles frente a llama.cpp ROCm y Vulkan, por lo que sirve como referencia para comparar stacks en hardware gfx1151 o gfx1201.
- Prototipado de agentes con contexto amplio: la ventana de 64k tokens configurada en llama.cpp ROCm permite mantener historiales largos de herramientas y observaciones en bucles multi-paso.

## Benchmarks y rendimiento

Mediciones del autor en AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), Loom 0.3.0 frente a llama.cpp ROCm b1374 y Vulkan b12211, mismo GGUF y mismos prompts:

| Metrica | Loom | Margen vs mejor llama.cpp | % del roofline |
|---|---|---|---|
| Decode tok/s, prompt corto | 28,2 | +34 % | 84 % |
| Decode tok/s, contexto 2k | 24,1 | +24 % | 76 % |
| Decode tok/s, contexto 32k | 23,3 | +11 % | 72 % |
| Prefill tok/s, documento 1k | 497,5 | +38 % | 58 % |
| Prefill tok/s, documento 2k | 526,6 | +42 % | 62 % |
| Prefill tok/s, documento 8k | 524,2 | +38 % | 63 % |
| Prefill tok/s, documento 16k | 518,3 | +39 % | 63 % |
| Prefill tok/s, documento 32k | 495,6 | +38 % | 62 % |
| 4 streams, decode agregado tok/s | 49,3 | +11 % | 96 % |
| Tokens borrador aceptados (especulativa) | 72 % | n/a | n/a |

No se han publicado resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Las cifras anteriores miden exclusivamente rendimiento del motor de inferencia.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el checkpoint es Q4_K_M de 30B, lo que tipicamente ronda los 18-20 GB de pesos, pero el autor no publica la cifra exacta. La Radeon AI PRO R9700 tiene 32 GB y el Strix Halo usa memoria unificada, ambos suficientes segun las pruebas.
- GPU soportadas: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) y AMD Radeon AI PRO R9700 (gfx1201, 32 GB). No se mencionan GPU NVIDIA ni otras Radeon.
- GPU consumer: el paquete esta orientado a APUs de gama alta y GPU profesionales AMD; no se documenta compatibilidad con Radeon RX consumer ni con CUDA.
- Despliegue: `loom-serve` (via `pipx install "hrx-loom[hf]==0.3.0"` y `loom-fetch`) o Lemonade (`lemonade pull loom-fun/ggml-org-Muse-Glimmer-30B-loom`). El mismo GGUF puede servirse con llama.cpp ROCm o Vulkan usando los argumentos documentados.
- Rendimiento: 28,2 tok/s de decodificacion en contexto corto y 497,5 tok/s de prefill en Strix Halo con Loom; 49,3 tok/s agregados con 4 streams. No hay mediciones publicadas para la R9700 en la informacion disponible.
- Memoria: el preset usa `--pool_backing=fixed`, que reserva el pool completo al arrancar; conviene dimensionar la memoria del sistema en consecuencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-30B-loom (este) | 30B | hasta 64k configurado | MIT | Paquete Loom para AMD con vision y especulativa | Hugging Face, Lemonade |
| ggml-org/Muse-Glimmer-30B-GGUF (base) | 30B | no disponible | no disponible en la informacion | Checkpoint GGUF original | Hugging Face |
| llama.cpp (motor alternativo) | n/a | hasta 64k (ROCm) | MIT | Motor de inferencia GGUF multiplataforma | GitHub, amplia adopcion |

La comparacion con otros modelos de la misma categoria (30B multimodales) no esta disponible en la informacion proporcionada. La comparativa relevante aqui es de motor, no de modelo: Loom frente a llama.cpp sobre el mismo checkpoint.

## Limitaciones y advertencias

- No es un modelo nuevo: los pesos son identicos al GGUF de ggml-org; cualquier limitacion del modelo base se hereda sin cambios.
- La model card no documenta sesgos, tasas de alucinacion ni evaluaciones de calidad; no hay datos para estimar su fiabilidad en produccion.
- Cobertura de idiomas no declarada: no se puede asumir un rendimiento solido en castellano sin evaluacion previa.
- Compatibilidad de hardware restringida a gfx1151 y gfx1201; no se garantiza funcionamiento en otras GPU AMD ni en NVIDIA.
- El paquete fija la version `hrx-loom==0.3.0`; actualizaciones del runtime pueden requerir regenerar los artefactos.
- Las mediciones de rendimiento provienen del propio autor, con sesiones distintas para Loom y llama.cpp (fechas 2026-12-01 y 2026-11-13) y ruido declarado de +-3 %; no son una comparacion independiente.
- La licencia MIT del paquete no cubre necesariamente el checkpoint base; conviene verificar la licencia de `ggml-org/Muse-Glimmer-30B-GGUF` antes de uso comercial.
- El repositorio tiene 0 likes y 151 descargas, con un tamano declarado de 0.0 GB, lo que sugiere que los pesos se descargan aparte mediante `loom-fetch`; verificar la integridad de los artefactos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-fun/ggml-org-Muse-Glimmer-30B-loom
- Modelo base GGUF: https://huggingface.co/ggml-org/Muse-Glimmer-30B-GGUF
- Modelo borrador DFlash: https://huggingface.co/z-lab/Muse-Glimmer-30B-DFlash2-GGUF
- Runtime Loom (hrx-system): https://github.com/ROCm/hrx-system
- Flujo de trabajo loom-skills: https://github.com/loom-fun/loom-skills
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
- Medicion Loom (DevLab Dispatch run 46569365518): https://github.com/loom-fun/loom-skills/actions/runs/46569365518
- Medicion llama.cpp (DevLab Dispatch run 43376548212): https://github.com/loom-fun/loom-skills/actions/runs/43376548212/job/131724300479
