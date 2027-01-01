# AlwaysFartin/kandinsky3d-rocm-9070xt

## Resumen

Kandinsky3D on AMD ROCm (RX 9070 XT) es un kit de instalación llave en mano publicado por el usuario AlwaysFartin que permite ejecutar Kandinsky3D, el modelo de generación image-to-3D de ai-forever, de forma nativa sobre GPU AMD RDNA4 dentro de ComfyUI. No es un modelo de pesos nuevo: es un conjunto de parches, scripts y configuraciones que corrige las suposiciones NVIDIA-only del proyecto original (extensiones CUDA precompiladas, kernels PTX de atención, intrinsics `__nv_*` de Triton y repositorios de Hugging Face con acceso restringido) para que funcionen sobre ROCm.

El pipeline completo verificado en una RX 9070 XT de 16 GB (`gfx1201`, ROCm 10.x, torch `2.12.0+rocm7.14.0`, ComfyUI 0.48.x) encadena imagen, RMBG, DINOv3, DiT grueso, DiT de detalle, VAE disperso y fill-marching-cubes, produciendo un GLB en aproximadamente 12 minutos con 50 pasos fijos y 30 de detalle, sin offload a CPU.

Su relevancia es práctica: elimina la barrera de entrada para generar mallas y Gaussianas 3D en GPUs AMD RDNA4 dentro de ComfyUI, un flujo hasta ahora dependiente de CUDA y de kernels propietarios de NVIDIA. La licencia del repositorio es Apache-2.0 y la documentación está en inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline image-to-3D: RMBG + DINOv3 + DiT (coarse y detail) + VAE disperso + fill-marching-cubes; kit de parches ROCm sobre Kandinsky3D |
| Parametros totales | No disponible (el kit no publica el recuento; el upstream Kandinsky3D tampoco lo detalla en la informacion disponible) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible (modelo de generacion 3D, no textual) |
| Tipos de cuantizacion | No disponible (el kit usa los pesos del upstream sin cuantizar) |
| Idiomas soportados | Inglés (documentacion y prompts del pipeline) |
| Licencia | Apache-2.0 |
| Formato de pesos | Snapshots de Hugging Face citados en el kit (~18 GB en 3 snapshots); salida en GLB |

## Arquitectura y entrenamiento

El kit no entrena ni modifica los pesos: aplica un parche a Kandinsky3D en el commit `9e93523d` (FlexGEMM `b1965ad0`) y reconstruye las extensiones C++/HIP necesarias sobre ROCm. El pipeline de inferencia encadena un modulo RMBG para segmentacion de primer plano, un encoder DINOv3, dos DiT (uno grueso y otro de detalle), un VAE disperso y una etapa de fill-marching-cubes que convierte la representacion en malla GLB.

Los cambios tecnicos destacados afectan a la portabilidad del stack: sustitucion de los kernels Triton que usaban `__nv_popc` y `__nv_ffs` por helpers SWAR portables; desactivacion de TF32 en la configuracion de `flex_gemm` porque las rutas TF32 de RDNA4 producen resultados silenciosamente incorrectos en las convoluciones dispersas; forzado del backend SDPA en `kandinsky3d.json` para evitar que la heuristica de capacidad seleccione kernels PTX de NVIDIA; y correccion de los clash de operadores vectoriales HIP, mascaras de warp de 64 bits y checks de capacidad en las extensiones. El kit tambien repara las cabeceras de torch recortadas en el wheel de ComfyUI Desktop y un guard de `complex.h` que arrastraba thrust. Se citan como upstream repos restringidos (`facebook/dinov3-*` y `briaai/RMBG-2.0`) que se sustituyen por espejos sin restriccion. No hay informacion sobre datos de entrenamiento ni sobre uso de RLHF/DPO.

## Capacidades

- Generacion de mallas 3D y Gaussianas a partir de una imagen (pipeline image-to-3D completo).
- Conversion a GLB mediante la etapa de fill-marching-cubes.
- Ejecucion integrada como nodo personalizado en ComfyUI (nodo `LoadKandinsky3D` y `Preview3DAdvanced`).
- Funcionamiento sin token de Hugging Face gracias a los espejos locales de los modelos auxiliares.
- Compatibilidad con GPUs AMD RDNA4 (verificado en RX 9070 XT, `gfx1201`; se menciona la posibilidad de `gfx1200` para la serie RX 9060, no probada).
- Verificacion de la ruta GPU completa mediante `scripts/runtime_check.py` (rope, knn, voxel FPS, convolucion dispersa y kernels FMC en aproximadamente 30 segundos).
- No dispone de tool calling, agentes, razonamiento multi-paso, vision por lenguaje ni modo de pensamiento; es exclusivamente un generador image-to-3D.

## Casos de uso

