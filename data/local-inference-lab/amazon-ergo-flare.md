# local-inference-lab/Amazon-Ergo-FLARE

## Resumen

Amazon Ergo FLARE es un paquete de inferencia firmado y optimizado para el modelo Amazon Ergo, un transformer MoE de 1,1 billones de parámetros totales y 55 mil millones activos desarrollado por Amazon-FMR. El repositorio, publicado por local-inference-lab, no contiene los pesos en un formato estándar de Hugging Face, sino un runtime nativo en Rust (Flare, de NVIDIA) con kernels precompilados, grafos de ejecución capturados y metadatos firmados, preparado específicamente para una única GPU NVIDIA GB300 (SM103, 252-256 GiB de HBM3e).

El modelo está orientado a generación de texto y programación, con una ventana de contexto contractual de hasta 1.048.576 tokens (1M), decodificación especulativa Ergo-dspark con hasta 7 tokens de borrador, separación nativa de razonamiento, tool calling y una API compatible con OpenAI. Su relevancia radica en que demuestra la viabilidad de servir un modelo de escala de billón de parámetros en un solo nodo GB300 con cuantización MXFP4 y un runtime sin Python ni compilación en tiempo de ejecución.

El paquete `gb300` ocupa 552,19 GiB repartidos en 70 archivos safetensors (shard máximo de 10,07 GB) y reserva 147.456 tokens de KV en GPU, con una caché opcional de prefijos de 64 GiB en memoria host Grace. Transformers, vLLM, SGLang y llama.cpp no pueden cargar este formato.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts) con cuantización MXFP4 y decodificación especulativa Ergo-dspark |
| Parametros totales | 1,1 billones (1.1T) |
| Parametros activos | 55 mil millones (55B) |
| Longitud de contexto | Hasta 1.048.576 tokens (1M) contractual; 147.456 tokens de KV en vivo en GPU (configuración C=8) |
| Tipos de cuantizacion | MXFP4 (pesos), MXFP8 y NVFP4 (soportados por el runtime Flare) |
| Idiomas soportados | Inglés (en) |
| Licencia | amazon-ergo-open-weight-license (licencia "other" en Hugging Face) |
| Formato de pesos | Safetensors preparados para Flare (70 archivos, shard máximo de 10,07 GB / 9,375 GiB); no compatible con Transformers, vLLM, SGLang ni llama.cpp |
| Modelo base | Amazon-FMR/Ergo (finetune) |
| Runtime | Flare (Rust, NVIDIA), con kernels precompilados y grafos de ejecución capturados |
| Hardware objetivo | 1× NVIDIA GB300 (SM103, 252-256 GiB HBM3e + memoria host Grace coherente vía NVLink-C2C), Linux ARM64 (aarch64) |
| Tamaño del repositorio | 593,0 GB (paquete `gb300`: 552,19 GiB) |

## Arquitectura y entrenamiento

La información disponible indica que Amazon Ergo es un modelo MoE con 1,1T de parámetros totales y 55B activos, cuantizado en MXFP4 para el despliegue en GB300. El paquete FLARE incorpora además Ergo-dspark, un mecanismo de decodificación especulativa con hasta 7 tokens de borrador por paso, que el runtime explota con verificación adaptativa (`--mtp-adaptive-verification-alpha 0.4`). No se detallan en la información proporcionada el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

La innovación técnica destacable no está en el modelo en sí, sino en el stack de despliegue: Flare es un runtime de inferencia nativo en Rust que sirve paquetes preparados y firmados directamente en la GPU, sin Python y sin compilación en tiempo de ejecución, verificando las firmas del publicador antes de cargar los pesos. Incluye una caché de prefijos en memoria host (Selene, 64 GiB opcionales) que reduce el TTFT en prefijos reutilizados de 3.709,6 ms a 219,9 ms (16,87× de aceleración).

## Capacidades

- Generación de texto en inglés con modo de razonamiento nativo (separación de razonamiento, con etiquetas think).
- Programación y tareas STEM: el autor reporta decodificación sostenida de 127,9 tok/s en coding y 110,3 tok/s en STEM en una GB300.
- Tool calling y function calling, con soporte verificado para tool calls en Chat Completions y Anthropic Messages.
- Salidas estructuradas con JSON Schema estricto.
- API compatible con OpenAI: Completions, Chat Completions, Anthropic Messages + `count_tokens`, y Responses API.
- Decodificación especulativa Ergo-dspark con hasta 7 tokens de borrador y verificación adaptativa.
- Contexto largo de hasta 1M tokens contractuales; la suite de agujas pasa 16/16 a 4K, 8K, 16K y 32K.
- Determinismo con semilla (`C1 == batched`) y logprobs.
- Cancelación a mitad de stream con recuperación de KV.
- Multilingüe: no disponible; solo inglés.
- Visión: no soportada (la suite de smoke test omite visión por ser text-only).
- Audio: no disponible.

