# evolocal/inferyard-tiny-muse-glimmer-GGUF

## Resumen
`evolocal/inferyard-tiny-muse-glimmer-GGUF` es un modelo de lenguaje de texto muy pequeno (44,57 millones de parametros) publicado por el usuario evolocal con arquitectura `muse-glimmer` (`MuseGlimmerForCausalLM`) y distribuido en formato GGUF Q8_0. Su proposito declarado en la model card no es competir en capacidad general, sino servir como modelo de verificacion end-to-end (E2E) para el runtime InferYard sobre `strata-glimmer` (Apple Metal y CUDA) y para probar la conversion a `.ninfer` con `ninfer-serve`.

El modelo emplea 4 capas con atencion mixta (dos capas de sliding attention con ventana de 512 y dos de atencion completa), una ventana maxima posicional de 8192 tokens, embeddings calentados por proyeccion SVD desde `Qwen/Qwen3-0.6B` y un tokenizador BPE de 24.576 tokens orientado al chino. La model card reporta una tasa de acierto global del 44,8% (26/58) en evaluacion greedy con pesos Q8_0 de-cuantizados, por lo que debe considerarse un artefacto de pruebas de integracion mas que un modelo de proposito general.

Su relevancia ahora es de tipo practico para ingenieria de runtimes: un GGUF de 48,26 MB con protocolo de chat propio (canales `to=self` y `to=user`, tool calling ATEM) permite validar pipelines de conversion, servidores de inferencia y decodificacion en hardware modesto antes de pasar a modelos mayores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `muse-glimmer` (`MuseGlimmerForCausalLM`), transformer con atencion mixta sliding/full, cabeza no atada (untied head), softcap=20.0, output_multiplier=0.70710678 |
| Parametros totales | 44.574.208 (44,57 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens (`max_position_embeddings=8192`), ventana deslizante de 512 en 2 de las 4 capas |
| Tipos de cuantizacion | Q8_0 (48,26 MB); no se publican otras variantes |
| Idiomas soportados | chino (zh) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`inferyard-tiny-muse-glimmer-q8_0.gguf`, sha256 `8317c625e4722523ed65dfd29fdb91e814d5ff9b9284fde9b873bb62390b724f`) mas directorio `strata-tokenizer/` |

Detalles adicionales de arquitectura: `hidden_size=512`, `intermediate_size=1024`, `num_attention_heads=16`, `num_key_value_heads=1` (GQA con un solo KV head), `head_dim=128`, `rope_theta=500000.0`. Tokenizador BPE de 24.576 tokens con `STD_QWEN_SPLIT_PATTERN` y tokens nativos de canal y parada (`<|begin_of_text|>`, `<|start|>`, `<|message|>`, `<|eom|>`, `<|eot|>`, `<|end_of_text|>`). El protocolo de chat oficial usa formato de canales Muse: `to=self` para razonamiento, `to=user` para respuesta y `to=<tool>` para llamadas a herramienta en formato `<atem:function_calls>`.

## Arquitectura y entrenamiento
El modelo es un transformer de 4 capas que alterna `sliding_attention`, `full_attention`, `sliding_attention` y `full_attention`, con ventana deslizante de 512 tokens en las capas de atencion local y atencion completa en el resto. Emplea RoPE con `rope_theta` de 500.000, un unico head de clave-valor compartido por 16 cabezas de consulta y una cabeza de salida no atada. El entrenamiento es masivamente subdimensionado respecto a la ventana nominal: la fase 1 de preentrenamiento base uso 12.582.912 tokens en 384 pasos, con perdida final de 5,5864, partiendo de embeddings inicializados por proyeccion SVD de `Qwen/Qwen3-0.6B`.

La fase 2 fue un SFT especializado en protocolo con 43.300 ejemplos Muse libres de contaminacion, 3 epocas y perdida final de 0,0221 (validacion: 0,7383 / 0,6804 / 0,6685). Todo el entrenamiento se realizo en una Tesla T4 con `fp16+GradScaler`. No se menciona RLHF, DPO ni optimizacion de preferencias. El resultado es un modelo "sobreajustado" al formato de protocolo Muse, no al conocimiento general: de ahi que la tasa de parada `<|eot|>` sea del 91,4% (53/58) mientras la tasa de acierto global es del 44,8%.

