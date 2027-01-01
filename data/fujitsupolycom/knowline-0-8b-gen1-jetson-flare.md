# FujitsuPolycom/KnowLine-0.8B-Gen1-Jetson-Flare

## Resumen

KnowLine-0.8B-Gen1-Jetson-Flare es una exportación nativa de inferencia (runtime Flare/Hyperflare) de los núcleos de decisión multimodal (Vision + Text) conocidos como Decision-1 o "System One" del modelo PelaAI/KnowLine-0.8B-Gen1, publicada por FujitsuPolycom. El modelo subyacente es un Qwen3.5-0.8B híbrido de Gated DeltaNet y atención completa con torre de vision integrada, de 0,8B parámetros y 24 capas, orientado a producir decisiones estructuradas (booleanas, scores, clasificaciones) sobre un estado textual o multimodal en lugar de generación de texto libre larga.

El valor principal de esta release es su despliegue en hardware de borde: corre de forma nativa en Flare sobre una NVIDIA Jetson Orin Nano de 8 GB (arquitectura SM87 / ga10b), sin dependencias de Python ni PyTorch en tiempo de ejecución y sin swap. Se ofrecen dos ramas: `ga10b`, con pesos, KV y cabeza en BF16 sin pérdida (1,60 GiB en disco, 1,71 GiB de GPU fija), y `q8-head`, que mantiene el tronco, la visión y la KV en BF16 y cuantiza a Q8_0 la cabeza `embed_tokens`/`lm_head` emparejada (1,38 GiB en disco, 1,48 GiB de GPU fija).

La relevancia actual es doble: por un lado, demuestra latencias de milisegundos (7,35 ms por pregunta en `/v1/systemone` tibio con `q8-head`) en un SoC de 8 GB; por otro, expone una API orientada a filtros de decisión (`POST /v1/systemone`, `POST /v1/decisions`) con contexto de hasta 65.536 tokens, pensada para automatización y guardarraíles en el borde más que para asistentes conversacionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida Qwen3.5: Gated DeltaNet + atención completa, con torre de visión (ViT) y cabeza `lm_head` emparejada con `embed_tokens`; 24 capas |
| Parametros totales | 0,8B (según nombre del modelo base) |
| Parametros activos | no disponible (no es un MoE según la información disponible) |
| Longitud de contexto | 65.536 tokens; chunk de prefill de 1.024 tokens |
| Tipos de cuantizacion | BF16 sin pérdida (rama `ga10b`); BF16 en tronco/visión/KV con Q8_0 (`dp4a`, 2 pasadas con residuo Q15) en la cabeza emparejada (rama `q8-head`) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Formato propietario del runtime Flare (núcleo exportado con `ignition-jetson`); no se distribuye en safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base es `PelaAI/KnowLine-0.8B-Gen1` (revisión `6f35883a0fc1ffa0156f532feb13dc043aae7e3b`, Apache-2.0), un Qwen3.5-0.8B de arquitectura híbrida que combina capas de Gated DeltaNet (GDN) con capas de atención completa, más una torre de visión que procesa hasta 2.048 parches por imagen. La rama exportada añade la infraestructura de ejecución de Flare: 19 grafos CUDA, 181 kernels (`ga10b`) o 188 kernels (`q8-head`) repartidos en 97 módulos, con pila máxima de kernel de 0 B y sin compilación `nvcc` en caliente.

El entrenamiento del modelo base (número de tokens, composición del dataset, existencia de RLHF/DPO) no está documentado en la información disponible. La innovación técnica documentada corresponde a la exportación: en `q8-head` se mantienen intactos en BF16 el tronco de 24 capas, la torre de visión y la caché KV, y solo se cuantiza a Q8_0 la matriz emparejada `embed_tokens`/`lm_head` de 248K de vocabulario mediante una cuantización de dos pasadas con residuo Q15 y `dp4a` sin derrame. Según las mediciones del autor, esto reduce el uso fijo de GPU en 236 MiB, amplía la caché KV viva sin pérdida de 239.616 a 266.240 tokens con `--memory-limit 5G`, y acelera la latencia tibia de `/v1/systemone` un 1,38x (de ~10,1 ms/Q a ~7,35 ms/Q).

## Capacidades

