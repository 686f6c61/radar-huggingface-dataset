# it-academy/GLM-5.4-MLX-4.6bit

## Resumen

GLM-5.4 es un modelo de lenguaje de arquitectura MoE (mixture of experts) desarrollado por zai-org (Z.AI), con 754.000 millones de parametros totales y aproximadamente 32.000 millones activos por token, distribuidos en 256 expertos enrutados con top-8. La version aqui descrita es una conversion no oficial a MLX realizada por la Academy of Information Technologies (ANO APE «Academy IT», Magas, Rusia), pensada para ejecutarse en Apple Silicon.

El modelo emplea atencion dispersa MLA + DSA y una innovacion estructural: un bloque central en bucle (26 capas prelude, 28 capas ejecutadas dos veces y 24 capas coda; 78 capas fisicas y 106 llamadas de capa por token). Esta cuantizacion mixta de 4,6 bits reduce los pesos originales en MXFP8 (~727 GB) a 427,6 GB en 79 shards, lo que permite ejecutar el modelo completo en un unico Mac Studio M3 Ultra con 512 GB de memoria unificada.

Es relevante ahora porque demuestra que un MoE de casi 800.000 millones de parametros puede ejecutarse localmente en hardware Apple Silicon de gama alta, con decodificacion a 11-13 tokens/s, algo hasta hace poco reservado a clusters de GPU. La conversion es solo de texto: excluye la torre de vision (`model.visual.*`) y la capa MTP.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion MLA + DSA y bloque central en bucle (`model_type: glm_loop`) |
| Parametros totales | 754.000 millones |
| Parametros activos | ~32.000 millones (256 expertos enrutados, top-8) |
| Longitud de contexto | No especificada en la model card; verificado funcionamiento con 16.112 tokens (prueba needle in a haystack) |
| Tipos de cuantizacion | Mixta ~4,6 bits en promedio: expertos enrutados en 4-bit affine (grupo 64); atencion, indexer, experto compartido, MLP denso, embeddings y lm_head en 8-bit (grupo 64); normas, router, gates y claves del indexer en BF16; `e_score_correction_bias` en FP32 |
| Idiomas soportados | en, zh, ru |
| Licencia | `glm-5.4` (etiquetada como `other`, con archivo LICENSE en el repo) |
| Formato de pesos | MLX safetensors, 79 shards, 427,6 GB |

## Arquitectura y entrenamiento

GLM-5.4 combina atencion multi-head latente (MLA) con atencion dispersa DSA sobre una arquitectura MoE de 256 expertos enrutados con top-8. La particularidad es el bloque central en bucle: 26 capas prelude, 28 capas que se ejecutan dos veces y 24 capas coda, sumando 78 capas fisicas y 106 llamadas de capa por token. Cada pasada del bucle se mezcla con una gate aprendida; la segunda pasada reutiliza la seleccion top-k de DSA de la primera y atiende simultaneamente a dos bancos KV en un mismo softmax (las claves top-k seleccionadas de la primera pasada y sus propias claves en una ventana deslizante de 128 tokens). En inferencia con DSA se aplica una seleccion top-2048 sobre todo el modelo.

