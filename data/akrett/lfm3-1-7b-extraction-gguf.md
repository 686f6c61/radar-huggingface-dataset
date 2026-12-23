# akrett/LFM3-1.7B-extraction-GGUF

## Resumen

LFM3-1.7B-extraction-GGUF es una conversión a formato GGUF del modelo akrett/LFM3-1.7B-extraction, un fine-tune mediante LoRA SFT de una época sobre LiquidAI/LFM3-1.7B, entrenado con el dataset LiquidAI/structured-extraction. Su propósito es la extracción estructurada de información: convertir texto no estructurado en JSON válido conforme a un esquema, con un enfoque claro en despliegue en el borde (edge) y en placas ARM64 de recursos limitados como el Arduino UNO Q de 4 GB.

El modelo cuenta con aproximadamente 1.728 millones de parámetros (1.7B) y está disponible en cuantizaciones f16, Q8_0 y Q4_K_M para llama.cpp. Soporta 16 idiomas, incluyendo español, inglés, árabe, chino, francés, alemán, italiano, japonés, coreano, portugués, vietnamita, tailandés, indonesio, hindi, ruso y polaco. La versión Q4_K_M ocupa 1.10 GB y, según las mediciones del autor, mantiene un 100% de JSON válido y un 100% de exact match en el conjunto de evaluación test_unseen de 20 tipos de documento.

