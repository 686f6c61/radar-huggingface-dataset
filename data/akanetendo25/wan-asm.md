# AkaneTendo25/wan.asm

## Resumen

`wan.asm` es un repositorio de pesos pre-exportados del modelo de generación de vídeo a partir de texto Wan2.1-T2V-1.3B de Alibaba, empaquetados en el formato propietario `WANASM01` (`.wbin`) por el autor AkaneTendo25 para su uso con el motor de inferencia homónimo escrito en ensamblador. El proyecto permite ejecutar difusión vídeo sin dependencias de Python, tanto en CPU (AVX2/VNNI con cuantización INT8) como en GPU (FP16 y W8A8), incluyendo entornos sin sistema operativo como UEFI sobre Pascal GP104.

El modelo base Wan2.1-T2V-1.3B es un transformer de difusión para vídeo con 1.300 millones de parámetros; este repo añade pesos destilados (Perflow DMD de 4 pasos con `shift=5`), cuantizaciones INT8/FP16, el text encoder UMT5-XXL en Q4, el VAE causal 3D de Wan2.1 y decodificadores de previsualización TAEHV. También incluye un LoRA de ejemplo (rango 16, 900 tensores) entrenado sobre 49 frames a 832x480 y un dataset empaquetado para reproducir el entrenamiento.

Su relevancia es de nicho pero técnica: demuestra que un pipeline completo de text-to-video puede ejecutarse en ensamblador con una huella mínima, lo que resulta útil para entornos embebidos, arranque UEFI sin sistema operativo y experimentación de bajo nivel sobre cuantización y destilación de difusión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusión text-to-video (Wan2.1-T2V-1.3B) con VAE causal 3D y text encoder UMT5-XXL |
| Parametros totales | 1.300 millones (modelo de vídeo, según nomenclatura Wan2.1-T2V-1.3B); parámetros del VAE y UMT5-XXL no disponibles en detalle |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (es un modelo de difusión, no un LLM con ventana de contexto) |
| Tipos de cuantizacion | FP16, INT8 (CPU AVX2/VNNI y GPU W8A8), Q4 para UMT5-XXL; variable de tiempo (DMD 4 pasos y CFG 20 pasos) |
| Idiomas soportados | No disponible (las etiquetas de idioma no se especifican en el repo) |
| Licencia | Apache-2.0 (pesos), MIT (código `wan.asm`); pesos derivados de Wan2.1 (Apache-2.0), TAEHV (MIT) y Perflow DMD |
| Formato de pesos | `.wbin` propietario `WANASM01`; LoRA en `.safetensors` compatible ComfyUI; dataset `.wds` en formato `WANDAT01` |

## Arquitectura y entrenamiento

El modelo subyacente es Wan2.1-T2V-1.3B, un transformer de difusión operando sobre latentes de un VAE causal 3D que alinea frames temporalmente. La generación se realiza en espacio latente con un codificador de texto UMT5-XXL (aquí cuantizado a Q4) y el decoder 3D causal `wan_2.1_vae` (FP16 o INT8). El repositorio incluye además un decoder de previsualización por paso (`taew2_1` / `taew2_1_int8`, TAEHV de madebyollin) y un embedding precalculado de prompt negativo en FP32 para inferencia con CFG.

Los pesos `wan_perflow_*` aplican destilación DMD de 4 pasos (Perflow `NonAR-DMD-4Step-Teacher14B`, con `shift=5`), lo que permite generar vídeo en 4 pasos de denoising sin CFG; los `wan_base_fp16` conservan el modelo base para inferencia de 20 pasos con CFG y para entrenamiento de LoRA. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset original ni si se aplicaron técnicas de alineamiento como RLHF o DPO sobre el modelo de vídeo. La innovación destacable no es arquitectónica sino de implementación: inferencia y entrenamiento de LoRA sin dependencias (ensamblador compilado, ejecución en CPU/GPU y en UEFI), más un formato de pesos `.wbin` auto-contenido con vocabulario SentencePiece embebido para UMT5.

## Capacidades

- Generación de vídeo a partir de texto (text-to-video) a resoluciones de destino típicas como 832x480, con número de frames configurable (ejemplos con 5, 13 y 49 frames).
- Inferencia en 4 pasos mediante destilación DMD (Perflow) o en 20 pasos con CFG para mayor calidad.
- Ejecución en CPU (INT8, AVX2/VNNI, multihilo) y GPU (FP16 o W8A8), incluyendo entornos sin sistema operativo (UEFI, Pascal GP104).
- Entrenamiento de LoRA de vídeo sobre el modelo base FP16 (ejemplo: rango 16, 900 tensores, batch 1, 300 pasos).
- Exportación de LoRA en `.safetensors` compatible con ComfyUI, con script de verificación de esquema.
- Empaquetado de datasets de vídeo con el encoder VAE (GPU) y el text encoder UMT5 (CPU) a formato `.wds` (`WANDAT01`).
- Previsualización por paso mediante el decoder TAEHV.
- No dispone de tool calling, agentes, razonamiento multi-paso, visión, audio ni capacidades multilingües declaradas (es un modelo generador de vídeo).

## Casos de uso

