# locraftapp/loxi-edit-fp8

## Resumen

Loxi-Edit FP8 es un paquete de pesos pre-cuantizados en FP8 E4M3 para las dos etapas del modelo DiT de 1.3B de parametros Loxi-Edit, orientado a reemplazo de personajes en video (video-to-video). Lo publica el usuario locraftapp como distribucion lista para su motor propietario LocAvatar (`loxi_native`, C++20/CUDA 12.8), que no requiere Python, PyTorch ni codificador de texto en inferencia. El modelo deriva de Soul-AILab/Loxi-Edit y de Wan-AI/Wan2.1-T2V-1.3B.

El interes practico esta en el rendimiento: en una unica RTX 5090 a 480p nativo con LightVAE alcanza 20,83 FPS estables (20,33 FPS extremo a extremo) consumiendo 12,18 GiB de VRAM, y en modo 384→480 llega a 24,46 FPS estables. El repositorio incluye tambien el VAE causal 3D de Wan2.1 (96 canales, BF16) y el LightVAE podado de 24 canales, ambos en Safetensors. La licencia es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (Diffusion Transformer) en dos etapas: high-noise (pasos 1-2) y low-noise (pasos 3-4), 30 bloques |
| Parametros totales | 1.3B (cada etapa DiT; repo de 3.1 GB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de video, no de texto; ventana temporal no especificada) |
| Tipos de cuantizacion | FP8 E4M3 (`float8_e4m3fn`) con `weight_scale` en float32 por tensor para los 180 pesos Linear; embeddings, normas, biases, modulacion y cabeza en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (FP8 E4M3 para DiT; BF16 para VAE y LightVAE) |

## Arquitectura y entrenamiento

El modelo es un Diffusion Transformer (DiT) de 1.3B de parametros dividido en dos etapas de ruido: `loxi_high_fp8_e4m3.safetensors` (etapa high-noise, pasos 1-2) y `loxi_low_fp8_e4m3.safetensors` (etapa low-noise, pasos 3-4), cada uno de 1,29 GiB. En los 30 bloques del transformer, las proyecciones `self_attn.{q,k,v}` estan fusionadas en `self_attn.qkv`, y los 180 pesos Linear (`self_attn.{qkv,o}`, `cross_attn.{q,o}`, `ffn.{0,2}`) estan cuantizados a FP8 E4M3 por tensor con escala en float32. El prompt fijo de reemplazo de Loxi-Edit viene pre-codificado en tensores `cross_attn.{k,v}_cache` por bloque, de modo que no se necesita el codificador T5 en inferencia.

Acompanan al DiT dos autoencoders: el VAE causal 3D de Wan2.1 de 96 canales en BF16 (242 MiB), usado como decoder en los modos de maxima calidad, y el LightVAE podado de 24 canales en BF16 (15 MiB), usado como encoder en todos los modos y como decoder en el modo Light. No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens o el uso de RLHF/DPO. La cuantizacion puede reproducirse con `engines/nvidia/loxi-edit/export_fp8.py` del repositorio de LocAvatar.

## Capacidades

- Edicion de video video-to-video con reemplazo de personajes (character replacement) a partir de un video fuente y un personaje objetivo.
- Inferencia en tiempo real: 20,83 FPS estables a 480p nativo en RTX 5090 con LightVAE.
- Dos modos de resolucion: 480p nativo (480×832 o 832×480) y modo 384→480.
- Dos modos de calidad de decoder: VAE completo de 96 canales o LightVAE de 24 canales (modo Light).
- Ejecucion sin Python, sin PyTorch y sin codificador de texto mediante el motor `loxi_native` en C++20/CUDA 12.8.
- Soporte de personajes realistas, 3D clay, anime 2D y personajes con armadura (segun los ejemplos oficiales).
- No se documentan capacidades de generacion de texto, razonamiento, codigo, tool calling ni agentes.

## Casos de uso

- Reemplazo de personaje en clips de redes sociales: el modelo procesa video de entrada y sustituye al personaje manteniendo el movimiento original; a 20 FPS en una sola GPU permite flujos casi interactivos para clips cortos de deporte, baile o moda.
- Edicion de video para creadores de contenido: los 14 presets de Genjutsu (deportes, danza, moda, livestream, comedia, magia y canto) muestran que el modelo cubre categorias habituales de contenido viral sin reentrenamiento.
- Prototipado de personajes en produccion audiovisual: los ejemplos oficiales con personas realistas, clay 3D, anime 2D y armaduras permiten validar casting o estilismo antes de rodar.
- Integracion en aplicaciones de escritorio o web con motor nativo: al no requerir Python ni PyTorch, el motor `loxi_native` simplifica el empaquetado de una herramienta de edicion de video en tiempo real.
- Procesado por lotes en una unica GPU: 12,18 GiB de VRAM a 480p deja margen en tarjetas de 24-32 GB para encolar varios clips o mantener el modelo residente.
- Investigacion en edicion de video con modelos de difusion: la cuantizacion FP8 E4M3 documentada y los scripts de exportacion permiten reproducir y comparar el impacto de la cuantizacion frente a los pesos originales en BF16.
- Demostraciones interactivas de "live swap": la interfaz Live Swap de LocAvatar reproduce fuente y resultado sincronizados, util para ferias, demos comerciales o evaluacion de usuarios.

