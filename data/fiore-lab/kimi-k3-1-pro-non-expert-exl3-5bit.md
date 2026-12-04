# fiore-lab/Kimi-K3.1-Pro-non-expert-EXL3-5bit

## Resumen

Este repositorio no contiene un modelo completo, sino un conjunto parcial de pesos cuantizados del modelo Kimi K3.1-Pro de Moonshot AI. En concreto, incluye las capas lineales "no-expert" (proyecciones de atención, MLP densa de la capa 0, expertos compartidos y proyecciones latentes up/down de los expertos enrutados) cuantizadas con EXL3 a 5 bits, más la capa de salida (`lm_head`) a 6 bits. Los expertos enrutados, embeddings, normas, router y otros tensores pequeños no se incluyen y deben tomarse del checkpoint original.

El paquete está pensado para el motor de inferencia ExpertAtlas-Kimi-K3.1-Pro de fiore-labo, que ejecuta Kimi K3.1-Pro sobre clústeres de 16 DGX Spark (o 12 con expertos EXL3 a 3 bits). Su función es sustituir los no-expertos en BF16 para liberar memoria destinada a la caché KV, permitiendo contextos de hasta 1M de tokens. No es cargable directamente en transformers ni en exllamav3 sin el resto del checkpoint y el motor específico.

La relevancia es práctica: demuestra una vía de cuantización selectiva (solo capas no-expertas) con pérdida de calidad mínima medida (KL de 0,0017 nat/token y 99,1 % de acuerdo top-1 frente a BF16), y un aumento de velocidad de decodificación de aproximadamente el 20 %. El repositorio ocupa 34,0 GB y contiene 188 ficheros safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE) y atención KDA (Kimi Delta Attention), según los módulos referenciados en la model card; arquitectura completa del modelo base no detallada en la información disponible |
| Parametros totales | no disponible (solo se cuantizan las capas no-expertas; el recuento total corresponde al modelo base Kimi K3.1-Pro, no indicado) |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 1M tokens en el motor K3.1 con estos pesos (262K en la configuración BF16 probada) |
| Tipos de cuantizacion | EXL3 trellis (`mcg`), K=5 para no-expertos y K=6 para `lm_head`; expertos enrutados en MXFP4 en las pruebas |
| Idiomas soportados | no disponible |
| Licencia | kimi-k3.1-pro-license (Moonshot AI) |
| Formato de pesos | safetensors con cuantización EXL3 (claves `trellis`, `suh`, `svh`, `mcg`) |

## Arquitectura y entrenamiento

El repositorio no entrena ningún modelo: cuantiza post-entrenamiento las matrices no-expertas del checkpoint `moonshotai/Kimi-K3.1-Pro` (revisión `d9e99b0792a5e93b78ea9bea62a68167e36ddd9e`). Se preservan a precisión original los embeddings, las normas, el router, `attn_res` y los parámetros de KDA (`b`, `f_a`, `f_b`, `conv`, `A_log`, `dt_bias`). Las matrices cuantizadas incluyen las proyecciones de atención, la MLP densa de la capa 0, los expertos compartidos y las proyecciones latentes up/down de los expertos enrutados, distribuidas en 93 capas (L00 a L92) más la cabeza de salida.

El proceso de cuantización usó calibración con 1.024 secuencias de 2.048 tokens (unos 2,0 M tokens) de texto y chat. Para cada matriz no-experta se calculó su Hessiano a partir de una pasada de referencia del modelo original sobre el conjunto de calibración, y se cuantizó contra ese Hessiano sin retrocesos a menor precisión (`fallback: false`). El error proxy máximo de las 880 matrices K=5 es 0,0011 (proyección latente up de expertos enrutados de la capa 71) y el de la cabeza es 0,00004. Se empleó ExLlamaV3 1.6.6 (trellis, `mcg`), tecnología basada en QTIP.

## Capacidades

- Generación de texto y razonamiento: heredadas del modelo base Kimi K3.1-Pro, aunque este repositorio por sí solo no puede ejecutarse.
- Atención con contexto muy largo: el motor K3.1 con estos pesos permite contextos de hasta 1M tokens.
- Decodificación especulativa: compatible con el modelo borrador DSpark en el motor K3.1 (usado en las mediciones de decodificación).
- Cuantización selectiva: permite mantener expertos enrutados en MXFP4 y no-expertos en EXL3 5 bits simultáneamente.
- Tool calling, agentes, visión, audio o modo thinking: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.

## Casos de uso

