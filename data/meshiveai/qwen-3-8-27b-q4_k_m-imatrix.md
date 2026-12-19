# MESHIVEAI/Qwen-3.8-27B-Q4_K_M-Imatrix

## Resumen

Qwen-3.8-27B-Q4_K_M-Imatrix es una cuantizacion GGUF en Q4_K_M del modelo Qwen/Qwen3.8-27B, publicada por el usuario MESHIVEAI y construida con una matriz de importancia (imatrix) calibrada sobre texto en ingles. El modelo base tiene 27.320.697.856 parametros (27,32 B) y una arquitectura hibrida `qwen35` de 65 bloques: 48 capas Gated DeltaNet de estado constante y 17 capas de atencion completa, con un vocabulario de 248.320 tokens y un contexto entrenado de 262.144 tokens.

El problema que resuelve esta publicacion es la perdida de precision al comprimir un modelo de 27 B a 4 bits: la imatrix permite al cuantizador asignar mas precision a los pesos que mas afectan a las predicciones. Segun las mediciones del autor, la version con imatrix reduce la divergencia KL media frente a F16 un 31 % respecto a la misma receta Q4_K_M sin imatrix (0,017486 frente a 0,025196) y mejora la coincidencia del token top-1 de 92,97 % a 94,18 %, con un tamaño de tensor identico byte a byte.