## Casos de uso

- Asistente de programación en producción: con 127,9 tok/s sostenidos en coding, tool calling y salidas JSON estrictas, el modelo puede integrarse en pipelines de CI/CD para revisión de código, generación de parches y ejecución de herramientas de build dentro de un bucle agéntico.
- Atención al cliente automatizada: la ventana de 1M tokens y la caché de prefijos de 64 GiB permiten mantener conversaciones multi-turno con historial extenso y reutilizar el prefijo del sistema entre peticiones, reduciendo el TTFT a 219,9 ms en 6.317 tokens reutilizados.
- Análisis de repositorios completos: el contexto de 1M tokens permite cargar codebases enteros y responder preguntas sobre ellos; la suite de agujas 16/16 a 32K valida la recuperación de información en contextos largos.
- Razonamiento STEM con verificación: el modo de razonamiento nativo y la decodificación especulativa con 44% de aceptación MTP en STEM lo hacen adecuado para resolución de problemas matemáticos y científicos con trazas de razonamiento separadas.
- Agentes multi-paso con herramientas: la API compatible con OpenAI y Anthropic, junto con tool calling y salidas estructuradas, permite construir agentes que encadenan llamadas a funciones y APIs externas.
- Servicio de inferencia local en DGX: para organizaciones con una GB300 que necesiten servir un modelo de escala de billón de parámetros sin depender de la nube, Flare ofrece un despliegue en un solo nodo con 537 W de consumo medio y 701 W de pico.
- Generación de documentación técnica y prosa: aunque con menor rendimiento (54,4 tok/s en prosa), el modelo puede redactar documentación y textos largos aprovechando el contexto extendido.

## Benchmarks y rendimiento

El autor no ha publicado evaluaciones de precisión del modelo (MMLU, HumanEval, GSM8K, etc.); la model card indica explícitamente que "comprehensive model-accuracy evaluation has not been run on this prepared core". Los únicos datos disponibles son métricas de rendimiento del runtime en una GB300 (`TP1`, 256 GiB HBM3e, 147.456 tokens de KV en vivo, `T=1.0`, `chunk=4096`, `seed=42`):

| Metrica | Resultado |
|---|---|
| Coding decode (C=1) | 127,9 tok/s sostenido; 228,1 tok/s pico 1s; 29,6 steps/s; 48% MTP; ITL p95/max 35,9/48,4 ms |
| STEM decode (C=1) | 110,3 tok/s sostenido; 173,1 tok/s pico 1s; 27,5 steps/s; 44% MTP; ITL p95/max 39,1/49,4 ms |
| Business decode (C=1) | 75,1 tok/s sostenido; 146,1 tok/s pico 1s; 23,5 steps/s; 32% MTP; ITL p95/max 46,3/52,8 ms |
| Prose decode (C=1) | 54,4 tok/s sostenido; 72,0 tok/s pico 1s; 23,2 steps/s; 30% MTP; ITL p95/max 48,4/59,6 ms |
| Prefill verificado en frío | 2.214 tok/s @ 4K (1,84 s); 2.152 tok/s @ 8K; 2.013 tok/s @ 16K; 2.024 tok/s @ 32K (16,19 s); 16/16 needle pass |
| Caché de prefijos en caliente | 3.709,6 ms en frío → 219,9 ms en caliente (16,87×) con 6.317 tokens reutilizados |
| Decode en contexto profundo (257 tokens de salida) | 72,9 tok/s @ 1K; 90,7 tok/s @ 8K; 80,6 tok/s @ 32K (19,5-21,1 steps/s) |
| Suite multi-API | 14/14 pruebas superadas (Completions, Chat, Anthropic Messages, Responses, tool calls, JSON Schema, stop sequences, determinismo, cancelación) |
| Consumo | 537 W medio / 701 W pico; 56 °C; 2070 MHz |

## Requisitos de hardware

