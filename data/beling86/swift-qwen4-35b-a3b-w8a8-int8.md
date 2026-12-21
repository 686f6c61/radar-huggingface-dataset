# Beling86/Swift-Qwen4-35B-A3B-W8A8-INT8

## Resumen

Swift-Qwen4-35B-A3B-W8A8-INT8 es una cuantización W8A8 INT8 del modelo ukisai/Swift-Qwen4-35B-A3B, publicada por el usuario Beling86 en Hugging Face. Se trata de un modelo de arquitectura MoE (Mixture of Experts) con 35B parámetros nominales y aproximadamente 3B parámetros activos por token, derivado de la familia Qwen4 y orientado a generación de texto y tareas de razonamiento. La cuantización se ha realizado con la librería compressed-tensors y está diseñada específicamente para funcionar con buen rendimiento en hardware Ampere (sm80).

El modelo conserva en BF16 todos los componentes no expertos, incluyendo las capas de hyper-connection y una tabla PLE de 38 GB en BF16, lo que eleva el tamaño total del repositorio a 82,2 GB. De las 40 capas MoE, 36 están cuantizadas a W8A8 INT8 y 4 (capas 0, 6, 7 y 22) permanecen en BF16. La fidelidad respecto al modelo original es alta: KLD medio de 0,0339 y top-1 del 94,15% con kernel Triton en W8A8.

Su relevancia radica en que ofrece una alternativa de despliegue en INT8 para infraestructura Ampere (A100, RTX 30xx) con soporte nativo en vLLM, decodificación especulativa dflash2 y parsers de razonamiento y tool calling para Qwen4, lo que facilita su integración en pipelines de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), 40 capas MoE; 36 en W8A8 INT8 y 4 en BF16 (capas 0, 6, 7, 22) |
| Parametros totales | 55.518.065.827 (metadatos del Hub); nominalmente 35B según el nombre del modelo |
| Parametros activos | Aproximadamente 3B (según nomenclatura A3B del modelo base) |
| Longitud de contexto | No disponible (se menciona evaluación long-context 4x4096) |
| Tipos de cuantizacion | W8A8 INT8 (compressed-tensors) y W8A16 (humming) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es una cuantización del base ukisai/Swift-Qwen4-35B-A3B, que emplea una arquitectura MoE con 40 capas de expertos. La cuantización W8A8 INT8 se aplica a 36 de esas 40 capas MoE, dejando las capas 0, 6, 7 y 22 en BF16 para preservar la fidelidad en las capas más sensibles. Todo el resto de componentes (atención, hyper-connections, embeddings y la tabla PLE de 38 GB) permanece en BF16.

No se dispone de información sobre el dataset de entrenamiento, el número de tokens procesados ni si se aplicaron técnicas de RLHF o DPO, ya que la model card no lo detalla. La innovación técnica destacable de esta ficha es la propia cuantización: se han medido métricas de fidelidad (KLD medio 0,0339, mediana 0,0069, P99 0,42, top-1 94,15% con kernel Triton) y se ha validado en contexto largo (4x4096: KLD medio 0,0601, top-1 92,55%). El modelo está optimizado para Ampere sm80 y soporta decodificación especulativa mediante dflash2 con 4 tokens especulativos.

## Capacidades

- Generación de texto autoregresiva con arquitectura MoE, con aproximadamente 3B parámetros activos por token.
- Razonamiento y modo de pensamiento: la configuración de vLLM incluye `--reasoning-parser qwen4`, lo que indica soporte de etiquetas think para razonamiento estructurado.
- Tool calling y function calling: soportado mediante `--enable-auto-tool-choice` y `--tool-call-parser qwen4`.
- Capacidades multimodales: el pipeline tag del Hub es image-text-to-text, lo que sugiere soporte de entrada de imagen y texto (aunque la model card no lo detalla).
- Decodificación especulativa con dflash2 (4 tokens especulativos, muestreo por rechazo en bloque).
- Soporte de contexto largo (validado hasta 4x4096 en las métricas de fidelidad).
- Compatibilidad con endpoints (tag endpoints_compatible).

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con tool calling para consultar sistemas internos (pedidos, estado de cuenta) gracias al parser qwen4 de tool calling y al soporte de razonamiento estructurado.
- Generación de código en producción: con tool calling y modo de razonamiento, puede integrarse en pipelines de CI/CD para revisión de código, generación de tests o resolución de incidencias, aprovechando la decodificación especulativa dflash2 para reducir latencia.
- Asistentes con razonamiento multi-paso: el modo de pensamiento (etiquetas think) permite descomponer problemas complejos en pasos intermedios, adecuado para agentes que planifican tareas.
- Procesamiento de documentos con imagen y texto: el pipeline image-text-to-text permite extraer información de capturas, formularios o diagramas combinados con texto.
- Despliegue en infraestructura Ampere existente: al estar optimizado para sm80 y cuantizado a W8A8 INT8, permite servir el modelo en A100 o RTX 30xx sin necesidad de migrar a hardware más reciente.
- Evaluación comparativa de cuantizaciones: las métricas de fidelidad publicadas (KLD, top-1) permiten usar este modelo como referencia para validar otras cuantizaciones del mismo base.
- Servicio con caché de prefijos y prefill fragmentado: la configuración de vLLM con `--enable-prefix-caching` y `--enable-chunked-prefill` lo hace adecuado para cargas con prompts largos repetidos, como sistemas RAG.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card solo reporta métricas de fidelidad de la cuantización respecto al modelo base:

