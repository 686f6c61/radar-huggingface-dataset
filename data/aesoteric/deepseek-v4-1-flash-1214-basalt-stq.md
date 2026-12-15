# aesoteric/DeepSeek-V4.1-Flash-1214-Basalt-STQ

## Resumen

DeepSeek-V4.1-Flash-1214-Basalt-STQ es un pack de cuantizacion en formato `.basalt` v2 del modelo base `deepseek-ai/DeepSeek-V4.1-Flash-1214`, publicado por el usuario aesoteric. Se trata de una mezcla de arquitectura MoE con vision, tool calling paralelo y un borrador especulativo DSpark, empaquetada a 2,724 bits por peso (bpw) de media mediante cuantizacion dinámica STQ (`pair1`) para servir en local sobre GPUs NVIDIA Ampere, Hopper y Blackwell.

El pack mantiene los pesos base 100 % sin modificar en disco y aplica, de forma opcional y en tiempo de ejecucion en FP32, una edicion de proyeccion de salida (`abliteration-edit.npz`, 41.780 bytes) que permite alternar entre comportamiento stock y sin censura con un simple flag de CLI (`--proj-edit`). El artefacto principal ocupa 379,08 GiB (407,03 GB) e incluye la tabla Engram en MXFP8 sin perdida, el tronco denso en Q8_0, routers en BF16, el proyector de vision en BF16 y el tokenizador con plantilla de chat.

Su relevancia radica en que permite ejecutar un modelo de la familia DeepSeek V4.1 Flash con ventana de contexto de 1M tokens en hardware local de gama alta, sin doble cuantizacion en las proyecciones densas y con la posibilidad de activar o desactivar la edicion de abliteracion sin reescribir el pack.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (transformer disperso) con vision y borrador especulativo DSpark |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 1.000.000 tokens (segun la model card) |
| Tipos de cuantizacion | STQ dinamico `pair1` a 2,724 bpw de media (10.869 capas a 2,5 bpw, 2.098 a 3,0 bpw, 2.393 a 3,5 bpw); tronco denso Q8_0; routers BF16; normas/gates F32; Engram MXFP8 sin perdida; proyector de vision BF16 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | `.basalt` v2 (pack propietario de aesoteric-labs/basalt) |

## Arquitectura y entrenamiento

El modelo base es `deepseek-ai/DeepSeek-V4.1-Flash-1214`, una arquitectura MoE con 40 capas y 384 expertos enrutados por capa (15.360 expertos en total), segun la composicion del pack. El pack incluye ademas una tabla Engram en MXFP8 sin perdida (188,83 GiB) que se transmite desde NVMe mediante `--ple-io direct`, un tronco denso en Q8_0 con routers en BF16 y normas/gates en F32 (8,86 GiB), un borrador especulativo DSpark en Q8_0 (7,43 GiB) y un proyector de vision BF16 (0,91 GiB).

El proceso de cuantizacion parte de `beamster/DeepSeek-V4.1-Flash-1214-Sushi-STQ-2.7bpw`, calibrado sobre 906.240 tokens de `6pCorpus-1m` con Hessianos por capa (biyeccion de router con `min_cos=0.999990` y `max_bias=0.00e+00`), y se reempaqueta con `tools/convert/stq_pack.py` de aesoteric-labs/basalt. La edicion de abliteracion se aplica en runtime en FP32 sobre las proyecciones de salida mediante `--proj-edit`, sin reescribir los pesos en disco ni introducir ruido de doble cuantizacion. No se dispone de datos sobre el numero de tokens de entrenamiento del modelo base ni sobre el uso de RLHF/DPO.

## Capacidades

- Generacion de texto y razonamiento en modelos de la familia DeepSeek V4.1 Flash.
- Codigo y matematicas (capacidad heredada del modelo base; no se detallan benchmarks).
- Vision: pipeline `image-text-to-text` con proyector BF16 incluido en el pack.
- Tool calling paralelo mediante plantilla de chat embebida.
- Modo de razonamiento con etiquetas think (heredado del modelo base).
- Capacidades multilingues: no disponible.
- Decodificacion especulativa mediante el borrador DSpark incluido.
- Servido sin censura opcional mediante `--proj-edit` con `abliteration-edit.npz`, conmutable en tiempo de ejecucion.

## Casos de uso

