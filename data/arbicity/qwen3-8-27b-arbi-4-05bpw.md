# arbicity/Qwen3.8-27B-ARBI-4.05bpw

## Resumen

Qwen3.8-27B-ARBI-4.05bpw es una versión cuantizada con trellis de 2 dimensiones del modelo Qwen3.8-27B, publicada por el usuario arbicity. El artefacto emplea el formato ARBI (código de libro `w20lloyd-tb`, rotación Walsh-Hadamard de bloques 128 y asignación de tasa por capa guiada por curvatura hessiana) para conseguir una precisión efectiva de 4,0531 bits por peso, reduciendo el peso en GPU a unos 13,4 GiB.

El modelo resuelve un problema concreto de ingeniería: ejecutar un transformer de 27B de parámetros con contexto largo en una GPU consumer de 24 GB (RTX 4090 o A5000) sin renunciar a fidelidad. Según la model card, la divergencia KL a vocabulario completo frente al profesor BF16 es de 0,02756, un 16,4 % inferior a EXL3 4,00 bpw, medida sobre 1.101 secuencias de evaluación retenidas (558.201 posiciones de token).

Es relevante ahora porque incluye las tablas de calibración del caché KV (`kv_calibration.json`) y una calibración opcional de dispersión de activaciones dentro del propio repositorio, lo que permite desplegarlo sin recalibrar por memoria de contexto y concurrencia. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con capas GDN (proyecciones recurrentes `in_proj_a` / `in_proj_b` protegidas en denso); base Qwen3.8-27B cuantizada en trellis 2D L=16 |
| Parametros totales | 27B (modelo base nominal) |
| Parametros activos | no disponible (no se indica que el base sea MoE) |
| Longitud de contexto | no disponible cifra exacta; etiquetado como `long-context` y con tablas `tkv` calibradas en el repositorio |
| Tipos de cuantizacion | ARBI 2D L=16 trellis, 4,0531 bpw efectivos (grupos: 20 a 3,5 bpw, 157 a 4,0 bpw, 80 a 4,5 bpw); LM head a 4,5 bpw; embeddings 8-bit con escala por grupo |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | pesos propios de `arbi-serve` (el repositorio no indica safetensors ni GGUF); incluye `rates.json`, `kv_calibration.json` y `act_sparsity_calibration.json` opcional |

## Arquitectura y entrenamiento

El modelo es una cuantización posterior al entrenamiento (PTQ) de Qwen3.8-27B, no un entrenamiento nuevo. La cuantización es un trellis 2D de longitud 16 con búsqueda Viterbi exacta de ventana tail-biting de 20 bits sobre un código de libro Lloyd (`w20lloyd-tb`), con búsqueda CUDA exacta y una única MMA en prefill con salida INT8. Antes de cuantizar se aplica una rotación Walsh-Hadamard con tamaño de bloque 128, lo que reduce la curtosis de los pesos y reparte la energía entre coordenadas.

La asignación de bits es fraccionaria y por grupos de sensibilidad: se calculan 257 grupos y se reparten según la curvatura hessiana de segundo orden. El reparto resultante es 20 grupos a 3,5 bpw (R7), 157 a 4,0 bpw (R8) y 80 a 4,5 bpw (R9), con el cabeceo LM a 4,5 bpw y los embeddings en 8 bits con escala por grupo. Las proyecciones recurrentes GDN `in_proj_a` e `in_proj_b` se mantienen en precisión densa por su sensibilidad al error acumulado. Los datos de entrenamiento del modelo base (tokens, composición del dataset, RLHF/DPO) no se detallan en la información disponible.

## Capacidades

- Generación de texto autoregresiva dentro de la etiqueta `text-generation`, incluyendo contextos largos.
- Compatible con endpoints OpenAI (`/v1/chat/completions`, `/v1/responses`) y Anthropic (`/v1/messages`) a través de `arbi-serve`.
- Decodificación calibráda de KV cache con tablas `tkv` precalculadas para ajustar memoria y latencia a la VRAM disponible.
- Modo opcional de dispersión de activaciones mediante `act_sparsity_calibration.json`.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión o audio en la información disponible.

## Casos de uso

- Servicio de chat y asistencia con contexto largo en una single RTX 4090: el peso del modelo ocupa 13,4 GiB, lo que deja más de 10 GiB para caché KV calibrada; permite atender prompts extensos o documentación completa en una única GPU consumer.
- RAG sobre corpus documentales largos: las tablas `tkv` y la calibración de contextos permiten insertar decenas de miles de tokens de fragmentos recuperados sin recalibrar el servidor.
- Despliegue en entornos de desarrollo local: `uvx arbi-serve` o el contenedor Docker arrancan el servidor en `:8000` sin dependencias externas, útil para prototipar agentes o pipelines con la API de OpenAI compatible.
- Evaluación comparativa de cuantizaciones: al publicar la métrica de KL frente al profesor BF16, sirve como referencia reproducible para decisiones de cuantización en proyectos propios.
- Sustitución de modelos de 4 bits en producción: el repo expone `rates.json` y el mismo formato que otros checkpoints ARBI/EXL, de modo que un servidor `arbi-serve` puede intercambiar pesos conservando la API.
- Evaluación de errores de cuantización: la calibración de densidad de activaciones y las tasas por grupo permiten estudiar cómo la asignación hessiana afecta a capas concretas, útil para investigación en PTQ de transformers con capas recurrentes.

