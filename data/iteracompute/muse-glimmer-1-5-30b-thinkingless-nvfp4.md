# IteraCompute/Muse-Glimmer-1.5-30B-Thinkingless-NVFP4

## Resumen

Muse-Glimmer-1.5-30B-Thinkingless-NVFP4 es una cuantizacion en NVFP4 (W4A16, formato `compressed-tensors`) del modelo multimodal `Ash-Eriga/Muse-Glimmer-1.5-30B-Thinkingless`, derivado a su vez de `meta-models/Muse-Glimmer-1.5-30B`. La publica IteraCompute, empresa especializada en cuantizacion reproducible de modelos abiertos, con licencia Apache 2.0 heredada del modelo original. La variante "Thinkingless" elimina el modo de razonamiento extendido (etiquetas think) para priorizar baja latencia en tareas de imagen-texto a texto.

El problema que resuelve es el despliegue de un modelo multimodal de 30.000 millones de parametros en una unica GPU consumer: la version BF16 original pesa 55,46 GiB (12 shards) y requiere 2x48 GB o 1x80 GB, mientras que esta cuantizacion reduce el artefacto a 21,77 GiB (6 shards, -60,7%), lo que permite ejecutarlo en 24-32 GB de VRAM (RTX 4090, RTX 5090 o Mac de 32 GB unificados). Las capas sensibles — codificador de vision, proyector, `embed_tokens`, `lm_head` y todas las normalizaciones (8,59 GiB en total) — se mantienen en BF16 nativo, y solo se cuantizan 416 matrices lineales del decodificador. Soporta ingles, chino y otros idiomas multilingues.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (etiqueta `muse_glimmer`, clase `MuseGlimmerForConditionalGeneration`, multimodal image-text-to-text; cuantizacion W4A16 sobre decodificador transformer) |
| Parametros totales | 30B segun el nombre del modelo; numero exacto no disponible |
| Parametros activos | No disponible |
| Longitud de contexto | 32.768 tokens (valor usado en el ejemplo de arranque con `--max-model-len 32768`; maximo nativo no confirmado) |
| Tipos de cuantizacion | NVFP4 (W4A16): dos niveles E2M1 con grupo 16, escala de bloque FP8 E4M3 y escala global FP32; 416 matrices lineales cuantizadas; resto en BF16 |
| Idiomas soportados | Ingles (en), chino (zh), multilingue (`multilingual`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (6 shards, 21,77 GiB / 23,38 GB; `compressed-tensors` `nvfp4-pack-quantized`) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, si hubo RLHF o DPO). Lo que si indica la model card es que se trata de una variante "thinkingless" de `meta-models/Muse-Glimmer-1.5-30B`, preparada en espacio de pesos por `Ash-Eriga`, sin modo de razonamiento extendido, orientada a latencia baja. La arquitectura es multimodal image-text-to-text con una clase `MuseGlimmerForConditionalGeneration` que integra un codificador de vision, un proyector hacia el espacio de lenguaje y un decodificador transformer de 30B parametros.

La innovacion tecnica de esta ficha concreta esta en la cuantizacion: IteraCompute aplica NVFP4 de dos niveles (formato E2M1 con escala de bloque en FP8 E4M3 y escala global FP32, grupo de 16) sobre 416 matrices lineales del decodificador, con kernels `W4A16` compatibles con Marlin/Blackwell, mientras preserva en BF16 el codificador de vision, el proyector, los embeddings, `lm_head` y las normas (8,59 GiB). Segun el autor, la reconstruccion de pesos medida sobre 2.268 tensores de salida alcanza una SQNR media de 20,486 dB (minimo 20,44 dB; equivalente a RMSE del 9,46%) frente a la revision `325052c2` del modelo upstream, con verificacion de integridad SHA256SUMS y ausencia de valores NaN/Inf. Los adaptadores (`adapters/`) del upstream se excluyen intencionadamente del export cuantizado.

