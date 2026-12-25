# leonsarmiento/Uni-Merge-Qwen3.5-4B-DomainMix-16in1-8bit-mtp-mlx

## Resumen
Este repositorio contiene una cuantización uniforme en 8 bits para MLX de inclusionAI/Uni-Merge-Qwen3.5-4B-DomainMix-16in1, un modelo multimodal de 4B parámetros obtenido mediante una fusión sin entrenamiento (CADS-Flow) de 16 especialistas de dominio derivados de Qwen/Qwen3.5-4B: diez generalistas y seis verticales (código 3D, razonamiento destilado, OCR de documentos, extracción, razonamiento espacial, medicina, comercio electrónico, portugués y lenguas africanas). El checkpoint añade las cabezas Multi-Token Prediction (MTP) originales de Qwen en bf16, lo que habilita decodificación especulativa nativa en el motor oMLX.

La arquitectura qwen3_5 (Qwen3_5ForConditionalGeneration) es híbrida densa: 32 capas, con 24 de atención lineal Gated-DeltaNet y 8 de atención completa (full_attention_interval: 4), hidden 2560, 16 cabezas de consulta y 4 KV, head_dim 256, vocabulario de 248.320 tokens, 262K de contexto, embeddings atados y torre de visión preservada para imagen y vídeo.

Su relevancia es doble: por un lado, aplica una cuantización 8-bit afín con group_size 64 que reduce el peso a 5,07 GB (8,699 bpw) manteniendo la torre de visión operativa; por otro, la licencia heredada de uno de los expertos fusionados (llamaindex/OCRia-1, ocria-1-license con restricciones OpenRAIL-M) limita el uso comercial, a diferencia de los hermanos 9B y 2B, que son permisivos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | híbrida densa tipo transformer con atención lineal Gated-DeltaNet y atención completa (qwen3_5, Qwen3_5ForConditionalGeneration) |
| Parametros totales | 4B (según nomenclatura del modelo base) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 262K tokens |
| Tipos de cuantizacion | 8-bit afín uniforme, group_size 64; normas en bf16; cabezas MTP en bf16 sin cuantizar |
| Idiomas soportados | no disponibles (el modelo base incluye variantes para portugués y lenguas africanas, sin lista explícita) |
| Licencia | ocria-1-license (other; hereda restricciones OpenRAIL-M) |
| Formato de pesos | safetensors (MLX), 1 shard, 5,07 GB, 8,699 bpw |

## Arquitectura y entrenamiento
El modelo base es una fusión CADS-Flow sin entrenamiento adicional que combina 16 especialistas fine-tuned a partir de Qwen/Qwen3.5-4B, cada uno orientado a un dominio concreto (código 3D, razonamiento destilado, instrucciones generales, OCR documental, extracción estructurada, razonamiento espacial, medicina, e-commerce, portugués y lenguas africanas). Al ser una fusión de pesos, no hay un corpus de entrenamiento nuevo, ni RLHF ni DPO adicional en esta etapa.

La arquitectura conserva las 32 capas con patrón mixto (24 Gated-DeltaNet más 8 capas de atención completa cada cuatro capas), hidden 2560, 16 cabezas de consulta y 4 KV con head_dim 256, gate de salida de atención, vocabulario de 248.320 tokens, embeddings atados y torre de visión para imagen y vídeo. Esta versión cuantiza todas las capas lineales, proyecciones Gated-DeltaNet, MLP, embed_tokens atados y torre de visión en 8 bits afín con group_size 64, dejando normas en bf16. Las 15 cabezas MTP (7 RMSNorm con offset +1,0, fc.weight y 7 capas lineales) se injertan bit-exactas desde el fine-tune en bf16, sin entradas de cuantización por tensor, con text_config.mtp_num_hidden_layers: 1 y mtp_use_dedicated_embeddings: false; Qwen sirve la arquitectura con --speculative-config '{"method":"qwen3_next_mtp","num_speculative_tokens":2}'.

