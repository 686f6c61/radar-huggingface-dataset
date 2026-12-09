# cooler8/Inkling2-yejintuning2

## Resumen

Inkling2-yejintuning2 es un ajuste fino (fine-tuning) del modelo coreano-inglés Thinking Machines/Inkling-2-Mini, desarrollado por el usuario independiente cooler8. Se trata de un modelo de tipo Mixture of Experts (MoE) con arquitectura "looped" (inkling2_loop), 27.153.053.184 parámetros totales y un presupuesto nativo de cuantización MXFP8. El objetivo declarado es mejorar las capacidades de razonamiento especializado en coreano mediante un pipeline de SFT, RFT nativo y RPO (Relative Preference Optimization) on-policy, seguido de un "model soup" con interpolación exacta en MXFP8.

La relevancia del modelo radica en su enfoque metodológico: el autor enfatiza la procedencia limpia de los datos (0.000% de contaminación verificada mediante decontaminación de 13-gramas sobre 1.170.030 n-gramas de evaluación) y la combinación de pesos mediante interpolación bit-exacta en bloques de 32 en MXFP8. El modelo se presenta como una mejora sobre la versión anterior (Inkling2-yejintuning1) con ganancias marginales pero medibles en benchmarks coreanos como CLIcK (+0,70 puntos porcentuales) y KoBALT-700 (+0,71 pp), aunque con retrocesos en Hard-STEM-500 (-1,40 pp).

El modelo se distribuye bajo licencia Apache-2.0, con la restricción adicional de la Política de Uso Aceptable de Thinking Machines Lab heredada del modelo base. Soporta entradas de imagen y texto (pipeline image-text-to-text) y está orientado a tareas de razonamiento con modo thinking configurable mediante el parámetro reasoning_effort.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE "looped" (inkling2_loop), 48 expertos MoE en capas F8_E4M3 |
| Parametros totales | 27.153.053.184 (27,1531B) |
| Parametros activos | no disponible |
| Longitud de contexto | 32.768 tokens (configurado en el ejemplo de servicio vLLM con --max-model-len 32768) |
| Tipos de cuantizacion | MXFP8 nativo (F8_E4M3 con escalas U8 ue8m0); BF16 para LoRA de entrenamiento |
| Idiomas soportados | coreano (ko), inglés (en) |
| Licencia | Apache-2.0, sujeta a Thinking Machines Lab Model Acceptable Use Policy |
| Formato de pesos | safetensors (6 shards, 27,08 GiB), hf_quant_config.json con quant_method "inkling2" |

## Arquitectura y entrenamiento

El modelo se basa en Thinking Machines/Inkling-2-Mini, un transformer MoE con arquitectura "looped" que repite bloques de capas, y que incorpora 48 expertos MoE cuantizados nativamente en MXFP8 (formato de coma flotante de 8 bits con escalas de exponente compartidas ue8m0). El ajuste fino se realizó en tres etapas: SFT, RFT nativo y RPO on-policy contrastivo, utilizando LoRA en BF16 con r=32, alpha=64, use_rslora=0, beta_avg=1.6 y lambda_nll=1.0, con enmascaramiento dual del asistente mediante etiquetas message_model y cálculo exacto de NLL de referencia congelada en dos pasadas.

La innovación técnica principal es la combinación de pesos mediante "model soup" con interpolación lineal bit-exacta en bloques de 32 en MXFP8: se de-cuantiza a FP32, se mezcla 0.50 × yejintuning1 + 0.50 × L3_RPO_ep10 y se re-cuantiza con mxfp8_nearest. El autor declara que todos los ejemplos de entrenamiento pasaron una decontaminación estricta de 13-gramas con 0 coincidencias sobre 1.170.030 n-gramas de evaluación de ocho benchmarks coreanos y STEM. No se especifica el número total de tokens de entrenamiento ni la composición detallada del dataset más allá de las siete ejes de entrenamiento (cultura/historia coreana, licenciatura, KoBALT, Com2, MuSR, IFEval, Hard-STEM).

## Capacidades

