# kusuriya-labs/Qwen3.8-27B-EXL3-INT8-4bpw

## Resumen

Qwen3.8-27B-EXL3-INT8-4bpw es una cuantizacion del modelo Qwen/Qwen3.8-27B realizada por kusuriya-labs. No se trata de una cuantizacion convencional: emplea el formato EXL3 trellis de ExLlamaV3 con un codebook modificado que fuerza a que cada peso decodificado caiga en una rejilla INT8 fija, de modo que los pesos alimentan directamente instrucciones `iu8` (dot-product y WMMA) con activaciones INT8. El checkpoint resultante ocupa unos 16 GB y esta pensado para ejecutarse en GPUs AMD RDNA4 (R9700, `gfx1201`) mediante el runtime propio `shelf` del autor.

El modelo base es multimodal (pipeline `image-text-to-text`) y, segun los metadatos reales de safetensors, contiene 8.294.323.584 parametros, un dato que no concuerda con el "27B" del nombre y que conviene tratar con cautela. La relevancia de esta ficha es doble: por un lado documenta una tecnica de cuantizacion poco habitual (INT8 de rejilla fija sobre trellis EXL3); por otro, advierte de que estos pesos no son cargables por Transformers, vLLM ni ExLlamaV3 upstream, lo que limita seriamente su portabilidad.

La licencia es Apache-2.0, heredada del modelo base, y el autor publica el codigo del runtime y mediciones de rendimiento y calidad (divergencia KL frente a BF16) en su repositorio de GitHub. El checkpoint incluye componentes de vision y MTP (multi-token prediction) cuantizados a 6 y 4 bits respectivamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (base Qwen3.8-27B), pesos cuantizados en formato EXL3-INT8 trellis |
| Parametros totales | 8.294.323.584 (dato real de safetensors; el nombre del repo indica 27B, discrepancia no aclarada) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3-INT8 4.0 bpw (lineales del LM); LM head y vision a 6 bits; MTP a 4 bits; embeddings en `int8_w32_fp16_g32` (grupo 32, escalas FP16); normas y controles recurrentes sin cuantizar |
| Idiomas soportados | no disponible (la model card incluye texto en ingles y japones en sus ejemplos) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (EXL3-INT8; no compatible con Transformers, vLLM ni ExLlamaV3 upstream) |

## Arquitectura y entrenamiento

El modelo base es un transformer multimodal de Qwen con capacidad de procesamiento image-text-to-text. Sobre el se aplica una cuantizacion post-entrenamiento con el cuantizador EXL3 (misma calibracion, misma asignacion de bits que el formato estandar) pero con el codebook sustituido: el estado trellis se multiplica por la constante de 24 bits `0xDCD12D` (`v_mul_u32_u24`), se suman los cuatro bytes del producto y se obtiene `q = (B - 509) >> 2` como peso INT8; el valor real es `q * 4 * 887 * 2^-17`. El multiplicador se almacena en el tensor `.mul1` de cada capa lineal con valor `0x00DCD12D` (frente al `0x83DCD12D` estandar) y `quantization_config.json` declara `"codebook": "exl3-int8"`.

La calibracion empleo 250 secuencias de 2048 tokens. No se dispone de informacion sobre el numero de tokens de preentrenamiento del modelo base, la composicion del dataset ni si hubo RLHF o DPO; la model card remite a `SOURCE_MODEL_CARD.md`, que no se incluye en la informacion disponible. La innovacion tecnica diferencial es el acoplamiento directo de los pesos decodificados a instrucciones INT8 de dot-product y WMMA, con activaciones INT8 (escala por grupo de 128 y epilogo fp32 con el `svh` original). El checkpoint no es convertible desde un EXL3 estandar, ya que el codebook forma parte de la propia cuantizacion. Ademas, los `embed_tokens` vienen pre-cuantizados en `int8_w32_fp16_g32`, reduciendo su tamano de 2.425,0 MiB a 1.288,3 MiB.

## Capacidades