## Benchmarks y rendimiento

| Escenario (RTX 5090 32 GB) | Casos | FPS estables | FPS extremo a extremo | VRAM |
|---|---:|---:|---:|---:|
| Presets Genjutsu (480p nativo, LightVAE) | 14 | 20,83 | 20,33 | 12,18 GiB |
| Ejemplos oficiales Loxi-Edit | 8 | 20,20 | 19,10 | 11,79-11,80 GiB |
| Modo 384→480 | no disponible | 24,46 | 24,24 | no disponible |

Los FPS son medias aritmeticas sobre los casos, con person gate activado y registros de 125 frames a 24 FPS. El conteo extremo a extremo excluye la deteccion externa de personas y el empaquetado de video. No se publican resultados de benchmarks academicos (PSNR, SSIM, FVD, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 12,18 GiB en 480p nativo con LightVAE en RTX 5090; 11,79-11,80 GiB en los ejemplos oficiales.
- GPU recomendada: RTX 5090 de 32 GB (unica configuracion con metricas publicadas); requiere CUDA 12.8 para el motor `loxi_native`.
- Cabe en GPU consumer: si, en tarjetas con al menos ~12-13 GiB libres de VRAM (por ejemplo RTX 4080/4090/5080/5090); no hay datos publicados para otras GPU.
- Opciones de despliegue: motor propietario LocAvatar `loxi_native` (C++20/CUDA 12.8); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (son herramientas de LLM, no aplicables a este modelo de video).
- Latencia y throughput: 20,83 FPS estables y 20,33 FPS extremo a extremo en 480p nativo; 24,46 FPS estables y 24,24 FPS extremo a extremo en modo 384→480.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Loxi-Edit FP8 (este) | 1.3B DiT x 2 etapas | 480×832 o 832×480, video-to-video | 20,83 FPS en RTX 5090 | Apache-2.0 | Hugging Face (locraftapp) |
| Soul-AILab/Loxi-Edit (original) | 1.3B DiT x 2 etapas | 480×832 o 832×480 | no disponible en FP8 | no disponible | Hugging Face |
| Wan-AI/Wan2.1-T2V-1.3B | 1.3B | texto-a-video | no disponible | no disponible | Hugging Face |

La comparativa se limita a los modelos base declarados; no se dispone de datos de rendimiento de los originales en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta empaquetado especificamente para el motor LocAvatar `loxi_native`; no se documenta compatibilidad con otros runtimes de difusion.
- El prompt de reemplazo viene fijo y pre-codificado en los tensores `cross_attn.{k,v}_cache`; cambiar el prompt o el personaje objetivo requiere re-exportar desde los pesos originales con `export_fp8.py`.
- Las metricas publicadas corresponden exclusivamente a una RTX 5090; el rendimiento en otras GPU es desconocido.
- El conteo extremo a extremo excluye deteccion externa de personas y empaquetado de video, por lo que el throughput real de una aplicacion completa sera menor.
- No hay informacion sobre sesgos, tasas de alucinacion ni calidad subjetiva mas alla de los videos de demostracion.
- La cuantizacion FP8 puede introducir degradacion de calidad frente a los pesos BF16 originales; no se publican metricas comparativas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion de la comunidad.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base y el VAE de Wan2.1 deben verificarse por separado en sus propios repositorios.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/locraftapp/loxi-edit-fp8
- Modelo base Loxi-Edit: https://huggingface.co/Soul-AILab/Loxi-Edit
- Codigo Loxi-Edit: https://github.com/Soul-AILab/Loxi-Edit
- Pagina del proyecto Loxi-Edit: https://soul-ailab.github.io/loxi-edit/
- Modelo base Wan2.1-T2V-1.3B: https://huggingface.co/Wan-AI/Wan2.1-T2V-1.3B
- Autoencoders LightX2V (LightVAE): https://huggingface.co/lightx2v/Autoencoders
- Producto LocAvatar: https://locraft.app/en/locavatar/
- Codigo LocAvatar: https://github.com/locraftapp/locavatar
- Metricas detalladas: https://github.com/locraftapp/locavatar/blob/main/docs/LOXI_RESULTS.md
- Showcase Genjutsu: https://huggingface.co/locraftapp/loxi-edit-fp8/resolve/main/demos/loxi_genjutsu_showcase_en.mp4
- Showcase ejemplos oficiales: https://huggingface.co/locraftapp/loxi-edit-fp8/resolve/main/demos/loxi_official_showcase_en.mp4
- Presets Genjutsu (Higgsfield): https://higgsfield.ai/higgsfield-genjutsu-presets
