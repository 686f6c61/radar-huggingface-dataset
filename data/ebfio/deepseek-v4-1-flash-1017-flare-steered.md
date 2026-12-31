# ebfio/DeepSeek-V4.1-Flash-1017-FLARE-Steered

## Resumen

DeepSeek-V4.1-Flash-1017-FLARE-Steered es un paquete de ejecución (runtime) preparado por el usuario ebfio para el modelo DeepSeek-V4.1-Flash-1017, un modelo multimodal de texto e imagen con arquitectura MoE de 522.000 millones de parámetros y una ventana de contexto de 1.048.576 tokens. El paquete no es un modelo entrenado desde cero, sino una distribución de pesos preparados, kernels CUDA compilados por arquitectura y grafos de ejecución capturados para el runtime Flare de NVIDIA (hyperflare-inference).

Su rasgo diferencial es el control de "activation steering" por petición: mediante el parámetro `steering_scale` en el rango `[0.0, 1.0]`, el mismo núcleo cargado sirve tanto el comportamiento original del modelo base (`0.0`) como el comportamiento "abliterated" del sidecar WARMIND v1.1 (`1.0`), o cualquier valor intermedio, con aislamiento de caché de prefijos por escala y sin contaminación cruzada entre peticiones del mismo lote.

Es relevante porque demuestra una técnica de personalización en producción que evita mutar los más de 476 GiB de pesos del checkpoint: el sidecar de steering ocupa 684 KB y se aplica en tiempo de inferencia. Además, las cifras publicadas son de hardware de gama muy alta (GB300 Blackwell Ultra y 4× RTX PRO 6000 Blackwell), lo que lo convierte en un caso de estudio de despliegue de modelos frontera con cuantización MXFP4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) con tablas Engram; multimodal texto+visión; runtime Flare con kernels CUDA específicos por arquitectura |
| Parametros totales | 522B (según la model card; más 188,8 GiB de tablas Engram) |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | MXFP4 (etiqueta del repo); no se detallan otras variantes |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | Núcleos Flare (pesos preparados + kernels CUDA + grafos de ejecución capturados); no compatible con safetensors estándar, transformers, vLLM, SGLang ni llama.cpp |

Datos adicionales del paquete:

| Parametro | Valor |
|---|---|
| Modelo base | deepseek-ai/DeepSeek-V4.1-Flash-1017 |
| Rama `gb300` | 1× NVIDIA GB300 Blackwell Ultra (SM103, 252 GiB HBM3e) + Grace CPU (aarch64), TP1, 563,42 GiB (50 archivos) |
| Rama `gb202` | 4× NVIDIA RTX PRO 6000 Blackwell (SM120, 4×96 GiB GDDR7, x86_64), TP4, 496,53 GiB (197 archivos) |
| Sidecar de steering | 684.060 bytes (`sidecar/warmind-v1.1-orth4c-steering.safetensors`) |
| Tamaño del repo | 1139,5 GB |
| Biblioteca | flare |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE multimodal con 522B de parámetros y tablas Engram de 188,8 GiB, diseñado para contexto de 1.048.576 tokens. El paquete FLARE no modifica el entrenamiento: toma los pesos de DeepSeek-V4.1-Flash-1017 y los prepara para el runtime Flare de NVIDIA, compilando kernels específicos para SM103 (GB300) y SM120 (RTX PRO 6000) y capturando grafos de ejecución para reducir la latencia de decodificación.

La innovación técnica principal es el steering por petición. En lugar de mutar permanentemente los pesos del checkpoint, se aplica un sidecar de 684 KB derivado de WARMIND-1017 v1.1 (`orth4c`), que actúa sobre las activaciones con una escala continua de `0.0` a `1.0`. El runtime incluye hashing de caché de prefijos dependiente de la escala, de modo que peticiones con escalas distintas coexisten en el mismo lote sin interferencias. La funcionalidad requiere un binario `flare` construido con la PR #404 de NVIDIA/hyperflare-inference, que añade `steering_scale` a `SamplingParameters` y a la API compatible con OpenAI.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron RLHF o DPO al modelo base en la documentación proporcionada.

