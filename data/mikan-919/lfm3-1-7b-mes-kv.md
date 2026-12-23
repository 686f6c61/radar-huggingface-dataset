# mikan-919/LFM3-1.7B-MES-KV

## Resumen

LFM3-1.7B-MES-KV es un fine-tune del modelo LiquidAI/LFM3-1.7B (1.729.588.352 parámetros) publicado por el usuario mikan-919 en Hugging Face. Su propuesta principal es convertir las 6 capas de atención global completa del modelo base (capas 2, 6, 10, 14, 18 y 22) en un mecanismo de memoria constante denominado MES-KV, de modo que todo el modelo opera con un estado de caché KV de tamaño fijo (O(1)) en lugar de crecer linealmente con la longitud del contexto. El resto de capas (13 Gated ShortConv y 5 SWA-256) se mantienen sin cambios, de forma que la arquitectura híbrida resultante elimina por completo el crecimiento del KV-cache.

El modelo se distribuye en formato safetensors con código personalizado (`trust_remote_code=True`) y está pensado para generación de texto con razonamiento, tool calling y conversación en inglés y japonés. Su relevancia radica en que permite contextos muy largos (hasta 128K tokens en las evaluaciones del autor) con un consumo de VRAM plano, lo que lo hace atractivo para despliegues en GPU de consumo como una RTX 5060 Ti de 16 GB.