Es relevante porque demuestra que una imatrix de solo 326.000 tokens puede mejorar de forma medible la calidad de una cuantizacion de 27 B, y porque el modelo resultante ocupa 15,65 GiB y mantiene el 69 % del throughput de generacion a 128.000 tokens de contexto gracias a la arquitectura hibrida. La licencia del modelo base es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida `qwen35`: 65 bloques (48 Gated DeltaNet + 17 atencion completa) |
| Parametros totales | 27.320.697.856 (27,32 B) |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens entrenados; el autor documenta problemas conocidos al respecto |
| Tipos de cuantizacion | Q4_K_M con imatrix (Q4_K x439, Q6_K x67, F32 x360) |
| Idiomas soportados | en, ko |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (15,65 GiB / 16.810.714.624 bytes) |
| Vocabulario | 248.320 tokens |
| Capas de atencion con KV cache | 17 (4 cabezas KV x 512 de dimension, F16) |
| Tamano del repositorio | 16,8 GB |
| Libreria | gguf (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura hibrida de 65 bloques en la que 48 capas son Gated DeltaNet, un mecanismo de estado constante que no acumula KV cache creciente, y 17 capas son de atencion completa con 4 cabezas KV de dimension 512 en F16. Esta mezcla explica que la generacion conserve el 69 % de su velocidad a 128.000 tokens de contexto (54,85 t/s frente a 79,85 t/s en contexto cero), algo poco habitual en un modelo de 27 B. El vocabulario es de 248.320 tokens.

La cuantizacion se realizo a partir de un GGUF F16 con la misma receta Q4_K_M, diferenciandose unicamente en la matriz de importancia usada por el cuantizador. La imatrix se calibro sobre 326.000 tokens de texto en ingles; el autor indica que una imatrix de llama.cpp construida con 10 millones de tokens ronda una mejora de ~10 % en KLD, mientras que esta alcanza el 31 %. No se dispone de informacion sobre el entrenamiento del modelo base (numero de tokens, composicion del dataset, RLHF/DPO) en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional (`pipeline_tag: text-generation`, tag `conversational`).
- Razonamiento y generacion de codigo: no disponible como afirmacion verificada en la informacion proporcionada; el modelo base Qwen suele cubrirlas, pero la model card de esta cuantizacion no lo detalla.
- Soporte multilingue limitado a ingles y coreano segun los metadatos declarados.
- Contexto largo: hasta 262.144 tokens entrenados, con degradacion de rendimiento medida a 16k, 64k y 128k.
- Compatibilidad con endpoints OpenAI (`endpoints_compatible`), es decir, servible via `llama-server` como API compatible con OpenAI.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo thinking / etiquetas think: no disponible en la informacion proporcionada.
- Vision y audio: no disponible (el pipeline es unicamente text-generation).

## Casos de uso

- Atencion al cliente automatizada: con 262.144 tokens de contexto entrenado y un KV cache que solo crece en 17 de 65 capas, el modelo puede mantener conversaciones multi-turno muy largas con historial extenso sin que el throughput caiga drasticamente (69 % retenido a 128k en una RTX PRO 6000).
- Despliegue en GPU de 24 GB: al ocupar 15,65 GiB los pesos, cabe en tarjetas de 24 GB con contextos de hasta ~64k (~23 GB totales), lo que permite servir un modelo de 27 B en hardware de gama alta de consumo o workstation.
- Procesamiento de documentos largos en ingles: el contexto de 262k y la baja degradacion en perplejidad (ΔPPL +0,0092 frente a F16) lo hacen adecuado para resumen y extraccion sobre documentos extensos en ingles.
- Aplicaciones en coreano: aunque la imatrix se calibro en ingles, la evaluacion out-of-domain en Wikipedia coreana muestra una degradacion de +1,02 % frente a +1,18 % sin imatrix, por lo que sigue siendo una opcion razonable para texto en coreano con expectativas ajustadas.
- Servidor local compatible con OpenAI: `llama-server` expone una API compatible con OpenAI, lo que permite integrarlo en pipelines existentes que ya consumen endpoints tipo OpenAI sin cambios de codigo.
- Ejecucion en CPU: con 32 GB de RAM de sistema se puede ejecutar en modo CPU-only, util para prototipado, entornos sin GPU o validacion offline.
- Investigacion sobre cuantizacion: el repositorio incluye el protocolo de medicion (KL, top-token agreement, RMS Δp, perplejidad) y los datos de Wikitext-2 y Wikipedia coreana, lo que lo convierte en una referencia reproducible para comparar estrategias de imatrix.

## Benchmarks y rendimiento

Evaluacion en el conjunto de test completo de Wikitext-2 (296.960 tokens, 580 fragmentos), frente a la misma receta Q4_K_M sin imatrix y a la referencia F16 (PPL 6,9527 ± 0,0450):

| Metrica | Esta cuantizacion (imatrix) | Q4_K_M sin imatrix | Mejora |
|---|---|---|---|
| Divergencia KL media (menor es mejor) | 0,017486 ± 0,000201 | 0,025196 ± 0,000291 | -31 % |
| Coincidencia del token top-1 (mayor es mejor) | 94,18 % ± 0,06 | 92,97 % ± 0,07 | +1,21 pp |
| RMS Δp (menor es mejor) | 3,583 % ± 0,034 | 4,305 % ± 0,040 | -17 % |
| Δp media (menor es mejor) | -0,124 % ± 0,009 | -0,195 % ± 0,011 | -36 % |
| Perplejidad | 6,9619 | 6,9755 | no disponible |
| ΔPPL frente a F16 (menor es mejor) | +0,0092 ± 0,0041 | +0,0228 ± 0,0050 | -60 % |

Evaluacion out-of-domain en Wikipedia coreana (`wikimedia/wikipedia`, `20231101.ko`, 1.123.328 tokens):

| Metrica | F16 | Esta cuantizacion | Sin imatrix |
|---|---|---|---|
| Perplejidad | 6,8782 | 6,9485 | 6,9596 |
| Degradacion frente a F16 | — | +1,02 % | +1,18 % |

Rendimiento medido en una RTX PRO 6000 Blackwell Workstation Edition (96 GB), CUDA 13.0, build de llama.cpp `d077b4c21`, todas las capas offloaded:

| Profundidad de contexto | Prefill (pp4096) | Generacion (tg128) | tg retenido |
|---|---|---|---|
| 0 | 4.019 t/s | 79,85 t/s | 100 % |
| 16.384 | 3.474 t/s | 73,83 t/s | 92 % |
| 65.536 | 2.276 t/s | 64,37 t/s | 81 % |
| 131.072 | 1.571 t/s | 54,85 t/s | 69 % |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM de los pesos: 15,65 GiB; 16 GB no es suficiente segun el autor.
- VRAM total estimada por contexto (KV cache F16): ~18 GB a 8k, ~20 GB a 32k, ~23 GB a 64k, ~27 GB a 128k.
- Tarjetas compatibles segun la tabla del autor: 24 GB para contextos de hasta 64k; 32 GB para 128k.
- Reduccion de KV cache: `--cache-type-k q8_0 --cache-type-v q8_0` aproximadamente a la mitad; o reducir capas offloaded con `-ngl` a costa de menor velocidad.
- CPU-only: funciona con 32 GB de RAM de sistema.
- GPU recomendadas: RTX PRO 6000 Blackwell (96 GB) es la plataforma medida; no se especifican otras GPU en la informacion disponible.
- Despliegue: llama.cpp (necesita un build reciente con soporte `qwen35`; builds anteriores fallan al cargar), `llama-cli`, `llama-server` (API compatible con OpenAI) y Ollama mediante `Modelfile`.
- Throughput medido: 79,85 t/s de generacion en contexto 0 y 54,85 t/s a 128k en RTX PRO 6000; prefill de 4.019 t/s a 0 y 1.571 t/s a 128k.
- Cuello de botella: la generacion esta limitada por ancho de banda de memoria, operando a ~1,29 TB/s (en torno al 72 % del pico teorico de la tarjeta).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| MESHIVEAI/Qwen-3.8-27B-Q4_K_M-Imatrix | 27,32 B | 262.144 | GGUF Q4_K_M con imatrix (15,65 GiB) | Apache-2.0 | KLD 0,017486 frente a F16 en Wikitext-2 |
| Qwen-3.8-27B Q4_K_M sin imatrix | 27,32 B | 262.144 | GGUF Q4_K_M (mismo tamano de tensor) | Apache-2.0 | KLD 0,025196; referencia directa del autor |
| Qwen/Qwen3.8-27B (F16) | 27,32 B | 262.144 | GGUF F16 | Apache-2.0 | PPL 6,9527 en Wikitext-2; linea base de calidad |

No se dispone de datos de comparacion con modelos de otros autores o familias en la informacion proporcionada.

## Limitaciones y advertencias

- La imatrix se calibro solo con texto en ingles (326.000 tokens); la mejora en coreano es menor (+1,02 % de degradacion frente a +1,18 % sin imatrix) y el propio autor la califica de indicativa, no de efecto establecido.
- La evaluacion en coreano midio unicamente perplejidad, sin las estadisticas pareadas por token que produce el modo de divergencia KL.
- La model card menciona "Known issues" en relacion con el contexto entrenado de 262.144, pero el contenido de esa seccion no esta disponible en la informacion proporcionada.
- Riesgo de alucinacion: no evaluado ni documentado en la informacion disponible.
- Sesgos conocidos: no documentados en la informacion disponible.
- Idiomas: solo en y ko declarados; el rendimiento en castellano no esta evaluado.
- Requiere un build reciente de llama.cpp con soporte de la arquitectura `qwen35`; versiones anteriores fallan al cargar con un error de tensor o arquitectura.
- Con 15,65 GiB de pesos, no cabe en GPU de 16 GB; en 24 GB el contexto maximo practico ronda 64k con KV cache F16.
- Las cifras de velocidad proceden de una unica configuracion (RTX PRO 6000, CUDA 13.0, build `d077b4c21`) y pueden variar segun el runtime.
- La licencia Apache-2.0 del modelo base permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen/Qwen3.8-27B antes de desplegarlo en produccion.
- El repositorio tiene 278 descargas y 0 likes, por lo que la validacion comunitaria es escasa.

## Enlaces

- Hugging Face: https://huggingface.co/MESHIVEAI/Qwen-3.8-27B-Q4_K_M-Imatrix
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- GPU Pod de Meshive (plataforma de medicion): https://meshive.ai/pods?utm_source=huggingface&utm_medium=model_card&utm_campaign=Qwen-3.8-27B-Q4_K_M-Imatrix
- Documentacion de Meshive (Open WebUI + Ollama): https://docs.meshive.ai/recipes/llm-inference/ollama-open-webui/