- VRAM: el paquete `gb300` ocupa 552,19 GiB de pesos en disco y requiere una GPU con 252-256 GiB de HBM3e; la KV en vivo es de 147.456 tokens (7,8 GiB a C=8), más hasta 64 GiB opcionales de caché de prefijos en memoria host Grace.
- GPU recomendada: 1× NVIDIA GB300 (SM103), con memoria host coherente Grace vía NVLink-C2C. No hay soporte documentado para otras GPU.
- GPU de consumo: no cabe en ninguna GPU de consumo (RTX 4090, etc.) ni en A100/H100 de 80 GiB.
- Plataforma: Linux ARM64 (aarch64) exclusivamente.
- Despliegue: runtime Flare (`flare-inference`, instalable desde `https://ppa.local-inference-lab.ai`), con `flare download` y `flare run`. No es compatible con vLLM, SGLang, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ver la tabla de benchmarks (127,9 tok/s sostenidos en coding, TTFT en caliente de 219,9 ms con 6.317 tokens reutilizados, prefill de 2.214 tok/s a 4K).
- API: compatible con OpenAI en `/v1`, con verificación de firmas del publicador antes de cargar los pesos.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de precisión ni de comparativas publicadas por el autor frente a otros modelos. La comparación se limita a características estructurales:

| Modelo | Parametros | Contexto | Licencia | Formato / runtime |
|---|---|---|---|---|
| Amazon Ergo FLARE (este) | 1,1T totales / 55B activos (MoE, MXFP4) | 1M contractual; 147.456 tokens KV en GB300 | amazon-ergo-open-weight-license | Paquete Flare propietario (safetensors preparados + kernels), solo GB300 |
| Amazon-FMR/Ergo (base) | 1,1T / 55B activos (según la model card) | no disponible en la información | amazon-ergo-open-weight-license | Pesos base en Hugging Face (formato no detallado) |
| Amazon-FMR/Ergo-dspark | no disponible | no disponible | no disponible | Borrador especulativo para Ergo |
| Otros MoE de escala similar | no disponible | no disponible | no disponible | no disponible |

No se han identificado en la información proporcionada alternativas comparables con datos verificables; cualquier comparación numérica con modelos como DeepSeek, Qwen o Llama sería especulativa y no se incluye.

## Limitaciones y advertencias

- Solo inglés: el modelo no soporta otros idiomas según la model card.
- Sin evaluación de precisión publicada: no hay resultados de MMLU, HumanEval, GSM8K ni similares; el autor indica que no se ha ejecutado una evaluación exhaustiva de exactitud sobre este núcleo preparado.
- Hardware extremadamente restringido: requiere una GB300 con 252-256 GiB de HBM3e y Linux ARM64; no es desplegable en A100, H100 ni GPU de consumo.
- Formato no estándar: Transformers, vLLM, SGLang y llama.cpp no pueden cargar el paquete; el despliegue queda ligado al runtime Flare y a la infraestructura de local-inference-lab (`ppa.local-inference-lab.ai`).
- Licencia restrictiva: `amazon-ergo-open-weight-license` (etiquetada como "other" en Hugging Face); es necesario revisar `LICENSE.md` antes de cualquier uso comercial.
- Contexto efectivo limitado por hardware: aunque el contexto contractual es de 1M tokens, la KV en vivo en GPU es de 147.456 tokens a C=8; contextos mayores dependen de la caché de prefijos en memoria host.
- Riesgo de alucinación: no cuantificado en la información disponible; al no haber benchmarks de exactitud, no puede estimarse su fiabilidad en tareas factuales.
- Visión no soportada: el modelo es text-only; la suite de smoke test omite las pruebas de visión.
- Sesgos: no disponibles en la información proporcionada.
- Dependencia de firmas y paquetes: el runtime verifica firmas del publicador antes de cargar; un paquete no firmado o manipulado no se cargará.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema muy incipiente, sin validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/local-inference-lab/Amazon-Ergo-FLARE
- Modelo base: https://huggingface.co/Amazon-FMR/Ergo
- Borrador especulativo: https://huggingface.co/Amazon-FMR/Ergo-dspark
- Setup para GB300: https://huggingface.co/local-inference-lab/Amazon-Ergo-FLARE/blob/gb300/README.md
- Runtime Flare (NVIDIA): https://github.com/NVIDIA/hyperflare-inference
- Herramienta de benchmarks Astrolabe: https://github.com/original-el8/astrolabe
- Repositorio de paquetes Flare: https://ppa.local-inference-lab.ai