No se dispone de informacion sobre el conjunto de datos de entrenamiento, numero de tokens vistos, composicion del dataset ni si se aplico RLHF o DPO en la model card proporcionada. La conversion a MLX se realizo leyendo el checkpoint original MXFP8 capa por capa (FP8 E4M3 con escalas de bloque UE8M0, convertido exactamente a BF16), renombrando tensores, apilando los 256 expertos de cada capa, separando `kv_b_proj` en las proyecciones MLA absorbidas y cuantizando con `mx.quantize`. El script `glm_loop.py` se valido contra la implementacion de referencia de Z.AI (PR de Transformers #52355), con coincidencia de logits de ~2e-6 sin seleccion dispersa y ~1e-5 con seleccion top-k activa.

## Capacidades

- Generacion de texto en ingles, chino y ruso; probado con respuestas coherentes en cuestiones cortas en ruso, ingles, codigo Python y aritmetica.
- Razonamiento siempre activo: la plantilla de chat abre cada respuesta con etiquetas think y no incluye interruptor para desactivarlo; la profundidad se controla con `reasoning_effort` en tres niveles (`low`, `high`, `max`, siendo `max` el valor por defecto).
- Recuperacion de informacion en contextos largos: supera pruebas de needle in a haystack a 4.060 y 16.112 tokens.
- Generacion de codigo: probada en preguntas de codigo Python.
- Aritmetica basica.
- Solo modalidad texto: no incluye vision ni audio.
- No se menciona soporte de tool calling, function calling ni uso como agente multi-paso en la informacion disponible.
- Integracion como servidor compatible con OpenAI mediante `mlx_lm.server`.

## Casos de uso

- Inferencia local de gran escala en estaciones de trabajo Apple: ejecutar un MoE de 754B parametros en un unico Mac Studio M3 Ultra de 512 GB con memoria pico de 428-448 GB, evitando infraestructura de GPU en la nube.
- Analisis de documentos largos: procesar hasta 16.000 tokens o mas, con recuperacion verificada de datos concretos en texto relleno (pruebas needle in a haystack a 4k y 16k), adecuado para revision de contratos, informes tecnicos o registros.
- Asistencia a desarrolladores en Python: el modelo genera codigo en Python y razona antes de responder, aunque no se ha documentado tool calling.
- Tareas multilingues en ruso, ingles y chino: atencion al cliente o traduccion asistida en esos tres idiomas mediante el servidor compatible con OpenAI.
- Prototipado e investigacion en entornos con privacidad estricta: al ejecutarse localmente, los datos no salen de la maquina, util para organizaciones que no pueden usar APIs externas.
- Evaluacion de arquitecturas MoE innovadoras: el codigo `glm_loop.py` y los scripts de conversion permiten estudiar el bucle de capas, MLA y DSA en un entorno reproducible con mediciones detalladas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K ni perplejidad frente al original) en la informacion disponible. Las mediciones publicadas corresponden a pruebas funcionales y de rendimiento en Mac Studio M3 Ultra (512 GB, macOS 27.2, mlx 0.32.5, mlx-lm en commit `c4c9c76`, decodificacion greedy, `reasoning_effort: low`, 25 de diciembre de 2026):

| Prueba | Resultado |
|---|---|
| Preguntas cortas (ruso, ingles, Python, aritmetica) | Respuestas correctas y coherentes |
| Needle in a haystack, 4.060 tokens | Encontrado |
| Needle in a haystack, 16.112 tokens | Encontrado |
| Velocidad de generacion | 11-13 tokens/s |
| Procesamiento de prompt | ~138 tokens/s a 4k tokens; ~86 tokens/s a 16k tokens |
| Memoria pico | 428 GB (prompts cortos), 434 GB (4k), 448 GB (16k) |

## Requisitos de hardware