## Capacidades
- Generacion de texto conversacional en formato de canales Muse (`to=self` / `to=user`).
- Razonamiento basico emulado mediante canal `to=self`, evaluado en la categoria `thinking_pair` con 33,3% de acierto.
- Clasificacion y QA en chino: 100% en `zh_classify` (5/5) y 60% en `zh_qa` (3/5).
- Aritmetica simple en chino: 40% en `zh_math` (2/5).
- Generacion de SVG: 100% en `svg` (5/5) y 33,3% en `bare_svg` (2/6).
- Formateado y plantillas en chino: 20% en `zh_format` (1/5).
- Parada rapida y control de fin de turno: 100% en `fast_stop` (5/5).
- Tool calling en formato ATEM `<atem:function_calls>`, aunque con acierto bajo (16,7% en `tool_call`, 1/6).
- Extraccion JSON y esquemas JSON: 0% de acierto en `json_extract` y `json_schema` (0/5 cada uno), pese a emitir el token de parada correctamente.
- No dispone de vision, audio ni multimodalidad; es texto puro.

## Casos de uso
- Verificacion E2E de runtimes de inferencia: es su proposito declarado; permite validar `strata/serve` (Metal y CUDA) y `ninfer-serve` con un binario de menos de 50 MB, comprobando carga de GGUF, tokenizacion de canales Muse y decodificacion greedy sin consumir recursos significativos.
- Pruebas de conversion GGUF a `.ninfer`: el repositorio incluye el tokenizador listo para usar (`strata-tokenizer/`), de modo que se puede automatizar un test de regression que convierta el GGUF, arranque el servidor y compruebe que las respuestas coinciden bit a bit con la evaluacion de referencia (26/58 aciertos y 53/58 paradas).
- Integracion continua (CI) de aplicaciones de chat: por su tamano (48,26 MB), el modelo cabe en runners pequeños y permite ejecutar tests de humo del protocolo de mensajes (`<|start|>`, `<|message|>`, `<|eot|>`) en cada pull request.
- Clasificacion y etiquetado de texto corto en chino: con un 100% de acierto en `zh_classify` (5 muestras) y 60% en `zh_qa`, es utilizable como baseline trivial para demos de clasificacion en entornos donde no hay GPU.
- Prototipado de agentes con tool calling: sirve para probar el cableado de `<atem:function_calls>` y el parseo de llamadas a funcion en el cliente antes de sustituir el modelo por uno mayor; el acierto real (16,7%) limita el uso a pruebas de integracion, no a produccion.
- Validacion de servidores de chat multichannel: los canales `to=self` y `to=user` permiten comprobar que un frontend separa correctamente el razonamiento de la respuesta final, con una tasa de parada del 91,4%.
- Educacion y demostraciones de arquitectura transformer minima: con 4 capas, GQA de un KV head y atencion mixta sliding/full, es un ejemplo didactico ejecutable en portatil para explicar mecanismos de atencion y protocolos de chat.

## Benchmarks y rendimiento
Evaluacion greedy sobre 58 muestras disjuntas con pesos Q8_0 de-cuantizados (datos publicados en la model card):

| Metrica | Resultado |
|---|---|
| Tasa de acierto global | 26/58 (44,8%) |
| Tasa de parada `<\|eot\|>` | 53/58 (91,4%) |