- Generacion de activos 3D para videojuego o prototipado: a partir de una imagen de referencia se obtiene un GLB en aproximadamente 12 minutos, util para iterar assets rapidamente sin salir de ComfyUI.
- Diseno de producto y previsualizacion de piezas: flujo image-to-3D en un entorno con GPU AMD para previsualizar variaciones de un objeto antes de pasar a CAD o impresion 3D.
- Automatizacion de prototipos en pipelines de diseno: el kit expone los scripts y el workflow JSON en ComfyUI, de modo que se puede encadenar generacion, previsualizacion y guardado dentro de un flujo automatizado.
- Democratizacion de entornos ComfyUI en equipos AMD: el kit resuelve las incompatibilidades de CUDA, PTX y Triton que impiden ejecutar el pipeline en estaciones de trabajo con ROCm.
- Investigacion en generacion 3D sobre arquitecturas RDNA4: permite medir tiempos de inferencia, consumo de VRAM y comportamiento de kernels en GPUs no NVIDIA sin reescribir el proyecto.
- Validacion rapida de instalacion en produccion: `runtime_check.py` ejecuta en unos 30 segundos todos los kernels GPU, sirviendo como smoke test tras la actualizacion de torch o ROCm.
- Docencia y laboratorios: reproduce el flujo completo en una GPU de consumo de 16 GB, con requisitos de disco de unos 18 GB y sin token de acceso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM: 16 GB recomendados (verificado en RX 9070 XT), sin offload a CPU.
- GPU compatibles: AMD RDNA4; RX 9070 XT validada (`gfx1201`), serie RX 9060 posible con `--arch gfx1200` pero no probada.
- Con GPU de consumo: si, en AMD RDNA4 de 16 GB; no hay datos para RTX 4090, A100 o H100 (el kit esta orientado a ROCm).
- Entorno: ROCm 7.x / 10.x con `hipcc` en `/opt/rocm`, torch compilado para ROCm, Triton para ROCm y ComfyUI con venv dedicado (ComfyUI Desktop AMD lo trae).
- Disco: aproximadamente 18 GB para modelos y 5 GB para espacios de compilacion.
- Dependencias: `git`, `curl`, `unzip` y opcionalmente `uv`; `transformers==4.57.6` entre las dependencias fijadas.
- Latencia: GLB completo en aproximadamente 12 minutos con 50 pasos fijos y 30 de detalle; el smoke test tarda aproximadamente 30 segundos.
- Despliegue: se usa dentro de ComfyUI mediante nodo personalizado; no se citan vLLM, llama.cpp, Ollama ni TGI.

## Comparativa con modelos similares

| Dimension | Kandinsky3D ROCm kit | Kandinsky3D upstream | Flujos CUDA image-to-3D (por ejemplo Trellis) |
|---|---|---|---|
| Objetivo | Ejecucion image-to-3D en RDNA4 dentro de ComfyUI | Generacion image-to-3D en CUDA | Generacion image-to-3D en CUDA |
| Parametros | No disponible | No disponible | No disponible |
| Contexto | No disponible | No disponible | No disponible |
| Rendimiento | Aproximadamente 12 minutos por GLB en RX 9070 XT | Dependiente de CUDA | No disponible |
| Licencia | Apache-2.0 | Apache-2.0 | Variable segun proyecto |
| Disponibilidad | Kit publico, 0 descargas | Repositorio publico | Repositorios publicos |

## Limitaciones y advertencias

- El kit fija los parches a un commit concreto de Kandinsky3D (`9e93523d`) y FlexGEMM (`b1965ad0`); un `git pull` revierte los parches y provoca errores de compilacion (`Error building extension 'curope'`, `__nv_popc` implicito, fallos de `static_assert` en mascaras de warp).
- Un update de torch en el venv requiere volver a ejecutar `--steps headers`; un update de Kandinsky3D puede hacer conflictar el parche.
- RDNA4 con TF32 activo da resultados silenciosamente incorrectos en convoluciones dispersas; el kit lo desactiva en `flex_gemm`, pero no debe activarse de forma manual.
- El proceso puede terminar con segmentation fault (exit 139) al descargar las librerias `librope`, `libsparse` y `libmesh` tras completar la ejecucion; `runtime_check.py` lo evita usando `os._exit(0)`.
- La GPU de 16 GB debe estar libre: un servidor LLM local o un navegador con aceleracion por hardware puede dejar sin VRAM al pipeline.
- La rama `gfx1200` para RX 9060 no esta probada.
- La salida puede ser de baja calidad segun la imagen de entrada; no se documentan sesgos ni evaluaciones de fidelidad.
- La licencia Apache-2.0 cubre el kit, pero el upstream y los modelos auxiliares (DINOv3, RMBG) tienen sus propias condiciones; conviene verificarlas antes de uso comercial.

## Enlaces

- Hugging Face: https://huggingface.co/AlwaysFartin/kandinsky3d-rocm-9070xt
- Upstream Kandinsky3D: https://github.com/ai-forever/Kandinsky3D
- Utilidad uv (mencionada en requisitos): https://docs.astral.sh/uv/
- Documentacion de solucion de problemas del kit: `docs/TROUBLESHOOTING.md` dentro del repositorio clonado
- Workflow de ComfyUI: `<work>/Kandinsky3D-9070xt-workflow.json` (por defecto en `~/kandinsky3d-work`)
