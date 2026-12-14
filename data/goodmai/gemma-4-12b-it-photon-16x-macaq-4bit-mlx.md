# goodmai/gemma-4-12b-it-PHOTON-16x-MACaQ-4bit-MLX

## Resumen

`goodmai/gemma-4-12b-it-PHOTON-16x-MACaQ-4bit-MLX` es una cuantización de 4 bits en formato MLX del checkpoint PHOTON-16x derivado de `google/gemma-4-12b-it`. Lo publica el usuario `goodmai` como vista previa de la "Fase 7" de su pipeline de destilación jerárquica y cuantización nativa MACaQ implementado en el framework Basalt. El modelo emplea una arquitectura `PHOTONForCausalLM` con chunking recursivo 16x (factores `[4, 4]`), donde un modelo donante de 12B se destila desde un profesor `google/gemma-4-31B-it`.

El checkpoint ha sido calibrado con Hessian y cuantizado con el pipeline MACaQ (afín 4 bits, group size 64) sobre 382 capas lineales, mientras que los embeddings, el `lm_head` (atado, 262.144 × 3.840) y los chunkers lineales se mantienen en 6 bits afín. El resultado ocupa 8,40 GB en tres shards, frente a los 27,79 GB del checkpoint BF16 de origen, y está orientado a ejecución en Apple Silicon mediante Metal.