| Categoria | Aciertos | Tasa de acierto | Tasa EOT |
|---|---:|---:|---:|
| `bare_svg` | 2/6 | 33,3% | 33,3% |
| `fast_stop` | 5/5 | 100,0% | 100,0% |
| `json_extract` | 0/5 | 0,0% | 100,0% |
| `json_schema` | 0/5 | 0,0% | 100,0% |
| `svg` | 5/5 | 100,0% | 100,0% |
| `thinking_pair` | 2/6 | 33,3% | 100,0% |
| `tool_call` | 1/6 | 16,7% | 100,0% |
| `zh_classify` | 5/5 | 100,0% | 100,0% |
| `zh_format` | 1/5 | 20,0% | 80,0% |
| `zh_math` | 2/5 | 40,0% | 100,0% |
| `zh_qa` | 3/5 | 60,0% | 100,0% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware
- VRAM para inferencia: inferior a 200 MB en el peor caso. Los pesos Q8_0 ocupan 48,26 MB; con cache KV sobre 8.192 tokens y 1 KV head de 128 dimensiones en 4 capas, el coste adicional es de pocos megabytes en fp16.
- GPU recomendadas: cualquier GPU con soporte Metal (Apple Silicon) o CUDA; el autor cita `strata-glimmer` sobre Apple Metal y CUDA, y el entrenamiento se hizo en una Tesla T4.
- GPU de consumo: cabe con enorme margen en cualquier RTX 4090, RTX 3060, iGPU moderna e incluso en CPU. Tambien cabe en movil o en Raspberry Pi con llama.cpp.
- Opciones de despliegue: `strata/serve/server.py` con el directorio `strata-tokenizer/` incluido, `ninfer-serve` (formato `.ninfer`), y en teoria cualquier runtime GGUF (llama.cpp, Ollama) siempre que se respete el protocolo de canales Muse y la plantilla de tokens nativa.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Con 44,57 M de parametros y 48 MB de pesos, el modelo estar a ligado por memoria en CPU y por lanzamiento de kernels en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---:|---:|---|---|---|
| `evolocal/inferyard-tiny-muse-glimmer-GGUF` | 44,57 M | 8.192 | Apache 2.0 | GGUF Q8_0 | Protocolo Muse con tool calling ATEM; 44,8% de acierto en 58 muestras propias |
| `Qwen/Qwen3-0.6B` | ~0,6 B | no disponible en la informacion | Apache 2.0 | safetensors / GGUF | Fuente del warm-start SVD de embeddings; ~13 veces mayor en parametros |
| Modelos tiny comparables (p. ej. familia SmolLM2-135M) | ~0,1-0,2 B | no disponible en la informacion | no disponible | GGUF / safetensors | Categorizacion por tamano; no hay datos de comparacion en la informacion proporcionada |

No se dispone de modelos comparables evaluados con la misma bateria de 58 muestras, por lo que la comparativa de rendimiento queda como no disponible.

## Limitaciones y advertencias
- Capacidad muy limitada por entrenamiento: solo 12,58 M de tokens de preentrenamiento base y 43.300 ejemplos de SFT; no es un modelo de proposito general.
- Riesgo alto de alucinacion: con una perdida de preentrenamiento de 5,5864, el conocimiento de mundo es practicamente inexistente.
- Formato JSON y tool calling poco fiables: 0% en `json_extract` y `json_schema`, 16,7% en `tool_call`; no usar en produccion para funciones que dependan de salidas estructuradas.
- Idioma: solo chino e ingles declarados; el tokenizador esta optimizado para chino, por lo que el rendimiento en castellano no esta evaluado y previsiblemente sera pobre.
- Licencia Apache 2.0: permite uso comercial con obligacion de incluir aviso de licencia y cambios; no hay restricciones adicionales declaradas en la model card.
- Metadatos del Hub: la model card indica licencia Apache 2.0 y tamano de repo 0,0 GB, lo que concuerda con un unico GGUF de 48,26 MB; el pipeline no esta definido (`no disponible`).
- Nota de seguridad: la model card menciona tokens y etiquetas de protocolo; en integraciones conviene validar estrictamente el canal `to=self` para que el texto de razonamiento no se filtre al usuario.
- Uso recomendado: exclusivamente pruebas de integracion, CI, validacion de runtimes y demos didacticas.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/evolocal/inferyard-tiny-muse-glimmer-GGUF
- Modelo fuente del warm-start de embeddings: https://huggingface.co/Qwen/Qwen3-0.6B
- Paper, blog, repos de InferYard o `ninfer`: no disponibles en la informacion proporcionada.
