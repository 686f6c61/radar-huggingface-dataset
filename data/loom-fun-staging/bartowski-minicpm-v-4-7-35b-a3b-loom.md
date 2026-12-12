# loom-fun-staging/bartowski-MiniCPM-V-4.7-35B-A3B-loom

## Resumen

El repositorio `loom-fun-staging/bartowski-MiniCPM-V-4.7-35B-A3B-loom` no contiene un modelo entrenado desde cero, sino un paquete de despliegue en formato Loom (programas `.loom` y un fichero `model.json`) generado a partir del checkpoint GGUF sin modificar `bartowski/MiniCPM-V-4.7-35B-A3B-GGUF`, en su cuantizacion Q4_K_M. El modelo subyacente es MiniCPM-V-4.7-35B-A3B, un modelo multimodal de la familia MiniCPM-V de OpenBMB, con arquitectura MoE (35B parametros totales, 3B activos por token segun la nomenclatura A3B).

El objetivo del paquete es ofrecer una ruta de servicio optimizada para GPUs AMD concretas: el AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) y la AMD Radeon AI PRO R9700 (gfx1201, 32 GB). El autor incluye presets de memoria y comandos `loom-fetch` / `loom-serve` listos para usar, ademas de mediciones comparativas frente a llama.cpp (ROCm y Vulkan) en el mismo hardware.

La relevancia es acotada pero clara: no aporta pesos nuevos ni mejoras de calidad, sino un empaquetado reproducible para servir un modelo multimodal MoE en GPUs AMD de consumo y profesionales, con ganancias medidas de decodificacion y, sobre todo, de prefill frente a llama.cpp. El repositorio esta vacio en cuanto a tamano (0.0 GB) y sin descargas, lo que sugiere un artefacto de staging.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos) sobre transformer, segun nomenclatura del modelo base; no detallada en la informacion disponible |
| Parametros totales | 35B (35.000 millones) |
| Parametros activos | 3B (3.000 millones) |
| Longitud de contexto | no disponible (las pruebas del paquete usan hasta 32k tokens de contexto y 32k de documento; llama.cpp configurado con `-c 65536`) |
| Tipos de cuantizacion | Q4_K_M (GGUF); otras cuantizaciones del modelo base no detalladas |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF dentro de paquete Loom (`.loom` + `model.json`) |
| Modelo base | bartowski/MiniCPM-V-4.7-35B-A3B-GGUF |
| Hardware objetivo | AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151); AMD Radeon AI PRO R9700 (gfx1201, 32 GB) |
| Runtime | hrx-loom 0.3.0 (`pipx install "hrx-loom[hf]==0.3.0"`) |
| API | servidor compatible con `/v1/chat/completions` en `127.0.0.1:8080` |
| Tamano del repositorio | 0.0 GB |

## Arquitectura y entrenamiento

El paquete no incluye informacion sobre el entrenamiento del modelo base. Por la nomenclatura MiniCPM-V-4.7-35B-A3B se deduce un transformer con mezcla de expertos de 35B parametros totales y 3B activos por token, con capacidad multimodal (vision) segun la familia MiniCPM-V. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo RLHF, DPO u otras etapas de alineamiento.