- Generacion de texto y conversacion multi-turno (tag `conversational`).
- Procesamiento image-text-to-text, con torre de vision cuantizada a 6 bits.
- Razonamiento y codificacion: las mediciones del autor incluyen tareas de edicion de codigo en ingles y japones.
- Decodificacion especulativa mediante un drafter DFlash2 (4 bpw) integrado en el runtime `shelf`.
- Multi-token prediction (MTP), componente presente y cuantizado a 4 bits.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Cobertura multilingue: no disponible; los ejemplos de rendimiento usan ingles y japones.

## Casos de uso

- Edicion de codigo asistida en local sobre GPU AMD: el checkpoint esta medido en tareas de edicion de codigo a 2k, 8k y 16k tokens de entrada, con decodificacion especulativa que eleva el throughput a unos 94 tok/s en una R9700.
- Despliegue de inferencia multimodal en hardware RDNA4: al ocupar unos 16 GB, cabe en una GPU de consumo o workstation AMD de gama alta y permite procesar imagen y texto en el mismo pipeline.
- Servicio de chat con contexto largo: la ventana de contexto no esta documentada, pero las pruebas a 16k tokens de entrada sugieren uso viable en conversaciones extensas y resumen de documentos.
- Prototipado de pipelines de vision-lenguaje: la torre de vision a 6 bits permite experimentar con tareas image-text-to-text sin el coste de memoria del modelo en BF16.
- Evaluacion de tecnicas de cuantizacion: util como referencia practica para estudiar el equilibrio entre KLD, acuerdo top-1 y velocidad del formato EXL3-INT8 frente al EXL3 estandar.
- Investigacion en decodificacion especulativa: el par target mas drafter DFlash2 y los experimentos de DFlash2 adaptativo con prefijo cacheado sirven de banco de pruebas para tecnicas de aceleracion.
- Inferencia por lotes en un unico nodo AMD: las mediciones con 4 y 32 peticiones concurrentes (hasta unos 236 tok/s agregados) indican viabilidad para cargas de servicio moderadas.

## Benchmarks y rendimiento

Calidad medida como divergencia KL frente a BF16 (referencia llama.cpp), 8 casos y 2.632 posiciones, con la build ROCm de ExLlamaV3:

| Configuracion | KLD media | Acuerdo top-1 |
|---|---|---|
| EXL3 4 bpw estandar (mismo cuantizador) | 0,01927 | 0,9457 |
| EXL3-INT8 4 bpw, activaciones FP16 | 0,01973 | 0,9472 |
| EXL3-INT8 4 bpw, activaciones INT8 (rejilla fija) | 0,02167 | 0,9403 |

Mediciones posteriores del runtime `shelf` en una R9700 (casos-v1, 2.632 posiciones teacher-forced):

| Ruta de prefill | KLD media | Acuerdo top-1 |
|---|---|---|
| Ruta A (por defecto) | 0,021176 | 94,7568 % |
| Ruta B | 0,020745 | 94,8708 % |

Rendimiento en R9700 (gfx1201):