## Capacidades

- Generación de texto con contexto ultra largo de 1.048.576 tokens.
- Razonamiento de múltiples pasos y modo de pensamiento (`enable_thinking` o `thinking_mode: "thinking"` en la plantilla nativa de DeepSeek).
- Procesamiento de imagen y texto (pipeline `image-text-to-text`).
- Control fino de comportamiento por petición mediante `steering_scale` de `0.0` a `1.0`; por ejemplo, `0.0` mantiene la alineación original y `1.0` activa el comportamiento "abliterated" de WARMIND v1.1.
- Compatibilidad con API OpenAI (`/v1/chat/completions` y `/v1/completions`), incluyendo `chat_template_kwargs` para proxies estrictos.
- Ejecución en lote con peticiones de escalas mixtas y caché de prefijos aislada por escala.
- No se documentan en la información disponible capacidades de tool calling, agentes ni audio.

## Casos de uso

- Investigación sobre "abliteration" y alineación: permite comparar, con el mismo modelo cargado, las respuestas originales (`steering_scale = 0.0`) frente a las versiones sin rechazo (`1.0`) y valores intermedios, útil para estudios de seguridad y evaluaciones de robustez.
- Análisis de documentos técnicos extensos: la ventana de más de un millón de tokens permite procesar manuales, patentes o bases de código completas en una única petición sin troceado.
- Atención multimodal sobre capturas y diagramas: al aceptar imagen y texto, el modelo puede responder preguntas sobre documentación visual adjunta en el mismo contexto largo.
- Despliegue de un router LiteLLM con dos backends heterogéneos: las ramas `gb300` y `gb202` pueden coexistir en un pool de LiteLLM, de modo que un clúster con una GB300 y otro con cuatro RTX PRO 6000 sirvan al mismo endpoint.
- Evaluación de latencia de decodificación por lotes: la rama `gb202` reporta 449,9 tok/s en decodificación `n=1` y 1.371,8 tok/s en `n=8`, lo que permite dimensionar carga de producción en batch.
- Investigación de estrategias de cuantización en hardware Blackwell: el paquete MXFP4 sobre SM103/SM120 con recetas de compilación completas en `recipe/` sirve como referencia reproducible para construir binarios `flare` propios.
- Generación de código con razonamiento extendido: el modo de pensamiento de la plantilla DeepSeek permite tareas de programación en contextos de repositorio, aunque no se documenta tool calling en la información disponible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Sí se publican métricas de rendimiento del runtime:

| Metrica | gb300 (1× GB300, TP1) | gb202 (4× RTX PRO 6000, TP4) |
|---|---|---|
| Decodificación C1 (`n=5`) | 424,6 tok/s (rango 357,6–438,2) | 449,9 tok/s |
| Decodificación C8 (`n=5`) | no disponible | 1.371,8 tok/s |
| Prefill 8,8k, nonce en frío | 40.512,8 tok/s (39.918,8–40.967,0) | 39.294,3 tok/s |
| Capacidad KV (RAM Engram) | 14.068.352 tokens | 17.010.176 tokens |
| Huella KV | 11,78 GiB, 109.909 páginas | 59,3 GiB, 132.892 páginas/GPU |
| Tamaño del paquete | 563,42 GiB | 496,53 GiB |

## Requisitos de hardware

