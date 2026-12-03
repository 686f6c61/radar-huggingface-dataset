# jackhan-amd/Index-Translate-9B-MXFP4

## Resumen

Index-Translate-9B-MXFP4 es una cuantización experimental en formato OCP MXFP4 del modelo IndexTeam/Index-Translate-9B, un modelo multimodal de traducción (image-text-to-text) construido sobre la arquitectura qwen3_5. Lo publica el usuario jackhan-amd y está orientado al ecosistema AMD (ROCm, Quark, AITER), con el objetivo de reducir el peso del checkpoint y acelerar la inferencia en hardware AMD Instinct. El checkpoint original en safetensors ocupa 19,3 GB y la versión cuantizada baja a 9,14 GB, es decir, una reducción de aproximadamente el 53 % del tamaño en disco.

El modelo base resuelve tareas de traducción, incluyendo entradas de texto e imagen, con soporte de salidas estructuradas en JSON. Esta variante cuantizada mantiene en precisión original las capas críticas (embeddings, cabeza de salida, módulos de visión, normas, convoluciones y estado recurrente) y solo cuantiza 248 matrices lineales, por lo que es un checkpoint de precisión mixta y no un modelo íntegramente de 4 bits.

Es relevante ahora porque demuestra un flujo de cuantización MXFP4 (W4A4) con Quark sobre un modelo multimodal y aporta una validación reproducible en AMD MI355X con vLLM sobre ROCm, incluyendo un parche de compatibilidad para el kernel nativo AITER. La licencia es Apache-2.0 y el repo tiene 35 descargas en el momento de la consulta, lo que indica un uso aún muy incipiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) basada en qwen3_5; incluye módulos de visión y estado recurrente |
| Parametros totales | 6.193.852.144 (según safetensors); el nombre comercial indica 9B |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible como máximo validado; las pruebas se hicieron con max-model-len 4096 y el autor indica que no validó el contexto máximo upstream |
| Tipos de cuantizacion | OCP MXFP4 (W4A4), grupos de 32, round-to-nearest en pesos y activaciones de entrada MXFP4 dinámicas; precisión mixta con tensores preservados en precisión original |
| Idiomas soportados | no disponible (la model card no enumera idiomas; las pruebas incluyen valores JSON solo en coreano) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repo de 9,2 GB; safetensors cuantizados con escalas: 9.144.781.408 bytes) |

## Arquitectura y entrenamiento

El modelo base es un transformer multimodal de la familia qwen3_5 con pipeline de traducción image-text-to-text. La model card de esta variante no describe el entrenamiento del modelo original (número de tokens, composición del dataset, RLHF/DPO); esa información corresponde al modelo upstream IndexTeam/Index-Translate-9B y no está incluida en la información disponible. La arquitectura incluye módulos de visión, capas convolucionales y estado recurrente, que en esta cuantización se mantienen en su precisión original.

La innovación de esta ficha es el proceso de cuantización: AMD Quark 0.12.post1 aplica MXFP4 con grupos de 32 sobre 248 pesos lineales, sin calibración, AWQ ni GPTQ, y con activaciones de entrada MXFP4 dinámicas. El resultado es un checkpoint de precisión mixta verificado byte a byte en los tensores preservados, con sumas de comprobación en `quantization_report.json`. El autor documenta además un parche de compatibilidad (`runtime_patch.py`) porque el kernel lineal MXFP4 nativo de AITER en vLLM asume entradas 2D mientras el backend de Transformers del modelo pasa tensores 3D; el parche aplana las dimensiones iniciales antes del mismo GEMM nativo y restaura la forma de salida, sin cambiar la precisión ni usar una ruta emulada.

## Capacidades

- Traducción de texto e imagen a texto (pipeline image-text-to-text).
- Generación de salidas estructuradas en JSON, con preservación de sintaxis, claves, recuento y marcadores de posición según las pruebas del autor.
- Modo de razonamiento configurable mediante plantilla de chat; para traducción se recomienda `enable_thinking=false`.
- Procesamiento multimodal: la cuantización preserva los módulos de visión en precisión original.
- Soporte de decodificación determinista (greedy, temperature=0) y generación estocástica según los ajustes sugeridos upstream.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no detalladas; las pruebas incluyen cadenas JSON únicamente en coreano.

## Casos de uso

- Traducción de documentos con imágenes: el modelo acepta entradas image-text-to-text, por lo que puede traducir texto incrustado en capturas, escaneos o material gráfico, manteniendo los módulos de visión sin cuantizar.
- Localización de contenidos con salida JSON: útil para pipelines que necesitan pares clave-valor traducidos y validables por máquina, ya que las pruebas confirman preservación de sintaxis, claves y marcadores de posición.
- Despliegue en infraestructura AMD Instinct: el checkpoint está pensado para vLLM sobre ROCm con AITER, lo que permite servir traducción en clústeres MI355X con menor huella de memoria que el BF16.
- Servicio de traducción de alto throughput: con batching C8 el autor midió 1037,5 tokens de salida por segundo frente a 803,6 en BF16, adecuado para APIs de traducción con varias peticiones concurrentes.
- Prototipado e investigación en cuantización: el repo incluye informe de cuantización, checksums y resultados de validación, lo que lo hace útil para estudiar el impacto de MXFP4 W4A4 en modelos multimodales.
- Traducción con razonamiento desactivable: al poder fijar `enable_thinking=false`, se puede usar en flujos de producción donde se prioriza latencia y formato estricto sobre razonamiento explícito.
- Evaluación comparativa BF16 frente a MXFP4: los scripts y resultados permiten reproducir comparaciones de calidad y velocidad en el mismo hardware antes de adoptar la variante cuantizada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, BLEU, COMET, etc.) en la información disponible. El autor advierte explícitamente que su suite de 18 casos construidos no es un benchmark de calidad de traducción ni una evaluación humana.

