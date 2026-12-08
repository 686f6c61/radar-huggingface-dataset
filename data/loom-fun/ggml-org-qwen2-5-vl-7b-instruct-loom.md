# loom-fun/ggml-org-Qwen2.5-VL-7B-Instruct-loom

## Resumen

Qwen2.5-VL-7B-Instruct es un modelo multimodal de vision y lenguaje desarrollado por el equipo Qwen de Alibaba, capaz de procesar imagenes y texto de forma conjunta para tareas de comprension visual, OCR, descripcion de imagenes y razonamiento sobre documentos. Esta ficha concreta no es el modelo original, sino un paquete de despliegue publicado por loom-fun que empaqueta el checkpoint GGUF oficial de ggml-org (cuantizacion Q4_K_M) en el formato `.loom` del ecosistema Loom, orientado a GPUs AMD.

El paquete esta pensado para ejecutarse sobre hardware AMD concretamente el APU Ryzen AI Max+ 395 "Strix Halo" (gfx1151) y la GPU Radeon AI PRO R9700 (gfx1201, 32 GB), mediante el servidor `loom-serve` y la herramienta `loom-fetch`. Incluye una tarjeta `model.json` con la configuracion del preset y comandos listos para copiar, ademas de mediciones de rendimiento comparativas frente a llama.cpp (ROCm y Vulkan) sobre el mismo GGUF.

La relevancia de esta publicacion es practica: demuestra que un modelo vision-lenguaje de 7B en cuantizacion 4-bit puede servirse con buen rendimiento en hardware AMD de consumo y estaciones de trabajo, con cifras de decodificacion cercanas al techo teorico de memoria del APU Strix Halo (hasta un 96-97 por ciento del roofline en decodificacion). La licencia del paquete es MIT, heredada del checkpoint base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (vision-lenguaje), checkpoint Qwen2.5-VL-7B-Instruct; empaquetado en formato Loom |
| Parametros totales | 7B (segun nombre del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 65536 tokens en la configuracion de llama.cpp ROCm; 36864 y 147456 en las configuraciones Vulkan (1 y 4 streams). Contexto nativo del modelo base: no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (Qwen2.5-VL-7B-Instruct-Q4_K_M.gguf), empaquetado como programa `.loom` + `model.json` |
| Pipeline | image-text-to-text |
| Hardware objetivo | AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151); AMD Radeon AI PRO R9700 (gfx1201, 32 GB) |
| Motor de inferencia | loom-serve (hrx-loom 0.3.0, ROCm) |
| Descargas / likes | 94 / 0 |
| Fecha de creacion | 2026-11-07 |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen2.5-VL-7B-Instruct, un transformer multimodal que combina un codificador visual con un modelo de lenguaje para tareas image-text-to-text. El checkpoint empaquetado es el GGUF oficial de ggml-org en cuantizacion Q4_K_M, sin modificaciones ("unmodified GGUF checkpoint" segun la model card). No se proporciona informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO en la informacion disponible.

La innovacion de esta publicacion no esta en el modelo sino en el empaquetado y el motor: el paquete `.loom` incluye programas y una tarjeta `model.json` generados con el flujo `loom-skills`, y se sirve con `loom-serve` sobre ROCm. La configuracion recomendada activa espera activa de finalizacion en GPU (`completion_spin_ns=4294967295`) y reserva fija del pool de memoria (`--pool_backing=fixed`). No se menciona decodificacion especulativa: la model card indica explicitamente que no hay cabecera MTP en el GGUF ni drafter publicado para este modelo exacto, por lo que las filas de decodificacion se miden sin drafting.

## Capacidades

