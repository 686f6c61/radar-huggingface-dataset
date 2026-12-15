# aesoteric/DeepSeek-V4.1-Flash-1214-Uncensored-STQ-2.7bpw-Basalt

## Resumen

DeepSeek-V4.1-Flash-1214-Uncensored-STQ-2.7bpw-Basalt es un pack cuantizado en formato `.basalt` v2 del modelo DeepSeek-V4.1-Flash-1214, publicado por el usuario aesoteric. Se trata de una cuantizacion de 2,724 bits por peso (bpw) en promedio mediante STQ dinámico (`pair1`) sobre los 15.360 expertos enrutados de la arquitectura MoE del modelo base, con una tabla Engram en MXFP8 sin perdida, el tronco denso en Q8_0, routers en BF16 y normas en F32.

El pack mantiene los pesos base en disco 100% sin modificar y solo en modo lectura; el comportamiento "uncensored" se activa en tiempo de ejecución mediante una edición de proyección de salida en FP32 exacto (`--proj-edit`) que aplica un archivo `abliteration-edit.npz` de 41.780 bytes. Esto permite alternar entre el modelo original y la variante sin censura con un único flag de linea de comandos, sin doble cuantizacion ni mutacion en disco.

El objetivo es el servicio local en GPUs NVIDIA Ampere, Hopper y Blackwell usando el runtime `aesoteric-labs/basalt`, que soporta vision, tool calling paralelo y un borrador especulativo DSpark. El pack ocupa 407,03 GB (379,08 GiB), por lo que esta orientado a despliegues con gran capacidad de VRAM o almacenamiento NVMe.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) con tronco denso, tabla Engram, proyector de vision y borrador especulativo DSpark |
| Parametros totales | No disponible (el repo ocupa 407,03 GB; se mencionan 40 x 384 = 15.360 expertos enrutados) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (la model card menciona "1M-context" en el servicio API de Aesoteric, no en el pack local) |
| Tipos de cuantizacion | STQ dinámico `pair1` a 2,724 bpw promedio (expertos: 10.869 a 2,5 bpw, 2.098 a 3,0 bpw, 2.393 a 3,5 bpw), Q8_0 (tronco y DSpark), MXFP8 (Engram), BF16 (routers, proyector de vision), F32 (normas y gates) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | `.basalt` v2 (pack propio del runtime basalt) |

## Arquitectura y entrenamiento

El modelo base DeepSeek-V4.1-Flash-1214 emplea una arquitectura MoE con 40 capas y 384 expertos por capa (15.360 expertos enrutados en total), un tronco denso, una tabla Engram y un proyector de vision. Sobre esa base, este pack aplica una cuantizacion STQ dinámica con representacion de trellis `pair1`, calibrada sobre 906.240 tokens del corpus `6pCorpus-1m` con hessianos por capa y una biyeccion de router con `min_cos=0.999990` y `max_bias=0.00e+00`.

La composicion del pack es: 173,02 GiB para los expertos enrutados, 188,83 GiB para la tabla Engram en MXFP8 sin perdida (que se transmite desde NVMe con `--ple-io direct`), 8,86 GiB para el tronco denso en Q8_0 junto con routers BF16 y normas F32, 7,43 GiB para el borrador especulativo DSpark en Q8_0 y 0,91 GiB para el proyector de vision en BF16. El tokenizador y la plantilla de chat con tool calling paralelo van embebidos.

La innovacion principal del pack es la edicion de proyeccion en tiempo de ejecucion: el archivo `abliteration-edit.npz` (procedente de `Piecrust/DeepSeek-V4.1-Flash-1214-Abliterated`, revision `ba0f08cb`, licencia MIT) contiene una edicion de rango 2 del subespacio de rechazo que se aplica en FP32 exacto mediante el hook `--proj-edit` del runtime basalt, sin modificar los pesos en disco ni introducir ruido de doble cuantizacion. No se dispone de informacion sobre el entrenamiento del modelo base (numero de tokens, composicion del dataset, RLHF o DPO).

## Capacidades

