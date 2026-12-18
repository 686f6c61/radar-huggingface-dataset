# mittwald/clef-2-FP8

## Resumen

`mittwald/clef-2-FP8` es una cuantización en FP8 del modelo multimodal de decisión `Cloudflare/clef-2`, publicada por mittwald para reducir el peso en GPU del checkpoint original. No es un modelo generativo: recibe un estado (texto, JSON e imágenes) junto con un esquema de preguntas tipadas (`noul`, `choice`, `score`) y devuelve una probabilidad para cada opción permitida en una única pasada forward. Esto lo convierte en un componente para sistemas de enrutamiento, clasificación y decisión estructurada.

La cuantización solo afecta a los expertos enrutados del backbone Qwen4-35B-A3B (40 capas x 256 expertos), que pasan a FP8 E4M3 con escalas de bloque 128x128; el resto de tensores, incluida la cabeza de esquema conjunta, se mantiene byte a byte idéntica al release de Cloudflare. El resultado es una reducción del 44 % en pesos en memoria de GPU (de 66 GiB a 36,7 GiB) con una precisión prácticamente idéntica (86,2 % frente a 86,0 % en la suite de 1.480 registros y 9 tareas) y una divergencia KL media de 0,0038.

Es relevante porque permite servir el modelo en una sola GPU de 96 GB con margen, algo que el checkpoint BF16 no permitía cómodamente. El modelo base está bajo licencia Apache 2.0 y la cuantización conserva esa licencia sin cambios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone Qwen4-35B-A3B (mixture of experts, encoder de visión, tablas n-gram PLE) más cabeza de esquema conjunta de Cloudflare |
| Parametros totales | no disponible (el autor no publica el recuento exacto; el backbone se denomina Qwen4-35B-A3B) |
| Parametros activos | no disponible |
| Longitud de contexto | 16.384 tokens (`max_length` por defecto de Cloudflare) |
| Tipos de cuantizacion | FP8 E4M3 con escalas de bloque 128x128 (round to nearest); activaciones cuantizadas dinámicamente en inferencia; formato `compressed-tensors` `float-quantized` |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (archivo de licencia de Cloudflare sin cambios) |
| Formato de pesos | safetensors (`compressed-tensors`), servido con vLLM |
| Peso del repo | 81,7 GB |
| Pesos en memoria GPU | 36,7 GiB (las tablas PLE n-gram de 41 GB permanecen en RAM de host con `--engram-config '{"cpu_offload":true}'`) |
| Modelo base | Cloudflare/clef-2 (revisión `0fe0dd34811ce7402715d7f37ea48ae3147394df`) |
| Pipeline | image-text-to-text |
| Libreria | vLLM |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de `Cloudflare/clef-2`, construida sobre el backbone Qwen4-35B-A3B: un transformer de mezcla de expertos con encoder de visión, atención lineal, hiperconexiones, expertos compartidos, enrutadores, embeddings, `lm_head`, una cabeza MTP y tablas n-gram PLE. Sobre ese backbone, Cloudflare añade una cabeza de esquema conjunta que produce, en un solo paso forward, una probabilidad por cada opción permitida de un esquema de preguntas tipadas. El modelo no genera texto libre.

La cuantización de mittwald aplica FP8 E4M3 únicamente a los expertos enrutados (40 capas x 256 expertos x gate/up/down), que representan aproximadamente 64 de los 67 GB que residen en GPU. El resto de tensores se conserva sin cambios y un script (`recipe/quantize.py`) verifica tras la escritura que cada uno de ellos es byte a byte idéntico al original. El método es round to nearest sin estadísticas de calibración, por lo que los pesos no contienen datos de calibración. Se generó con llm-compressor `main` @ `3c8eed95b`, compressed-tensors `0.20.2a20261208` y transformers `5.27.1`. No se dispone de información sobre el entrenamiento original (tokens, composición del dataset, RLHF/DPO) en la documentación proporcionada.

## Capacidades

- Decisión estructurada: devuelve probabilidades para cada opción de un esquema de preguntas tipadas (`noul`, `choice`, `score`) en una única pasada forward, sin generación de texto.
- Entrada multimodal: acepta texto, JSON e imágenes como estado de entrada (pipeline image-text-to-text).
- Esquema de preguntas tipadas: soporta preguntas booleanas (`noul`), de elección (`choice`) y de puntuación (`score`) definidas por el llamador.
- Procesamiento de contexto largo: ventana de 16.384 tokens.
- Integración con vLLM mediante la ruta `/v1/systemone` y el plugin `clef2_vllm_plugin` que registra `Clef2ForJointSchema`.
- No soporta generación de texto, tool calling ni razonamiento multi-paso autónomo (no es un modelo generativo).
- Idiomas soportados: no disponible.

## Casos de uso

