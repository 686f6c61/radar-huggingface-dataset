# kindlingai/ling-3.3-flash-exlr8

## Resumen

Ling-3.3-Flash EXLR8 v4 (K4.5) es una cuantizacion comunitaria del modelo base inclusionAI/Ling-3.3-flash, un modelo Mixture-of-Experts multimodal de 72 capas con 560.000 millones de parametros totales y 25.000 millones activos por token. La cuantizacion, desarrollada por kindlingai, reduce los 34.816 expertos enrutados (68 capas MoE, 512 expertos por capa) a 4,50 bits por peso mediante el formato propietario EXLR8 v4 con overlays de escalas calibradas, manteniendo en BF16 o FP8 las capas densas, el encoder de vision y los embeddings.

El modelo base combina atencion hibrida (63 capas de atencion lineal KDA y 9 capas MLA con compuerta CSA) con un encoder de vision qwen3_moe_vit, y soporta un contexto de hasta 1 millon de tokens. La versión cuantizada está pensada para despliegues con tensor parallelism, con un shard denso nativo MXFP8 preempaquetado que evita reempaquetado en servido, y se ha validado con KL de 0,0384 frente al profesor FP8 upstream en evaluacion multdominio de 4K.

Su relevancia radica en que permite servir un MoE de 560B en hardware modesto (el autor recomienda 4x DGX Spark con TP=4 para contexto de 1M y FP8 KV) manteniendo una degradacion de calidad medible y documentada, algo poco habitual en cuantizaciones extremas de modelos multimodales de gran escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrida con atencion KDA/CSA-MLA (7:1) y encoder de vision qwen3_moe_vit; tipo `bailing_moe_v3_vl` |
| Parametros totales | 560B (modelo base) |
| Parametros activos | 25B por token |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | EXLR8 v4 K4.5 (4,50 bits/peso en expertos enrutados), FP8 b128 y MXFP8 en capas densas, BF16 en embeddings, LM head, vision tower e indexadores CSA |
| Idiomas soportados | Ingles y chino (en, zh) |
| Licencia | MIT |
| Formato de pesos | Safetensors con trellis EXLR8 v4 (expertos), safetensors FP8/MXFP8 (densas) y BF16 (vocab, vision); tamano del repo 343,9 GB |

## Arquitectura y entrenamiento

El modelo base Ling-3.3-Flash presenta 72 capas: 4 capas densas iniciales (L0-L3, intermediate_size 10240) y 68 capas MoE (L4-L71) con hidden_size 4096, moe_intermediate_size 1280, 512 expertos enrutados por capa y enrutamiento top-8. La atencion es hibrida en proporcion 7:1: 63 capas de atencion lineal KDA y 9 capas MLA con compuerta CSA (L7, L15, L23, L31, L39, L47, L55, L63 y L71), cuyos pesos de indexador se conservan en BF16. Las capas L64-L71 mantienen swiglu_limit = 10. El encoder de vision es qwen3_moe_vit con 27 bloques.

La cuantizacion EXLR8 v4 almacena cada experto enrutado como bytes trellis alineados a 64 KiB, con ficheros de indice que incluyen offsets, checksums xxhash64 por unidad, escalas laterales y signos de capa (I8 [4096]). Existe un manifiesto `k4p5-mxfp8` con shard denso MXFP8 nativo para servido sin reempaquetado y un manifiesto `k4p5` con shard denso base en FP8 b128 para sobrescrituras personalizadas de dtype. No se proporcionan datos sobre el corpus de entrenamiento del modelo base, el numero de tokens ni si se aplico RLHF o DPO.

## Capacidades

- Generacion de texto conversacional multi-turno con ventana de contexto de hasta 1M tokens.
- Comprension de imagen y texto combinados (pipeline image-text-to-text) mediante el encoder qwen3_moe_vit y su proyector.
- Razonamiento multi-paso y flujos agénticos: el autor documenta una prueba de sonda agéntica de 128K con 127.727 tokens de prompt y cache de prefijo superada.
- Capacidades bilingues en ingles y chino.
- Inferencia distribuida con tensor parallelism (configuracion validada TP=4).
- Compatibilidad con cuantizacion mixta configurable: FP8, MXFP8, mxint8, BF16 en las capas densas, cabecera y KV cache.
- No se documentan capacidades de tool calling, function calling, generacion de codigo ni matematicas en la informacion disponible.

## Casos de uso