- Servido local de un modelo de contexto largo (1M tokens) en GPUs Ampere, Hopper o Blackwell: el pack de 379,08 GiB cabe en configuraciones de multiples GPUs de gama alta y permite procesar documentos extensos sin fragmentacion agresiva.
- Asistente de codigo con tool calling paralelo: la plantilla de chat embebida y el soporte de llamadas a herramientas permiten integrar el modelo en agentes que ejecutan varias herramientas en un solo turno.
- Analisis de imagenes y documentos: el pipeline `image-text-to-text` con proyector BF16 permite tareas de vision-lenguaje sobre capturas, diagramas o paginas escaneadas.
- Razonamiento multi-paso con decodificacion especulativa: el borrador DSpark reduce la latencia en generacion autoregresiva, adecuado para agentes que encadenan muchas llamadas.
- Experimentacion en investigacion sobre cuantizacion: el pack permite comparar el comportamiento stock frente al abliterado con un flag, sin reescribir pesos, util para estudios de alineacion y censura.
- Despliegue en entornos con requisitos de licencia permisiva: la licencia MIT del pack y del modelo base facilita su uso en productos comerciales, siempre que se cumplan las condiciones del modelo base.
- Servido sin censura en entornos controlados: el flag `--proj-edit` permite activar la edicion de abliteracion solo cuando se necesita, manteniendo el pack stock como referencia reproducible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el pack ocupa 379,08 GiB en disco; en memoria se requiere espacio para los pesos cuantizados mas el tronco denso, routers, normas, proyector de vision y borrador DSpark. No se proporciona una cifra exacta de VRAM pico.
- GPUs recomendadas: NVIDIA Ampere (RTX A6000, RTX 3090, sm_86), Hopper (H200, sm_90a) y Blackwell (B200 sm_100a, RTX PRO 6000 / RTX 5090 sm_120).
- No cabe en GPUs de consumo individuales: 379,08 GiB excede la VRAM de cualquier GPU consumer; requiere configuraciones multi-GPU o servidores con memoria agregada suficiente.
- Opciones de despliegue: `aesoteric-labs/basalt` (commit `6b11f3d` o posterior), con binarios `bin/basalt` y `bin/basalt-vision`; no se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| aesoteric/DeepSeek-V4.1-Flash-1214-Basalt-STQ | no disponible | 1M tokens | MIT | `.basalt` v2 | Pack 2,724 bpw con edicion de abliteracion opcional en runtime |
| beamster/DeepSeek-V4.1-Flash-1214-Sushi-STQ-2.7bpw | no disponible | no disponible | no disponible | STQ 2,7 bpw | Fuente de los expertos enrutados del pack |
| mixture88/DeepSeek-V4.1-Flash-1214-STQ-2.5-Basalt | no disponible | no disponible | no disponible | `.basalt` | Fuente de Engram, tronco, DSpark y proyector de vision |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 | no disponible | no disponible | no disponible | safetensors (presumible) | Modelo base original |

## Limitaciones y advertencias

- La edicion de abliteracion modifica el comportamiento del modelo en tiempo de ejecucion; puede degradar la calidad en tareas que dependen de rechazos de seguridad y no esta evaluada con benchmarks en la informacion disponible.
- El pack depende de `aesoteric-labs/basalt` en commit `6b11f3d` o posterior; no es compatible con otros runtimes de inferencia sin conversion.
- El tamano de 379,08 GiB limita el despliegue a servidores con VRAM agregada muy alta o a configuraciones con offload a NVMe (la tabla Engram se transmite desde disco por defecto).
- No se dispone de informacion sobre idiomas soportados, sesgos conocidos ni tasas de alucinacion.
- La licencia MIT aplica al pack, pero el modelo base puede tener condiciones adicionales no detalladas en la informacion disponible; conviene verificar la licencia de `deepseek-ai/DeepSeek-V4.1-Flash-1214` antes de uso comercial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria del pack.

## Enlaces

- Hugging Face: https://huggingface.co/aesoteric/DeepSeek-V4.1-Flash-1214-Basalt-STQ
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Fuente de expertos enrutados: https://huggingface.co/beamster/DeepSeek-V4.1-Flash-1214-Sushi-STQ-2.7bpw
- Fuente de Engram, tronco, DSpark y vision: https://huggingface.co/mixture88/DeepSeek-V4.1-Flash-1214-STQ-2.5-Basalt
- Edicion de abliteracion: https://huggingface.co/Piecrust/DeepSeek-V4.1-Flash-1214-Abliterated
- Edicion alternativa en safetensors: https://huggingface.co/OpenUncensored/DeepSeek-V4.1-Flash-1214-Uncensored
- Runtime basalt: https://github.com/aesoteric-labs/basalt
- Pull request de `--proj-edit`: https://github.com/aesoteric-labs/basalt/pull/12
- Pull request de soporte Ampere: https://github.com/aesoteric-labs/basalt/pull/11
- Servicio API: https://aesoteric.ai