## Benchmarks y rendimiento

La única medida reportada es la divergencia KL a vocabulario completo frente al profesor BF16, evaluada sobre 1.101 secuencias retenidas (558.201 posiciones):

| Cuantizacion | Precision efectiva | KL (vocabulario completo) | Relativo vs EXL3 4.00 |
|---|---:|---:|---:|
| ARBI 4.05 bpw (`w20lloyd-tb`, este repo) | 4,05 bpw | 0,02756 | −16,4 % |
| EXL3 4.00 bpw (`SCP_4.00`, `arbi-serve`) | 4,00 bpw | 0,03289 | −0,2 % |
| EXL3 4.00 bpw (`SCP_4.00`, exllamav3 1.7.4 nativo) | 4,00 bpw | 0,03297 | base |

La comparación pareada con intervalo de confianza al 95 % frente a EXL3 4.00 nativo es de −16,27 % [−20,57 %, −11,90 %]. Excluyendo las filas de chat, la mejora se reduce a −4,90 % [−10,69 %, +1,28 %], por lo que la ventaja depende en parte de las filas conversacionales.

No hay resultados de benchmarks típicos de habilidad (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Peso total en GPU estimado en ~13,4 GiB: 11.738 MiB para capas del transformer, 683 MiB para el LM head a 4,5 bpw y 1.288 MiB para embeddings en 8 bits.
- RTX 4090 o A5000 (24 GB): dejando más de 10 GiB libres para caché KV calibrada y concurrencia variable; es el objetivo declarado de la cuantización.
- GPUs de datacenter (H100, A100 40/80 GB): funcionan con holgura, permitiendo contextos y lotes mayores; no hay cifras publicadas de latencia o throughput.
- Despliegue: `arbi-serve` (CLI con `uvx` o contenedor Docker con mount de caché `arbi-cache`). No se menciona soporte en vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- El servidor ajusta automáticamente el tamaño de contexto y la concurrencia según la VRAM disponible a partir de `kv_calibration.json`.

## Comparativa con modelos similares

| Modelo | Parametros | Precision | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen3.8-27B-ARBI-4.05bpw | 27B | 4,05 bpw ARBI trellis | long-context (sin cifra) | KL 0,02756 vs BF16 | Apache 2.0 | este repositorio |
| EXL3 4.00 bpw (`SCP_4.00`, arbi-serve) | 27B | 4,00 bpw EXL3 | no disponible | KL 0,03289 | no disponible | vía `arbi-serve` |
| EXL3 4.00 bpw (exllamav3 1.7.4 nativo) | 27B | 4,00 bpw EXL3 | no disponible | KL 0,03297 | no disponible | exllamav3 |
| Qwen3.8-27B BF16 | 27B | BF16 | no disponible | Referencia (profesor) | Apache 2.0 presumible | Hugging Face |

## Limitaciones y advertencias

- La cuantización a 4,05 bpw introduce pérdida de fidelidad (KL 0,02756 frente al profesor BF16); para tareas con umbrales estrictos conviene validar sobre un conjunto propio.
- La ventaja sobre EXL3 4.00 bpw se reduce a −4,90 % fuera de filas de chat, por lo que la mejora no es homogénea entre dominios.
- No se documentan los idiomas soportados; el uso en castellano se hereda del modelo base sin garantía de evaluaciones.
- La longitud de contexto exacta no está cifrada; la dependencia de las tablas `tkv` implica recalibrar si se cambian configuraciones de contexto o batching fuera de las tablas incluidas.
- El repositorio tiene 0 descargas y 0 likes, publicado el 2026-12-27 y actualizado minutos después: es un artefacto reciente, sin validación comunitaria independiente.
- Los pesos requieren el motor `arbi-serve` (repositorio `github.com/arbicity/arbi-serve` y registro `registry.arbicity.com`), lo que introduce dependencia de un software y de un registro de contenedores de terceros.
- Licencia Apache 2.0 en este repositorio; los términos de licencia y pesos del modelo base Qwen3.8-27B no se detallan en la información disponible y conviene verificarlos antes de uso comercial.

## Enlaces

- Hugging Face: https://huggingface.co/arbicity/Qwen3.8-27B-ARBI-4.05bpw
- Repositorio `arbi-serve`: https://github.com/arbicity/arbi-serve
- Registro de contenedores: `registry.arbicity.com/arbi-serve`
- No se proporcionan papers, blogs, demos ni enlaces adicionales en la información disponible.