- Despliegue de Kimi K3.1-Pro en clústeres de DGX Spark: el paquete está diseñado para el motor ExpertAtlas-Kimi-K3.1-Pro sobre 16 nodos DGX Spark (o 12 con expertos EXL3 3 bits), donde sustituye los no-expertos BF16 y libera memoria para la caché KV.
- Inferencia con contexto de hasta 1M tokens: al reducir la huella de los no-expertos, permite servir conversaciones o documentos de hasta un millón de tokens en el motor K3.1, frente a los 262K de la configuración BF16 probada.
- Servicio de chat de alta concurrencia: la decodificación con borrador DSpark alcanza 32-34 tok/s a 64K de contexto (frente a 25-28 tok/s con BF16), lo que mejora el throughput en cargas interactivas.
- Procesamiento por lotes de documentos largos: el prefill de 32K tokens ronda 1.005 tok/s, adecuado para resumir o extraer información de corpus extensos.
- Investigación en cuantización: los registros JSON con forma y `proxy_err` de cada matriz, junto con los SHA256, permiten reproducir y auditar el proceso de cuantización Hessiano por matriz.
- Evaluación de calidad de cuantización: la comparación KL y de acuerdo top-1 frente a BF16 sirve como referencia para estudiar el impacto de EXL3 en modelos MoE de gran tamaño.
- Integración en pipelines de inferencia distribuida: los pesos están guardados como matrices completas (no divididas para paralelismo tensorial), lo que simplifica su distribución entre nodos del motor.

## Benchmarks y rendimiento

| Metrica | EXL3 5-bit (este repo) | BF16 (original) |
|---|---:|---:|
| KL (nat/token) | 0,0017 | 0,0011 (suelo con otro layout paralelo) |
| Acuerdo top-1 | 99,1 % | 99,2 % (suelo) |
| Prefill, 32K tokens | 1.005 tok/s | 993 tok/s |
| Decodificación, 64K contexto, con DSpark | 32-34 tok/s | 25-28 tok/s |
| Contexto | 1M | 262K (probado) |

Mediciones realizadas en el motor K3.1 sobre una flota de 8 nodos TP + 8 nodos Pendant DGX Spark con expertos MXFP4. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM: no disponible de forma directa; el repositorio ocupa 34,0 GB en disco para los no-expertos cuantizados, a los que hay que sumar expertos, embeddings y caché KV del modelo base.
- GPU recomendadas: DGX Spark en clúster (16 nodos, o 12 con expertos EXL3 3 bits) según el motor ExpertAtlas-Kimi-K3.1-Pro; no se indica compatibilidad con A100, H100 o RTX 4090.
- GPU de consumo: no disponible; el diseño apunta a clústeres de DGX Spark, no a una sola GPU de consumo.
- Despliegue: exclusivamente mediante el motor ExpertAtlas-Kimi-K3.1-Pro; no carga en exllamav3 ni transformers tal cual, y carece de `config.json` y tokenizer.
- Latencia y throughput: prefill de 1.005 tok/s a 32K y decodificación de 32-34 tok/s a 64K con DSpark, medidos en la flota indicada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kimi-K3.1-Pro-non-expert-EXL3-5bit (este repo) | no disponible (solo no-expertos) | 1M en motor K3.1 | EXL3 safetensors | kimi-k3.1-pro-license | Hugging Face, 0 descargas |
| Kimi K3.1-Pro (BF16, original) | no disponible | 262K probado | safetensors BF16 | kimi-k3.1-pro-license | Hugging Face (moonshotai) |
| Alternativas de misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre otros modelos comparables en la documentación proporcionada.

## Limitaciones y advertencias

- No es un modelo completo: faltan expertos enrutados, embeddings, normas, router, `attn_res` y parámetros de KDA; sin el checkpoint original no es utilizable.
- No incluye `config.json` ni tokenizer, y no carga en exllamav3 ni transformers de forma directa.
- Requiere el motor ExpertAtlas-Kimi-K3.1-Pro y su herramienta de pesos, que identifica la carpeta por nombres y tamaños de fichero.
- Licencia `kimi-k3.1-pro-license` de Moonshot AI: es necesario revisar las restricciones de uso comercial en el fichero LICENSE antes de producción.
- La calidad se midió solo en texto natural (KL y acuerdo top-1); no hay evaluación en código, matemáticas, multilingüe ni tareas de agente.
- El contexto de 1M tokens se probó en el motor K3.1; no se garantiza en otros entornos.
- Riesgo de alucinación y sesgos: no documentados en la información disponible; heredados del modelo base.
- Sin descargas ni likes en el momento de la consulta: soporte comunitario mínimo y validación externa limitada.
- Los pesos están guardados como matrices completas, no divididas para paralelismo tensorial, lo que puede limitar su uso en configuraciones TP distintas de las previstas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/fiore-lab/Kimi-K3.1-Pro-non-expert-EXL3-5bit
- Modelo base: https://huggingface.co/moonshotai/Kimi-K3.1-Pro
- Motor de inferencia: https://github.com/fiore-labo/ExpertAtlas-Kimi-K3.1-Pro
- Guía del motor (inglés): https://github.com/fiore-labo/ExpertAtlas-Kimi-K3.1-Pro/blob/main/K31_GUIDE_en.md
- Guía del motor (japonés): https://github.com/fiore-labo/ExpertAtlas-Kimi-K3.1-Pro/blob/main/K31_GUIDE_ja.md
- Guía del motor (chino simplificado): https://github.com/fiore-labo/ExpertAtlas-Kimi-K3.1-Pro/blob/main/K31_GUIDE_zh-CN.md
- ExLlamaV3: no disponible en la información proporcionada
- QTIP (Cornell RelaxML): no disponible en la información proporcionada
