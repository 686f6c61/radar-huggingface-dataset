# hannahglz25/megapapers-smollm

## Resumen

`megapapers-smollm` es una colección de seis modelos base derivados de SmolLM3-3B, publicados por el usuario hannahglz25 en el marco del proyecto megapapers. Cada subcarpeta contiene el resultado de un entrenamiento continuado (continued pretraining, CPT) sobre el checkpoint `stage3-step-4720000` de `HuggingFaceTB/SmolLM3-3B-checkpoints`, es decir, el final del preentrenamiento de SmolLM3 antes de sus fases propias de contexto largo. El objetivo es estudiar cómo distintos formatos de datos científicos (papers citantes y citados, con distintas etiquetas de impacto y disposición) afectan al comportamiento del modelo tras la fase de extensión de contexto.

Los modelos se entrenan con la receta oficial de SmolLM3 para la transición de 32k a 64k tokens (`long_context_32k_to_64k.yaml`), con `rope_theta` 5e6, NoPE en cada cuarta capa y document masking. Cada variante procesa entre ~1,56B y ~2,00B tokens en una época, con lotes globales de 36 × 65.536 tokens, y se ejecuta en 4× H100 con nanotron (TP 2, CP 2). Ninguno está ajustado por instrucciones: son modelos base pensados para investigación sobre datos de preentrenamiento y contexto largo.

La relevancia actual reside en que proporciona controles experimentales explícitos (token-matched, concatenación aleatoria, citas de alto/bajo impacto, orden citante-primero/último y variantes con etiquetas think generadas por LLM) para analizar el efecto de la estructura de datos en modelos de 3B con ventana de 65.536 tokens, un tamaño y contexto poco habituales en modelos abiertos de esta escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (SmolLM3ForCausalLM), NoPE en cada 4.ª capa |
| Parametros totales | ~3B (heredados de SmolLM3-3B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 65.536 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16; sin GGUF ni cuantizaciones oficiales) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato Hugging Face, exportado con transformers 4.53.2) |

## Arquitectura y entrenamiento

La arquitectura es la de SmolLM3-3B: un transformer decoder-only de aproximadamente 3.000 millones de parámetros con atención por pares de consultas y claves, `rope_theta` de 5e6 y capas sin posición (NoPE) intercaladas cada cuatro capas para favorecer la generalización a longitudes de contexto largas. El entrenamiento parte del checkpoint `stage3-step-4720000` de `HuggingFaceTB/SmolLM3-3B-checkpoints` (solo pesos, optimizador reiniciado) y aplica la configuración oficial de contexto largo 32k→64k, con document masking para que las filas empaquetadas en una misma secuencia no se atiendan entre sí.

Cada variante se entrena durante una época sobre su configuración de datos correspondiente del dataset megapapers. Las secuencias tienen 65.536 tokens, con lote global de 36 secuencias (~2,36M tokens por paso), LR máximo de 2e-5 con warmup lineal del 4,5 % de los pasos y decaimiento coseno hasta 0, AdamW (0,9, 0,95), weight decay 0,1 (sin él en embeddings), clipping de gradiente 1,0, bf16 y semilla 6. El número de pasos varía entre 661 y 847 según el volumen de tokens de cada variante (~1,56B a ~2,00B). El entrenamiento se realiza con nanotron en 4× H100 (TP 2, CP 2) y la conversión a formato Hugging Face se valida comparando las pérdidas del checkpoint nanotron y del exportado a 4.096 y 32.768 tokens, con tolerancia de 0,02 (en `independent-shuffled` la diferencia máxima fue 0,001).

## Capacidades

- Generación de texto autoregresiva en modo base, sin ajuste por instrucciones.
- Modelado de contexto largo: ventana efectiva de 65.536 tokens con document masking durante el entrenamiento.
- Procesamiento de documentos científicos: la CPT se realiza sobre papers citantes y citados, por lo que el modelo está expuesto a vocabulario y estructura de artículos académicos.
- En la variante `high-impact-citing-last-thoughts`, el modelo se entrena con etiquetas think generadas por un LLM antes de cada paper posterior al primero, lo que introduce ese patrón en la distribución de entrenamiento.
- No dispone de tool calling, function calling, capacidades de agente, visión, audio ni modo de razonamiento ajustado por RLHF/DPO.
- Capacidades multilingües: no disponible (los idiomas no están declarados en la model card).

## Casos de uso

