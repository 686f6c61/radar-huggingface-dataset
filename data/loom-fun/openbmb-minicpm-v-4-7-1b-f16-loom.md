# loom-fun/openbmb-MiniCPM-V-4.7-1B-F16-loom

## Resumen

MiniCPM-V-4.7-1B-F16-loom es un paquete de despliegue para el modelo multimodal MiniCPM-V-4.7-1B de OpenBMB, empaquetado por loom-fun para el runtime Loom sobre GPUs AMD. No se trata de un modelo nuevo entrenado desde cero, sino de una distribucion del checkpoint GGUF oficial `openbmb/MiniCPM-V-4.7-1B-gguf` (fichero `MiniCPM-V-4_7-1B-F16.gguf`) en formato `.loom`, que incluye programas compilados y una tarjeta `model.json`. El paquete se genero en un AMD Ryzen AI Max+ 395 "Strix Halo" mediante el flujo loom-skills.

El modelo subyacente es un modelo imagen-texto-a-texto (pipeline `image-text-to-text`) de 1B parametros en precision F16, orientado a tareas de vision-lenguaje en entornos con recursos limitados. El interes de este paquete concreto reside en el rendimiento medido frente a llama.cpp en el mismo hardware: decodificacion de hasta 215,4 tok/s a 2k de contexto (hasta +266 % frente al mejor llama.cpp) y prefill de 16.014 tok/s en documentos de 2k tokens.

La relevancia actual es doble: por un lado, demuestra el estado del ecosistema de inferencia para GPUs integradas AMD (Strix Halo, gfx1151) con aceleracion por decodificacion especulativa; por otro, ofrece una alternativa de despliegue lista para usar con Lemonade o loom-serve con licencia MIT, lo que facilita su integracion en prototipos y pipelines locales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (vision-lenguaje); detalles internos no disponibles en la informacion proporcionada |
| Parametros totales | 1B (segun el nombre del modelo) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | hasta 65.536 tokens en configuracion ROCm (segun argumentos de llama.cpp de referencia); 36.864 en Vulkan |
| Tipos de cuantizacion | F16 (checkpoint empaquetado); otras cuantizaciones del modelo base no detalladas |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint base) empaquetado como programa `.loom` + `model.json` |
| Tamano del repo | 0.0 GB (metadatos; los pesos se referencian desde el modelo base) |
| Hardware objetivo | AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) |
| Runtime | loom-serve (hrx-loom 0.3.0), Lemonade |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo MiniCPM-V-4.7-1B (numero de capas, dimension del encoder visual, mecanismo de atencion, composicion del dataset o fases de alineacion como RLHF/DPO). Lo que si se documenta es el pipeline: `image-text-to-text`, es decir, un modelo que acepta imagenes y texto y genera texto. El checkpoint empaquetado es F16 y se distribuye sin modificaciones respecto al GGUF oficial de OpenBMB.

La innovacion tecnica destacable de este paquete no esta en el modelo sino en el runtime Loom: soporta decodificacion especulativa con un modelo drafter DSpark (`dspark-MiniCPM-V-4_7-1B-F16.gguf`) y una profundidad de borrador de 2, con una tasa de aceptacion medida del 68 % en la puerta `spec`. Ademas, el paquete incluye un preset de memoria con `pool_backing=fixed` y espera activa de finalizaciones de GPU (`completion_spin_ns=4294967295`), ajustes que forman parte de la configuracion medida.

## Capacidades

- Generacion de texto e inferencia multimodal imagen-texto-a-texto (pipeline declarado `image-text-to-text`).
- Comprension de imagenes combinadas con instrucciones en lenguaje natural.
- Decodificacion especulativa integrada mediante drafter DSpark, con aceptacion del 68 % de tokens propuestos.
- Servicio compatible con API OpenAI (`/v1/chat/completions`) a traves de loom-serve.
- Soporte de multiples streams concurrentes (medido con 4 streams, 495,7 tok/s agregados).
- Contexto largo: hasta 65.536 tokens en ROCm y 36.864 en Vulkan (configuracion de referencia).
- Capacidades de tool calling, agentes, thinking mode, audio o vision avanzada: no disponibles en la informacion proporcionada.
- Cobertura multilingue: no disponible.

## Casos de uso

- Asistente visual local en estaciones de trabajo AMD: el modelo puede procesar capturas de pantalla o imagenes junto a preguntas del usuario, aprovechando el prefill de 16.014 tok/s en documentos de 2k para responder con baja latencia en hardware integrado Strix Halo.
- Descripcion y etiquetado de imagenes en lote: con 215,4 tok/s de decodificacion a 2k de contexto, es viable procesar catalogos de imagenes generando descripciones o metadatos de forma local sin depender de la nube.
- Prototipado de aplicaciones multimodal con API OpenAI: al exponer `/v1/chat/completions`, se puede integrar en frameworks existentes (LangChain, LlamaIndex) sin adaptadores adicionales y con licencia MIT.
- Analisis de documentos con contexto largo: la ventana de hasta 65.536 tokens permite incorporar transcripciones o documentos extensos junto a imagenes de referencia en una sola peticion.
- Servicio multiusuario ligero: los 495,7 tok/s agregados con 4 streams lo hacen adecuado para un pequeno equipo interno que consulte un asistente visual compartido en una unica maquina.
- Evaluacion comparativa de motores de inferencia: el paquete incluye mediciones reproducibles frente a llama.cpp ROCm y Vulkan, util para equipos que decidan que runtime adoptar en GPUs AMD.
- Educacion e investigacion: al ser un modelo de 1B en F16 con licencia MIT, sirve como banco de pruebas para experimentos de decodificacion especulativa y tecnicas de serving.

