# kaisers/Inkling-2-Mini-Uncensored-Pi-Metal

## Resumen

Inkling 2 Mini Uncensored + Pi LoRA (Native Metal) es una compilación del modelo Inkling 2 Mini de Thinking Machines, publicada por el usuario kaisers en Hugging Face, que fusiona en los pesos dos modificaciones: la edición sin censura de AtomicChat y el LoRA de codificación Pi (s034, rango 16). El resultado se empaqueta en un formato híbrido de precisión mixta (NVFP4, MXFP8 y BF16) pensado para inferencia nativa en Apple Silicon mediante un runtime Metal basado en nanoattention v0.3.4.

El modelo conserva la arquitectura del base, un transformer con mezcla de expertos (MoE) y atención híbrida, con 26.388.643.860 parámetros totales y un peso de 22,71 GB repartido en cinco shards alineados a 16 bytes. Su rasgo diferencial es la combinación de cuantización selectiva por capas (el 48,5 % de los parámetros se mantiene en 8 bits o BF16) con decodificación especulativa opcional mediante un modelo draft DFlash 2 en Q8, lo que permite alcanzar entre 56 y 70 tokens por segundo en un M2 Max de 64 GiB con contexto de 128K.

Es relevante ahora porque demuestra un flujo de despliegue local en Mac sin PyTorch ni MLX, con adaptación automática de configuración según el chip y la memoria disponible, y porque integra un ajuste orientado a codificación agéntica (Pi) directamente en los pesos, evitando la sobrecarga de cargar adaptadores separados en tiempo de ejecución.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE) y atención híbrida (nanoattention v0.3.4), layout `model.llm.*` |
| Parámetros totales | 26.388.643.860 (26,39B) |
| Parámetros activos | no disponible |
| Longitud de contexto | 131.072 tokens (128K) en Macs de 48 GiB o más; 16.384 (16K) en Macs de menos de 48 GiB |
| Tipos de cuantización | Híbrida: NVFP4 (4 bits), MXFP8 (8 bits OCP), BF16 y F32; pesos de 22,71 GB |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (5 shards alineados a 16 bytes), formato nativo Metal de nanoattention; no compatible con oMLX/MLX-LM |

## Arquitectura y entrenamiento

El modelo parte de thinkingmachines/Inkling-2-Mini y aplica una relación de merge sobre dos linajes: la edición sin censura de AtomicChat y el LoRA s034 de codificación Pi (rango 16), fusionado de forma sin pérdida en las 144 tensores de atención en BF16. La distribución de precisión es deliberada: los expertos enrutados `experts.w13` de las capas 0 a 19 se cuantizan a 4 bits NVFP4 (13,59B parámetros, 7,64 GB), los `experts.w2` de las 24 capas se mantienen en 8 bits MXFP8 (8,15B, 8,41 GB) para preservar la edición sin censura con un error máximo de cuantización de 0,026 frente a FP32, y los `experts.w13` de las capas 20 a 23 también en MXFP8 (2,72B, 2,80 GB). El 7,3 % restante (1,93B, 3,86 GB) queda sin cuantizar en BF16 o F32: atención, embeddings, `unembed`, visión y normas/routers.

El entrenamiento original del base no se detalla en la información disponible (número de tokens, composición del dataset, uso de RLHF o DPO). La innovación técnica destacable es el runtime: nanoattention v0.3.4 con megakernels Metal, rutas rápidas MMA y `d2_gate` para chips M3/M4/M5, y decodificación especulativa opcional con el draft Q8 DFlash 2 (aproximadamente 990 MB, licencia Apache 2.0), que eleva la tasa de aceptación a 4,20–4,73 tokens por paso.

## Capacidades

- Generación de texto conversacional y razonamiento con modo de pensamiento en vivo (toggle `TINTA_EFFORT=none|low|medium|high`, por defecto `low`).
- Codificación agéntica: el LoRA Pi s034 está fusionado en los pesos y orientado a tareas de programación con herramientas.
- Uso de herramientas (tool calling) en sesiones multiturno, con herramientas `read` y `bash` verificadas en el benchmark del autor.
- Razonamiento multi-paso dentro del agente Pi 1.6.0.
- Capacidad de visión, ya que los tensores de visión se conservan en BF16/F32 sin cuantizar (el alcance exacto no se detalla en la información disponible).
- Búsqueda web opcional mediante SearXNG con el flag `--search`.
- Decodificación especulativa con DFlash 2 para acelerar la generación.
- Multilingüe: solo inglés según la model card.

## Casos de uso

- Asistente de codificación local en Mac: el LoRA Pi fusionado y el soporte de tool calling permiten ejecutar un agente que lee archivos y ejecuta comandos bash en sesiones de cinco turnos a 56–59 tok/s, sin depender de la nube.
- Autocompletado y generación de código en el editor: con 128K de contexto en Macs de 48 GiB o más, el modelo puede mantener un repositorio mediano en ventana y reutilizar prefijos (0,079 s de prefill en caliente con 3.619/3.626 tokens reutilizados).
- Refactorización guiada por agente: la combinación de razonamiento con modo de pensamiento y herramientas de lectura/escritura permite iterar sobre varios archivos en un solo flujo.
- Procesamiento de documentos largos en local: la ventana de 128K admite resúmenes y extracción sobre contratos, informes o transcripciones sin salir del equipo.
- Experimentación en investigación sobre alineación y censura: al ser una variante sin censura, sirve para estudiar el comportamiento del modelo base frente al editado en tareas sensibles, con la advertencia de los riesgos asociados.
- Prototipado de agentes con búsqueda web: el flag `--search` con SearXNG habilita respuestas aumentadas con recuperación en tiempo real para tareas de investigación.
- Despliegue en flotas de portátiles Apple: el script de arranque detecta chip y memoria y ajusta contexto y batch, lo que facilita distribuir el mismo modelo en M1 a M5 con configuraciones coherentes.