- Evaluación multimodal de texto e imagen: soporta 3 PNG con 2 preguntas en la misma petición (100% de equivalencia entre ramas, 310,1–316,2 ms en `q8-head`).
- Respuestas tipadas orientadas a decisión: "noul" (booleana) y "score" con criterios discretos (por ejemplo, `none`, `low`, `medium`, `high`, `critical`).
- Endpoints específicos `POST /v1/systemone` y `POST /v1/decisions`, con `reasoning=0` para decisiones directas.
- Procesamiento de estado estructurado: el campo `state` admite JSON arbitrario (por ejemplo, logs de alertas, eventos de red).
- Modo multimodal en `/v1/systemone` activado mediante la cabecera `TypeSafe-Danger-Zone-Images: true`.
- Procesamiento de lotes hasta C=4 de concurrencia y 4 imágenes simultáneas (`C=4`, `image_concurrency=4`).
- Ejecución en el borde sin runtime de Python ni PyTorch, con 0 kB de swap y 0 B de pila máxima de kernel.
- No se documentan capacidades de tool calling genérico, agentes multi-paso ni modo de razonamiento extendido más allá del parámetro `reasoning=0`.

## Casos de uso

- Automatización de respuesta a incidentes en el borde: el ejemplo de la model card muestra una alerta de fuerza bruta SSH (412 intentos fallidos en 60 s); el modelo decide en milisegundos si conviene bloquear la IP (`block_ip`) y asigna una severidad discretizada (`severity`), apto para un firewall automatizado que no puede esperar a un LLM en la nube.
- Guardarraíles de decisión de baja latencia: con 7,35 ms por pregunta en `q8-head`, se pueden encadenar filtros de decisión (¿permitir esta acción?, ¿es esta salida peligrosa?) antes de cada paso de un sistema mayor, sin penalizar el presupuesto de latencia.
- Triaje visual en dispositivos de borde: con la cabecera `TypeSafe-Danger-Zone-Images: true` y hasta 2.048 parches por imagen, el modelo puede clasificar escenas de riesgo (zonas peligrosas, señalización, estado de equipos) en maquinaria industrial o cámaras fijas donde no hay GPU de centro de datos.
- Clasificación de telemetría y logs en gateways: gracias a sus 65.536 tokens de contexto, puede recibir ventanas largas de eventos y emitir scores por categoría criterio, útil para agregar episodios de alertas en un gateway de borde (`edge-gw-02` en el ejemplo del autor).
- Moderación o validación de contenido multimodal en tiempo real: la combinación de texto e imagen y la salida tipada permiten validar acciones de usuario en una aplicación móvil o kiosco sin enviar datos fuera del dispositivo.
- Test de regresión y calibración de decisiones: el autor documenta una suite homelab de 12 casos (p50 = 73,3 ms, media 73,5 ms con `q8-head`); el mismo modelo puede usarse como evaluador de canalizaciones de decisión en CI, comparando resultados antes y después de cambios en umbrales de negocio.
- Despliegue en parques de Orin: la huella fija de 1,48 GiB de GPU deja más de 6 GB de VRAM libre en un Orin Nano de 8 GB para otros servicios de visión, lo que permite compartir la placa entre inferencia de decisión y otros módulos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible para tareas estándar de LLM (MMLU, HumanEval o GSM8K). La model card publica métricas de rendimiento de la exportación:

| Carga | `ga10b` (BF16) | `q8-head` (Q8_0 tied head) | `q8-head` frente a BF16 |
| --- | ---: | ---: | ---: |
| Tamaño del núcleo / GPU fija | 1,60 GiB / 1,71 GiB | 1,38 GiB / 1,48 GiB | −236 MiB de GPU |
| KV viva en BF16 (`--memory-limit 5G`) | 239.616 tok (252 GDN) | 266.240 tok (280 GDN) | +26.624 tok |
| Tiempo de arranque tibio | 4,5 s (181 kernels) | 4,5 s (188 kernels) | 0 B de pila máxima |
| `/v1/systemone` 3 preguntas, p50 | 30,40 ms (~10,1 ms/Q) | 22,05 ms (~7,35 ms/Q) | 1,38x más rápido |
| `/v1/decisions` 3 preguntas en frío (`reasoning=0`) | 223,1 ms | 204,80 ms | 1,09x más rápido |
| `/v1/systemone` visual (3 PNG x 2 preguntas) | 3/3 (322,6–326,5 ms) | 3/3 (310,1–316,2 ms) | 100% de equivalencia |
| Suite homelab de 12 casos | p50 = 79,0 ms (media 78,1) | p50 = 73,3 ms (media 73,5) | 1,08x más rápido |

