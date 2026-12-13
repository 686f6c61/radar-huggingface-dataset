# loom-draft/ggml-org-Muse-Glimmer-30B-loom

## Resumen

Muse-Glimmer-30B-loom es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) que empaqueta el checkpoint GGUF sin modificar `Muse-Glimmer-30B-Q4_K_M.gguf`, publicado originalmente por ggml-org en `ggml-org/Muse-Glimmer-30B-GGUF`. Lo publica el usuario loom-draft y esta orientado a la ejecucion del modelo sobre GPUs AMD: el APU Ryzen AI Max+ 395 «Strix Halo» (gfx1151) y la Radeon AI PRO R9700 (gfx1201, 32 GB). No es un modelo nuevo ni un fine-tune: es un artefacto de empaquetado y optimizacion de inferencia generado con el flujo `loom-skills` del ecosistema Loom.

El modelo subyacente, Muse-Glimmer-30B, es un modelo multimodal de 30 000 millones de parametros con pipeline `image-text-to-text` y contexto nativo de 131 072 tokens. El paquete Loom anade decodificacion especulativa mediante un modelo borrador DFlash (Muse-Glimmer-30B-DFlash2-Q4_K_M) y presets de memoria fija adaptados a cada GPU. Su relevancia actual es que ofrece una alternativa de alto rendimiento a llama.cpp en hardware AMD de consumo y estacion de trabajo, con ganancias medidas de entre el 11 % y el 40 % segun la metrica.

La licencia es MIT y el repositorio tiene un tamano de 0,0 GB, lo que indica que el paquete referencia los pesos externos en lugar de redistribuirlos. Las descargas y los likes son cero en el momento de la consulta, y el autor no declara idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base multimodal image-text-to-text; familia no detallada en la informacion) |
| Parametros totales | 30 000 millones (por el nombre del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | 131 072 tokens nativos; el preset para R9700 sirve hasta 32 768 tokens por peticion |
| Tipos de cuantizacion | Q4_K_M (GGUF); modelo borrador DFlash2 en Q4_K_M |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint `Muse-Glimmer-30B-Q4_K_M.gguf`) empaquetado como programa `.loom` con `model.json` |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base Muse-Glimmer-30B (tipo de transformer, atencion, composicion del dataset de entrenamiento, numero de tokens o fases de RLHF/DPO). Lo que si se documenta es la capa de despliegue: el paquete Loom ejecuta el GGUF sin modificar sobre un runtime propio (`hrx-loom[hf]==0.2.0`) con soporte para `amdgpu://`, pool de memoria de backing fijo, precarga de parametros en host y espera activa de finalizacion en GPU (`completion_spin_ns=4294967295`).

La innovacion tecnica destacable es la decodificacion especulativa con DFlash: se usa el modelo borrador `z-lab/Muse-Glimmer-30B-DFlash2-GGUF` con profundidad de borrador 3 en Loom (frente a `--spec-draft-n-max 15` en llama.cpp), alcanzando un 82 % de tokens borrador aceptados en las pruebas de un solo stream. El paquete incluye presets separados por GPU (`chat` para Strix Halo y `chat-r9700` para la R9700) que dimensionan el pool de memoria de forma distinta.

## Capacidades

- Generacion de texto y conversacion multi-turno via API compatible con `/v1/chat/completions`.
- Procesamiento de imagen y texto (`image-text-to-text`): el modelo base acepta entradas visuales junto a texto.
- Contexto largo: hasta 131 072 tokens nativos, con presets que sirven 32 768 tokens por peticion en la R9700.
- Decodificacion especulativa integrada con modelo borrador DFlash, con un 82 % de aceptacion medida.
- Servicio concurrente: soporta al menos 4 streams paralelos con decodificacion agregada.
- Capacidades de razonamiento, codigo, matematicas, tool calling o modo thinking: no disponibles en la informacion proporcionada.

## Casos de uso

- Analisis de documentos extensos con imagen: el contexto nativo de 131 072 tokens permite procesar informes, contratos o articulos con figuras en una sola peticion, usando el preset R9700 para documentos de hasta 32 768 tokens.
- Asistencia visual sobre capturas o diagramas: al ser `image-text-to-text`, se puede usar para describir, resumir o extraer datos de imagenes tecnicas en un flujo de chat.
- Servicio de chat local en estacion de trabajo AMD: con la R9700 (32 GB) se despliega un endpoint OpenAI-compatible en `127.0.0.1:8080` sin depender de la nube, adecuado para entornos con requisitos de privacidad.
- Procesamiento por lotes de prompts largos: el prefill medido (hasta 515,9 tok/s en documentos de 2k) hace viable clasificar o resumir lotes de documentos en hardware de consumo.
- Prototipado de aplicaciones multimodales: la API compatible con OpenAI permite conectar clientes existentes y comparar el rendimiento frente a llama.cpp con el mismo GGUF.
- Evaluacion de inferencia en hardware AMD: el paquete sirve como referencia reproducible (DevLab) para medir decodificacion especulativa y prefill en Strix Halo y R9700 antes de adoptar el stack en produccion.
- Despliegue en mini-PC con APU: Strix Halo permite servir el modelo cuantizado a Q4_K_M con 28,2 tok/s de decodificacion en prompt corto, util para asistentes locales siempre encendidos.

## Benchmarks y rendimiento

Rendimiento de Loom frente a llama.cpp con el mismo GGUF en Strix Halo (gfx1151), mediana de 3 sesiones:

| Metrica | llama.cpp | Loom | Margen | Roofline | Loom % roofline |
|---|---|---|---|---|---|
| Decode tok/s, prompt corto | 21,0 | 28,2 | +34 % | 31,5 | 90 % |
| Decode tok/s, contexto 2k | 19,4 | 24,3 | +25 % | 30,1 | 81 % |
| Decode tok/s, contexto 32k | 21,0 | 25,5 | +21 % | 33,3 | 77 % |
| Prefill tok/s, documento 1k | 361,0 | 487,9 | +35 % | 1162,5 | 42 % |
| Prefill tok/s, documento 2k | 369,7 | 515,9 | +40 % | 1152,8 | 45 % |
| Prefill tok/s, documento 8k | 379,2 | 514,7 | +36 % | 1124,1 | 46 % |
| Prefill tok/s, documento 16k | 373,8 | 509,3 | +36 % | 1106,1 | 46 % |
| Prefill tok/s, documento 32k | 357,9 | 486,4 | +36 % | 1071,9 | 45 % |
| 4 streams, decode agregado tok/s | 40,1 | 49,3 | +11 % | 48,2 | 102 % |
| Decodificacion especulativa, tokens aceptados | — | 82 % | — | n/a | n/a |

Referencia adicional: llama.cpp Vulkan obtuvo 13,2 tok/s en decode de prompt corto y 281,1-291,0 tok/s en prefill, por debajo de ambas variantes ROCm. No se han publicado resultados de benchmarks del modelo base (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- GPU objetivo: AMD Ryzen AI Max+ 395 «Strix Halo» (gfx1151) y AMD Radeon AI PRO R9700 (gfx1201, 32 GB de VRAM).
- VRAM estimada: no disponible con precision; el modelo es de 30 000 millones de parametros en Q4_K_M y el preset de la R9700 dimensiona el pool para 32 768 tokens por peticion, por lo que encaja en los 32 GB de esa GPU.
- En consumer GPU: el paquete esta pensado para APU y GPU AMD profesionales; no se documenta compatibilidad con GPUs NVIDIA ni con modelos consumer de menos de 24 GB.
- Despliegue: `pipx install "hrx-loom[hf]==0.2.0"`, `loom-fetch` del preset `chat` o `chat-r9700` y `loom-serve` con `--pool_backing=fixed --parameter_mode=preload`.
- Latencia y throughput: 28,2 tok/s de decode en prompt corto y 487,9-515,9 tok/s de prefill en Strix Halo; 49,3 tok/s agregados con 4 streams.
- Alternativa de despliegue: llama.cpp ROCm (b1374) o Vulkan (b12211) con el mismo GGUF y el borrador DFlash2.

## Comparativa con modelos similares

| Motor / modelo | Parametros | Contexto | Decode (Strix Halo) | Prefill 2k | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Loom + Muse-Glimmer-30B Q4_K_M | 30 000 M | 131 072 nativo; 32 768 por peticion en R9700 | 28,2 tok/s | 515,9 tok/s | MIT | Paquete Loom en Hugging Face |
| llama.cpp ROCm + mismo GGUF | 30 000 M | 65 536 configurado | 21,0 tok/s | 369,7 tok/s | MIT | Build b1374 |
| llama.cpp Vulkan + mismo GGUF | 30 000 M | 65 536 configurado | 13,2 tok/s | 291,0 tok/s | MIT | Build b12211 |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El paquete no incluye los pesos: el repositorio ocupa 0,0 GB y depende del GGUF externo de ggml-org; hay que descargarlo aparte.
- Solo esta validado en dos GPUs AMD concretas (gfx1151 y gfx1201); no se documenta soporte para NVIDIA, Intel ni otras arquitecturas AMD.
- El preset de la R9700 limita el servicio a 32 768 tokens por peticion pese al contexto nativo de 131 072; los prompts mas largos requieren otro preset o configuracion manual.
- Las mediciones comparan trabajos ejecutados en fechas distintas (llama.cpp el 2026-11-13 y Loom el 2026-11-17) sobre el mismo tipo de runner pero no en la misma ejecucion, y llama.cpp no se re-midio para este paquete.
- El margen de ruido declarado es de +-3 %; diferencias menores deben considerarse empate.
- No hay informacion sobre sesgos, riesgo de alucinacion ni calidad multilingue del modelo base.
- La licencia MIT del paquete no exime de verificar la licencia y condiciones del checkpoint original de ggml-org antes de uso comercial.
- Cero descargas y cero likes: el artefacto es reciente y no tiene validacion de la comunidad.
- El nombre «Loom» colisiona con la herramienta de grabacion de pantalla homonima; conviene no confundir los enlaces al buscar documentacion.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/loom-draft/ggml-org-Muse-Glimmer-30B-loom
- Modelo base GGUF: https://huggingface.co/ggml-org/Muse-Glimmer-30B-GGUF
- Modelo borrador DFlash2: https://huggingface.co/z-lab/Muse-Glimmer-30B-DFlash2-GGUF
- Repositorio del runtime Loom: https://github.com/ROCm/hrx-system
- Flujo loom-skills: https://github.com/loom-fun/loom-skills
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Ejecucion de referencia de llama.cpp (DevLab): https://github.com/loom-fun/loom-skills/actions/runs/43376548212/job/131724300479
- Ejecucion de referencia de Loom (DevLab): https://github.com/loom-fun/loom-skills/actions/runs/44088677167/job/134057871515