La licencia es `lfm-open-license-1.0` (etiquetada como `other` en el Hub), heredada del modelo base de LiquidAI. El repositorio ocupa 3,5 GB y cuenta con 261 descargas y 2 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido de LiquidAI (13 Gated ShortConv, 5 SWA-256 y 6 capas globales convertidas a MES-KV) |
| Parametros totales | 1.729.588.352 (1,73B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 128K tokens evaluados por el autor; el modelo base no especifica ventana nativa en la informacion disponible |
| Tipos de cuantizacion | BF16 (el checkpoint se distribuye en safetensors; no se documentan otras cuantizaciones) |
| Idiomas soportados | Ingles y japones (en, ja) |
| Licencia | lfm-open-license-1.0 (etiquetada como `other` en el Hub) |
| Formato de pesos | safetensors (con `custom_code`, requiere `trust_remote_code=True`) |
| Modelo base | LiquidAI/LFM3-1.7B |
| Tamano del repositorio | 3,5 GB |
| Libreria | transformers |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo parte de LiquidAI/LFM3-1.7B, una arquitectura híbrida que combina capas Gated ShortConv (13 capas), capas de atención de ventana deslizante SWA-256 (5 capas) y capas de atención global completa (6 capas: 2, 6, 10, 14, 18 y 22). El fine-tune sustituye estas últimas por un mecanismo MES-KV con parámetros `W_loc=256`, `chunk_sz=256`, `bank_cap=256` y `tau=0.85`, de forma que el estado de memoria global queda acotado a un número fijo de slots (banco de 256 entradas por defecto) independientemente de la longitud de la secuencia. El autor documenta que el banco es elástico en tiempo de inferencia: puede ampliarse a 512 o 1024 slots sin reentrenamiento mediante `--bank-cap` o `config.mes_bank_cap`, porque las claves del banco usan NoPE + QAKS y la agregación Union-LSE no depende del tamaño del banco.

El entrenamiento consistió en una destilación en una sola GPU desde el modelo base en BF16, según el informe técnico publicado en Zenodo (DOI 10.5281/zenodo.25472883). No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. La innovación técnica destacable es la eliminación del crecimiento O(T) del KV-cache: el autor reporta un estado de 75,43 MiB en transformers (90,13 MiB en su runtime Galois) y una VRAM viva plana de 4.626,6 MiB en una RTX 5060 Ti de 16 GB, frente a los 12,44 a 151,89 MiB de caché del modelo base entre 1K y 32K tokens. También se menciona una implementación CUDA con `cublasGemmStridedBatchedEx` en BF16 Tensor Cores y commit exacto en FP32 de chunks sucios, que acelera la evaluación de 64K y 128K con `M=1024` en un factor 1,53x (de 491,8 s a 320,5 s).

## Capacidades

- Generación de texto conversacional en inglés y japonés con soporte de plantilla de chat (`apply_chat_template`).
- Modo de razonamiento activable mediante `enable_thinking=True` (etiquetas think).
- Razonamiento matemático y resolución de problemas tipo GSM8K en modo thinking.
- Seguimiento de instrucciones verificables (evaluado con IFEval).
- Tool calling y function calling, con evaluación específica de llamada y abstención en inglés y japonés.
- Comportamiento agéntico multi-paso con paridad exacta respecto al modelo base en la evaluación del autor.
- Recuperación de información tipo passkey a 2K y 4K tokens con precisión del 100% (8/8 en 8 profundidades).
- Memoria constante O(1) en inferencia, con estado fijo independiente de la longitud de contexto.
- Capacidad elástica de banco en test time (256, 512, 1024 slots) sin reentrenamiento.
- Servidor compatible con OpenAI (`/v1/chat/completions`, `reasoning_content`, `tool_calls`) mediante el runtime Galois del autor.
- Reutilización de estado multi-turno mediante `SessionPrefixCache` O(1) en el runtime Galois.

## Casos de uso

- Atención al cliente multi-turno en japonés e inglés: el modelo mantiene conversaciones largas con estado KV fijo, lo que permite sesiones extensas sin que la VRAM crezca con el número de turnos. Adecuado para despliegues en GPU de consumo donde el coste de memoria es crítico.
- Procesamiento de documentos largos con RAG: con `bank_cap` ampliado a 512 o 1024 slots, el modelo alcanza el 100% en NIAH multi-atributo de 1K a 128K según el autor, lo que lo hace utilizable para resúmenes y preguntas sobre contratos, informes o manuales extensos.
- Asistentes con tool calling en producción: la evaluación de agentic tool-calling reporta 95% global, 93,75% de llamada correcta y 100% de abstención, con paridad exacta frente al modelo base. Puede integrarse en pipelines que requieran invocar APIs externas.
- Generación de código asistida en entornos con memoria limitada: el modelo soporta razonamiento en modo thinking y puede ejecutarse en una GPU de 16 GB con VRAM plana, lo que facilita su despliegue en estaciones de trabajo de desarrollo.
- Razonamiento matemático en modo thinking: útil para tutores automáticos o verificación de ejercicios, con un 57,5% de exact match en GSM8K (n=40) y un 62,5% de cierres correctos de etiquetas think.
- Servidor OpenAI-compatible para prototipado de agentes: el runtime Galois expone `/v1/chat/completions` con `reasoning_content` y `tool_calls`, lo que permite sustituir modelos comerciales en pruebas de integración sin cambiar el cliente.
- Evaluación de seguimiento de instrucciones en japonés: IFEval reporta 64% de prompt strict y 69,74% de instruction strict, adecuado para tareas de formateo y restricciones de salida en entornos japoneses.
- Investigación sobre mecanismos de memoria constante: el checkpoint y el informe técnico permiten reproducir y comparar el comportamiento de MES-KV frente a atención completa en tareas de recuperación y perplejidad.

## Benchmarks y rendimiento

Los datos provienen de la model card del autor y comparan el checkpoint MES-KV en BF16 con el modelo base LiquidAI/LFM3-1.7B en BF16.

| Eje | Metrica | LFM3-1.7B (BF16, O(T) KV) | LFM3-1.7B-MES-KV (BF16, O(1)) | Delta |
|---|---|---|---|---|
| Perplejidad held-out (JA+EN+Code+Math) | 2K NLL / PPL | 2,52694 / 12,5152 | 2,51197 / 12,3291 | -0,01497 nats (-0,1860 PPL) |
| Perplejidad contexto largo | 8K NLL / PPL | 2,51439 / 12,3591 | 2,50450 / 12,2375 | -0,00989 nats (-0,1216 PPL) |
| openai/gsm8k (n=40, thinking) | Exact Match / cierre think | 57,50% / 57,50% | 57,50% / 62,50% | 0,00 pt / +5,00 pt |
| google/IFEval (n=50) | Prompt strict / Inst strict | 64,00% / 67,11% | 64,00% / 69,74% | 0,00 pt / +2,63 pt |
| Agentic tool-calling (n=20, EN/JA) | Overall / Call / Abstention | 95,00% / 93,75% / 100,00% | 95,00% / 93,75% / 100,00% | 0,00 pt (paridad exacta) |
| Single-needle passkey (2K y 4K, 8 profundidades) | Exact passkey accuracy | 100,0% (8/8, 8/8) | 100,0% (8/8, 8/8) | 0,00 pt |
| Estado y VRAM viva (1K a 32K) | Cache / VRAM viva | 12,44 a 151,89 MiB (O(T)) | 75,43 MiB (HF) / 90,13 MiB (Galois), 4.626,6 MiB plana | +0,0 MiB (34,11x menor a 256K) |

Resultados adicionales reportados por el autor:

| Escenario | Resultado |
|---|---|
| NIAH multi-atributo conversacional (1K-16K, `bank_cap=256`) | 40%-60% |
| NIAH multi-atributo conversacional (32K, `bank_cap=256`) | 20% |
| OpenAI MRCR (4K-128K, 2-needle), copia literal | 0,50%-3,23% (suelo rate-distortion) |
| MRCR 32K-64K, velocidad CUDA stream-pooled | 8,0x mas rapido que Full-KV (19,0 s vs 151,8 s) |
| MRCR 128K, VRAM viva | 5.139 MiB plana, 34 s |
| NIAH multi-atributo con `bank_cap=512` (1K-32K) | 30/30 (100,0%) |
| NIAH extendido con `bank_cap=1024` (1K-128K, hasta 101.709 tok) | 40/40 (100,0%) |
| Aceleracion BF16 Tensor-Core en 64K+128K con M=1024 | 1,53x (491,8 s a 320,5 s) |

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: el modelo pesa 1,73B parámetros, lo que supone aproximadamente 3,46 GB solo de pesos; con el estado MES-KV de 90,13 MiB (Galois) o 75,43 MiB (transformers) y overhead de activaciones, el autor reporta 4.626,6 MiB de VRAM viva plana en una RTX 5060 Ti de 16 GB para `bank_cap=256`, 4.960,6 MiB para `bank_cap=512` y 5.082,6 MiB para `bank_cap=1024`.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM en BF16; el autor valida en RTX 5060 Ti de 16 GB. No se documentan pruebas en A100, H100 ni RTX 4090 en la información disponible.
- Cabe en GPU de consumo: sí, en tarjetas de 8 GB o más en BF16; el checkpoint no se distribuye en cuantizaciones GGUF o int8 en la información disponible.
- Opciones de despliegue: transformers con `trust_remote_code=True` y `device_map="cuda"`; runtime nativo Galois (`galois lfm info | run | chat | serve | bench`) con servidor HTTP/1.1 + SSE compatible con OpenAI. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: el autor reporta 19,0 s para 32K-64K frente a 151,8 s de Full-KV en MRCR (8,0x más rápido) y 34 s para 128K con VRAM plana de 5.139 MiB. No se publican tokens por segundo en la información disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Memoria KV | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM3-1.7B-MES-KV | 1,73B | Hasta 128K evaluados | O(1), 90,13 MiB (Galois) | lfm-open-license-1.0 | Hugging Face, runtime Galois |
| LiquidAI/LFM3-1.7B (base) | 1,73B | No especificado en la informacion disponible | O(T), 12,44 a 151,89 MiB entre 1K y 32K | lfm-open-license-1.0 | Hugging Face |
| Alternativas de 1,7B con atencion completa | No disponible | No disponible | O(T) | No disponible | No disponible |

La comparación directa disponible es únicamente con el modelo base LiquidAI/LFM3-1.7B, del que este checkpoint es un fine-tune. El autor reporta paridad o mejora en perplejidad, GSM8K, IFEval, tool calling y passkey, con la ventaja de memoria constante. No se proporcionan datos de otros modelos de tamaño comparable en la información disponible.

## Limitaciones y advertencias

- En NIAH multi-atributo conversacional con `bank_cap=256` y `enable_thinking=false`, el modelo obtiene entre 40% y 60% en 1K-16K y 20% en 32K, frente a la retención exacta del KV O(T). Para búsquedas numéricas exactas sobre documentos largos, el autor recomienda ampliar `mes_kv_bank_cap` o combinar con tool-use o RAG.
- En OpenAI MRCR (4K-128K, 2-needle), la copia literal de pasajes de 350-500 tokens cae al suelo rate-distortion (0,50%-3,23%) porque un pasaje supera el `bank_cap=256`; no es adecuado para copia verbatim de párrafos largos.
- El modelo base de 1,7B con Full-KV muestra intercambio ordinal del último needle del 100% en 4K-8K (4,23% oficial frente a 98,59% de recall any-needle) y colapso al 0,00% en 32K-64K, según el autor; conviene tenerlo en cuenta al interpretar comparativas.
- Riesgo de alucinación inherente a modelos de 1,7B; no se documentan evaluaciones de factualidad en la información disponible.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Idiomas soportados limitados a inglés y japonés; no se garantiza rendimiento en castellano ni en otros idiomas.
- Restricciones de licencia: `lfm-open-license-1.0` (etiquetada como `other`); deben revisarse los términos del archivo LICENSE del repositorio antes de uso comercial, ya que la información disponible no detalla las condiciones.
- Requiere `trust_remote_code=True` en transformers, lo que implica ejecutar código personalizado del repositorio; conviene auditar el código antes de desplegarlo en producción.
- El checkpoint se distribuye únicamente en BF16 safetensors; no hay cuantizaciones oficiales GGUF o int8 en la información disponible, lo que limita el despliegue en GPUs con menos de 8 GB.
- El modo thinking debe activarse explícitamente (`enable_thinking=True`); con `enable_thinking=false` el rendimiento en tareas de recuperación multi-atributo cae notablemente según el autor.

## Enlaces

- Hugging Face: https://huggingface.co/mikan-919/LFM3-1.7B-MES-KV
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Informe técnico Zenodo: https://doi.org/10.5281/zenodo.25472883
- Paper MES-KV Zenodo: https://doi.org/10.5281/zenodo.25060605
- Repositorio Project Galois: https://github.com/mikan-919/galois