Medición realizada por el autor sobre NVIDIA Jetson Orin Nano Super de 8 GB (SM87, 8 SM, MAXN_SUPER, CUDA 13.2, `--memory-limit 5G`, C=4, 0 llamadas JIT a `nvcc`, 0 B de pila de kernel, 0 kB de swap).

## Requisitos de hardware

- VRAM estimada: 1,48 GiB de asignación fija en GPU para `q8-head` y 1,71 GiB para `ga10b`, sobre una Jetson Orin Nano de 8 GB.
- Hardware objetivo: NVIDIA Jetson Orin Nano de 8 GB (SM87 / ga10b); se recomienda Orin Nano Super a 25 W en perfil MAXN_SUPER; las AGX Orin de 32 GB y 64 GB funcionan sin cambios según el autor.
- Cabe en GPU de consumo: el núcleo está compilado y calibrado específicamente para `sm_87` (Jetson Orin), no se documenta soporte para RTX, A100 ni H100.
- Almacenamiento: SSD NVMe local con 1,38 GiB (`q8-head`) o 1,60 GiB (`ga10b`).
- Opciones de despliegue: runtime nativo Flare (`flare run`), con autodetección de GPU Tegra pendiente en la versión estándar, por lo que hay que indicar las ramas con `@q8-head` o `@ga10b`. No se ofrecen vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput documentados: 7,35 ms por pregunta en `/v1/systemone` tibio con `q8-head`; 204,80 ms para 3 preguntas frías en `/v1/decisions`; arranque tibio en 4,5 s; concurrencia C=4.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tipo de salida | Licencia | Hardware objetivo |
| --- | --- | --- | --- | --- | --- |
| KnowLine-0.8B-Gen1-Jetson-Flare (`q8-head`) | 0,8B | 65.536 tokens | Decisiones tipadas (noul, score) multimodales | Apache-2.0 | Jetson Orin (SM87) |
| PelaAI/KnowLine-0.8B-Gen1 | 0,8B | 65.536 tokens | Decisiones tipadas multimodales | Apache-2.0 | no disponible |
| Qwen3.5-0.8B (referencia del autor) | 0,8B | no disponible | Generación de texto | no disponible en esta ficha | no disponible |

No se dispone de datos de benchmarks comparativos entre estos modelos en la información suministrada, por lo que la comparativa de rendimiento no está disponible.

## Limitaciones y advertencias

- Idiomas soportados no documentados: la ficha del repositorio indica "Idiomas: no disponibles"; la cobertura multilingüe no se puede garantizar.
- Riesgo de alucinación: las respuestas son tipadas pero se generan por un modelo de 0,8B con Qwen3.5 híbrido; no hay documentación de tasas de falsos positivos o falsos negativos en la calibración de umbrales.
- Ámbito restringido: no se documentan capacidades de tool calling, agentes o razonamiento extenso; el uso previsto es la evaluación de estado con salidas cortas.
- Hardware específico: el núcleo está calibrado para ga10b / sm_87 (Jetson Orin Nano). No hay evidencia de traducción a otras arquitecturas ni de que los grafos CUDA funcionen en GPUs no Orin.
- Compatibilidad del runtime: requiere el CLI de Flare en versión `ee77488b` o posterior para `/v1/systemone` y `/v1/decisions`; hay que pasar explícitamente la rama (`@q8-head` o `@ga10b`) hasta que exista autodetección de GPU Tegra.
- Licencia: Apache-2.0 permite uso comercial, pero se debe verificar la vigencia y atribución del modelo base PelaAI/KnowLine-0.8B-Gen1 (rev `6f35883a0fc1ffa0156f532feb13dc043aae7e3b`) por si impone avisos adicionales.
- Formato propietario: no hay pesos en safetensors ni GGUF, lo que impide su uso con pilas estándar de evaluación o despliegue (vLLM, llama.cpp, TGI).
- Atribución y marcas: la publicación está firmada por `FujitsuPolycom` con `publisher.json`; conviene confirmar el alcance de esa firma antes de integrar el modelo en productos de terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/FujitsuPolycom/KnowLine-0.8B-Gen1-Jetson-Flare
- Modelo base: https://huggingface.co/PelaAI/KnowLine-0.8B-Gen1
- Repositorio Hyperflare: https://github.com/NVIDIA/hyperflare-inference
