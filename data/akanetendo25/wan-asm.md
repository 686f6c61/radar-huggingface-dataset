# AkaneTendo25/wan.asm

## Resumen

`wan.asm` (repositorio `AkaneTendo25/wan.asm`) es un paquete de pesos pre-exportados del modelo de generacion de video texto-a-video Wan2.1-T2V-1.3B de Alibaba, convertidos al formato propio `WANASM01` (`.wbin`) para ser consumidos por el motor de inferencia homonimo escrito en ensamblador (x86-64 con AVX2/VNNI y CUDA/PTX), publicado en GitHub. El autor es AkaneTendo25 y el repositorio ocupa 12,0 GB.

El objetivo del proyecto no es proponer un modelo nuevo, sino ofrecer una via de ejecucion de un modelo de difusion de video de 1,3B parametros sin Python ni dependencias de framework: inferencia en CPU con INT8, en GPU con W8A8 o FP16, e incluso en entornos UEFI sin sistema operativo sobre Pascal GP104. Incluye tambien el codificador de texto UMT5-XXL cuantizado a Q4, los VAE 3D causales y el decodificador TAEHV.

Su relevancia practica radica en las restricciones de despliegue: el pipeline completo (text encoder, transformer de difusion, VAE y decodificador rapido) cabe en un unico directorio de binarios y pesos, permite destilacion DMD de 4 pasos para reducir el coste de inferencia y expone un flujo de entrenamiento LoRA sobre el checkpoint base. El alcance es, sin embargo, el de un proyecto personal con cero descargas y sin benchmarks publicados en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion (Wan2.1-T2V) con VAE 3D causal; text encoder UMT5-XXL externo |
| Parametros totales | 1,3B (variante Wan2.1-T2V-1.3B); parametros del UMT5-XXL no disponibles |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de contexto textual; el limite practico lo marca la longitud del prompt y el numero de fotogramas) |
| Tipos de cuantizacion | INT8 (W8A8 en GPU, INT8 AVX2/VNNI en CPU), FP16, Q4 para el text encoder UMT5-XXL |
| Idiomas soportados | No disponibles (el prompt textual se codifica con UMT5-XXL; no hay lista declarada en la model card) |
| Licencia | Apache-2.0 para los pesos; MIT para el codigo fuente de wan.asm |
| Formato de pesos | `.wbin` (formato propietario `WANASM01`); LoRA de ejemplo en `.safetensors` (compatible con ComfyUI) |

## Arquitectura y entrenamiento

Los pesos derivan de Wan2.1-T2V-1.3B de Alibaba: un transformer de difusion para generacion de video a partir de texto, combinado con un VAE 3D causal que comprime y reconstruye las secuencias de fotogramas. El paquete incluye cuatro familias de ficheros: los pesos del transformer (`wan_base_fp16.wbin` en FP16 a 20 pasos con CFG, y dos variantes destiladas con Perflow DMD de 4 pasos con `shift=5` en INT8 y FP16), el codificador de texto `umt5_q4.wbin` con vocabulario SentencePiece embebido, el VAE 3D causal en version encoder y decoder (FP16 e INT8) y el decodificador TAEHV de `madebyollin`, mas un embedding FP32 precalculado del prompt negativo oficial para inferencia con CFG.

El proceso de exportacion y el motor de ejecucion son los elementos diferenciales: todos los tensores se reorganizan al formato `WANASM01`, y la inferencia la realiza `wan_gpu.asm.bin` (Linux/WSL2), `wan_gpu.exe` (Windows x64) o `wan.asm.bin` (CPU) sin runtime de Python. La ruta INT8 emplea instrucciones AVX2/VNNI en CPU y kernels W8A8 en GPU, e incluye un modo UEFI sin sistema operativo sobre Pascal GP104. Para el entrenamiento se incorpora un pipeline de LoRA en el binario GPU: el ejemplo documentado es un LoRA de rango 16 sobre 300 matrices objetivo (900 tensores) entrenado 300 pasos con `lr=2e-4`, `alpha=16`, `shift=3` y `seed=1337` sobre un dataset `WANDAT01` de 12 clips a 832x480 y 49 fotogramas, medido en RTX 3090 a 17,198 s/paso y 14.068 MiB de VRAM pico. El empaquetado del dataset (`--pack-wds`) ejecuta el VAE encoder en GPU y UMT5-XXL en CPU, y existe una herramienta Python alternativa (`tools/pack_train_clip.py`).