Es relevante porque demuestra la viabilidad de servir un modelo de 12B en un Mac con 24 GB de RAM unificada a más de 100 tokens por segundo y con ventanas de hasta 35K tokens, aunque el propio autor advierte de que se trata de una vista previa con repetición de chunks de 4 tokens en generación libre.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | PHOTONForCausalLM (transformer con chunking recursivo 16x, factores [4, 4]) |
| Parametros totales | no disponible (el recuento de parametros no esta verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | 35K tokens validados en la escalera de contexto medida |
| Tipos de cuantizacion | MACaQ afín 4 bits (group size 64) en 382 capas lineales; 6 bits afín en embeddings, lm_head y chunkers; BF16 denso en Conv1d 3D y normas |
| Idiomas soportados | no disponible (solo se han probado prompts en ingles y ruso) |
| Licencia | gemma |
| Formato de pesos | safetensors (MLX, 3 shards, 8,40 GB) |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-12b-it` como donante y de `google/gemma-4-31B-it` como profesor, y aplica una arquitectura jerárquica PHOTON con chunking recursivo de factor 16x (`[4, 4]`). La destilación se realizó en Colab y el checkpoint publicado corresponde al commit `3a36228aae8b` de la Fase 7, tras 46 millones de tokens vistos, con una perplejidad de validación de 92,39. El autor indica que la destilación completa de 400 millones de tokens sigue en curso.

La cuantización se aplica con el pipeline nativo MACaQ de Basalt (`macaq:affine:4:64`, `--no-pv`), con calibración Hessiana sobre 382 capas lineales y 142.532.746 bit flips. Los embeddings `encoder_embed_tokens` y `decoder_embed_tokens` (con `lm_head` atado, 262.144 × 3.840) y los chunkers lineales se conservan en 6 bits afín con `group_size=64`. Los convertidores `Conv1d` 3D (`levels.*.converter.conv.weight`) y las normas permanecen en BF16 denso. La conversión completa tardó 12 minutos y 14 segundos en un M4 Pro de 24 GB, tras el paso base a 6 bits.

## Capacidades

- Generación de texto autoregresiva con hasta 35K tokens de contexto validados en inferencia.
- Razonamiento de múltiples pasos y conversación multi-turno (hereda las capacidades del modelo base Gemma 4 12B IT, aunque la vista previa no las evalúa de forma sistemática).
- Soporte de tool calling y function calling heredado del modelo base instruct (no verificado en esta cuantización).
- Capacidades multilingües del modelo base Gemma 4; en las pruebas publicadas solo se han usado prompts en inglés y ruso.
- Ejecución nativa en Apple Silicon mediante kernels Metal de Basalt, con cero fallbacks y cero estados no finitos en las mediciones.
- Carga en frío en 4,29 s y decodificación superior a 95 tokens por segundo incluso con 35K tokens de contexto en un M4 Pro de 24 GB.

## Casos de uso

- Asistentes locales en Mac: el modelo cabe en 8,62 GB de VRAM en 512 tokens y 10,06 GB en 35K, por lo que puede ejecutarse en un MacBook con 16-24 GB de memoria unificada sin GPU dedicada, manteniendo más de 95 tokens por segundo.
- Procesamiento de documentos largos en local: la escalera de contexto medida hasta 35.121 tokens con prefill de 2.666 tokens por segundo permite resumir o extraer información de contratos, informes o transcripciones sin enviar datos a la nube.
- Generación asistida en editores y terminales: la latencia de primer token (0,14-0,16 s en prompts cortos) y el ITL p50 de 6,19 ms son compatibles con autocompletado interactivo en entornos de desarrollo sobre Apple Silicon.
- Evaluación comparativa de estrategias de cuantización: el checkpoint sirve como referencia reproducible para medir el impacto de MACaQ 4 bits frente a BF16 en perplejidad (92,39 en validación) y velocidad en hardware Apple.
- Validación de cargadores PHOTON: el autor lo publica explícitamente para verificar el loader nativo de PHOTON en Basalt v0.20.0 o superior, por lo que es útil como banco de pruebas de integración.
- Experimentos de destilación jerárquica: investigadores que trabajen en chunking recursivo pueden usar este punto de control como línea base de Fase 7 frente a las fases posteriores de 400M de tokens.
- Servicio local de API REST: con `basalt serve --rest` se puede exponer el modelo como endpoint HTTP en un entorno controlado, útil para prototipos internos con requisitos de privacidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K) en la información disponible. El autor sí proporciona mediciones de inferencia en un Apple M4 Pro (24 GB, 273 GB/s) con `basalt serve`, `--no-model-probe`, kernels Metal nativos y `max_tokens = 96` en carga en frío:

| Metrica / Prompt | Tokens de prompt | TTFT | Decodificacion (tok/s) |
|---|---:|---:|---:|
| Carga en frio del modelo | — | 4,29 s | — |
| `en_t0.0` (T=0,0) | 27 | 0,157 s | 131,4 |
| `en_t0.7` (T=0,7) | 24 | 0,146 s | 113,2 |
| `ru_t0.7` (T=0,7) | 29 | 0,140 s | 117,9 |

Escalera de contexto vectorizada (prefijos únicos en frío, `cached = 0`, `max_tokens = 64`, T = 0,0):

| Contexto objetivo | Tokens reales | TTFT | Prefill (tok/s) | Decode (tok/s) | VRAM pico | Presion |
|---:|---:|---:|---:|---:|---:|---|
| 512 | 598 | 0,44 s | 1.364 | 121,4 | 8,62 GB | normal |
| 2K | 2.203 | 1,16 s | 1.902 | 120,6 | 9,07 GB | normal |
| 4K | 4.371 | 1,82 s | 2.402 | 117,8 | 9,33 GB | normal |
| 8K | 8.760 | 3,56 s | 2.459 | 113,5 | 9,35 GB | normal |
| 16K | 17.571 | 6,50 s | 2.704 | 98,9 | 9,47 GB | normal |
| 32K | 35.121 | 13,17 s | 2.666 | 95,6 | 10,06 GB | warning (0 evictions) |

Telemetría de servicio: perfil `memory_bound`, 72,7 % de utilización de ancho de banda de memoria (198,4 de 273 GB/s), `decode_tps` medio de 110,1 e `itl_p50` de 6,19 ms.

## Requisitos de hardware

- VRAM/RAM unificada estimada: 8,62 GB de pico con contexto de 512 tokens y 10,06 GB con 35K tokens; el modelo pesa 8,40 GB en disco.
- GPU recomendadas: Apple Silicon con Metal (mediciones oficiales en M4 Pro de 24 GB, 273 GB/s). No se han publicado mediciones para GPU NVIDIA, AMD ni para CUDA.
- Cabe en GPU de consumo: sí en Mac con memoria unificada de 16 GB o superior (el pico medido es de 10,06 GB). No hay datos para RTX 4090, RTX 3090 u otras GPU de consumo.
- Opciones de despliegue: `basalt serve` (v0.20.0 o superior) con soporte REST; al estar en formato MLX, no es directamente compatible con vLLM, llama.cpp, Ollama o TGI sin conversión previa.
- Latencia y throughput: TTFT de 0,14-0,16 s en prompts cortos, prefill de hasta 2.704 tokens por segundo y decodificación de 95,6-131,4 tokens por segundo según contexto y temperatura; `itl_p50` de 6,19 ms en la medición de servicio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `goodmai/gemma-4-12b-it-PHOTON-16x-MACaQ-4bit-MLX` | no disponible (base 12B, recuento sin verificar) | 35K validados | MACaQ 4 bits + 6 bits afín | gemma | Hugging Face, formato MLX |
| `goodmai/gemma-4-12b-it-PHOTON-16x-MLX` (BF16) | no disponible | no disponible | BF16 | gemma | Hugging Face, 27,79 GB |
| `google/gemma-4-12b-it` (modelo base) | 12B (segun nombre) | no disponible | BF16 | gemma | Hugging Face |
| `google/gemma-4-31B-it` (profesor) | 31B (segun nombre) | no disponible | BF16 | gemma | Hugging Face |

No se dispone de datos de rendimiento de los modelos comparables en la información proporcionada, por lo que la comparativa se limita a tamaño, formato y licencia.

## Limitaciones y advertencias

- Vista previa de fase temprana: el autor advierte de repetición de chunks de 4 tokens en generación libre, derivada de que la destilación completa de 400M de tokens sigue en curso (solo 46M vistos).
- Perplejidad de validación de 92,39, elevada para un modelo de 12B, lo que anticipa degradación de calidad frente al modelo base.
- Sesgos: no se han documentado sesgos específicos de esta cuantización; hereda los del modelo base Gemma 4, no evaluados aquí.
- Riesgo de alucinación: no cuantificado en la model card; la cuantización agresiva a 4 bits y la destilación parcial pueden incrementarlo.
- Idiomas: solo se han probado prompts en inglés y ruso; no hay evaluación multilingüe publicada.
- Licencia `gemma`: sujeta a los términos de uso de Gemma, con restricciones específicas para uso comercial que deben revisarse antes de desplegar en producción.
- Compatibilidad limitada: formato MLX y cargador PHOTON nativo de Basalt; no hay soporte documentado para ecosistemas CUDA ni para servidores estándar como vLLM o TGI.
- Presión de memoria en contexto de 32K: la propia telemetría marca `warning` a 35.121 tokens, aunque sin evictions.
- Recuento de parámetros sin verificar: no se debe inferir el tamaño real del modelo a partir de los pesos ni de la etiqueta del nombre.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/goodmai/gemma-4-12b-it-PHOTON-16x-MACaQ-4bit-MLX
- Checkpoint base en BF16: https://huggingface.co/goodmai/gemma-4-12b-it-PHOTON-16x-MLX
- Modelo donante original: https://huggingface.co/google/gemma-4-12b-it
- Repositorio Basalt: https://github.com/goodmai/basalt