| Metrica | Valor |
|---|---|
| Prefill a 2.048 tokens (ROCm 10.2, KV BF16) | 2.324,6 tok/s |
| Decodificacion a contexto 2.048 | 31,78 tok/s |
| Decodificacion con drafter DFlash2 4 bpw (media, 6 tareas, 2k-16k) | 93,98 tok/s |
| Prefill `shelf` con hipBLASLt int8 GEMM (medicion previa) | 1.112 ms a 2.048 tokens (~1.840 tok/s), 7-15 % mas rapido que W16A16 |
| Decodificacion en V620 | ~22 tok/s (igual que el formato estandar) |
| Throughput agregado, 4 peticiones, con cache de prefijo | 160,19 -> 173,12 tok/s (DFlash2 adaptativo) |
| Throughput agregado, 32 peticiones, con cache de prefijo | 190,60 -> 205,91 tok/s |
| Throughput agregado, 32 peticiones, sin cache | 215,07 -> 235,98 tok/s |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: unos 16 GB para los pesos cuantizados, mas overhead de KV cache y activaciones; el repo completo ocupa 23,8 GB.
- GPU verificadas por el autor: AMD Radeon R9700 (RDNA4, `gfx1201`) y AMD V620 con la build ROCm parcheada de ExLlamaV3.
- GPU NVIDIA (A100, H100, RTX 4090): no disponibles; el formato depende de instrucciones INT8 y del runtime `shelf` orientado a ROCm.
- Cabe en GPU de consumo AMD de gama alta; no hay datos para GPUs de consumo NVIDIA.
- Opciones de despliegue: exclusivamente `shelf` (runtime del autor) o la build ROCm parcheada de ExLlamaV3 con el multiplicador `0xDCD12D`. No funciona en Transformers, vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: prefill de 2.324,6 tok/s a 2.048 tokens y decodificacion de 31,78 tok/s sin drafter; hasta 93,98 tok/s con DFlash2 en una R9700.
- Requiere ROCm 10.2 para las cifras de rendimiento publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-EXL3-INT8-4bpw | 8.294.323.584 (safetensors) | no disponible | EXL3-INT8 4 bpw, solo `shelf`/ExLlamaV3 parcheado | Apache-2.0 | Hugging Face, 206 descargas |
| Qwen/Qwen3.8-27B (base) | no disponible | no disponible | BF16 safetensors | Apache-2.0 | Hugging Face |
| EXL3 4 bpw estandar (mismo cuantizador) | mismo modelo base | no disponible | EXL3 trellis estandar | Apache-2.0 | no disponible como checkpoint concreto |

La comparativa con alternativas de otros fabricantes (Llama, Mistral, Gemma) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Los pesos no son cargables por Transformers, vLLM ni ExLlamaV3 upstream; cargarlos con el multiplicador estandar produce salida basura.
- No es convertible desde un checkpoint EXL3 estandar: hay que recuantizar con el codebook INT8.
- Dependencia de un runtime propio (`shelf`) o de una build ROCm parcheada de ExLlamaV3, lo que reduce la portabilidad y el soporte de la comunidad.
- Discrepancia entre el nombre del repo (27B) y los parametros reales de safetensors (8.294.323.584): conviene verificar antes de dimensionar infraestructura.
- La model card original no se incluye en la informacion; las capacidades del modelo base (contexto, idiomas, tool calling) no estan verificadas aqui.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible; se heredan del modelo base.
- La evaluacion de calidad se limita a 8 casos y 2.632 posiciones, una muestra pequena que no cubre todos los dominios.
- Las cifras de rendimiento proceden de un unico tipo de GPU (R9700) y de builds concretas; no hay datos de escalado a otros aceleradores.
- Licencia Apache-2.0 permite uso comercial, pero la viabilidad practica en produccion queda condicionada por la madurez de `shelf` y del soporte ROCm.

## Enlaces

- Hugging Face: https://huggingface.co/kusuriya-labs/Qwen3.8-27B-EXL3-INT8-4bpw
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Repositorio del runtime shelf: https://github.com/kusuriya-labs/shelf
- ExLlamaV3: https://github.com/turboderp-org/exllamav3
- Informe de calidad de prefill EXL3-INT8: https://github.com/kusuriya-labs/shelf/blob/1fb31fd963cc4c71210aa0c9c461679af150be71/docs/perf/exl3-int8-prefill-quality.md
- Benchmark en R9700: https://github.com/kusuriya-labs/shelf/blob/1fb31fd963cc4c71210aa0c9c461679af150be71/docs/perf/engine-compare-qwen38-27b-r9700.en.md
- PR #53 (DFlash2 adaptativo): https://github.com/kusuriya-labs/shelf/pull/53
- Registro de mediciones DFlash2: https://github.com/kusuriya-labs/shelf/blob/2e5e9d68b1a985598defb43c95455d059ee8fe09/docs/research/20261125/qwen4exp_hy4_port_audit.md