- Generacion de texto y comprension de imagenes (pipeline image-text-to-text).
- Razonamiento sobre documentos visuales, OCR y descripcion de imagenes (capacidades propias de la familia Qwen2.5-VL; no detalladas en la model card del paquete).
- Servicio via API compatible con OpenAI: el ejemplo de la model card usa el endpoint `/v1/chat/completions` con el identificador `Qwen/Qwen2.5-VL-7B-Instruct`.
- Soporte de multiples peticiones concurrentes: se miden 4 streams en paralelo con decodificacion agregada de 176,6 tok/s en Strix Halo.
- Contexto largo en el servidor: configuracion de hasta 65536 tokens en ROCm y 147456 en Vulkan para 4 streams.
- Soporte de tool calling, agentes, thinking mode, audio o capacidades multilingues: no disponible en la informacion proporcionada para este paquete.

## Casos de uso

- Procesamiento de documentos escaneados en estaciones de trabajo AMD: el modelo puede recibir una imagen de factura o formulario y devolver texto estructurado; el prefill de 1k tokens a 1935 tok/s en Strix Halo permite procesar documentos de una pagina con latencia baja.
- Asistente de accesibilidad sobre capturas de pantalla: descripcion de imagenes y lectura de texto en pantalla, servido localmente con `loom-serve` y consumido desde una aplicacion mediante la API compatible con OpenAI.
- Analisis de imagenes en flujos de investigacion con hardware AMD: al ejecutarse sobre Radeon AI PRO R9700 (32 GB) o Strix Halo, permite iterar sobre datasets de imagen-texto sin depender de GPUs NVIDIA ni de servicios en la nube.
- Chat multimodal multi-turno con contexto largo: la configuracion de 65536 tokens en ROCm permite mantener conversaciones extensas con imagenes intercaladas, util en soporte tecnico o revision de incidencias con capturas.
- Servicio concurrente para pequenos equipos: con 4 streams agregando 176,6 tok/s en Strix Halo, un unico nodo puede atender a varios usuarios simultaneos con peticiones de vision y texto.
- Evaluacion comparativa de motores de inferencia AMD: el paquete incluye mediciones frente a llama.cpp ROCm y Vulkan sobre el mismo GGUF, por lo que sirve como referencia reproducible para decidir el motor de despliegue en hardware AMD.
- Prototipado de pipelines image-text-to-text en local: la instalacion via `pipx install "hrx-loom[hf]==0.3.0"` y `lemonade pull` reduce la friccion para probar el modelo en un equipo AMD antes de escalar.

## Benchmarks y rendimiento

Rendimiento medido en AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), GGUF Q4_K_M, Loom frente al mejor llama.cpp (ROCm o Vulkan). Medianas de 3 sesiones (4 streams: mediana de 2). Roofline calculado a 216 GB/s y 59 TFLOP/s.

| Metrica | Loom | Margen vs mejor llama.cpp | % del roofline |
|---|---|---|---|
| Decodificacion tok/s, prompt corto | 47,3 | +2 % | 96 % |
| Decodificacion tok/s, contexto 2k | 44,6 | +2 % | 92 % |
| Decodificacion tok/s, contexto 32k | 33,6 | +5 % | 97 % |
| Prefill tok/s, documento 1k | 1935,0 | +40 % | 43 % |
| Prefill tok/s, documento 2k | 2022,6 | +45 % | 46 % |
| Prefill tok/s, documento 8k | 1843,4 | +48 % | 46 % |
| Prefill tok/s, documento 16k | 1644,5 | +55 % | 45 % |
| Prefill tok/s, documento 32k | 1200,2 | +49 % | 40 % |
| 4 streams, decodificacion agregada tok/s | 176,6 | +24 % | 92 % |
| Decodificacion especulativa, tokens aceptados | n/a | n/a | n/a |