- Generación de texto y razonamiento en coreano e inglés, con modo thinking configurable mediante reasoning_effort (valores por defecto 0.08; overrides "high"/0.9, "medium"/0.7, "low"/0.2, "none"/0).
- Procesamiento de imagen y texto (pipeline image-text-to-text), lo que permite tareas multimodales de visión-lenguaje.
- Razonamiento multi-paso y cadenas de pensamiento extensas, con soporte de hasta 8.192 tokens de salida en las evaluaciones.
- Capacidades matemáticas y STEM, evaluadas en Hard-STEM-500.
- Comprensión lingüística coreana avanzada: pragmática, fonética/fonología, sintaxis, semántica y morfología (evaluado en KoBALT-700).
- Conocimiento de cultura e historia coreana, así como de licenciatura profesional (KMMLU-Pro).
- Seguimiento de instrucciones en coreano (IFEval-Ko-342).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso autónomo: no disponible explícitamente, aunque el modo thinking y el razonamiento multi-paso están presentes.
- Capacidades de audio: no disponible.

## Casos de uso

- Atención al cliente en coreano: el modelo puede gestionar conversaciones multi-turno con hasta 32.768 tokens de contexto, adecuado para historiales de soporte largos y consultas sobre productos o servicios en coreano.
- Asistencia en licenciatura y exámenes profesionales coreanos: entrenado específicamente en KMMLU-Pro y ejes de licenciatura, puede emplearse como tutor o generador de preguntas de práctica para oposiciones y certificaciones coreanas.
- Análisis lingüístico y corrección de textos en coreano: su evaluación en KoBALT-700 (pragmática, sintaxis, morfología) lo hace útil para herramientas de revisión gramatical, estilo y adecuación pragmática en textos coreanos.
- Razonamiento STEM en contextos educativos: con un rendimiento de 0,8120 en Hard-STEM-500, puede apoyar la resolución de problemas de matemáticas y ciencias en coreano e inglés, aunque con cautela por el retroceso frente a la versión anterior.
- Procesamiento de documentos con imagen y texto: al ser un modelo image-text-to-text, puede extraer y razonar sobre información de capturas, formularios o diagramas combinados con instrucciones textuales.
- Generación de contenido cultural e histórico coreano: su entrenamiento en ejes de cultura e historia de Corea permite generar materiales divulgativos, preguntas de trivia o contenido educativo contextualizado.
- Evaluación y benchmarking de modelos coreanos: dado su énfasis en procedencia limpia y decontaminación verificada, puede servir como referencia en pipelines de evaluación de modelos de razonamiento en coreano.

## Benchmarks y rendimiento

Resultados oficiales de la suite eval8 (8.209 ítems, reasoning_effort=0.08, T=1.0, max_tokens=8192):

| Benchmark (n) | Inkling2-yejintuning1 | Inkling2-yejintuning2 | Delta |
|---|---:|---:|---:|
| KAI-7 Strict (todas las 7 ejes) | 0,6410 | 0,6415 | +0,05 pp |
| KAI-7 Mean4 | 0,6430 | 0,6435 | +0,05 pp |
| KAI-5 Core | 0,5993 | 0,5998 | +0,05 pp |
| 4-Bench cap8192 Mean4 | 0,7341 | 0,7348 | +0,07 pp |
| CLIcK (1.995) | 0,7860 | 0,7930 | +0,70 pp |
| KoBALT-700 Strict (700) | 0,5500 (trunc 5,00%) | 0,5571 (trunc 3,43%) | +0,71 pp |
| Ko-MuSR (750) | 0,7653 | 0,7680 | +0,27 pp |
| KMMLU-Pro (2.822) | 0,6733 | 0,6722 | -0,11 pp |
| Com2-Ko (500) | 0,7120 | 0,7060 | -0,60 pp |
| IFEval-Ko-342 Strict / Mean4 | 0,9327 / 0,9462 | 0,9298 / 0,9437 (trunc 0,00%) | -0,29 pp |
| Hard-STEM-500 (500) | 0,8260 | 0,8120 (trunc 0,00%) | -1,40 pp |
| Multi-Marker-600 (600) | 0,7417 | 0,7383 | -0,34 pp |