## Capacidades
- Generación de texto multimodal (image-text-to-text) con torre de visión preservada para imágenes y vídeo.
- Razonamiento y matemáticas: el autor reporta MATH-500 79,0 y GSM8K 94,0 sobre el modelo base fusionado.
- Conocimiento general: MMLU 83,0 reportado por la fusión.
- OCR y extracción documental (olmOCR-Bench 47,89), razonamiento espacial (EmbSpatial 79,60, ZoomBench 50,95) y dominio e-commerce en chino (Chinese-EcomQA 79,19).
- Modo thinking controlable mediante el toggle enable_thinking del chat template; el modelo base documenta parsers qwen3 y qwen3_coder para razonamiento y tool calling.
- Multilingüismo parcial: la fusión incluye expertos para portugués y lenguas africanas, sin lista completa de idiomas publicada.
- Soporte de decodificación especulativa mediante cabezas MTP nativas en oMLX.
- Soporte de tool calling y función calling a través de los parsers qwen3_coder (no declarados en config.json; han de configurarse en el servidor).

## Casos de uso
- Atención al cliente multimodal: el modelo gestiona conversaciones con imágenes adjuntas (capturas, facturas, fotos de productos) gracias a la torre de visión y a una ventana de 262K tokens que permite usuarios con historiales extensos.
- Digitalización y OCR de documentos: procesamiento de facturas, formularios y PDFs escaneados con extracción estructurada, apoyándose en el experto OCRia-1 fusionado (olmOCR-Bench 47,89) y en la cuantización 8-bit que permite despliegue local en Mac.
- Asistente de razonamiento local con modo thinking: consultas matemáticas y de conocimiento general (MATH-500 79,0, MMLU 83,0) servidas en un Apple Silicon con 8,68 GB de pico de memoria, útil para equipos pequeños o prototipado offline.
- Generación de código asistida en flujos con parser qwen3_coder: integrable en entornos de desarrollo locales para autocompletado y explicación con llamadas a herramientas, usando el modo thinking preciso (temperature 0,6).
- Razonamiento espacial y visión para robótica doméstica o análisis de planos: aprovecha las métricas EmbSpatial y ZoomBench para responder preguntas sobre disposición de objetos y detalles ampliados en imágenes.
- Soporte en portugués y lenguas africanas: la fusión incorpora expertos para estos idiomas, útil para organizaciones que trabajan en mercados lusófonos o africanos con despliegue local.
- Extracción e-commerce y análisis de catálogo: el experto Chinese-EcomQA facilita consultas en chino sobre productos, precios y atributos a partir de imágenes y texto.
- Validación de pipelines de decodificación especulativa: como referencia técnica para evaluar el impacto de MTP nativo en oMLX (586,4 tok/s de prefill, 85,0 tok/s de decode en contexto de código Python, PP16384/TG128).

## Benchmarks y rendimiento

Los benchmarks del modelo base fusionado reportados por el autor (campos heredados de inclusionAI, no medidos sobre esta cuantización):

| Benchmark | Base Qwen3.5-4B | Uni-Merge-Qwen3.5-4B-DomainMix-16in1 |
|---|---:|---:|
| MATH-500 | 50,4 | 79,0 |
| MMLU | 57,0 | 83,0 |
| GSM8K | 75,4 | 94,0 |
| MMMU | 40,4 | 56,3 |
| EmbSpatial | 68,60 | 79,60 |
| Chinese-EcomQA | 72,25 | 79,19 |
| ZoomBench | 46,56 | 50,95 |
| olmOCR-Bench | 44,51 | 47,89 |
| Retención Common-8 | 100% (referencia) | 110,62% |

Rendimiento medido por el autor de la cuantización en oMLX (Engine Auto, contexto Code Python, petición única, PP16384/TG128):

| Métrica | Valor |
|---|---:|
| Time to first token | 27,94 s |
| Time per output token | 11,86 ms |
| Prefill | 586,4 tok/s |
| Decode | 85,0 tok/s |
| End-to-end | 29,45 s |
| Throughput | 560,6 tok/s |
| Pico de memoria MLX | 8,68 GB |

