# loom-draft/bartowski-Ornith-1.5-122B-loom

## Resumen

Ornith-1.5-122B-loom es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) para el checkpoint GGUF sin modificar `bartowski/Ornith-1.5-122B-GGUF`, concretamente la cuantizacion Q4_K_M. Lo publica el usuario `loom-draft` y se genera con el flujo de trabajo loom-skills sobre un AMD Ryzen AI Max+ 395 "Strix Halo". No es un modelo nuevo: es un empaquetado optimizado para servir el modelo Ornith-1.5-122B en hardware AMD mediante el runtime Loom, con decodificacion especulativa DFlash y soporte de vision (pipeline image-text-to-text).

El modelo subyacente, Ornith-1.5-122B, es un transformer de 122.000 millones de parametros con capacidades multimodales (texto e imagen) y un modo de razonamiento opcional controlable mediante plantilla de chat. El paquete anade un preset de memoria fijo, espera activa de finalizacion en GPU y un pool de memoria preasignado, orientados a maximizar el rendimiento en la GPU integrada de Strix Halo.

La relevancia de este paquete es practica: demuestra que un modelo de 122B en Q4_K_M (unos 82 GB de peso) puede servirse en una APU de consumo con memoria unificada, superando a llama.cpp ROCm y Vulkan en decodificacion (hasta +174 % en prompt corto) y en prefill (hasta +119 %). La licencia es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text); detalles internos del modelo base no disponibles |
| Parametros totales | 122.000 millones (122B) |
| Parametros activos | no disponible |
| Longitud de contexto | 65.536 tokens (configuracion de servido del paquete); contexto nativo del modelo base no disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF); borrador especulativo DFlash2 en Q4_K_M |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (dos shards: `Ornith-1.5-122B-Q4_K_M-00001-of-00002.gguf` y `-00002-of-00002.gguf`) empaquetado como programa Loom |

## Arquitectura y entrenamiento

El modelo base es un transformer de 122B con capacidad de vision (pipeline image-text-to-text) y un modo de pensamiento opcional que se activa o desactiva mediante `chat_template_kwargs.enable_thinking`. La model card del paquete no detalla la composicion del dataset de entrenamiento, el numero de tokens ni si hubo RLHF o DPO; esa informacion corresponde al modelo original Ornith-1.5-122B y no esta disponible en la informacion proporcionada.

La innovacion tecnica del paquete reside en el runtime Loom: sirve el GGUF con decodificacion especulativa DFlash (modelo borrador `kaivoss/Ornith-1.5-122B-DFlash2-GGUF`), con profundidad de borrador 1 en Loom frente a `--spec-draft-n-max 15` en llama.cpp. La tasa de aceptacion de tokens borradorados es del 76 %. Ademas, el paquete usa `completion_spin_ns=4294967295` (espera activa de finalizacion en GPU) y `--pool_backing=fixed` (pool de memoria preasignado). La model card menciona una cabeza MTP (NextN experts en q4_0) presente pero aun no soportada por Loom.

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento opcional (etiquetas think controlables via `enable_thinking`).
- Procesamiento de imagen y texto (image-text-to-text), apto para tareas de comprension visual.
- Decodificacion especulativa integrada mediante borrador DFlash2, con 76 % de tokens aceptados.
- Servido como API compatible con OpenAI (`/v1/chat/completions`).
- Soporte de multiples flujos concurrentes (medido con 4 streams).
- Capacidades de codigo, matematicas y tool calling del modelo base: no disponibles en la informacion proporcionada.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Servicio local de un modelo de 122B en una APU Strix Halo: el paquete permite ejecutar un modelo grande en memoria unificada sin GPU discreta, con 27,9 tok/s en decodificacion de prompt corto, suficiente para asistentes interactivos de un solo usuario.
- Asistente conversacional con contexto largo: con 65.536 tokens de ventana configurada y 25,5 tok/s a 2k de contexto, es adecuado para dialogos multi-turno con documentos extensos adjuntos.
- Analisis de documentos largos: el prefill de 932,9 tok/s en documentos de 8k permite procesar informes, contratos o articulos completos antes de generar respuestas.
- Procesamiento de imagenes con descripcion textual: el pipeline image-text-to-text habilita tareas de captioning, extraccion de informacion de capturas o analisis de diagramas.
- Razonamiento con modo de pensamiento para tareas complejas: activando `enable_thinking`, el modelo puede emplearse en problemas de logica o analisis que requieren cadena de razonamiento, desactivandolo para respuestas rapidas.
- Despliegue en entornos con requisitos de licencia permisiva: la licencia MIT permite uso comercial, modificacion y redistribucion del paquete sin restricciones de atribucion adicionales.
- Evaluacion comparativa de runtimes: sirve como referencia para medir Loom frente a llama.cpp ROCm y Vulkan sobre el mismo GGUF y hardware.

## Benchmarks y rendimiento

Rendimiento medido en AMD Strix Halo (Ryzen AI Max+ 395) con hrx-loom 0.2.0, mediana de 3 sesiones:

