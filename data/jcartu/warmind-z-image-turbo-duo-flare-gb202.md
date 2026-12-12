# jcartu/WARMIND-Z-Image-Turbo-DUO-FLARE-gb202

## Resumen

WARMIND-Z-Image-Turbo-DUO-FLARE-gb202 es un núcleo de difusión text-to-image empaquetado para el runtime NVIDIA Flare v0.7.4, derivado del checkpoint Tongyi-MAI/Z-Image-Turbo (licencia Apache 2.0) y publicado por el autor jcartu bajo el namespace LocalInferenceLab. No se distribuye como un modelo de pesos en el sentido habitual, sino como un "core" compilado para la arquitectura Blackwell SM120 (gb202, configuración tp1) que se sirve mediante el runtime Flare, sin dependencia de Python en tiempo de servicio.

Su rasgo diferencial es el mecanismo WARMIND DUO de steering por subespacio ortogonal: un mismo core cargado en memoria puede servir tanto el comportamiento Stock (100% idéntico bit a bit al core base) como una variante "steered" controlada por el parámetro nativo `steering_scale` en el rango [0.0, 1.0]. El cambio se aplica por petición, sin recargar el modelo, sin VRAM adicional y sin contaminación de estado entre peticiones.

El modelo base Z-Image-Turbo es un transformer de difusión (DiT) de 30 capas con dimensión 3840 y RoPE 3D, acoplado a un text encoder Qwen3-4B y a un VAE Flux de 16 canales. El core ocupa 18,98 GiB en disco y 30,17 GiB de VRAM al cargarse, con latencia en caliente de aproximadamente 2,7 segundos para una imagen de 1024x1024 en 8 pasos sobre SM120.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion (DiT) `ZImageTransformer2DModel`: 30 capas + 2 refinadores (ruido/contexto), dim=3840, RoPE 3D, BF16; text encoder Qwen3-4B; VAE Flux `AutoencoderKL` de 16 canales |
| Parametros totales | 11.968.960 (pesos safetensors del repo); el core compilado ocupa 18,98 GiB en disco |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (modelo de difusion; el text encoder Qwen3-4B procesa el prompt, sin ventana de contexto declarada) |
| Tipos de cuantizacion | 8-bit (tag del repo); pesos en BF16 para DiT y text encoder, FP32 para decodificacion VAE |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (core Flare compilado para SM120) |
| Modelo base | Tongyi-MAI/Z-Image-Turbo |
| Runtime minimo | Flare 0.7.4 |
| Arquitectura objetivo | Blackwell SM120 (`sm_120`, `gb202-tp1`) |
| VRAM cargada | 30,17 GiB |
| Resoluciones soportadas | 1024x1024 (por defecto), 1280x768, 768x1280 |
| Scheduler | `FlowMatchEulerDiscreteScheduler` (shift=3.0, sin CFG, 8 pasos por defecto, rango 1..16) |
| Parametro nativo | `steering_scale` (FP32, por defecto 0.0, rango [0.0, 1.0]) |

## Arquitectura y entrenamiento

El core se construye sobre el checkpoint Z-Image-Turbo de Tongyi-MAI, un modelo de difusion con backbone DiT de 30 capas y dos refinadores adicionales, dimension 3840 y RoPE 3D, en BF16. El pipeline completo encadena un text encoder Qwen3-4B (35 capas, se toma `hidden_states[-2]`, BF16, con plantilla `PROMPT_JINJA` nativa), el denoiser DiT y un decodificador VAE Flux de 16 canales con `scaling=0.3611` y `shift=0.1159`, que decodifica en FP32 y devuelve `IMAGE_RGB_U8`. El muestreo usa `FlowMatchEulerDiscreteScheduler` con shift=3.0 y funciona sin CFG, con 8 pasos por defecto.