## Benchmarks y rendimiento

Mediciones del autor en AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), comparando Loom frente al mejor llama.cpp (ROCm b1397 o Vulkan b12211), mismo GGUF y mismos prompts:

| Metrica | Loom | Margen vs mejor llama.cpp | % del roofline |
|---|---|---|---|
| Decode tok/s, prompt corto | 201,5 | +293 % | 62 % |
| Decode tok/s, contexto 2k | 215,4 | +266 % | 59 % |
| Decode tok/s, contexto 32k | 118,8 | +355 % | 87 % |
| Prefill tok/s, documento 1k | 14.058,9 | +86 % | 33 % |
| Prefill tok/s, documento 2k | 16.014,7 | +84 % | 38 % |
| Prefill tok/s, documento 8k | 16.816,5 | +101 % | 46 % |
| Prefill tok/s, documento 16k | 14.088,2 | +93 % | 45 % |
| Prefill tok/s, documento 32k | 11.034,5 | +87 % | 45 % |
| 4 streams, decode agregado | 495,7 | +92 % | 70 % |
| Tokens del drafter aceptados | 68 % | n/a | n/a |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; al ser un modelo de 1B en F16, los pesos ocupan del orden de 2 GB, aunque el paquete esta pensado para memoria unificada de APU, no para VRAM discreta.
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" con grafica Radeon 8060S (gfx1151). El paquete se genero y midio en este hardware.
- GPU consumer: si, cabe en APUs AMD Strix Halo con memoria unificada; no se documenta soporte para GPUs NVIDIA ni para tarjetas AMD discretas.
- Despliegue: loom-serve (hrx-loom 0.3.0) o Lemonade (`lemonade pull loom-fun/openbmb-MiniCPM-V-4.7-1B-F16-loom`).
- Latencia y throughput: 201,5-215,4 tok/s de decodificacion en un stream; 495,7 tok/s agregados con 4 streams; prefill de 11.000-16.800 tok/s segun longitud del documento.
- Configuracion medida: `--device=amdgpu://?completion_spin_ns=4294967295 --pool_backing=fixed`; contexto de 65.536 tokens en ROCm y 36.864 en Vulkan.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniCPM-V-4.7-1B (este paquete, Loom) | 1B | hasta 65.536 (ROCm) | Vision-lenguaje, runtime Loom para AMD | MIT | Hugging Face (loom-fun) |
| MiniCPM-V-4.7-1B (GGUF oficial) | 1B | no disponible | Vision-lenguaje, checkpoint base | MIT | Hugging Face (openbmb) |
| llama.cpp ROCm / Vulkan (motor) | n/a | 65.536 / 36.864 | Motor de inferencia generico | MIT | GitHub |

No se dispone de datos de benchmarks de calidad que permitan comparar este modelo con alternativas de la misma categoria (por ejemplo, otros modelos vision-lenguaje de ~1B). La comparativa disponible se limita al rendimiento del motor Loom frente a llama.cpp en el mismo hardware.

## Limitaciones y advertencias

- No es un modelo entrenado por loom-fun: es un empaquetado del checkpoint oficial de OpenBMB; cualquier limitacion del modelo base (sesgos, alucinaciones, calidad en tareas concretas) se hereda sin cambios.
- La model card no documenta sesgos conocidos, tasas de alucinacion ni evaluaciones de seguridad.
- Idiomas soportados no declarados; no se puede asumir un rendimiento multilingue homogeneo.
- El paquete esta optimizado y medido exclusivamente para AMD Strix Halo (gfx1151); no hay evidencia de funcionamiento en otras GPUs.
- El contexto maximo depende del backend: 65.536 tokens en ROCm y 36.864 en Vulkan; en Vulkan se usa una unica ranura de contexto.
- Los benchmarks de rendimiento provienen del propio autor y de ejecuciones en runners de DevLab que varian entre sesiones; conviene tratarlos como orientativos y reproducirlos en el hardware propio.
- La licencia MIT permite uso comercial, pero se recomienda verificar la licencia y condiciones del modelo base `openbmb/MiniCPM-V-4.7-1B-gguf` antes de desplegarlo en produccion.
- El tamano del repo es de 0.0 GB, lo que sugiere que los pesos no se alojan directamente en este repositorio sino que se resuelven desde el modelo base; verificar la disponibilidad de los artefactos antes de integrarlo en un pipeline automatizado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/loom-fun/openbmb-MiniCPM-V-4.7-1B-F16-loom
- Modelo base: https://huggingface.co/openbmb/MiniCPM-V-4.7-1B-gguf
- Repositorio Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Flujo loom-skills: https://github.com/loom-fun/loom-skills
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecucion de referencia (rendimiento): https://github.com/loom-fun/loom-skills/actions/runs/47402752807/job/145285312844
- Ejecucion de referencia (aceptacion del drafter): https://github.com/loom-fun/loom-skills/actions/runs/47387231661
- Ejecucion de referencia (Vulkan): https://github.com/loom-fun/loom-skills/actions/runs/47402752807/job/145285312914