| Metrica | llama.cpp ROCm | Loom | Margen vs mejor llama.cpp | Roofline | Loom % roofline | llama.cpp Vulkan |
|---|---|---|---|---|---|---|
| Decode tok/s, prompt corto | 10,2 | 27,9 | +174 % | 33,1 | 84 % | 6,0 |
| Decode tok/s, contexto 2k | 10,1 | 25,5 | +152 % | 32,9 | 78 % | 5,8 |
| Decode tok/s, contexto 32k | 9,3 | 19,5 | +110 % | 29,6 | 66 % | 5,8 |
| Prefill tok/s, documento 1k | 398,5 | 777,8 | +95 % | 3459,7 | 22 % | 289,8 |
| Prefill tok/s, documento 2k | 420,0 | 890,0 | +112 % | 3420,3 | 26 % | 315,3 |
| Prefill tok/s, documento 8k | 426,3 | 932,9 | +119 % | 3201,4 | 29 % | 329,0 |
| Prefill tok/s, documento 16k | 400,4 | 851,5 | +113 % | 2949,6 | 29 % | 309,1 |
| Prefill tok/s, documento 32k | 355,9 | 756,4 | +113 % | 2548,8 | 30 % | 278,9 |
| 4 streams, decode agregado tok/s | 47,9 | 53,8 | +12 % | 104,6 | 51 % | 45,6 |
| Decodificacion especulativa, tokens aceptados | — | 76 % | — | n/a | n/a | n/a |

No se han publicado resultados de benchmarks del modelo base (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria necesaria: aproximadamente 82 GB para el paquete Q4_K_M completo, segun la model card.
- GPU recomendada: AMD Ryzen AI Max+ 395 "Strix Halo" con memoria unificada; es el hardware de referencia de las mediciones.
- No cabe en AMD Radeon AI PRO R9700 (gfx1201, 32 GB): el paquete necesita unos 82 GB.
- No cabe en GPU de consumo con VRAM discreta convencional (RTX 4090, 24 GB; RTX 3090, 24 GB); requiere memoria unificada o multi-GPU.
- Despliegue: `loom-serve` (runtime Loom, instalacion via `pipx install "hrx-loom[hf]==0.2.0"`); tambien compatible con llama.cpp ROCm y llama.cpp Vulkan, que sirven el mismo GGUF.
- En hosts con memlock de 8 MiB, arrancar con `systemd-run --user --pty --same-dir -p SystemCallFilter=~io_uring_setup -p SystemCallErrorNumber=ENOSYS` o elevar `ulimit -l`.
- Throughput medido: 27,9 tok/s decode (prompt corto), 19,5 tok/s decode a 32k de contexto, 932,9 tok/s prefill en 8k, 53,8 tok/s agregados con 4 streams.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Ornith-1.5-122B (este paquete, Loom) | 122B | 65.536 tokens (configurado) | MIT | Hugging Face (loom-draft) | Paquete optimizado para Strix Halo; 27,9 tok/s decode |
| Ornith-1.5-122B GGUF (bartowski) | 122B | no disponible | MIT (heredada) | Hugging Face (bartowski) | Checkpoint GGUF original, sin empaquetado Loom |
| Ornith-1.5-122B-DFlash2-GGUF (kaivoss) | no disponible | no disponible | no disponible | Hugging Face (kaivoss) | Modelo borrador para decodificacion especulativa |

No se dispone de datos de benchmarks del modelo base que permitan comparar calidad (MMLU, HumanEval) con alternativas de la misma categoria.

## Limitaciones y advertencias

- El paquete no cabe en GPUs de 32 GB ni en tarjetas de consumo con VRAM discreta; requiere unos 82 GB de memoria, lo que limita su despliegue a APUs con memoria unificada o configuraciones multi-GPU.
- La cabeza MTP (NextN experts en q4_0) esta presente pero no soportada por Loom, por lo que no se aprovecha esa via de aceleracion.
- Las mediciones comparativas se realizaron en sesiones distintas (llama.cpp el 2026-11-13, Loom el 2026-11-17) con runners diferentes; la model card advierte de que los runners varian entre sesiones y que un margen dentro de +-3 % es empate.
- El rendimiento de prefill alcanza solo el 22-30 % del roofline, lo que indica margen de mejora en procesamiento de prompts largos.
- Sesgos conocidos, riesgo de alucinacion y limitaciones idiomaticas del modelo base: no disponibles en la informacion proporcionada.
- Licencia MIT: permite uso comercial sin restricciones adicionales, pero no se detallan las condiciones del modelo base Ornith-1.5-122B mas alla de la heredada.
- El paquete tiene 0 descargas y 0 likes en el momento de la consulta; es un artefacto reciente (creado el 2026-11-19) sin validacion comunitaria.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/loom-draft/bartowski-Ornith-1.5-122B-loom
- Modelo base GGUF: https://huggingface.co/bartowski/Ornith-1.5-122B-GGUF
- Modelo borrador DFlash2: https://huggingface.co/kaivoss/Ornith-1.5-122B-DFlash2-GGUF
- Repositorio Loom (ROCm): https://github.com/ROCm/hrx-system
- Flujo loom-skills: https://github.com/loom-fun/loom-skills
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Ejecucion de referencia llama.cpp (DevLab): https://github.com/loom-fun/loom-skills/actions/runs/43392400146/job/131775276661
- Ejecucion de referencia Loom (DevLab): https://github.com/loom-fun/loom-skills/actions/runs/44088653570/job/134057765599