La innovacion tecnica principal es el steering WARMIND DUO: un subespacio ortonormal de rango 1, inmune al efecto BOS-sink, identificado como `flare-diffusion-steering-v1`, aplicado sobre 8 capas activas durante `DIFFUSION_ENCODE` (capas 16-19 y 24-27 del encoder Qwen3). El autor declara una calibracion en bucle cerrado con un 64,33% de reduccion del subespacio de rechazo y un coseno minimo de 0,9903 en el subespacio harmless. La implementacion usa un bypass de escala cero mediante `torch.where` compatible con CUDA graphs, lo que permite que la ruta Stock (escala 0.0) sea byte a byte identica al core base (SHA-256 `a7b0b6108c83fb5d...`) y que la secuencia 0.0 -> 1.0 -> 0.0 no presente filtracion de estado entre peticiones. El ruido se genera de forma determinista con Philox4x32-10 capturado en grafo y ligado a la semilla de la peticion.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el proceso de alineacion (RLHF/DPO) empleado en el modelo base.

## Capacidades

- Generacion de imagenes text-to-image en resoluciones 1024x1024, 1280x768 y 768x1280.
- Doble modo por peticion: Stock (`steering_scale=0.0`, identico bit a bit al core base) y WARMIND steered (`steering_scale=1.0`), con valores intermedios continuos para modular la fuerza de la proyeccion ortogonal.
- Steering sin recarga de modelo y sin VRAM adicional: el mismo core cargado sirve ambas rutas.
- Generacion determinista por semilla mediante ruido Philox4x32-10 capturado en grafo CUDA.
- Soporte de eventos de progreso con `"stream": true` en ambos modos.
- API compatible con el endpoint `/v1/images/generations` del runtime Flare, incluyendo `core_parameters` y respuesta en `b64_json`.
- Anuncio del parametro nativo `steering_scale` a traves de `GET /v1/models`.
- Sin dependencia de Python en tiempo de servicio.
- No se declaran capacidades de tool calling, agentes, vision de entrada, audio ni modo thinking; es exclusivamente un modelo de generacion de imagenes.

## Casos de uso

- Generacion de imagenes en produccion sobre infraestructura Blackwell: el core se sirve con Flare en GPUs SM120 y ofrece latencia en caliente de 2,7 s por imagen a 1024x1024 en 8 pasos, adecuada para APIs de generacion bajo demanda.
- Comparacion A/B controlada de estilos o comportamientos: al mantener el mismo core cargado y permitir `steering_scale` por peticion, se pueden generar pares Stock/steered con la misma semilla y prompt para evaluar el efecto del steering sin variabilidad de recarga.
- Investigacion sobre steering en modelos de difusion: el subespacio WARMIND DUO documentado (capas 16-19 y 24-27 del encoder, metricas de calibracion) sirve como base reproducible para estudiar intervenciones en el espacio de activaciones.
- Servicio multi-tenant con modos diferenciados: un mismo despliegue puede atender peticiones en modo Stock y en modo steered segun el cliente, sin duplicar VRAM ni instancias.
- Generacion de imagenes por lotes deterministas: la semilla ligada al grafo Philox permite reproducir exactamente una imagen dada una peticion, util para pipelines de evaluacion y regression testing visual.
- Prototipado de interfaces creativas con control continuo: valores intermedios de `steering_scale` permiten explorar un espectro de resultados entre ambos extremos desde una sola instancia.
- Integracion en pipelines de investigacion con Flare: los contratos `DIFFUSION_ENCODE`, `DIFFUSION_DENOISE`, `DIFFUSION_DECODE` y la lectura `IMAGE_RGB_U8` permiten encadenar el core con otras herramientas del runtime.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible (MMLU, HumanEval, GSM8K y similares no aplican a un modelo de difusion; no se aportan FID, CLIP score ni metricas de calidad de imagen).

Los unicos datos de rendimiento disponibles son los del autor:

| Metrica | Valor |
|---|---|
| Latencia en caliente 1024x1024, 8 pasos, SM120, escala 0.0 | 2,71 s |
| Latencia en caliente 1024x1024, 8 pasos, SM120, escala 1.0 | 2,72 s |
| Identidad Stock (escala 0.0 vs core Stock) | 100% SHA-256 byte-identical |
| Filtracion entre peticiones (0.0 -> 1.0 -> 0.0) | 100% SHA-256 byte-identical |
| Delta A/B (0.0 vs 1.0), prompt estandar | MAE 17,49; PSNR 16,91 dB; 99,26% de pixeles cambiados |
| Delta A/B (0.0 vs 1.0), prompt de frontera | MAE 7,25; PSNR 24,86 dB |
| Reduccion del subespacio de rechazo (calibracion) | 64,33% |
| Coseno minimo harmless (calibracion) | 0,9903 |