## Capacidades

- Generacion de texto e interaccion conversacional multi-turno, orientada a respuestas directas sin cadena de razonamiento extendida.
- Comprension de imagenes y generacion de texto condicionada por imagen (pipeline `image-text-to-text`).
- Capacidad multilingue declarada, con soporte destacado de ingles y chino.
- Encaje con endpoints compatibles (`endpoints_compatible`) y despliegue via vLLM.
- Compatibilidad con el ecosistema `transformers` (`transformers>=4.51.0`) y `compressed-tensors`.
- Soporte de tool calling / function calling: no confirmado en la informacion disponible.
- Modo de razonamiento con etiquetas think: eliminado por diseno en esta variante.
- Capacidades de audio: no disponible.

## Casos de uso

- Asistente visual de baja latencia: atender consultas sobre capturas, diagramas o fotos con respuestas immediatas gracias a la variante Thinkingless, que evita el coste de tokens de razonamiento. Adecuado porque el modelo prioriza latencia y cabe en una sola RTX 4090/5090.
- Catalogacion y etiquetado de imagenes a escala: procesar lotes de imagenes y generar descripciones o metadatos en ingles o chino; el footprint de 21,77 GiB permite desplegar en una unica GPU 24 GB en lugar de requerir 80 GB.
- Agente de escritorio con entrada visual: integrar el modelo en un asistente local (patron IteraBot) que analice pantalla o documentos escaneados; la cuantizacion NVFP4 encaja con equipos de 24-32 GB de VRAM o memoria unificada.
- Atencion al cliente multimodal: gestionar conversaciones multi-turno con imagenes adjuntas (capturas de error, fotos de producto) usando la ventana de hasta 32.768 tokens configurada en el arranque de vLLM.
- Analisis de documentos tecnicos con figuras: extraer informacion de informes o papers con graficos, aprovechando el codificador de vision mantenido en BF16 para preservar la calidad perceptual.
- Servicio de inferencia via API compatible con OpenAI: desplegar en vLLM como backend de una pasarela de API (patron de IteraCompute), con `pip install -U "vllm>=0.8.5"` y el comando `vllm serve` documentado.
- Prototipado en notebooks: reproducir la cuantizacion o probar el modelo en Colab con el notebook que enlaza el autor, util para investigacion sin hardware propio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card declara un `model-index` con lista de resultados vacia.

Unica metrica objetiva publicada por el autor: SQNR de reconstruccion de pesos de 20,486 dB de media (minimo 20,44 dB, RMSE equivalente 9,46%) sobre 2.268 tensores, y compresion del artefacto de 55,46 GiB (BF16) a 21,77 GiB (-60,7%). No se han publicado evaluaciones de calidad tipo MMLU, HumanEval o GSM8K para esta cuantizacion ni para el modelo base en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia: el artefacto pesa 21,77 GiB (23,38 GB en 6 shards); con overhead de runtime y KV cache, el autor recomienda una GPU de 24-32 GB, usando `--gpu-memory-utilization 0.92` en vLLM.
- GPU recomendadas: RTX 4090 (24 GB) y RTX 5090 (32 GB) como objetivo principal; tambien Mac con 32 GB de memoria unificada. El formato admite kernels Marlin/Blackwell, por lo que es compatible con Ampere, Ada, Hopper y Blackwell.
- El modelo BF16 original requeria 2x48 GB o 1x80 GB; esta cuantizacion caben en consumer GPU de gama alta.
- Opciones de despliegue: vLLM (documentado por el autor, `vllm>=0.8.5` con `--dtype bfloat16`); el resto de runtimes (llama.cpp, Ollama, TGI) no estan confirmados en la informacion disponible y la cuantizacion `compressed-tensors` apunta especificamente a vLLM.
- Latencia y throughput: no disponibles. La variante Thinkingless esta disenada para reducir latencia al prescindir de tokens de razonamiento, pero no se publican cifras.
- Cuantizacion adicional: el autor publica una edicion MXFP4 alternativa para hardware Blackwell.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Thinkingless-NVFP4 (esta ficha) | 30B (nombre) | 32.768 tokens en ejemplo vLLM | NVFP4 W4A16, 21,77 GiB | Apache 2.0 | Hugging Face, IteraCompute API |
| Muse-Glimmer-1.5-30B-Thinkingless (BF16) | 30B (nombre) | No disponible | BF16, 55,46 GiB | Apache 2.0 | Hugging Face (Ash-Eriga) |
| Muse-Glimmer-1.5-30B-Thinkingless-MXFP4 | 30B (nombre) | No disponible | MXFP4 | Apache 2.0 | Hugging Face (IteraCompute) |
| Muse-Glimmer-1.5-30B (original) | 30B (nombre) | No disponible | BF16 | Apache 2.0 | Hugging Face (meta-models) |