| Metrica | W8A8 INT8 (Triton) | W8A16 (humming) |
|---|---|---|
| KLD medio | 0,0339 | 0,0306 |
| KLD mediana | 0,0069 | 0,0061 |
| KLD P99 | 0,42 | 0,37 |
| Top-1 agreement | 94,15% | 94,37% |
| KLD medio long-context (4x4096) | 0,0601 | 0,0532 |
| Top-1 long-context (4x4096) | 92,55% | 92,80% |

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 82,2 GB en safetensors; en carga completa en BF16/INT8 se requiere del orden de 80 GB o más de VRAM, aunque la estrategia de carga lazy y el offload a disco de la configuración engram pueden reducir el pico.
- GPU recomendadas: hardware Ampere sm80, como A100 (80 GB) para carga completa; también compatible con H100 por retrocompatibilidad, aunque el modelo está optimizado para sm80.
- Cabe en consumer GPU: no de forma completa; una RTX 3090/4090 (24 GB) no puede cargar el modelo entero, aunque con offload y cuantización adicional podría ejecutarse parcialmente.
- Opciones de despliegue: vLLM (configuración oficial con `--trust-remote-code`, `--language-model-only`, `--dtype bfloat16`, `--kv-cache-dtype nvfp4`, `--safetensors-load-strategy lazy`, `--max-num-batched-tokens 4096`, `--enable-prefix-caching`, `--enable-chunked-prefill`).
- Latencia y throughput estimados: no disponibles; la decodificación especulativa dflash2 con 4 tokens y el muestreo por rechazo en bloque están orientados a mejorar el throughput, pero no se publican cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Beling86/Swift-Qwen4-35B-A3B-W8A8-INT8 | 55,5B totales / ~3B activos | No disponible | KLD 0,0339; top-1 94,15% (vs base) | Apache 2.0 | Hugging Face (41 descargas) |
| ukisai/Swift-Qwen4-35B-A3B (base) | 35B nominales / ~3B activos | No disponible | Modelo de referencia sin cuantizar | Apache 2.0 | Hugging Face |
| Otras cuantizaciones W8A16 del mismo base | 35B nominales | No disponible | KLD 0,0306; top-1 94,37% | Apache 2.0 | No disponible como modelo publicado |

La comparativa se limita al modelo base y a la variante W8A16 evaluada en la propia model card, ya que no se dispone de información sobre otros modelos comparables de la misma categoría.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; al derivar de Qwen4, hereda los sesgos del modelo base, que no se documentan.
- Riesgo de alucinación: no cuantificado en la model card; como todo modelo generativo, presenta riesgo de alucinación, especialmente en contextos largos donde el KLD aumenta (0,0601 en 4x4096).
- Limitaciones de contexto o idioma: la longitud máxima de contexto no está documentada; los idiomas soportados no están disponibles.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se debe mantener la atribución al modelo base ukisai/Swift-Qwen4-35B-A3B.
- Caveats para producción: requiere `--trust-remote-code` en vLLM; el tamaño de 82,2 GB exige hardware de gama alta (A100 80 GB o superior); la tabla PLE de 38 GB en BF16 no está cuantizada y domina el consumo de memoria; el rendimiento en hardware no-Ampere no está validado; la fidelidad se degrada en contexto largo (top-1 baja de 94,15% a 92,55%).

## Enlaces

- Hugging Face: https://huggingface.co/Beling86/Swift-Qwen4-35B-A3B-W8A8-INT8
- Modelo base: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