La innovacion tecnica del repositorio es el empaquetado Loom: presets de memoria con `--pool_backing=fixed` (reserva del pool de memoria por adelantado en lugar de crecimiento elastico) y `completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU, que consume CPU mientras hay trabajo en vuelo). El paquete incluye dos variantes de preset, `chat` para Strix Halo y `chat-r9700` para la R9700. Segun la model card, no hay cabeza MTP en el GGUF ni drafter publicado para este modelo exacto, por lo que la decodificacion especulativa no esta disponible.

## Capacidades

- Generacion de texto y conversacion multi-turno mediante API compatible con OpenAI (`/v1/chat/completions`).
- Modo de razonamiento opcional: la plantilla de chat acepta `chat_template_kwargs: {"enable_thinking": false}` para desactivar el modo de pensamiento (etiquetas think).
- Capacidad multimodal (vision) heredada de la familia MiniCPM-V, segun la denominacion del modelo base; el paquete no documenta detalles adicionales.
- Servicio concurrente: el preset admite al menos 4 peticiones en paralelo (medido como 4 streams con decodificacion agregada).
- Contexto largo en servicio: las pruebas cubren contextos de hasta 32k tokens y documentos de hasta 32k tokens.
- Soporte de tool calling, function calling y agentes: no disponible en la informacion proporcionada.
- Cobertura multilingue: no disponible.

## Casos de uso

- Despliegue local de un modelo multimodal MoE en estaciones de trabajo AMD: el paquete permite servir MiniCPM-V-4.7-35B-A3B en una Radeon AI PRO R9700 de 32 GB con un solo comando `loom-serve`, sin necesidad de configurar manualmente el offload ni el contexto.
- Procesamiento de documentos largos: con prefill medido de 2.178,8 tok/s a 32k tokens en Strix Halo, el modelo es adecuado para resumir o extraer informacion de documentos extensos en un equipo de sobremesa.
- Asistentes conversacionales interactivos: la decodificacion de 61,5 tok/s en contexto corto y 59,7 tok/s a 2k tokens permite respuestas en tiempo real en un unico flujo.
- Servicio multiusuario ligero: con 159,7 tok/s agregados en 4 streams, puede atender pequenas oficinas o equipos de desarrollo con varias conversaciones simultaneas.
- Evaluacion y prototipado en hardware AMD de consumo: util para investigadores que quieran comparar el rendimiento de un MoE multimodal en Strix Halo frente a soluciones NVIDIA antes de invertir en infraestructura.
- Integracion en pipelines internos via API OpenAI-compatible: cualquier cliente que hable con `/v1/chat/completions` puede apuntar a `127.0.0.1:8080` y usar el modelo sin adaptadores adicionales.
- Benchmarking de runtimes en AMD: el paquete incluye metodologia y resultados frente a llama.cpp, lo que facilita reproducir comparativas de motores de inferencia en GPUs AMD.

## Benchmarks y rendimiento

Los datos disponibles son de rendimiento de inferencia (tokens por segundo), no de calidad. Medidos en Strix Halo (gfx1151) con el mismo GGUF Q4_K_M, comparando Loom 0.3.0 frente a llama.cpp ROCm b1374 y llama.cpp Vulkan b12211:

| Metrica | llama.cpp ROCm | Loom | Margen vs mejor llama.cpp | Roofline | Loom % roofline |
|---|---|---|---|---|---|
| Decode tok/s, prompt corto | 52,6 | 61,5 | +10 % | 78,5 | 78 % |
| Decode tok/s, contexto 2k | 51,8 | 59,7 | +10 % | 77,4 | 77 % |
| Decode tok/s, contexto 32k | 44,9 | 47,6 | +6 % | 63,4 | 75 % |
| Prefill tok/s, documento 1k | 1.271,6 | 2.481,2 | +95 % | 11.902,0 | 21 % |
| Prefill tok/s, documento 2k | 1.373,1 | 2.634,6 | +92 % | 11.708,5 | 23 % |
| Prefill tok/s, documento 8k | 1.376,1 | 2.894,0 | +110 % | 10.668,0 | 27 % |
| Prefill tok/s, documento 16k | 1.260,9 | 2.525,0 | +100 % | 9.537,8 | 26 % |
| Prefill tok/s, documento 32k | 1.068,8 | 2.178,8 | +104 % | 7.870,2 | 28 % |
| 4 streams, decode agregado | 126,1 | 159,7 | +27 % | 308,6 | 52 % |
| Decodificacion especulativa, tokens aceptados | n/a | n/a | n/a | n/a | n/a |

Notas metodologicas de la model card: valores medianos de 3 sesiones (2 en el caso de 4 streams); Loom medido el 2026-12-01 y llama.cpp el 2026-11-13, en runners del mismo tipo pero jobs distintos; sin barrido de tuning en ninguno de los dos motores; margen dentro de +-3 % considerado empate. Los resultados para la Radeon AI PRO R9700 no se incluyen en la informacion disponible. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el modelo base en Q4_K_M de 35B parametros totales requiere del orden de 20-22 GB de pesos, mas overhead de contexto y pool de memoria. El preset `chat-r9700` esta pensado para una GPU de 32 GB.
- GPU soportadas por el paquete: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151, memoria unificada) y AMD Radeon AI PRO R9700 (gfx1201, 32 GB).
- GPU consumer: no se documenta soporte para GPUs de consumo AMD o NVIDIA en este paquete; el runtime es especifico de AMD (`amdgpu://`).
- Opciones de despliegue: `hrx-loom` 0.3.0 con `loom-fetch` y `loom-serve`; el paquete es un preset de Loom, no un GGUF suelto para llama.cpp, aunque el checkpoint base si es GGUF y puede usarse con otros motores.
- Throughput medido en Strix Halo: 61,5 tok/s de decodificacion en contexto corto, 47,6 tok/s a 32k, 2.481-2.894 tok/s de prefill segun tamano de documento y 159,7 tok/s agregados con 4 streams.
- Latencia: no disponible de forma directa; puede inferirse a partir del throughput de decodificacion y prefill anteriores.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato / despliegue | Notas |
|---|---|---|---|---|---|---|
| MiniCPM-V-4.7-35B-A3B (este paquete Loom) | 35B | 3B | no disponible (probado hasta 32k) | MIT | GGUF Q4_K_M en paquete Loom para AMD | Optimizado para Strix Halo y R9700 |
| MiniCPM-V-4.7-35B-A3B (bartowski GGUF) | 35B | 3B | no disponible | MIT | GGUF para llama.cpp y otros motores | Mismo checkpoint, sin preset Loom |
| llama.cpp ROCm / Vulkan sobre el mismo GGUF | 35B | 3B | configurable (`-c`) | MIT (llama.cpp) | GGUF | Referencia de rendimiento en la tabla anterior |