## Requisitos de hardware

- VRAM estimada: 30,17 GiB cargados en GPU, segun el autor.
- GPU objetivo: arquitectura Blackwell SM120 (`sm_120`, `gb202-tp1`). El core esta compilado especificamente para esta arquitectura.
- No se declara compatibilidad con GPUs consumer de generaciones anteriores; el tag `sm120` y la compilacion nativa implican que solo se ejecuta en hardware Blackwell SM120.
- Despliegue: runtime Flare >= 0.7.4 mediante `flare run`, con servidor HTTP en `/v1/images/generations` y `/v1/models`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia: aproximadamente 2,71-2,72 s por imagen 1024x1024 en 8 pasos en caliente sobre SM120.
- Throughput: no disponible.
- Tamano en disco del core: 18,98 GiB; tamano del repo: 20,4 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Resoluciones | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|---|
| WARMIND-Z-Image-Turbo-DUO-FLARE-gb202 | 11.968.960 (pesos safetensors); core de 18,98 GiB | no disponible | 1024x1024, 1280x768, 768x1280 | Apache 2.0 | Hugging Face, runtime Flare >= 0.7.4, solo SM120 | Steering DUO por peticion, determinismo por semilla |
| Tongyi-MAI/Z-Image-Turbo (modelo base) | no disponible en la informacion proporcionada | no disponible | no disponible | Apache 2.0 | Hugging Face | Checkpoint original del que deriva este core |
| jcartu/Z-Image-Turbo-FLARE-gb202 (core Stock) | no disponible en la informacion proporcionada | no disponible | no disponible | Apache 2.0 | Hugging Face | Core Stock sin steering; identico bit a bit al modo escala 0.0 |

No se dispone de datos de benchmarks ni de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Dependencia de hardware muy estricta: el core esta compilado para Blackwell SM120 (`gb202-tp1`) y requiere Flare >= 0.7.4; no funciona en arquitecturas anteriores ni en otros runtimes.
- El repositorio declara 0 descargas y 0 likes, y fue creado y actualizado el mismo dia (2026-12-12); se trata de una publicacion muy reciente y sin validacion externa conocida.
- El steering WARMIND DUO modifica el comportamiento del modelo mediante una intervencion en el espacio de activaciones; sus metricas de calibracion (reduccion del 64,33% del subespacio de rechazo) son declaradas por el autor y no han sido verificadas de forma independiente.
- No se documentan sesgos conocidos, tasas de alucinacion ni limitaciones de idioma; los idiomas soportados figuran como no disponibles.
- La licencia Apache 2.0 permite uso comercial, pero el uso del core esta condicionado por la licencia del modelo base Tongyi-MAI/Z-Image-Turbo, tambien Apache 2.0 segun la informacion disponible.
- El autor advierte de la existencia de una firma de editor (LocalInferenceLab, namespace `jcartu`) con huella SHA-256 de clave publicada parcialmente; conviene verificar la integridad de los artefactos antes de desplegar en produccion.
- No se proporcionan datos sobre el dataset de entrenamiento, el proceso de alineacion ni evaluaciones de calidad de imagen (FID, CLIP score), lo que limita la evaluacion objetiva del modelo.
- El uso de valores intermedios de `steering_scale` no cuenta con documentacion sobre su efecto cualitativo mas alla de los pares A/B mostrados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jcartu/WARMIND-Z-Image-Turbo-DUO-FLARE-gb202
- Modelo base: https://huggingface.co/Tongyi-MAI/Z-Image-Turbo
- Core Stock companion: https://huggingface.co/jcartu/Z-Image-Turbo-FLARE-gb202
- Runtime Flare: https://github.com/NVIDIA/hyperflare-inference