La tabla de rendimiento para Radeon AI PRO R9700 (gfx1201, 32 GB) aparece truncada en la informacion proporcionada; no se dispone de sus valores numericos. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el checkpoint es Q4_K_M de un modelo de 7B; el paquete esta validado en Radeon AI PRO R9700 con 32 GB y en el APU Strix Halo con memoria unificada. La VRAM exacta necesaria no se detalla en la informacion proporcionada.
- GPU recomendadas: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) y AMD Radeon AI PRO R9700 (gfx1201, 32 GB).
- GPU de consumo: el paquete esta orientado a hardware AMD con soporte ROCm; no se confirma compatibilidad con GPUs NVIDIA ni con graficas AMD de gama baja en la informacion disponible.
- Despliegue: `loom-serve` (hrx-loom 0.3.0 con ROCm), descarga via `loom-fetch` o `lemonade pull loom-fun/ggml-org-Qwen2.5-VL-7B-Instruct-loom`; API compatible con OpenAI en `127.0.0.1:8080/v1/chat/completions`.
- Almacenamiento: el paquete incluye un GGUF Q4_K_M de 7B; el tamano exacto del archivo no se indica en la informacion proporcionada.
- Latencia y throughput: en Strix Halo, 47,3 tok/s en decodificacion con prompt corto y 1935 tok/s de prefill con documento de 1k; en contexto de 32k la decodificacion baja a 33,6 tok/s. Los valores para R9700 no estan disponibles (tabla truncada).
- Configuracion: `completion_spin_ns=4294967295` y `--pool_backing=fixed` son los ajustes usados en las mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| loom-fun/ggml-org-Qwen2.5-VL-7B-Instruct-loom (este paquete) | 7B | 65536 (config ROCm) | MIT | Hugging Face, via Loom/Lemonade | Paquete `.loom` para AMD con mediciones frente a llama.cpp |
| ggml-org/Qwen2.5-VL-7B-Instruct-GGUF (base) | 7B | no disponible | MIT (heredada) | Hugging Face | Mismo GGUF Q4_K_M sin empaquetar; requiere motor GGUF |
| llama.cpp ROCm / Vulkan (motor, no modelo) | n/a | 65536 (ROCm) / 36864-147456 (Vulkan) | no disponible | Amplia | Referencia de rendimiento en la model card; Loom supera en prefill (+40 a +55 %) y decodificacion (+2 a +5 %) |

No se dispone de datos de benchmarks de calidad para comparar con otras alternativas de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos, tasas de alucinacion ni evaluaciones de seguridad del modelo; deben asumirse los riesgos habituales de un modelo de 7B en cuantizacion 4-bit.
- La cuantizacion Q4_K_M puede degradar ligeramente la precision respecto al checkpoint original en tareas de OCR fino o razonamiento visual complejo; no se aportan mediciones de esa perdida.
- El paquete esta validado unicamente en dos plataformas AMD (gfx1151 y gfx1201); su funcionamiento en otras GPUs o en CPU no se confirma.
- La tabla de rendimiento para Radeon AI PRO R9700 esta truncada en la informacion disponible, por lo que no se pueden verificar sus cifras.
- No hay cabecera MTP ni drafter publicado para este modelo exacto, por lo que no se puede usar decodificacion especulativa con este GGUF.
- Las mediciones comparan sesiones distintas (llama.cpp el 2026-11-13 y Loom el 2026-12-01) sobre runners del mismo tipo pero no identicos; el margen de ruido declarado es de +-3 %.
- Idiomas soportados no documentados en la model card del paquete; conviene verificar el comportamiento multilingue con el modelo base antes de usarlo en produccion.
- La licencia MIT del paquete se hereda del checkpoint base; verificar los terminos del modelo Qwen2.5-VL original si se redistribuye o se usa comercialmente.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/loom-fun/ggml-org-Qwen2.5-VL-7B-Instruct-loom
- Modelo base GGUF: https://huggingface.co/ggml-org/Qwen2.5-VL-7B-Instruct-GGUF
- Repositorio Loom (ROCm): https://github.com/ROCm/hrx-system
- Flujo loom-skills: https://github.com/loom-fun/loom-skills
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecucion de referencia llama.cpp (DevLab Dispatch run 43392598780): https://github.com/loom-fun/loom-skills/actions/runs/43392598780/job/131775918554
- Ejecucion de referencia Loom (DevLab Dispatch run 46560140391): https://github.com/loom-fun/loom-skills/actions/runs/46560140391
