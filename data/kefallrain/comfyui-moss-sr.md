# kefallrain/comfyui-moss-sr

## Resumen

comfyui-moss-sr es un repositorio de pesos y material de demostración para un conjunto de nodos de superresolución (SR) integrados en ComfyUI. Lo publica el usuario kefallrain y está pensado para trabajar con MOSS-Image-Base Turbo v1 y con modelos de latentes FLUX.2 de 32 canales compatibles. El problema que aborda es el escalado rápido de imágenes de 1K a 2K y de 1K a 4K en GPUs de consumo con 16 GB de VRAM, evitando los costes de un pipeline de difusión completo en cada etapa de escalado.

El núcleo técnico del repositorio es un upsampler de latentes de 32 canales denominado MOSS-Flux2-LatentSR-32ch-v1, un modelo de 11,15 millones de parámetros y 44,6 MB que realiza un escalado 2× sobre el espacio latente de FLUX.2. Se acompaña de flujos de trabajo de referencia en formato API de ComfyUI (2K turbo, 4K fast, 4K híbrido y 4K pixel-seeded) y de figuras de muestra a resolución nativa 4096×4096.

No se trata de un modelo de lenguaje ni de un modelo fundacional generativo: es un componente auxiliar de posprocesado de imagen. Su relevancia radica en que permite cadenas de superresolución de segundos de duración sobre hardware consumer, con métricas de calidad publicadas (PSNR, sesgo de color y pendiente de contraste) en lugar de afirmaciones genéricas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Upsampler de latentes convolucional sobre espacio latente FLUX.2 de 32 canales (2×) |
| Parametros totales | 11,15 M (modelo LatentSR); el pipeline completo depende del modelo base MOSS-Image-Base Turbo v1 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de texto) |
| Tipos de cuantizacion | No disponible; pesos distribuidos en safetensors de 44,6 MB (equivalente a FP16/BF16 por tamano) |
| Idiomas soportados | No disponible (modelo de imagen) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`MOSS-Flux2-LatentSR-32ch-v1.safetensors`) |

## Arquitectura y entrenamiento

El componente principal es un upsampler que opera directamente sobre latentes de 32 canales, el formato empleado por los modelos FLUX.2 y por MOSS-Image-Base Turbo v1. En lugar de decodificar a píxeles, aplicar un escalador de píxeles y volver a codificar, el nodo realiza el escalado 2× en el espacio latente, lo que reduce el coste computacional y el uso de memoria. El repositorio incluye además flujos que combinan este upsampler latente con el escalador de píxeles de terceros Phips/2xHFA2k_LUDVAE_SPAN (4,5 MB, licencia CC-BY-4.0) para las variantes híbridas y pixel-seeded.

No se detallan en la información disponible el dataset de entrenamiento, el número de pasos, la composición de datos ni si se emplearon técnicas de ajuste fino supervisado o preferencias. Tampoco se especifica la arquitectura interna exacta (número de capas, canales intermedios o mecanismos de atención). La innovación destacable es el uso de codificación/decodificación VAE de FLUX.2 con precisión GN exacta a 4K, que según la model card alcanza 41,86–41,88 dB de PSNR en ida y vuelta con un pico de asignación de 5,99 GiB, lo que supone +16,43 dB frente a la codificación por teselas de 512.

## Capacidades

- Superresolución de latentes 2× sobre modelos FLUX.2 de 32 canales y MOSS-Image-Base Turbo v1.
- Flujos 1K → 2K (turbo) y 1K → 4K (fast, híbrido y pixel-seeded) listos para ComfyUI en formato API JSON.
- Preservación de LoRAs de estilo de terceros aplicadas sobre MOSS-Image-Base, según la figura de demostración a 4K.
- Codificación y decodificación VAE de FLUX.2 a 4K con precisión GN exacta.
- Integración con el escalador de píxeles Phips/2xHFA2k_LUDVAE_SPAN para las variantes que combinan latente y píxel.
- No incluye generación de texto, razonamiento, código, tool calling ni capacidades de agente.

## Casos de uso

- Restauración y ampliación de renders generados con MOSS-Image-Base Turbo v1: el flujo 4K pixel-seeded permite pasar de una salida 1K a 4096×4096 en 8,29 s de mediana en una RTX 5080 de 16 GB, adecuado para iterar rápido en producción de arte conceptual.
- Ampliación por lotes en pipelines de ComfyUI: los flujos en formato API JSON se pueden encadenar en scripts de automatización para procesar colecciones de imágenes sin intervención manual.
- Preservación de estilos personalizados: al operar sobre latentes y mantener la coherencia con LoRAs de estilo de terceros, sirve para escalar imágenes manteniendo la identidad visual entrenada.
- Previsualización rápida en 2K: la variante turbo reduce el coste frente al flujo 4K, útil para revisiones intermedias antes del render final.
- Integración en herramientas de edición y retoque: el nodo de escalado latente se puede insertar en cadenas existentes de ComfyUI para aumentar la resolución de imágenes ya generadas o importadas.
- Investigación en superresolución latente: el repositorio publica pesos, checksums SHA-256 y métricas reproducibles (PSNR, sesgo de color, pendiente de contraste), lo que facilita la comparación con otros upscalers.
- Despliegue en estaciones de trabajo con GPU consumer: al requerir 16 GB de VRAM y un pico de 5,99 GiB en la codificación VAE a 4K, encaja en equipos con RTX 4080/5080 o superiores sin necesidad de GPUs de centro de datos.