## Capacidades

- Generacion de video texto-a-video a partir de prompts en lenguaje natural, con resolucion de trabajo indicada de 832x480 y 5 a 49 fotogramas en los ejemplos.
- Modo destilado de 4 pasos (Perflow DMD) frente al modo base de 20 pasos con CFG, orientado a latencia baja.
- Inferencia con prompt negativo precalculado (`official_neg_prompt.bin`) para guiado sin clasificador.
- Decodificacion rapida y previsualizacion por paso mediante el decodificador TAEHV, alternativo al VAE 3D completo.
- Soporte de LoRA: carga de LoRA de video con escala configurable y entrenamiento de LoRA propio (rango, alpha, learning rate, warmup, grad clipping, guardado periodico).
- Exportacion de LoRA a `.safetensors` compatible con ComfyUI, con herramienta de verificacion de esquema (`tools/verify_lora_comfy.py`).
- Ejecucion en GPU CUDA, en CPU x86-64 con AVX2/VNNI y en modo UEFI sin sistema operativo.
- Salida en formato de video `.y4m` y dataset de entrenamiento empaquetado en `.wds`.
- No se documenta soporte de tool calling, agentes, vision de entrada, audio ni modo de razonamiento.

## Casos de uso

- Prototipado rapido de clips cortos en estaciones de trabajo sin Python: el binario `wan_gpu.asm.bin` con los pesos Perflow FP16 permite generar video de 17 fotogramas en 4 pasos sin instalar PyTorch ni CUDA toolkit completo, solo los binarios y los `.wbin`.
- Generacion de video en servidores sin interfaz grafica o en entornos efimeros: la ruta CPU INT8 con AVX2/VNNI y `--threads 16` cubre maquinas que no tienen GPU, a cambio de mayor latencia que la ruta GPU.
- Despliegue en kioscos, equipos industriales o arranque bare-metal: la variante UEFI sobre Pascal GP104 permite ejecutar el pipeline de difusion fuera de un sistema operativo, util en demos de hardware o entornos con arranque restringido.
- Personalizacion de estilo mediante LoRA: entrenar un LoRA de rango 16 sobre 12 clips propios (49 fotogramas, 832x480) en una RTX 3090 con ~14 GB de VRAM pico y aplicar el resultado con la frase disparadora, como en el ejemplo `cbltglass style`.
- Integracion en flujos ComfyUI: el LoRA exportado en `.safetensors` con verificacion de esquema se puede usar en ComfyUI, de modo que el entrenamiento se hace con wan.asm y la composicion final en un grafo visual.
- Previsualizacion iterativa de prompts: el decodificador TAEHV permite generar previsualizaciones por paso antes de decodificar con el VAE completo, reduciendo el coste de explorar variaciones de prompt y semilla.
- Investigacion sobre cuantizacion de modelos de difusion de video: el paquete ofrece comparativas listas entre FP16 e INT8 de un mismo checkpoint (transformer, VAE y TAEHV) con un binario controlado, util para medir impacto de cuantizacion en calidad y velocidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Los unicos datos de rendimiento explicitos en la model card son de entrenamiento LoRA: 17,198 s/paso y 14.068 MiB de VRAM pico en una RTX 3090, con `batch_size=1`, 300 pasos, `r=16`, 49 fotogramas a 832x480. No hay cifras de latencia ni de throughput de inferencia, ni metricas de calidad (FVD, CLIP score u otras).

## Requisitos de hardware