- VRAM/memoria unificada: 428 GB de pesos; memoria pico de 428 GB (prompts cortos), 434 GB (4k tokens) y 448 GB (16k tokens). Requiere Apple Silicon con 512 GB de memoria unificada (probado en Mac Studio M3 Ultra 512 GB).
- Ajuste de sistema: es necesario elevar el limite de memoria del GPU con `sudo sysctl iogpu.wired_limit_mb=480000` (por defecto macOS asigna ~75 % de la RAM al GPU; el ajuste se reinicia tras cada reinicio).
- GPU recomendadas: Apple Silicon con 512 GB (M3 Ultra 512 GB es la configuracion probada). Se anuncia una version mas pequena en preparacion para Mac de 256 GB. No hay soporte documentado para GPU NVIDIA u otras.
- Cabe en GPU consumer: no en RTX 4090 ni equipos de 24-128 GB; solo en Mac de 512 GB.
- Opciones de despliegue: `mlx` >= 0.32.5 y `mlx-lm` desde git en el commit `c4c9c76` mas el archivo `glm_loop.py` del repo, copiado al directorio de modelos de mlx-lm. Servidor compatible con OpenAI via `python -m mlx_lm.server --model GLM-5.4-MLX --host 0.0.0.0 --port 8080 --chat-template-args '{"reasoning_effort": "low"}'`. LM Studio no es compatible todavia (requiere soporte upstream en mlx-lm; se esta preparando un pull request). No compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 11-13 tokens/s de generacion; ~138 tokens/s de procesamiento de prompt a 4k tokens y ~86 tokens/s a 16k tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GLM-5.4 (MLX 4.6bit, este repo) | 754B totales / ~32B activos | No especificado; verificado a 16k | 11-13 tok/s en M3 Ultra 512 GB; sin benchmarks publicados | `glm-5.4` (other) | Hugging Face, MLX, no oficial |
| zai-org/GLM-5.4 (original) | 754B totales / ~32B activos | No disponible en esta ficha | No disponible | `glm-5.4` (other) | Hugging Face, pesos MXFP8 ~727 GB |
| Versiones MLX para 256 GB | No disponible | No disponible | No disponible | No disponible | Anunciadas como "coming soon" |

No se dispone de datos de otros modelos comparables (parametros, contexto, licencia) en la informacion proporcionada.

## Limitaciones y advertencias

- Conversion no oficial: no es un lanzamiento de Z.AI y la Academy IT no esta afiliada a Z.AI; el autor asume que la conversion puede contener diferencias frente al original.
- Solo texto: la torre de vision y la capa MTP no estan incluidas.
- Sin benchmarks ni perplejidad frente al original: no hay datos cuantitativos de calidad para comparar la cuantizacion de 4,6 bits con el modelo MXFP8 completo.
- Razonamiento siempre activo: la plantilla abre cada respuesta con etiquetas think y no hay interruptor para desactivarlo; con el valor por defecto `max` el razonamiento es largo y consume tokens, por lo que hay que dejar margen en `max_tokens` y considerar `reasoning_effort: low` para chat.
- Limitaciones de contexto: la longitud de contexto oficial no se especifica; solo se ha verificado hasta 16.112 tokens, y la memoria pico crece con el contexto (448 GB a 16k).
- Requisito de memoria muy elevado: solo viable en Apple Silicon de 512 GB; no funciona en LM Studio ni en pilas de despliegue habituales (vLLM, llama.cpp, Ollama, TGI).
- Dependencia de una version concreta de `mlx-lm` (commit `c4c9c76`) y de copiar manualmente `glm_loop.py`, ya que `glm_loop` no esta en upstream.
- Restricciones de licencia: la licencia `glm-5.4` (`other`) no detalla en la informacion disponible los terminos de uso comercial; revisar el archivo LICENSE antes de producir despliegues.
- Possible alucinacion: como todo modelo generativo, no hay datos sobre tasas de alucinacion; el modo de razonamiento largo puede amplificar respuestas incorrectas si la pregunta es ambigua.
- Sesgos: no se documentan sesgos conocidos en la informacion disponible; el entrenamiento multilingue se limita a en, zh, ru.
- Rendimiento lento para produccion en tiempo real: 11-13 tokens/s es adecuado para uso interactivo pausado o batch, no para servicios de alta concurrencia.
- Existe un riesgo de exactitud de la conversion: la validacion reporta diferencias de logits de ~1e-5 frente a la referencia, por lo que conviene validar tareas criticas contra el modelo original.

## Enlaces

- Hugging Face: https://huggingface.co/it-academy/GLM-5.4-MLX-4.6bit
- Modelo base: https://huggingface.co/zai-org/GLM-5.4
- README en ruso: README.ru.md (en el mismo repo)
- PR de referencia de Transformers de Z.AI: https://github.com/huggingface/transformers/pull/52355
- Repositorio de mlx-lm: https://github.com/ml-explore/mlx-lm.git (commit `c4c9c76`)
- Web de la Academy of Information Technologies: https://ingacademy.ru/