Desglose de KoBALT-700 por subcategoría (v1 → v2): dificultad L1 0,9066 → 0,9121 (+0,55 pp), L2 0,6409 → 0,6409 (+0,00 pp), L3 0,2651 → 0,2785 (+1,34 pp); por clase lingüística: pragmática 0,3951 → 0,4321 (+3,70 pp), fonética/fonología 0,2742 → 0,2903 (+1,61 pp), sintaxis 0,5967 → 0,6100 (+1,33 pp), semántica 0,6465 → 0,6372, morfología 0,4286 → 0,4048. Tasa de truncamiento: 5,00% → 3,43% (-1,57 pp).

No se han publicado comparaciones con modelos de terceros en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 29,1 GB en safetensors (27,08 GiB en 6 shards); con cuantización MXFP8 nativa, se requiere aproximadamente 27-30 GB de VRAM para los pesos, más overhead de KV cache para 32.768 tokens de contexto.
- GPU recomendadas: A100 40GB/80GB, H100 80GB, L40S 48GB; una RTX 4090 de 24GB no es suficiente para los pesos completos en MXFP8 sin offloading o cuantización adicional.
- Cabe en consumer GPU: no de forma holgada; sería necesario offloading a CPU o cuantizaciones más agresivas no documentadas.
- Opciones de despliegue: vLLM reciente con soporte inkling2 y --reasoning-parser inkling (imagen vllm/vllm-openai multi-arquitectura), SGLang, o imagen Docker de AI Hub. El ejemplo oficial usa --tensor-parallel-size 1, --max-model-len 32768 y --gpu-memory-utilization 0.90.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---:|---|---|---|---|
| Inkling2-yejintuning2 | 27,15B | 32.768 | Apache-2.0 (+ política de uso) | Hugging Face | Este modelo |
| Inkling2-yejintuning1 | 27,15B | no disponible | Apache-2.0 | Hugging Face | Versión anterior; rendimiento ligeramente inferior en CLIcK y KoBALT, superior en Hard-STEM |
| thinkingmachines/Inkling-2-Mini | 27,15B | no disponible | Apache-2.0 (+ política de uso) | Hugging Face | Modelo base sin ajuste coreano específico |

No se dispone de datos de benchmarks de terceros (por ejemplo, Qwen, Llama o EXAONE) en la información proporcionada para establecer comparaciones cuantitativas.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados explícitamente; al estar especializado en coreano e inglés, el rendimiento en otros idiomas puede degradarse significativamente.
- Riesgo de alucinación: inherente a los modelos de lenguaje; no se han publicado tasas de alucinación específicas. El modo thinking con reasoning_effort alto puede aumentar la latencia y el consumo de tokens.
- Limitaciones de contexto o idioma: ventana de 32.768 tokens; soporte declarado solo para coreano e inglés. El truncamiento en KoBALT-700 se redujo al 3,43%, pero sigue existiendo.
- Restricciones de licencia: Apache-2.0 con la Política de Uso Aceptable de Thinking Machines Lab heredada; es necesario revisar dicha política para uso comercial.
- Retrocesos en benchmarks: Hard-STEM-500 cae 1,40 pp, Com2-Ko 0,60 pp y Multi-Marker-600 0,34 pp respecto a la versión anterior; en producción, evaluar el impacto en tareas STEM.
- Dependencia de versiones recientes de vLLM/SGLang con soporte inkling2; versiones antiguas no podrán cargar el modelo.
- Modelo con 0 descargas y 0 likes en el momento de la ficha; no hay validación comunitaria independiente.
- El pipeline image-text-to-text sugiere capacidades multimodales, pero no se detallan en la model card; verificar su funcionamiento real antes de usarlo en producción.

## Enlaces

- Hugging Face: https://huggingface.co/cooler8/Inkling2-yejintuning2
- Versión anterior: https://huggingface.co/cooler8/Inkling2-yejintuning1
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- vLLM: https://github.com/vllm-project/vllm
- SGLang: https://github.com/sgl-project/sglang
