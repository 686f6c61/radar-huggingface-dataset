# Drop-by-Drop/Qwen2.5-3B-DbyD-234W-2to4-FT

## Resumen

El modelo **Qwen2.5-3B-DbyD-234W-2to4-FT** es una versión cuantizada del modelo base Qwen2.5-3B de Alibaba, desarrollada por el equipo Drop-by-Drop. Su aportación principal es que un único checkpoint puede ejecutarse a 2, 3 o 4 bits por peso sin necesidad de recuantizar, gracias a una técnica de cuantización aditiva por codebooks que es "any-precision". Las precisiones menores son prefijos de las mayores, de modo que el usuario puede conmutar entre 2, 3 y 4 bits en tiempo de ejecución cargando el modelo una sola vez.

Está pensado para escenarios en los que se necesita desplegar un modelo de 3.000 millones de parámetros con distintos presupuestos de memoria o latencia sin mantener múltiples versiones. La relevancia del checkpoint radica en que reduce el coste de almacenamiento y permite adaptar la precisión a las restricciones del hardware (GPU de consumidor, edge o servidor), a la vez que sirve de demostración de una técnica publicada en ICLR 2027. El contexto de entrenamiento y evaluación reportado es de 4096 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen2.5-3B), cuantizacion any-precision con codebooks aditivos |
| Parametros totales | 1.702.607.872 (según metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 tokens (contexto de entrenamiento/evaluación del checkpoint) |
| Tipos de cuantizacion | 2, 3 y 4 bits por peso; codebooks aditivos de 8 bits; grupos de 8 pesos |
| Idiomas soportados | no disponible (el modelo base Qwen2.5-3B es multilingüe, pero el checkpoint no aporta detalle propio) |
| Licencia | Qwen Research License (uso no comercial) |
| Formato de pesos | Safetensors (repo de 2.0 GB); pipeline `text-generation` |

## Arquitectura y entrenamiento

El checkpoint parte de Qwen2.5-3B, un transformer decoder-only de 3B parámetros, y aplica cuantización aditiva por codebooks (**DbyD**). La técnica utiliza **4 codebooks aditivos codificados con 8 bits**, agrupa los pesos en **grupos de 8**, y aplica una **rotación Block-Hadamard** (bloque de 256 y signos aleatorios) antes de la cuantización para reducir valores atípicos. La calibración se realizó sobre el split de entrenamiento de WikiText-2 con **1024 secuencias de 4096 tokens**.

Tras la calibración capa a capa, se llevó a cabo un **fine-tuning con pérdida Matryoshka KL** sobre los niveles de 2, 3 y 4 bits. Esta pérdida "matryoshka" garantiza que el modelo mantenga un comportamiento consistente al truncar la precisión en tiempo de ejecución, lo que permite conmutar bits sin recuantizar. El checkpoint acompaña al artículo *Multi-Bitwidth Quantization for LLMs Using Additive Codebooks*, aceptado en ICLR 2027 (arXiv:2606.12876).

## Capacidades

- Generación de texto conversacional y de propósito general heredada del modelo base Qwen2.5-3B.
- Cuantización any-precision: ejecución a 2, 3 o 4 bits por peso con conmutación en runtime (`model.set_bits()`).
- Razonamiento y generación de texto en el dominio de los modelos Qwen2.5, sujeto a la degradación por cuantización (notable a 2 bits).
- Compatibilidad con `transformers` y `text-generation-inference` (tag de Hub), además de endpoints compatibles.
- Capacidades multilingües: no detalladas en la card; se heredan del base Qwen2.5-3B pero no hay datos específicos del checkpoint.
- No se documentan capacidades de visión, audio, tool calling ni agentes en la información disponible.

## Casos de uso

- **Despliegue con presupuesto variable de memoria**: cargar el mismo checkpoint a 4 bits para calidad máxima y conmutar a 2 bits cuando la GPU se comparte con otros procesos, sin recargar pesos. Útil en entornos con memoria limitada.
- **Inferencia en GPU de consumidor**: a 2 o 3 bits el modelo reduce drásticamente su huella de VRAM, permitiendo ejecutarlo en GPUs de gama media o incluso integradas con cuantización.
- **Prototipado y benchmarking de cuantización**: sirve como referencia para comparar perplejidad y calidad entre 2, 3 y 4 bits en tareas de generación, investigando el compromiso precisión/memoria.
- **Servicio de generación de texto de bajo coste en investigación**: fine-tuning o evaluaciones no comerciales en las que el ahorro de memoria es crítico y la licencia de investigación es aceptable.
- **Experimentos reproducibles con contextos de 4096 tokens**: validación de la metodología DbyD en pipelines de NLP con secuencias largas.
- **Educación y docencia sobre cuantización**: demostración práctica de codebooks aditivos, rotaciones Hadamard y fine-tuning Matryoshka KL con un modelo abierto de 3B.

## Benchmarks y rendimiento

La model card reporta perplejidad (menor es mejor) sobre WikiText-2 y C4 con contexto de 4096, en una única ejecución:

| Bits | Bits/peso medidos | WikiText-2 | C4 |
|---|---|---|---|
| FP16 (base) | 16 | 7.45 | 11.14 |
| 4 | 4.02 | 7.75 | 11.74 |
| 3 | 3.01 | 8.65 | 13.14 |
| 2 | 2.01 | 13.44 | 20.55 |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- **VRAM estimada** (según parámetros y bits/peso, más overhead de activaciones y KV cache para 4096 tokens):
  - 4 bits: ~1.7 GB de pesos (medido 4.02 bits/peso) + overhead de activaciones/KV.
  - 3 bits: ~1.3 GB de pesos (3.01 bits/peso) + overhead.
  - 2 bits: ~0.9 GB de pesos (2.01 bits/peso) + overhead.
- **GPU recomendadas**: H100, A100, L40S para producción; RTX 4090, RTX 3090, RTX 4080 son suficientes por memoria, aunque el cuello de botella será el soporte de kernels para la cuantización any-precision.
- **GPU de consumidor**: cabe en RTX 3060 12 GB, RTX 4060 Ti 16 GB y GPUs con ≥8 GB de VRAM a 2/3 bits; a 4 bits cabe en GPUs con ≥6 GB.
- **Opciones de despliegue**: el código de carga específico está en el repositorio GitHub `liza-babaoglu/Drop-by-Drop` (`hf.dbyd_hf.load_dbyd`), sobre `transformers`. El Hub etiqueta `text-generation-inference` y `endpoints_compatible`, aunque no se detalla si TGI soporta la conmutación de bits dinámica. No consta soporte documentado para llama.cpp, Ollama ni vLLM en la información disponible.
- **Latencia y throughput**: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-3B (base FP16) | ~3B (1.70B según metadatos) | 32.768 en base; 4096 evaluado aquí | FP16/BF16, cuantizaciones estándar | Apache 2.0 en base (verificar; el checkpoint usa Qwen Research) | Hugging Face |
| Qwen2.5-3B-DbyD-234W-2to4-FT | 1.702.607.872 | 4096 | 2/3/4 bits any-precision | Qwen Research (no comercial) | Hugging Face |
| Modelos 3B cuantizados con GPTQ/AWQ | ~3B | el del base | 4 bits fija | según base/modelo | Hugging Face |

Nota: no se dispone de resultados de benchmarks (MMLU, HumanEval, GSM8K) en la información proporcionada para comparar directamente con alternativas; la comparación se limita a características estructurales y de licencia.

## Limitaciones y advertencias

- **Licencia no comercial**: Qwen Research License, igual que el base; no permite uso comercial. Afecta directamente a cualquier despliegue en producción.
- **Degradación significativa a 2 bits**: la perplejidad en WikiText-2 pasa de 7.45 (FP16) a 13.44 (2 bits) y en C4 de 11.14 a 20.55; a 2 bits la calidad cae de forma notable.
- **Contexto limitado a 4096 tokens** en la evaluación/entrenamiento del checkpoint, aunque el base Qwen2.5-3B soporta contextos más largos.
- **Riesgo de alucinación**: inherente al modelo base y potencialmente agravado por la cuantización, especialmente a 2 bits.
- **Sesgos**: heredados del base Qwen2.5-3B; no se documentan análisis de sesgo específicos del checkpoint.
- **Soporte de herramientas limitado**: el código de carga específico (DbyD) debe usarse; no hay garantía de compatibilidad total con ecosistemas estándar (vLLM, llama.cpp) para conmutación dinámica de bits.
- **Un solo punto de medida**: los resultados de perplejidad provienen de una única ejecución y no incluyen múltiples métricas ni comparativas publicadas en la card.
- **Idiomas no especificados**: la card no detalla el soporte multilingüe del checkpoint; se asume el del base pero sin verificación propia.
- **Etiquetas think**: la card no menciona etiquetas think, pero conviene tener en cuenta que el comportamiento de razonamiento paso a paso depende del base y puede degradarse con la cuantización.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Drop-by-Drop/Qwen2.5-3B-DbyD-234W-2to4-FT
- Modelo base Qwen2.5-3B: https://huggingface.co/Qwen/Qwen2.5-3B
- Licencia del base: https://huggingface.co/Qwen/Qwen2.5-3B/blob/main/LICENSE
- Código de carga (GitHub): https://github.com/liza-babaoglu/Drop-by-Drop
- Paper (arXiv): https://arxiv.org/abs/2606.12876