Su relevancia radica en que demuestra que un modelo de 1.7B cuantizado a 4 bits puede ejecutarse en CPU de una placa embebida de 4 GB con ~1.55 GB de RSS a contexto 4096, ofreciendo extracción estructurada fiable sin GPU. Está publicado bajo licencia LFM 1.0 (lfm1.0) y requiere llama.cpp >= v0.8.0 (build b11940+) con soporte nativo de lfm3.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base LFM3-1.7B de LiquidAI; familia LFM, detalles de arquitectura no especificados en la informacion disponible) |
| Parametros totales | 1.728.801.600 (~1.7B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 4096 tokens (contexto de evaluacion y servidor recomendado; contexto nativo maximo no disponible) |
| Tipos de cuantizacion | f16, Q8_0, Q4_K_M |
| Idiomas soportados | en, ar, zh, fr, de, it, ja, ko, pt, es, vi, th, id, hi, ru, pl (16 idiomas) |
| Licencia | lfm1.0 (license: other, license_name: lfm1.0) |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo es una conversión GGUF de akrett/LFM3-1.7B-extraction, que a su vez es un fine-tune LoRA SFT de 1 época sobre el modelo base LiquidAI/LFM3-1.7B, entrenado con el dataset LiquidAI/structured-extraction. No se dispone en la información proporcionada de detalles sobre la arquitectura interna del modelo base (tipo de transformer, mecanismos de atención, etc.), ni del número de tokens de entrenamiento, composición del dataset o si se aplicó RLHF/DPO.

La innovación destacable es la especialización en extracción estructurada: el modelo fue ajustado en modo no-razonamiento (enable_thinking=False), de modo que genera JSON directamente en lugar de bloques de etiquetas think. La conversión GGUF está optimizada para llama.cpp con soporte nativo lfm3, Apple Silicon Metal y placas ARM64 Linux como el Arduino UNO Q. El autor indica que futuras ejecuciones con más épocas actualizarán main y añadirán nuevas etiquetas de release (v2.0, etc.).

## Capacidades

- Generación de texto y extracción estructurada de información a JSON conforme a esquemas.
- Salida de JSON válido con decodificación restringida por JSON Schema (response_format con json_schema strict en llama-server).
- Modo no-razonamiento: genera JSON directo sin bloques de etiquetas think cuando se pasa --reasoning off --no-reasoning-preserve.
- Capacidad multilingüe en 16 idiomas (español, inglés, árabe, chino, francés, alemán, italiano, japonés, coreano, portugués, vietnamita, tailandés, indonesio, hindi, ruso y polaco).
- Compatibilidad con endpoints OpenAI (endpoints_compatible, ruta /v1/chat/completions).
- Ejecución en CPU en placas ARM64 de recursos limitados (Arduino UNO Q de 4 GB) y en Apple Silicon Metal.
- Soporte de reutilización de prefijo KV (--cache-prompt) para extracciones repetidas con system prompt compartido.
- No se mencionan capacidades de visión, audio, tool calling ni razonamiento multi-paso en la información disponible.

## Casos de uso

- Extracción de campos desde documentos en el borde: el modelo convierte texto no estructurado en JSON conforme a un esquema, ejecutándose en CPU de placas ARM64 de 4 GB con Q4_K_M (~1.55 GB RSS a ctx=4096), lo que permite procesar documentos localmente sin GPU ni nube.
- Servidor local de extracción con JSON Schema: usando llama-server con --jinja y response_format json_schema strict, se garantiza salida JSON válida para integrarla en pipelines de ingesta de datos.
- Digitalización de formularios y facturas en dispositivos embebidos: con 16 idiomas soportados y 100% de JSON válido en test_unseen, es adecuado para extraer campos de documentos multilingües en entornos de bajo consumo.
- Procesamiento por lotes con reutilización de prefijo: al mantener --cache-prompt activado, el prefijo KV del system prompt compartido se reutiliza entre extracciones repetidas, reduciendo el coste de prefill en lotes de documentos del mismo tipo.
- Integración en aplicaciones de escritorio en Apple Silicon: con cuantización Q8_0 o f16 y Metal, el modelo alcanza 76.2 y 43.3 t/s de generación respectivamente en un M2 Pro, adecuado para extracción interactiva en local.
- Clasificación y normalización de datos en pipelines ETL: la salida JSON estricta permite alimentar directamente bases de datos o APIs sin post-procesado heurístico, con 99.6-100% de precisión de campos según la cuantización.
- Prototipado de agentes de extracción en entornos sin GPU: al ser compatible con endpoints OpenAI, puede sustituir a APIs en la nube durante desarrollo y pruebas en hardware de bajo coste.

## Benchmarks y rendimiento

Evaluación con llama.cpp (build b1b70d90 / 12359) en Apple M2 Pro (16 GB memoria unificada, Metal), sobre 20 tipos de documento no vistos (LiquidAI/structured-extraction, test_unseen, seed=42, ctx=4096, temperature=0.0, repeat_penalty=1.1):

| Archivo | Tamano | RSS servidor (ctx=4096) | pp512 (t/s) | tg128 (t/s) | JSON valido | Precision campos | Exact match |
|---|---|---|---|---|---|---|---|
| LFM3-1.7B-extraction-f16.gguf | 3.47 GB (3.22 GiB) | 3.798 MB | 1.770,9 | 43,3 | 100,0% | 99,6% | 95,0% |
| LFM3-1.7B-extraction-Q8_0.gguf | 1.85 GB (1.71 GiB) | 2.151 MB | 1.444,8 | 76,2 | 100,0% | 100,0% | 100,0% |
| LFM3-1.7B-extraction-Q4_K_M.gguf | 1.10 GB (1.02 GiB) | 1.553 MB | 1.362,5 | 111,4 | 100,0% | 100,0% | 100,0% |

Mediciones en Arduino UNO Q de 4 GB (QRB2210, 4x Kryo-V2 CPU, Debian ARM64, llama.cpp 1.2.0-dev / b13638, ctx=2048, threads=4, greedy temp=0, --reasoning off) usando el modelo base LiquidAI/LFM3-1.7B-QAD-Q4_0.gguf (no re-medido aún en el Q4_K_M fine-tuneado):

- Modo CPU-only (-ngl 0 -t 4): 4,0-4,8 t/s de decodificación y 14,0-14,5 t/s de evaluación de prompt, con ~1,97 GiB de RSS pico a ctx=2048.
- Backends GPU/NPU no utilizables en llama.cpp b13638: Vulkan (Turnip Adreno 702) cayó a 0,26-0,74 t/s de prefill y falló con ggml_vulkan: device lost; OpenCL (FD702) no soportado; Hexagon (HTP) sin libcdsprpc.so en QRB2210.
- Decodificación especulativa ralentiza el modelo en Kryo-V2: borradores neuronales (DFlash2/DSpark) a 0,45x-0,48x respecto a base_cpu; n-grama simple (ngram-simple, ngram-map-k, ngram-cache) a 0,68x-0,82x.

## Requisitos de hardware

- VRAM/RAM para inferencia: f16 ~3.8 GB RSS, Q8_0 ~2.15 GB RSS, Q4_K_M ~1.55 GB RSS a ctx=4096 (mediciones en M2 Pro). En Arduino UNO Q, ~1.97 GiB pico a ctx=2048 con Q4_0 del modelo base.
- GPU recomendadas: Apple Silicon (M2 Pro probado, Metal); en placas embebidas QRB2210 se recomienda CPU-only. No hay datos de rendimiento en A100, H100 ni RTX 4090 en la información disponible.
- Cabe en consumer GPU: sí, con Q4_K_M (1.10 GB) o Q8_0 (1.85 GB) en cualquier GPU con >=2-4 GB de VRAM; f16 requiere ~3.5-4 GB.
- Placas embebidas: Arduino UNO Q de 4 GB con Q4_K_M (~1.55 GB RSS a ctx=4096, dejando ~2.4 GB para sistema y aplicación).
- Opciones de despliegue: llama.cpp (llama-cli, llama-server) >= v0.8.0 build b11940+ con soporte nativo lfm3; endpoints compatibles OpenAI en /v1/chat/completions.
- Latencia y throughput: M2 Pro Q4_K_M 111,4 t/s tg128 y 1.362,5 t/s pp512; Arduino UNO Q 4,0-4,8 t/s decode y 14,0-14,5 t/s prompt eval (modelo base Q4_0, ctx=2048).
- Configuración recomendada en borde: -ngl 0 -t 4, --cache-prompt activado, --reasoning off --no-reasoning-preserve.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM3-1.7B-extraction-GGUF (este) | ~1.7B | 4096 (eval) | 100% JSON valido, 100% exact match (Q4_K_M/Q8_0) en test_unseen | lfm1.0 | Hugging Face, GGUF para llama.cpp |
| Qwen3.5-0.8B-Q4_0 | ~0.8B | no disponible | ~8,5 t/s en Arduino UNO Q (según el autor) | no disponible | GGUF |
| LFM2-350M-Extract-GGUF | ~350M | no disponible | no disponible | no disponible | GGUF |
| LFM2.5-350M-QAD-Q4_0 | ~350M | no disponible | no disponible | no disponible | GGUF |

Los modelos de 350M y el Qwen3.5-0.8B se mencionan en la model card como alternativas para menor latencia en el Arduino UNO Q. No se dispone de datos comparativos de benchmarks entre ellos y este modelo en la información proporcionada.

## Limitaciones y advertencias

- El template de chat incluido por defecto activa enable_thinking=true, pero el modelo fue ajustado en modo no-razonamiento; es obligatorio pasar --reasoning off --no-reasoning-preserve para obtener JSON directo en lugar de bloques de etiquetas think.
- Requiere llama.cpp >= v0.8.0 (build b11940+) con soporte nativo lfm3; versiones anteriores no son compatibles.
- En Arduino UNO Q, los backends GPU/NPU (Vulkan, OpenCL, Hexagon) no son utilizables en llama.cpp b13638; solo CPU.
- La decodificación especulativa (borradores neuronales y n-grama) ralentiza el modelo en Kryo-V2 (0,45x-0,82x respecto a base_cpu).
- Los benchmarks de precisión (100% exact match) se basan en 20 tipos de documento de test_unseen; el rendimiento en dominios fuera de distribución no está verificado.
- Licencia lfm1.0 (license: other): es necesario revisar los términos del enlace de licencia para uso comercial; no se detallan restricciones en la información disponible.
- No se dispone de datos sobre sesgos, riesgo de alucinación, ni comportamiento en contextos superiores a 4096 tokens.
- Las mediciones en Arduino UNO Q se realizaron con el modelo base Q4_0, no con el Q4_K_M fine-tuneado; el rendimiento real del fine-tune en esa placa puede diferir.
- No se mencionan capacidades de tool calling, agentes, visión ni audio; el modelo está especializado en extracción estructurada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/akrett/LFM3-1.7B-extraction-GGUF
- Modelo base (fine-tune): https://huggingface.co/akrett/LFM3-1.7B-extraction
- Modelo base original: https://huggingface.co/LiquidAI/LFM3-1.7B
- Dataset de entrenamiento: https://huggingface.co/datasets/LiquidAI/structured-extraction
- Licencia LFM 1.0: https://huggingface.co/LiquidAI/LFM3-1.7B/blob/main/LICENSE