Los únicos datos medidos son de throughput en AMD Instinct MI355X (TP1, vLLM 0.33.0+rocm100), mediana de dos observaciones cortas tras warmup, con longitudes de salida reales y EOS:

| Batch del motor | BF16 (tokens/s de salida) | MXFP4 (tokens/s de salida) | Ratio |
|---|---:|---:|---:|
| C1 | 197,2 | 248,5 | 1,26x |
| C8 | 803,6 | 1037,5 | 1,29x |

El autor aclara que estos datos no establecen una aceleración general ni un SLA de producción, y que TraceLens subregistró la reproducción de grafos, por lo que no se hace ninguna afirmación de eficiencia por capa.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint cuantizado pesa 9,14 GB en safetensors; con escalas y overhead de runtime, el autor configuró `--gpu-memory-utilization 0.80` en una MI355X, pero no publica una cifra exacta de VRAM mínima.
- GPU recomendadas: AMD Instinct MI355X es el único hardware validado por el autor. No hay validación publicada en otras GPU AMD ni en NVIDIA.
- GPU de consumo: no disponible; no se ha probado en RTX 4090, RX 7900 u otras tarjetas consumer, y el kernel AITER MXFP4 está orientado a Instinct.
- Opciones de despliegue: vLLM 0.33.0+rocm100 con la imagen fijada `docker.io/vllm/vllm-openai-rocm@sha256:4fcd39b758b660c4e9c345c021e2ea8f0ccdb31e3c32507d676cc3005ae83fba` más `runtime_patch.py`, con `VLLM_ROCM_USE_AITER=1`. No se documenta soporte para llama.cpp, Ollama ni TGI.
- Parámetros de servicio usados en las pruebas: `--tensor-parallel-size 1 --dtype auto --max-model-len 4096 --max-num-batched-tokens 8192 --max-num-seqs 16 --enable-prefix-caching --enable-chunked-prefill --language-model-only`.
- Latencia y throughput: ver la tabla de la sección anterior; son mediciones cortas, no un SLA.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Hardware validado |
|---|---|---|---|---|---|
| Index-Translate-9B-MXFP4 (esta ficha) | 6,19 B según safetensors | no disponible (probado a 4096) | MXFP4 W4A4, precisión mixta | Apache-2.0 | AMD MI355X con vLLM/ROCm |
| IndexTeam/Index-Translate-9B (base) | no disponible en la información | no disponible | BF16 original (19,3 GB) | Apache-2.0 | no disponible |
| Otras variantes cuantizadas del mismo modelo base | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks que permitan comparar calidad frente a alternativas de la misma categoría; la comparación disponible se limita al par BF16/MXFP4 del propio modelo.

## Limitaciones y advertencias

- La cuantización MXFP4 puede alterar el fraseo y el significado de las traducciones; el autor recomienda validar con datos representativos antes de desplegar.
- La suite de validación son 18 casos construidos y no constituye una evaluación humana de calidad de traducción ni una garantía de contexto largo.
- Las métricas por caracteres excluyen JSON y pueden no detectar errores de idioma o de significado.
- El contexto máximo upstream no fue validado; las pruebas se limitaron a 4096 tokens.
- El modelo requiere un parche de compatibilidad (`runtime_patch.py`) sobre vLLM estándar; sin él, el kernel AITER MXFP4 falla con entradas 3D. El autor indica que es un arreglo de compatibilidad, no una optimización de rendimiento demostrada.
- Solo hay validación publicada en AMD Instinct MI355X; el comportamiento en otro hardware es desconocido.
- No se detallan sesgos conocidos ni idiomas soportados; las pruebas de JSON solo cubren coreano.
- Riesgo de alucinación: no cuantificado en la información disponible.
- Licencia Apache-2.0 permite uso comercial, pero se recomienda revisar los ficheros de licencia del modelo base, que el autor indica que se conservan.
- El modelo está marcado como experimental y el repo tiene muy poca adopción (35 descargas, 0 likes), por lo que carece de validación independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jackhan-amd/Index-Translate-9B-MXFP4
- Modelo base: https://huggingface.co/IndexTeam/Index-Translate-9B
- Revisión original del modelo base: https://huggingface.co/IndexTeam/Index-Translate-9B/tree/4e06279e62352dab96bbeb6fa0579bca5e822d75
- Imagen de runtime vLLM ROCm fijada: docker.io/vllm/vllm-openai-rocm@sha256:4fcd39b758b660c4e9c345c021e2ea8f0ccdb31e3c32507d676cc3005ae83fba
- Ficheros de validación citados en la model card: `quantization_report.json`, `validation_results.json`, `validation_smoke.json`, `runtime_patch.py` (incluidos en el repo)
- Papers, blogs o demos adicionales: no disponible en la información proporcionada.