No se dispone de datos de calidad ni de comparativas con otros modelos multimodales MoE en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio esta vacio (0.0 GB) y sin descargas; es un artefacto de staging y puede no ser estable ni estar completo.
- El paquete no modifica el modelo: cualquier limitacion del checkpoint base (sesgos, alucinaciones, cobertura idiomatica) se hereda sin cambios.
- Solo se documenta soporte para dos GPUs AMD concretas; no hay garantia de funcionamiento en otras GPUs, en CPU o en NVIDIA.
- La licencia MIT se aplica al paquete; la licencia del modelo base debe verificarse por separado antes de uso comercial.
- La decodificacion especulativa no esta disponible (sin cabeza MTP ni drafter), lo que limita el throughput maximo alcanzable.
- El rendimiento medido corresponde a una unica configuracion de hardware y a jobs distintos entre motores; los margenes pueden variar en otros equipos.
- El modo de pensamiento (etiquetas think) esta activado por defecto en la plantilla; para respuestas directas hay que pasar `enable_thinking: false`.
- No hay informacion sobre tool calling, agentes ni capacidades multilingues; no deben asumirse en produccion sin validacion previa.
- El contexto maximo soportado por el modelo no se documenta; las pruebas usan hasta 32k tokens, pero llama.cpp se configura con 65.536, lo que no confirma que el modelo lo soporte de forma nativa.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-fun-staging/bartowski-MiniCPM-V-4.7-35B-A3B-loom
- Modelo base GGUF: https://huggingface.co/bartowski/MiniCPM-V-4.7-35B-A3B-GGUF
- Runtime Loom (hrx-system): https://github.com/ROCm/hrx-system
- Flujo loom-skills: https://github.com/loom-fun/loom-skills
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Medicion Loom (DevLab Dispatch run 46563504352): https://github.com/loom-fun/loom-skills/actions/runs/46563504352
- Medicion llama.cpp (DevLab Dispatch run 43376548212): https://github.com/loom-fun/loom-skills/actions/runs/43376548212/job/131724300488