- Generación de clips de vídeo en entornos embebidos o sin sistema operativo: arrancando directamente `wan.asm.bin` o el binario W8A8 desde UEFI (Pascal GP104) se puede generar vídeo sin Python, contenedores ni librerías CUDA, gracias al formato `.wbin` auto-contenido.
- Prototipado de text-to-video en CPU comercial: la variante INT8 AVX2/VNNI con 16 hilos permite producir clips cortos (por ejemplo 832x480 y 17 frames) en máquinas sin GPU dedicada.
- Investigación en cuantización y destilación de difusión: el repositorio ofrece pesos FP16 e INT8 de la misma arquitectura y los destilados de 4 pasos, lo que permite comparar perplejidad visual y fidelidad entre configuraciones con el mismo motor.
- Personalización de estilos con LoRA: el ejemplo `cbltglass_video_lora.safetensors` (trigger `cbltglass style`, rango 16, 900 tensores) sirve como plantilla para entrenar estilos propios en una RTX 3090 en unas 300 iteraciones a ~17 s/iteración.
- Integración en ComfyUI: el LoRA exportado es esquema-compatible con ComfyUI, por lo que puede cargarse en flujos existentes basados en Wan2.1-T2V-1.3B para producción creativa.
- Reproducibilidad de experimentos de entrenamiento: el dataset `cbltglass_49f.wds` (832x480, 49 frames RGB, 13 latentes) y las 12 clips fuente permiten reproducir exactamente una sesión de fine-tuning documentada, útil como benchmark controlado de entrenamiento.
- Pipeline de empaquetado de datos: `--pack-wds` convierte clips `.y4m`/`.ppm` con captions `.txt` a un formato binario, útil para crear datasets de vídeo-texto compactos y sin dependencias de Python en inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Inferencia GPU en FP16 (modelo de 1.300 millones de parámetros): se estima en el orden de 3-5 GB de VRAM solo para pesos, más activaciones y latentes; no hay cifra oficial publicada en el repo.
- Inferencia CPU en INT8 (AVX2/VNNI): apropiada para máquinas sin GPU; el repo documenta uso con `--threads 16` en 832x480 y 17 frames.
- Entrenamiento de LoRA: documentado en RTX 3090 con **14.068 MiB de VRAM pico** y **17,198 s/step** en configuración de 49 frames, batch 1, rango 16, 300 pasos. Esa cifra implica que tarjetas consumer con ≥16 GB pueden entrenar este LoRA de ejemplo.
- GPU compatibles: RTX 3090 (entrenamiento documentado), Pascal GP104 (inferencia W8A8 en modo UEFI). No se mencionan A100, H100 ni otras.
- Despliegue: motor propio `wan_gpu.asm.bin` (Linux/WSL2), `wan_gpu.exe` (Windows x64) o `wan.asm.bin` (CPU), compilados desde el repositorio GitHub.
- Latencia y throughput: no disponibles salvo el dato de entrenamiento anterior (17,198 s por paso de LoRA); no hay tiempos de inferencia publicados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/ventana | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| `AkaneTendo25/wan.asm` (Wan2.1-T2V-1.3B export) | ~1.300 M (vídeo) | No aplica (difusión) | Apache-2.0 | `.wbin` propietario | Hugging Face + GitHub |
| Wan2.1-T2V-1.3B original (Alibaba) | ~1.300 M | No aplica | Apache-2.0 | safetensors | Hugging Face, repos oficiales |
| Wan2.1 con LoRA ComfyUI | ~1.300 M + LoRA | No aplica | Apache-2.0 | safetensors | ComfyUI ecosystem |
| Otros text-to-video open source (p. ej. CogVideoX, Open-Sora) | No disponible en la información | No aplica | No disponible | safetensors | No disponible |

El repositorio es compatible a nivel de pesos y LoRA con el Wan2.1-T2V-1.3B oficial y sus ecosistemas (ComfyUI), pero su principal diferencia frente al original es la cadena de herramientas (motor en ensamblador, cuantización INT8, ejecución UEFI) y no el modelo en sí. La comparación con modelos de otros autores no se puede completar sin datos en la información proporcionada.

## Limitaciones y advertencias

- No es un LLM: no tiene ventana de contexto, ni capacidades de razonamiento, tool calling, agentes, visión o audio. No debe evaluarse como sustituto de un modelo de lenguaje.
- El formato de pesos `WANASM01` (`.wbin`) es propietario y solo usable con el motor `wan.asm`. No es compatible directamente con difusers, vLLM, llama.cpp, Ollama ni TGI.
- Requiere compilación manual del motor desde el repositorio GitHub; no hay paquetes instalables documentados en la información disponible.
- Los pesos son derivados de Wan2.1, TAEHV y Perflow DMD: las condiciones y avisos de esos proyectos upstream siguen aplicando (Apache-2.0, MIT y la licencia de Perflow DMD).
- La cuantización INT8 y Q4 degradan la calidad respecto a FP16; los destilados de 4 pasos con `shift=5` producen menores fidelidad que 20 pasos con CFG.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta: es un proyecto muy reciente (creado el 24-12-2026) y sin validación community amplia.
- El LoRA de ejemplo está entrenado sobre 12 clips concretos; no es un añadido universal de calidad, solo una plantilla.
- No hay datos de número de tokens, composición del dataset original de Wan2.1 ni de sesgos conocidos en la información disponible.
- Riesgos habituales de text-to-video (artefactos temporales, paletas o poses sesgadas, alucinación visual respecto al prompt) no están cuantificados aquí, dado que no hay benchmarks.
- Los modelos de difusión de vídeo en entornos consumer con poca VRAM pueden requerir reducciones de frames/resolución; no hay números de throughput publicados.

## Enlaces

- Hugging Face del repo: https://huggingface.co/AkaneTendo25/wan.asm
- Repositorio GitHub (motor y scripts): https://github.com/AkaneTendo25/wan.asm
- Sección de entrenamiento LoRA en RTX 3090: https://github.com/AkaneTendo25/wan.asm#lora-training-on-rtx-3090