## Benchmarks y rendimiento

Datos publicados en la model card, medidos en RTX 5080 de 16 GB con ComfyUI v0.46.0:

| Flujo / metrica | Resultado |
|---|---|
| Flagship 4K pixel-seeded: etapa SR en caliente | 3,43–3,52 s |
| Flagship 4K pixel-seeded: 1K→4K extremo a extremo (mediana, 30 escenas) | 8,29 s |
| PSNR de las escenas 4K con downsample a 1K | 30,98 dB |
| Sesgo de color medio RGB | 0,027 |
| Pendiente de contraste | 1,0011 |
| Fastest 4K (latent SR + 2xHFA2k_LUDVAE_SPAN): etapa SR en caliente | 2,45 s |
| VAE encode/decode 4K FLUX.2 (GN exacta): PSNR ida y vuelta | 41,86–41,88 dB |
| Pico de asignación en VAE 4K | 5,99 GiB |
| Mejora frente a codificación por teselas de 512 | +16,43 dB |

No se han publicado comparaciones con otros modelos de superresolución en la información disponible.

## Requisitos de hardware

- VRAM estimada: 16 GB de VRAM para los flujos completos según la model card; el pico medido en la codificación/decodificación VAE a 4K es de 5,99 GiB.
- GPU recomendadas: RTX 5080 de 16 GB (plataforma de referencia de los benchmarks); por capacidad, también RTX 4080/4090 y GPUs de centro de datos como A100 o H100, aunque no se han publicado mediciones en estas.
- Cabe en GPU consumer: sí, en tarjetas de 16 GB o más; no se documenta comportamiento en GPUs de 8 o 12 GB.
- Opciones de despliegue: ComfyUI (nodos y flujos API JSON del repositorio); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: 2,45 s de etapa SR en caliente en el flujo más rápido y 8,29 s de mediana extremo a extremo en el flujo pixel-seeded a 4K, sobre RTX 5080.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Escalado | Licencia | Contexto de uso |
|---|---|---|---|---|---|
| comfyui-moss-sr (este) | Upsampler latente 2× para FLUX.2/MOSS | 11,15 M | 1K→2K y 1K→4K | Apache 2.0 | ComfyUI, GPU consumer 16 GB |
| Phips/2xHFA2k_LUDVAE_SPAN | Escalador de píxeles 2× | No disponible | 2× píxel | CC-BY-4.0 | Complementario; usado junto al anterior |
| MOSS-Image-Base Turbo v1 | Modelo generativo de imagen base | No disponible | No aplica | No disponible | Modelo base sobre el que opera el SR |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada, por lo que no se puede establecer una comparación cuantitativa de calidad.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona, no soporta tool calling ni agentes; cualquier uso en esos ámbitos es inadecuado.
- Solo es compatible con modelos de latentes FLUX.2 de 32 canales y MOSS-Image-Base Turbo v1; no se garantiza su funcionamiento con otras arquitecturas latentes.
- Los benchmarks están medidos exclusivamente en una RTX 5080 de 16 GB con ComfyUI v0.46.0; el rendimiento en otras GPUs no está documentado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación de la comunidad ni informes independientes de calidad.
- La licencia Apache 2.0 permite uso comercial, pero el escalador auxiliar Phips/2xHFA2k_LUDVAE_SPAN es CC-BY-4.0 y exige atribución.
- No se documentan sesgos, tasas de alucinación visual ni limitaciones idiomáticas; al ser un modelo de imagen, los riesgos se refieren a artefactos de ampliación y pérdida de detalle fino.
- La información sobre el dataset de entrenamiento y el proceso de ajuste es inexistente, lo que dificulta evaluar su robustez fuera de los escenarios de demostración.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/kefallrain/comfyui-moss-sr
- Repositorio GitHub del proyecto: https://github.com/lepetitprince716-prog/comfyui-moss-sr
- Checkpoints base MOSS-Image-Base Turbo v1: https://huggingface.co/kefallrain/moss-turbo-z3
- Escalador de píxeles auxiliar: https://huggingface.co/Phips/2xHFA2k_LUDVAE_SPAN