- Generacion de texto y razonamiento con arquitectura MoE de gran escala.
- Soporte de vision: pipeline `image-text-to-text` con proyector de vision BF16.
- Tool calling paralelo mediante plantilla de chat dedicada.
- Decodificacion especulativa nativa con el borrador DSpark incluido en el pack.
- Modo "uncensored" opcional y reversible en tiempo de ejecucion mediante `--proj-edit`, sin alterar el pack en disco.
- Compatibilidad con archivos de edicion `.safetensors` alternativos (por ejemplo, `edit.safetensors` de `OpenUncensored/DeepSeek-V4.1-Flash-1214-Uncensored`).
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Servicio local de inferencia multimodal: el pack incluye proyector de vision BF16 y pipeline `image-text-to-text`, por lo que puede atender consultas sobre imagenes en un entorno local con GPUs Ampere, Hopper o Blackwell mediante el runtime basalt.
- Asistentes con tool calling paralelo: la plantilla de chat embebida soporta llamadas a herramientas en paralelo, adecuada para agentes que consultan varias APIs o fuentes de datos en un mismo turno.
- Despliegue con requisitos de moderacion ajustables: la edicion `--proj-edit` permite alternar entre el modelo stock y la variante sin censura con un flag, util para equipos que necesitan comparar ambos comportamientos en el mismo servidor sin duplicar 379 GiB de pesos.
- Inferencia acelerada con decodificacion especulativa: el borrador DSpark en Q8_0 (7,43 GiB) reduce la latencia de generacion en despliegues locales donde el cuello de botella es la decodificacion autoregresiva.
- Servicio de contexto largo en entornos con NVMe: la tabla Engram en MXFP8 (188,83 GiB) se transmite desde disco con `--ple-io direct`, lo que permite servir el modelo en configuraciones con VRAM limitada pero almacenamiento NVMe rapido.
- Investigacion sobre cuantizacion extrema: el pack documenta la composicion exacta por componente (STQ a 2,5/3,0/3,5 bpw, Q8_0, MXFP8, BF16, F32) y las metricas de calibracion del router, lo que lo convierte en una referencia reproducible para estudiar el impacto de la cuantizacion a 2,724 bpw en modelos MoE.
- Pipelines de evaluacion de seguridad: al poder alternar entre modelo stock y abliterado con un flag, es adecuado para comparar tasas de rechazo y calidad en tareas sensibles sin mantener dos copias del modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el pack completo ocupa 379,08 GiB (407,03 GB) en disco; la tabla Engram (188,83 GiB) puede transmitirse desde NVMe con `--ple-io direct`, por lo que la VRAM necesaria depende de si se mantiene en memoria o se transmite. No se proporcionan cifras exactas de VRAM.
- GPUs recomendadas: NVIDIA Ampere (RTX A6000, RTX 3090, sm_86), Hopper (H200, sm_90a) y Blackwell (RTX PRO 6000, RTX 5090, sm_120; B200, sm_100a), segun las instrucciones de compilacion del runtime basalt.
- GPU de consumo: el pack esta disenado para servir en GPUs Blackwell de consumo como la RTX 5090 (sm_120) y Ampere como la RTX 3090 (sm_86), aunque el tamano total de 379 GiB excede la VRAM de cualquier GPU individual, por lo que requiere transmision desde NVMe o configuraciones multi-GPU no detalladas.
- Opciones de despliegue: runtime `aesoteric-labs/basalt` (commit `6b11f3d` o posterior), con binarios `bin/basalt` y `bin/basalt-vision`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. Se incluye decodificacion especulativa DSpark para reducir latencia, pero sin cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-Uncensored-STQ-2.7bpw-Basalt | No disponible (15.360 expertos enrutados) | No disponible | STQ 2,724 bpw + MXFP8 + Q8_0 | MIT | Hugging Face, runtime basalt |
| beamster/DeepSeek-V4.1-Flash-1214-Sushi-STQ-2.7bpw | No disponible | No disponible | STQ 2,7 bpw | No disponible | Hugging Face (modelo base del pack) |
| mixture88/DeepSeek-V4.1-Flash-1214-STQ-2.5-Basalt | No disponible | No disponible | STQ 2,5 bpw + MXFP8 + Q8_0 | No disponible | Hugging Face (fuente de Engram, tronco y DSpark) |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 | No disponible | No disponible | Pesos originales | No disponible | Hugging Face (modelo base original) |

Los tres modelos comparables pertenecen a la misma familia DeepSeek-V4.1-Flash-1214 y comparten arquitectura; las diferencias principales son el nivel de cuantizacion (2,5 frente a 2,7 bpw), la inclusion del borrador DSpark y el proyector de vision en el pack de mixture88, y la edicion de abliteracion en tiempo de ejecucion exclusiva de este pack. No se dispone de datos de rendimiento comparativo.

## Limitaciones y advertencias

- La variante "uncensored" elimina el subespacio de rechazo mediante una edicion de rango 2; puede aumentar la probabilidad de generar contenido sensible o inapropiado y debe usarse con controles de moderacion externos en produccion.
- El pack no ha sido mutado en disco: si se omite `--proj-edit`, el comportamiento es el del modelo stock, por lo que hay que verificar el flag en el despliegue.
- La cuantizacion a 2,724 bpw promedio es agresiva; no se han publicado evaluaciones de calidad (benchmarks) que cuantifiquen la perdida frente al modelo original.
- La tabla Engram (188,83 GiB) se transmite desde NVMe por defecto; el rendimiento dependera de la velocidad del almacenamiento y puede degradarse si el disco no es rapido.
- El pack requiere el runtime `aesoteric-labs/basalt` en commit `6b11f3d` o posterior; no es compatible con vLLM, llama.cpp, Ollama ni TGI segun la informacion disponible.
- El tamano total de 379,08 GiB excede la VRAM de cualquier GPU individual; no se detallan configuraciones multi-GPU ni requisitos minimos de RAM del sistema.
- No se dispone de informacion sobre idiomas soportados ni sobre sesgos conocidos del modelo base.
- La licencia MIT del pack no implica necesariamente que los pesos del modelo base tengan la misma licencia; no se proporciona la licencia de `deepseek-ai/DeepSeek-V4.1-Flash-1214`.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin senales de validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/aesoteric/DeepSeek-V4.1-Flash-1214-Uncensored-STQ-2.7bpw-Basalt
- Modelo base original: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Modelo base cuantizado (Sushi STQ): https://huggingface.co/beamster/DeepSeek-V4.1-Flash-1214-Sushi-STQ-2.7bpw
- Modelo base cuantizado (mixture88 Basalt): https://huggingface.co/mixture88/DeepSeek-V4.1-Flash-1214-STQ-2.5-Basalt
- Fuente de la edicion de abliteracion: https://huggingface.co/Piecrust/DeepSeek-V4.1-Flash-1214-Abliterated
- Edicion alternativa en safetensors: https://huggingface.co/OpenUncensored/DeepSeek-V4.1-Flash-1214-Uncensored
- Runtime basalt: https://github.com/aesoteric-labs/basalt
- Pull request del hook `--proj-edit`: https://github.com/aesoteric-labs/basalt/pull/12
- Soporte Ampere (sm_86): https://github.com/aesoteric-labs/basalt/pull/11
- Servicio API de Aesoteric: https://aesoteric.ai