- VRAM para inferencia: no disponible de forma explicita. Como referencia del propio repositorio, el entrenamiento LoRA con el checkpoint base FP16 a 49 fotogramas y 832x480 consume 14.068 MiB pico en RTX 3090; la inferencia con el modelo destilado de 4 pasos en FP16 es mas ligera, pero no se publica la cifra.
- GPU recomendadas: no disponibles. La model card cita RTX 3090 como hardware de referencia para entrenamiento y menciona soporte de W8A8 en GPU y de Pascal GP104 en modo UEFI.
- Cabe en GPU de consumo: si, segun el ejemplo documentado, una RTX 3090 (24 GB) ejecuta el entrenamiento LoRA; los demas modelos de GPU no se detallan.
- CPU: ruta INT8 con AVX2/VNNI, con `--threads` configurable (ejemplos con 8 y 16 hilos).
- Opciones de despliegue: motor propio `wan.asm` (binarios `wan_gpu.asm.bin`, `wan_gpu.exe`, `wan.asm.bin`), mas exportacion de LoRA a ComfyUI. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI (son runtimes de LLM, no aplicables directamente a un modelo de difusion de video).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| wan.asm (Wan2.1-T2V-1.3B exportado) | 1,3B | 832x480, 5-49 fotogramas en ejemplos | Apache-2.0 (pesos), MIT (codigo) | Hugging Face + GitHub; 0 descargas | Motor en ensamblador, sin Python; INT8 CPU/GPU, UEFI, LoRA |
| Wan2.1-T2V-1.3B (Alibaba, original) | 1,3B | No disponible en esta informacion | Apache-2.0 | Publico en Hugging Face | Checkpoint de origen, requiere stack Python/PyTorch |
| Wan2.1-T2V-14B (Alibaba) | 14B | No disponible en esta informacion | Apache-2.0 | Publico en Hugging Face | Variante mayor citada como base del maestro DMD de 4 pasos; coste de hardware muy superior |
| No disponible | - | - | - | - | No hay datos de otros modelos de video comparables en la informacion proporcionada |

## Limitaciones y advertencias

- Datos de calidad inexistentes: no hay benchmarks, evaluaciones cualitativas ni comparativas publicadas; el proyecto registra 0 descargas y 0 likes, por lo que no existe validacion de la comunidad.
- Los pesos son derivados de terceros (Wan2.1 de Alibaba, Apache-2.0; TAEHV de madebyollin, MIT; Perflow DMD `NonAR-DMD-4Step-Teacher14B`) y siguen sujetos a las licencias upstream, que deben revisarse antes de uso comercial.
- El formato `WANASM01` (`.wbin`) es propietario del proyecto: los pesos no son directamente cargables por frameworks estandar como diffusers; la portabilidad depende de los scripts de exportacion del repositorio.
- El codigo del motor es ensamblador x86-64 y CUDA/PTX, con lo que el soporte queda restringido a arquitecturas x86-64 (AVX2/VNNI), GPU NVIDIA y, en el caso UEFI, Pascal GP104; no se menciona soporte ARM ni de otras GPU.
- No hay informacion sobre sesgos, idiomas soportados ni comportamiento del prompt en lenguas distintas del ingles; los prompts de ejemplo estan en ingles.
- Riesgo de alucinacion y de artefactos visuales propio de los modelos de difusion de video, agravado por la destilacion a 4 pasos, que reduce pasos de refinado; no se publican evaluaciones al respecto.
- Los ejemplos de CLI usan resoluciones reducidas (`--height 60 --width 104`) con una nota de 832x480; conviene verificar la correspondencia entre esos argumentos y la resolucion de salida real antes de usar el pipeline en produccion.
- El ejemplo de LoRA se documenta con 300 pasos y 12 clips: es una prueba de concepto, no un recetario de calidad de produccion.
- Licencia Apache-2.0 y MIT permiten uso comercial, pero al tratarse de pesos derivados y de un proyecto personal sin mantenimiento declarado, no hay garantias de soporte ni de estabilidad de API.

## Enlaces

- Hugging Face: https://huggingface.co/AkaneTendo25/wan.asm
- Repositorio del motor wan.asm: https://github.com/AkaneTendo25/wan.asm
- Seccion de entrenamiento LoRA en GitHub: https://github.com/AkaneTendo25/wan.asm#lora-training-on-rtx-3090