- Investigación sobre datos de preentrenamiento: comparar el efecto de distintas estructuras de datos (control token-matched, concatenación aleatoria, citas de alto/bajo impacto, orden citante-primero/último) en el rendimiento de un modelo de 3B tras la fase de contexto largo.
- Experimentos de contexto largo: evaluar la degradación o retención de información en ventanas de 65.536 tokens con document masking, útil para estudiar atención efectiva en modelos pequeños.
- Análisis de currículos de CPT: las variantes con etiquetas think permiten medir si la introducción de trazas latentes generadas por LLM durante el preentrenamiento continuado altera la perplejidad o la generación posterior.
- Punto de partida para ajuste fino posterior: al ser modelos base con pesos en safetensors y licencia Apache 2.0, sirven como inicialización para SFT o DPO en dominios científicos.
- Reproducción de experimentos: la model card documenta receta, semilla, número de pasos, tolerancias de conversión y archivos `SOURCE.txt`/`conversion_check*.json`, lo que facilita replicar o auditar cada ejecución.
- Evaluación de sesgos de citación: comparar variantes con citas de alto frente a bajo impacto para estudiar si el modelo reproduce sesgos de impacto académico en la generación de texto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: alrededor de 6-7 GB para pesos (3B × 2 bytes) más overhead de activaciones y caché KV; con contexto de 65.536 tokens la caché KV crece de forma significativa y puede requerir decenas de GB adicionales según el batch.
- GPU recomendadas: H100 o A100 para entrenamiento (la receta original usa 4× H100 con TP 2 y CP 2); para inferencia con contexto completo, A100 80 GB o H100 80 GB son la opción segura.
- En GPU de consumo: los pesos en bfloat16 caben en una RTX 4090 (24 GB) para contextos cortos; con 65.536 tokens y batch mayor que 1 probablemente no quepa sin cuantización o sin técnicas de atención eficiente.
- Opciones de despliegue: transformers ≥ 4.53 (requerido por `SmolLM3ForCausalLM`), vLLM y TGI para servir; llama.cpp/Ollama no tienen conversión oficial publicada en este repositorio.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| megapapers-smollm (esta ficha) | ~3B | 65.536 | Apache 2.0 | Base, CPT científico, 6 variantes experimentales |
| SmolLM3-3B (HuggingFaceTB) | ~3B | 65.536 (tras fases de contexto largo) | Apache 2.0 | Modelo base e instructivo oficial; incluye RLHF/DPO en la versión instruct |
| OLMo 3 7B (megapapers-models) | ~7B | no disponible en esta ficha | no disponible | Contraparte del mismo proyecto para la familia OLMo 3 |
| Qwen2.5-3B | ~3B | 32.768 (versión base) | Apache 2.0 | Base multilingüe ampliamente usado como referencia de 3B |

## Limitaciones y advertencias

- Modelos base sin ajuste por instrucciones: no siguen instrucciones de forma fiable ni están alineados con preferencias humanas.
- Riesgo de alucinación propio de modelos de 3B sin RLHF; la exposición a papers científicos no garantiza veracidad factual.
- Los datos de CPT contienen artículos científicos con sus propias licencias; la model card remite a los datasets megapapers para consultar fuentes y licencias, lo que conviene revisar antes de uso comercial.
- La licencia Apache 2.0 cubre los pesos, pero no necesariamente los datos de entrenamiento subyacentes.
- Idiomas soportados no declarados: no hay garantía de comportamiento multilingüe más allá de lo heredado de SmolLM3-3B.
- El contexto de 65.536 tokens exige hardware con memoria suficiente; la caché KV puede limitar el batch efectivo en GPU de consumo.
- Las variantes con etiquetas think introducen un patrón de generación específico en la distribución de entrenamiento que puede aparecer en las salidas aunque el modelo no esté ajustado para razonamiento.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay validación comunitaria ni informes independientes de calidad.
- Los archivos de conversión (`conversion_check*.json`) documentan tolerancias de hasta 0,02 en pérdida; pequeñas diferencias respecto al checkpoint nanotron son esperables.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hannahglz25/megapapers-smollm
- Proyecto megapapers (contraparte OLMo 3 7B): https://huggingface.co/hannahglz25/megapapers-models
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM3-3B-checkpoints
- Configuración de entrenamiento citada: `long_context_32k_to_64k.yaml` (receta oficial de SmolLM3)
- Dataset megapapers: no disponible (enlace no incluido en la información proporcionada)