- VRAM: los paquetes requieren 563,42 GiB en la rama `gb300` (1× GB300 con 252 GiB HBM3e más memoria del sistema Grace) y 496,53 GiB en la rama `gb202` (4×96 GiB GDDR7). No hay cuantizaciones más pequeñas publicadas en la información disponible.
- GPU compatibles: NVIDIA GB300 Blackwell Ultra (SM103, siempre con CPU Grace aarch64) y 4× NVIDIA RTX PRO 6000 Blackwell (SM120, x86_64). No se mencionan A100, H100, RTX 4090 ni otras GPUs.
- GPU de consumo: no cabe en ninguna GPU de consumo; el propio tamaño de los paquetes (más de 496 GiB) lo excluye.
- Despliegue: exclusivamente mediante el runtime `flare` y los binarios precompilados `bin/linux-aarch64/flare` (28 MB) y `bin/linux-x86_64/flare` (33 MB), con soporte de la PR #404. No es cargable en vLLM, SGLang, transformers ni llama.cpp.
- Latencia y throughput: según las cifras de la tabla de benchmarks; la rama `gb202` destaca en decodificación en lote (`n=8`), mientras que `gb300` ofrece más capacidad KV en menos hardware.
- Almacenamiento: descarga de 1.139,5 GB en el repo completo; cada rama por separado ocupa 496–563 GiB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Runtime | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1017-FLARE-Steered (gb202) | 522B MoE + 188,8 GiB Engram | 1.048.576 | Flare, 4× RTX PRO 6000 SM120 | MIT | Hugging Face, rama `gb202` |
| DeepSeek-V4.1-Flash-1017-FLARE-Steered (gb300) | 522B MoE + 188,8 GiB Engram | 1.048.576 | Flare, 1× GB300 SM103 | MIT | Hugging Face, rama `gb300` |
| DeepSeek-V4.1-Flash-1017 (base) | 522B MoE | 1.048.576 | Múltiples (según el modelo base) | no disponible | Hugging Face, deepseek-ai |
| WARMIND-1017 v1.1 (`orth4c`) | no disponible (sidecar de steering) | no disponible | No disponible | no disponible | Hugging Face, jcartu |

No se dispone de datos de rendimiento comparativo de calidad frente a otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Formato propietario: los archivos Flare no son cargables por transformers, vLLM, SGLang ni llama.cpp; cualquier intento de carga estándar falla. Es imprescindible descargar la rama correspondiente a la arquitectura de GPU y el binario `flare` adecuado.
- Dependencia de un fork: `steering_scale` requiere un binario construido con la PR #404 de NVIDIA/hyperflare-inference, que no está fusionada en `main` según la model card. El binario debe tomarse del propio repo o compilarse desde `recipe/`.
- Hardware restringido: solo funciona en SM103 (GB300) y SM120 (RTX PRO 6000 Blackwell); no hay alternativa para A100, H100 u otras GPUs.
- Riesgo de alucinación: al ser un paquete de ejecución sin benchmarks publicados de calidad, no existen evaluaciones independientes de fidelidad factual en la información disponible.
- Modo "abliterated": `steering_scale > 0.0` interpola hacia el sidecar WARMIND, que elimina el comportamiento de rechazo; en entornos de producción esto puede exponer contenido susceptible de abuso, por lo que el valor por defecto (`0.0`) es la opción segura.
- Sesgos e idiomas: no se documentan sesgos conocidos ni la lista de idiomas soportados.
- Licencia MIT: permite uso comercial, pero el modelo base DeepSeek y el sidecar WARMIND no tienen licencia documentada en la información disponible; conviene verificar sus términos antes de producción.
- API: pasar `steering_scale` con valores conflictivos en top-level y en `chat_template_kwargs` devuelve HTTP 400. La plantilla nativa de DeepSeek usa `enable_thinking`, no `thinking`.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ebfio/DeepSeek-V4.1-Flash-1017-FLARE-Steered
- Rama `gb300`: https://huggingface.co/ebfio/DeepSeek-V4.1-Flash-1017-FLARE-Steered/tree/gb300
- Rama `gb202`: https://huggingface.co/ebfio/DeepSeek-V4.1-Flash-1017-FLARE-Steered/tree/gb202
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Sidecar de steering (WARMIND-1017): https://huggingface.co/jcartu/WARMIND-1017
- Runtime Flare de NVIDIA: https://github.com/NVIDIA/hyperflare-inference
- PR #404 del runtime: https://github.com/NVIDIA/hyperflare-inference/pull/404