- Enrutamiento de tickets de soporte: el modelo evalúa el texto de un ticket y un esquema de preguntas (`urgency` como `score`, `outage` como `noul`) y devuelve probabilidades por opción, lo que permite asignar colas o prioridades sin generar texto.
- Clasificación de incidencias con imágenes: al aceptar imágenes junto al estado textual, puede clasificar capturas de error o paneles de monitorización en un esquema de elección, útil en triaje de operaciones.
- Extracción de decisiones en pipelines de negocio: con preguntas `choice` y `score` definidas por el llamador, se integra como paso de decisión en flujos donde se necesita una distribución de probabilidad sobre opciones, no una respuesta en lenguaje natural.
- Moderación o evaluación de contenido estructurada: un esquema con preguntas booleanas y de puntuación permite obtener probabilidades calibradas por criterio en una sola pasada.
- Servicio de baja latencia en una sola GPU: con 94 ms de latencia mediana por petición (una petición a la vez) y 36,7 GiB en GPU, es adecuado para servicios internos que necesitan decisiones rápidas en una RTX PRO 6000 Blackwell.
- Evaluación de formularios o encuestas: el modelo puede puntuar respuestas de texto libre frente a criterios definidos en el esquema (`score` con criterios como "Can wait", "This week", "Today").
- Clasificación de solicitudes con contexto largo: la ventana de 16.384 tokens permite incluir historiales o documentos extensos junto a la pregunta estructurada.

## Benchmarks y rendimiento

Datos publicados por el autor de la cuantización en una RTX PRO 6000 Blackwell Server Edition (14 de diciembre de 2026), sobre una suite de 1.480 registros de los splits de test de nueve tareas:

| Metrica | BF16 (Cloudflare/clef-2) | clef-2-FP8 |
|---|---:|---:|
| Pesos en memoria GPU (vLLM) | 66 GiB | 36,7 GiB (-44 %) |
| Precisión "gold", 1.480 registros, 9 tareas | 86,0 % | 86,2 % |
| Misma respuesta top que el release BF16 | - | 98,60 % |
| Divergencia KL media frente al BF16 | - | 0,0038 |
| Latencia mediana por petición (una a la vez) | 77 ms (vLLM) | 94 ms |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 36,7 GiB de pesos en GPU; el motor vLLM usó 50,0 GiB en la tarjeta con `--max-num-batched-tokens 16384` y `--max-num-seqs 64`, más 43,8 GiB de RAM de host.
- Las tablas PLE n-gram de 41 GB permanecen en RAM de host con `--engram-config '{"cpu_offload":true}'`.
- Caché KV: 4 GiB (170.104 tokens) es suficiente con `--max-num-batched-tokens 16384`, ya que cada petición es una única pasada de prefill; el prefix caching no aporta y puede desactivarse.
- GPU recomendada: NVIDIA RTX PRO 6000 Blackwell Server Edition (96 GB), probada por el autor. El objetivo declarado es que quepa en una sola GPU de 96 GB con margen.
- No cabe en GPU de consumo (24 GB) ni en tarjetas de 48 GB sin recortes adicionales no documentados.
- Despliegue: vLLM nightly `vllm/vllm-openai:cu135-nightly-44d15cc43dd72c1ef9eca8e37ff08704897eb7b8` (vLLM `0.35.0rc1.dev928+g44d15cc43`, transformers 5.27.1). Las versiones publicadas de vLLM hasta 0.35.0 no pueden cargar Clef-2 porque su transformers no conoce el tipo `qwen4_moe`.
- Requiere el plugin `recipe/serve/clef2_vllm_plugin.py` y su directorio `clef2_vllm_plugin-0.1.dist-info` en `PYTHONPATH`, junto con `--trust-remote-code` y `--hf-overrides '{"architectures":["Clef2ForJointSchema"]}'`.
- Latencia: 94 ms medianos por petición (una a la vez) en la RTX PRO 6000 Blackwell. Throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precisión (suite del autor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mittwald/clef-2-FP8 | no disponible (backbone Qwen4-35B-A3B) | 16.384 | 86,2 % gold; 98,60 % coincidencia top con BF16 | Apache 2.0 | Hugging Face (26 descargas) |
| Cloudflare/clef-2 (BF16) | no disponible (backbone Qwen4-35B-A3B) | 16.384 | 86,0 % gold | Apache 2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B | no disponible | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de información sobre otros modelos comparables de decisión estructurada en la documentación proporcionada.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto libre, solo probabilidades sobre opciones de un esquema. No sirve para tareas de generación, chat o tool calling.
- No es un release de Cloudflare ni está respaldado por Cloudflare; mittwald no está afiliado a Cloudflare.
- Requiere vLLM nightly y un plugin personalizado (`clef2_vllm_plugin`); las versiones estables de vLLM hasta 0.35.0 no cargan el modelo.
- El plugin rechaza audio y vídeo con HTTP 400 y admite como máximo 4 imágenes por petición; además elimina el límite de 26 opciones del esquema.
- La cuantización introduce una divergencia KL media de 0,0038 frente al BF16 y un 1,40 % de peticiones con respuesta top distinta; en aplicaciones sensibles a la calibración de probabilidades conviene validar frente al release BF16.
- El modelo necesita 41 GB adicionales de RAM de host para las tablas PLE n-gram si se usa `cpu_offload`; sin ese ajuste no cabe en una GPU de 96 GB.
- La longitud de contexto está limitada a 16.384 tokens.
- Idiomas soportados: no disponible; no se puede asumir cobertura multilingüe.
- Sesgos conocidos y riesgo de alucinación: no documentados en la información disponible; al tratarse de un modelo de decisión, el riesgo relevante es la calibración incorrecta de probabilidades más que la alucinación de texto.
- Licencia Apache 2.0 con el archivo de licencia de Cloudflare sin cambios; se deben respetar los términos del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/mittwald/clef-2-FP8
- Modelo base: https://huggingface.co/Cloudflare/clef-2
- Backbone: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Web de mittwald: https://www.mittwald.de