- Servido de chat multimodal de contexto largo: el modelo acepta imagenes y texto con hasta 1M tokens de contexto, lo que permite conversaciones con documentos extensos o multiples imagenes sin truncar.
- Analisis de documentos extensos con imagenes intercaladas: informes, expedientes o PDFs escaneados convertidos a imagen mas texto, aprovechando la ventana de 1M tokens y la retention verificada a 32K y 128K.
- Despliegue en clusters pequenos de GPU de baja memoria: el manifiesto k4p5-mxfp8 con TP=4 sobre 4x DGX Spark permite servir el modelo con contexto de 1M y KV en FP8 sin reempaquetado previo.
- Flujos agénticos de larga duracion: la sonda agéntica de 128K tokens con cache de prefijo indica idoneidad para agentes con historial extenso y multiples turnos.
- Evaluacion comparativa de tecnicas de cuantizacion extrema: el modelo publica KL frente al profesor FP8 en 4K, 32K y 128K, lo que lo hace util como referencia reproducible para investigar formatos trellis y cuantizacion de MoE.
- Investigacion en atencion hibrida lineal: al conservar intactos los indexadores CSA en BF16 y las capas KDA, sirve para estudiar el comportamiento de atencion lineal frente a MLA en contextos largos.
- Aplicaciones en ingles y chino: atencion al cliente o generacion de contenido en ambos idiomas con licencia MIT que permite uso comercial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Los unicos datos de calidad son metricas de divergencia KL frente al profesor FP8 upstream (`inclusionAI/Ling-3.3-flash@dc830a57e4d00d675978946b7a48f33115a6af6c`), evaluadas en FP64:

| Metrica | Resultado |
|---|---|
| KL 4K multdominio (`k4p5-mxfp8`, densas mxfp8, head mxint8, KV fp8) | 0,0384 global; 0,0141 en prosa/wikitext (0,0346 con densas/head/KV en bf16) |
| KL 32K long-context, compuerta CSA | 0,0537; solapamiento medio top-512 de bloques CSA del 93,15% en las 9 capas CSA |
| Eval retenida Morrowmake fitq (540 docs, 516.577 tokens) | KL medio 0,0683 |
| Sonda agéntica 128K multturno (TP=4 sobre 4x DGX Spark) | Superada con 127.727 tokens de prompt y cache de prefijo |

## Requisitos de hardware

- VRAM estimada: el repo ocupa 343,9 GB en disco; con 4,50 bits/peso en los 34.816 expertos, la huella de pesos en inferencia ronda los 300-350 GB, ademas de la KV cache.
- GPU recomendadas: el autor indica 4x DGX Spark con tensor parallelism TP=4 para el manifiesto k4p5-mxfp8 con contexto de 1M, 8 slots y KV en FP8.
- Uso en GPU de consumo: no es viable en una unica GPU consumer; un MoE de 25B activos con pesos de ~300 GB exige agregacion de memoria entre varias unidades.
- Opciones de despliegue: libreria trellis (segun se indica en los metadatos del repositorio); no se documentan soportes para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kindlingai/ling-3.3-flash-exlr8 | 560B totales, 25B activos | 1M | texto e imagen | MIT | Hugging Face, 0 descargas |
| inclusionAI/Ling-3.3-flash | 560B totales, 25B activos | 1M | texto e imagen | MIT | Hugging Face (modelo base) |
| Alternativas equivalentes de 500B+ MoE multimodal | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparacion directa con modelos de otra familia no puede realizarse con los datos aportados; el unico punto de comparacion documentado es el propio modelo base sin cuantizar, del que esta ficha solo dispone de los datos de arquitectura y de las metricas KL frente a su profesor FP8.

## Limitaciones y advertencias

- La cuantizacion a 4,50 bits introduce una divergencia medible frente al profesor FP8 (KL global de 0,0384 en 4K y 0,0683 en la eval retenida); en tareas sensibles a errores numericos conviene validar con el manifiesto bf16 o el modelo original.
- La calidad en contextos superiores a 32K solo esta verificada indirectamente mediante solapamiento de bloques CSA (93,15%), no con evaluaciones de downstream tasks.
- Idiomas: solo se declaran ingles y chino; no hay garantias para castellano ni otros idiomas.
- Los datos de capacitacion del modelo base no se detallan, por lo que no se puede descartar sesgo de dominio ni contaminacion de benchmarks.
- Riesgo de alucinacion propio de modelos conversacionales de gran escala; no se aportan evaluaciones de factualidad.
- El repositorio requiere la libreria trellis y la carga con `custom_code`, lo que anade dependencias no estandar frente a safetensors puros.
- El codigo de cuantizacion es comunitario (34.816 slots donados por 11 contribuyentes), y cada release se protege solo con ficheros SHA256SUMS; es recomendable verificar integridad antes de desplegar.
- Tamano de 343,9 GB: el almacenamiento y la transferencia son un cuello de botella practico.
- La licencia MIT se hereda del modelo base; no se documentan restricciones adicionales, pero tampoco condiciones especificas del autor de la cuantizacion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kindlingai/ling-3.3-flash-exlr8
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.3-flash
- Plataforma campfire de cuantizacion colaborativa: https://campfire.kindlingai.dev
- Documentacion de la libreria trellis: no disponible
- Paper, blog o demo del modelo: no disponible