## Requisitos de hardware
- Pico de memoria MLX medido: 8,68 GB; tamaño del checkpoint en disco: 5,07 GB (8-bit, 1 shard).
- Entorno de destino: Apple Silicon con oMLX (obligatorio para las cabezas MTP). LM Studio carga el checkpoint pero ignora las cabezas MTP y pierde la aceleración especulativa.
- No hay datos publicados de despliegue en GPU NVIDIA; los formatos GGUF/AWQ/GPTQ no están disponibles en este repositorio.
- Con 2560 de dimensión oculta y 262K de contexto, la formulación híbrida Gated-DeltaNet reduce el coste del KV cache frente a atención completa, pero la memoria final depende de la longitud real del contexto y del uso de TurboQuant KV cache (que el autor recomienda desactivar si se usan MTP).
- Latencia documentada en el hardware de referencia: 27,94 s hasta el primer token con prefill de 16.384 tokens; 11,86 ms por token generado.
- Comparación con el hermano 9B: 333,4 tok/s prefill y 92,3 tok/s decode con 12,41 GB de pico, útil para dimensionar recursos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (leonsarmiento) | 4B | 262K | ocria-1-license (OpenRAIL-M) | MLX safetensors 8-bit | Hugging Face, 0 descargas al cierre |
| inclusionAI/Uni-Merge-Qwen3.5-4B-DomainMix-16in1 | 4B | 262K | other (OCRia-1) | safetensors | Hugging Face |
| inclusionAI/Uni-Merge-Qwen3.5-9B-DomainMix-16in1 | 9B | no disponible | permisiva | safetensors | Hugging Face |
| Qwen/Qwen3.5-4B | 4B | 262K | Apache-2.0 | safetensors | Hugging Face |

## Limitaciones y advertencias
- Licencia no comercial sin condiciones: el checkpoint hereda la licencia ocria-1-license con restricciones OpenRAIL-M del experto llamaindex/OCRia-1; no es Apache-2.0. Los hermanos 9B y 2B sí son permisivos.
- Dependencia de oMLX: las cabezas MTP solo se ejecutan en ese motor; el checkpoint no funciona plenamente en LM Studio pese a cargar.
- La cuantización 8-bit introduce una degradación potencial respecto al modelo bf16 original; no hay mediciones publicadas de esta pérdida concreta sobre los benchmarks.
- El config.json del merge no declara parsers de razonamiento ni de tool calling; hay que configurar qwen3 y qwen3_coder en el servidor, con riesgo de errores si se omiten.
- El modelo base es una fusión sin entrenamiento posterior: puede heredar sesgos y alucinaciones de cualquiera de los 16 especialistas, sin correcciones de RLHF específicas.
- La lista de idiomas soportados no está publicada; el multilingüismo es heterogéneo según el experto dominante en cada consulta.
- El campo de descargas y likes indica 0 al cierre de registro, por lo que esta versión no cuenta con validación comunitaria ni reportes de terceros.
- Repositorio con tamaño declarado de 0,0 GB frente a 5,07 GB detallados en la model card: discrepancia que conviene verificar antes de descargar.
- El contexto de 262K no está respaldado por pruebas de longitud larga publicadas para esta cuantización.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/leonsarmiento/Uni-Merge-Qwen3.5-4B-DomainMix-16in1-8bit-mtp-mlx
- Modelo base fusionado: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-4B-DomainMix-16in1
- Modelo base original: https://huggingface.co/Qwen/Qwen3.5-4B
- Licencia de referencia: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-4B-DomainMix-16in1#acknowledgements--license
- Hermano 9B: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-9B-DomainMix-16in1
- Cuantización 9B: https://huggingface.co/leonsarmiento/Uni-Merge-Qwen3.5-9B-DomainMix-16in1-8bit-mtp-mlx