## Benchmarks y rendimiento

| Benchmark / sesión | Configuración | Resultado medido |
|---|---|---|
| Codificación autónoma (512 tok, contexto 4K) | Base sin draft | 36,3 tok/s |
| Codificación autónoma (512 tok, contexto 4K) | Con Q8 DFlash 2 | 70,1 tok/s (4,20 tok/paso) |
| Pi 1.6.0 en vivo con herramientas (5 turnos) | Q8 DFlash 2, herramientas `read` y `bash` | 56,1–59,2 tok/s (4,39–4,73 tok/paso), prefill en caliente de 0,079 s |

Todas las mediciones corresponden a un M2 Max de 64 GiB con 400 GB/s de ancho de banda. No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM o memoria unificada: aproximadamente 34 GB de memoria GPU total con contexto de 128K en la configuración de 48–127 GiB; el peso del modelo es de 22,71 GB y el draft DFlash 2 añade unos 990 MB.
- Macs de 128 GiB o más: contexto 131.072, flag `--lsa`, batch 4096.
- Macs de 48–127 GiB: contexto 131.072, flag `--lsa`, batch 1024 (cabe en equipos de 64 GiB).
- Macs de menos de 48 GiB: contexto 16.384, batch 512; para 24–32 GiB el autor recomienda la variante MLX con LoRA separado y base oQ4e de 4 bits.
- Chips: M1 a M5 con macOS 15 o superior. M3/M4/M5 usan `inkling.json` con rutas MMA y `d2_gate`; M1/M2 usan `inkling-m2.json` con `relative_long_fast=false` y `d2_gate=false` para evitar fallos del compilador Metal de Apple.
- Requisitos de software: Node.js 22.19 o superior y `uv`; no requiere PyTorch, MLX ni oMLX.
- Despliegue: runtime nativo nanoattention v0.3.4 (binario precompilado de aproximadamente 903 KB con verificación SHA-256 o compilación desde fuente con un parche de unas 30 líneas); no compatible con vLLM, llama.cpp, Ollama ni TGI según la información disponible.
- Throughput: 36,3 tok/s sin draft y 70,1 tok/s con DFlash 2 en M2 Max; 56,1–59,2 tok/s en uso agéntico real.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling 2 Mini Uncensored + Pi (Metal) | 26,39B | 128K (16K en menos de 48 GiB) | 56–70 tok/s en M2 Max con DFlash 2 | Apache 2.0 | Hugging Face, runtime Metal propio |
| thinkingmachines/Inkling-2-Mini | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| kaisers/Inkling-2-Mini-Uncensored-Pi-Tuned-MLX | no disponible | no disponible | no disponible | Apache 2.0 (según repo relacionado) | Hugging Face, orientado a oMLX/MLX |

No se dispone de datos de benchmarks ni de especificaciones completas de los modelos comparables en la información proporcionada, por lo que la comparación cuantitativa de rendimiento no está disponible.

## Limitaciones y advertencias

- Modelo sin censura: la edición de AtomicChat elimina filtros de seguridad del base, lo que incrementa el riesgo de generar contenido dañino, sesgado o ilegal; no es apto para aplicaciones de cara al público sin moderación adicional.
- Riesgo de alucinación no cuantificado: no se han publicado evaluaciones de fidelidad factual en la información disponible.
- Idiomas: solo inglés; el rendimiento en castellano u otras lenguas no está garantizado.
- Contexto reducido a 16K en Macs de menos de 48 GiB, lo que limita casos de uso con documentos largos en hardware modesto.
- Formato propietario del runtime: los pesos están en layout `model.llm.*` para nanoattention y no funcionan con oMLX/MLX-LM, vLLM, llama.cpp, Ollama ni TGI; migrar a otro stack requiere la variante MLX o reconvertir los pesos.
- Dependencia de un runtime de terceros (nanoattention v0.3.4 con parche de 30 líneas) y de un binario precompilado; la cadena de suministro debe verificarse con el SHA-256 incluido.
- La cuantización NVFP4 en los expertos `w13` de las capas 0–19 puede degradar ligeramente la calidad frente a BF16; el autor no publica una evaluación de esta pérdida.
- Licencia Apache 2.0 permite uso comercial, pero la responsabilidad legal sobre el contenido generado por una variante sin censura recae en el desplegador.
- Fecha de creación del repositorio (2026-11-30) y bajo número de descargas (105) y likes (0): ecosistema y validación comunitaria aún muy limitados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kaisers/Inkling-2-Mini-Uncensored-Pi-Metal
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- LoRA Pi s034: https://huggingface.co/kaisers/Inkling-2-Mini-Pi-Tuned-LoRA
- Variante MLX: https://huggingface.co/kaisers/Inkling-2-Mini-Uncensored-Pi-Tuned-MLX
- Modelo draft DFlash 2: https://huggingface.co/incoai/Inkling-2-Mini-DFlash2
- Runtime nanoattention: https://github.com/justrach/nanoattention
- Repositorio de despliegue: https://github.com/Yxonyx/inkling-2-mini-uncensored-pi
- Release v0.2.0: https://github.com/Yxonyx/inkling-2-mini-uncensored-pi/releases/tag/v0.2.0
- Guía del runtime: https://github.com/Yxonyx/inkling-2-mini-uncensored-pi/blob/main/docs/runtime.md
- Imagen de portada: https://huggingface.co/kaisers/Inkling-2-Mini-Uncensored-Pi-Metal/resolve/main/assets/inkling-uncensored-cover.png