No se dispone de datos de rendimiento comparativo entre estas variantes ni frente a modelos de terceros de tamano similar; la informacion disponible solo permite comparar footprint, formato y requisitos de hardware.

## Limitaciones y advertencias

- Riesgo de alucinacion: inherente a los modelos de lenguaje de 30B; no se publican evaluaciones de fidelidad ni tasas de alucinacion.
- Perdida de calidad por cuantizacion: la reconstruccion de pesos tiene RMSE del 9,46% (SQNR 20,486 dB); no se reportan mediciones de impacto en tareas downstream, por lo que se recomienda validar en el caso de uso concreto.
- La variante Thinkingless elimina el razonamiento extendido; tareas que requieran cadenas de razonamiento complejas (matematicas, planes multi-paso) pueden verse perjudicadas frente al modelo base.
- Cobertura idiomatica: solo se declaran ingles, chino y multilingue generico; el soporte real de otros idiomas no esta cuantificado.
- El numero de parametros (30B) proviene del nombre del modelo y no de un recuento verificado; el propio author advierte que el recuento de parametros del campo de Hugging Face no esta verificado.
- Compatibilidad practica limitada: la cuantizacion `compressed-tensors` NVFP4 esta orientada a vLLM; no hay confirmacion de soporte en llama.cpp, Ollama o TGI.
- Los adaptadores del modelo upstream no estan incluidos en este export.
- Licencia Apache 2.0: permite uso comercial con atribucion y aviso de licencia; no se identifican restricciones adicionales en la informacion disponible.
- El repo tiene 0 descargas y 1 like en el momento de la consulta, sin historial de uso en produccion; considerar como publicacion reciente.

## Enlaces

- Hugging Face (esta cuantizacion): https://huggingface.co/IteraCompute/Muse-Glimmer-1.5-30B-Thinkingless-NVFP4
- Modelo base Thinkingless: https://huggingface.co/Ash-Eriga/Muse-Glimmer-1.5-30B-Thinkingless
- Modelo original: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Edicion MXFP4: https://huggingface.co/IteraCompute/Muse-Glimmer-1.5-30B-Thinkingless-MXFP4
- Perfil de IteraCompute en Hugging Face: https://huggingface.co/IteraCompute
- Coleccion de cuantizaciones FP4/FP8 de IteraCompute: https://huggingface.co/collections/IteraCompute/nvfp4-mxfp4-and-fp8-open-weight-quantizations-174-models-6b17b7402d966c3919ccd775
- Repositorio compressed-tensors: https://github.com/vllm-project/compressed-tensors
- Notebook de reproduccion en Colab: https://colab.research.google.com/github/IteraCompute/qwen4-35b-a3b-quant/blob/main/notebooks/56_colab_muse_glimmer_1_5_30b_thinkingless_nvfp4_mxfp4.ipynb
- Plataforma de IteraCompute: https://iteracompute.com/models/
- IteraBot (Windows Store): https://apps.microsoft.com/detail/9MT45W3LQC6N
