# McClain/PlasmidLM-kmer6

## Resumen

PlasmidLM-kmer6 es un modelo de lenguaje causal (decoder-only transformer) de 19,3 millones de parámetros entrenado desde cero para la generación condicional de secuencias de ADN de plásmidos. Lo desarrolla McClain Thiel (autor del repositorio `McClain`), en el contexto de un proyecto de biología sintética computacional, y resuelve un problema muy concreto: dado un conjunto de restricciones funcionales (gen de resistencia a antibiótico, origen de replicación, etc.), generar una secuencia de plásmido completa y plausible desde el punto de vista biológico.

El modelo no es un LLM de propósito general: su vocabulario está formado por tokens k-mer de ADN y tokens especiales de control biológico (`<AMR_KANAMYCIN>`, `<ORI_COLE1>`, `<SEQ>`, etc.). Está entrenado sobre un split de Addgene certificado como disjunto a nivel de clúster de secuencia (`cluster_v3`, sin solapamiento ≥90%/90%), lo que mitiga la fuga de datos entre entrenamiento y evaluación, un problema endémico en modelos génicos.

La versión `v2.0` (rama `main`, checkpoint `cluster_base_s42`, 100.000 pasos) sustituye a la `v1.0` de 65.000 pasos. Es relevante ahora porque demuestra que un modelo de apenas 19 M de parámetros, entrenado con un pipeline de evaluación verificado computacionalmente (pLannotate, Prodigal, NCBI AMRFinderPlus), puede generar plásmidos funcionalmente plausibles, y porque sirve de base para un modelo complementario post-entrenado con RL (GRPO).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only causal (código personalizado, `trust_remote_code=True`) |
| Parametros totales | 19.318.656 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible de forma explícita; la generación de referencia usa hasta 4.096 tokens nuevos |
| Tipos de cuantizacion | No disponible (solo se distribuyen pesos safetensors en fp32/bf16; no se publican GGUF ni cuantizaciones) |
| Idiomas soportados | No es un modelo de lenguaje natural; declara `en` en metadatos, pero su dominio real es secuencia de ADN |
| Licencia | Apache 2.0 |
| Formato de pesos | `safetensors` (`model.safetensors`, SHA-256 `c6499c7d…f6563de`) |

## Arquitectura y entrenamiento

Se trata de un transformer decoder-only de 19,3 M de parámetros que opera sobre un vocabulario de k-mers de ADN (k=6, según el nombre del modelo) más tokens especiales de control biológico. El prompt de condicionamiento se construye con etiquetas como `<BOS><AMR_KANAMYCIN><ORI_COLE1><SEQ>`, y el modelo genera la secuencia nucleotídica a continuación. El entrenamiento parte de cero (no es un fine-tuning de un LLM existente) sobre un split de Addgene construido con certificación BLAST de disjunción a nivel de clúster de secuencia (`cluster_v3`, sin solapamiento ≥90%/90% entre train y test).

Dos decisiones de entrenamiento destacan: la rotación circular aleatoria del punto de inicio de cada plásmido (los plásmidos son moléculas circulares, por lo que el inicio de la secuencia es arbitrario) y un reescalado de minorías con raíz cuadrada inversa limitado a un factor máximo de 4x, para evitar que las clases raras (orígenes de baja copia, resistencias poco frecuentes) dominen el gradiente. La versión `v2.0` se entrenó 100.000 pasos sobre el split `cluster_v3`; la `v1.0`, 65.000 pasos sobre un split disjunto por identificador de fuente (108K secuencias). No se documenta en la información disponible el uso de RLHF o DPO en este checkpoint base; el post-entrenamiento con recompensa verificable (GRPO con anotación pLannotate) se publica como modelo complementario separado. La pérdida de validación en `cluster_v3` retenido es 0,9867, con un 85,23% de precisión por token.

## Capacidades

- Generación condicional de secuencias completas de plásmidos de ADN a partir de etiquetas funcionales (resistencia a antibiótico, origen de replicación, etc.).
- Generación de regiones codificantes y no codificantes coherentes con el contexto biológico solicitado.
- Control de contenido GC y de viabilidad estructural de la secuencia generada (tasa de viabilidad del 74,15% en single-shot).
- Generación de ORFs intactos detectables por NCBI AMRFinderPlus (recall del 55,17%).
- Soporte de generación por muestreo con temperatura y top-p (la model card documenta `temperature=0.3`, `top_p=0.95`).
- Generación best-of-N: la tasa de plásmidos útiles sube del 47,7% (single-shot) al 78,42% con best-of-4.
- No soporta tool calling, function calling, agentes, visión, audio ni razonamiento multi-paso en el sentido de un LLM convencional.
- Capacidad multilingüe: no aplica; el dominio es secuencia de ADN, no lenguaje natural.

## Casos de uso

- Diseño de plásmidos de expresión en biología sintética: dado un par (resistencia, origen), el modelo propone un backbone completo que puede filtrarse después con pLannotate y Prodigal antes de síntesis. Es adecuado porque genera la secuencia completa, no solo fragmentos, y respeta el condicionamiento explícito.
- Generación de candidatos para cribado computacional: usar best-of-4 o best-of-N para obtener un conjunto de secuencias con tasa de utilidad cercana al 78%, y priorizar las que pasen validación con AMRFinderPlus.
- Aumento de datos para entrenar otros modelos genómicos: generar plásmidos sintéticos plausibles como corpus aumentado, con la cautela de que no están validados en laboratorio.
- Prototipado rápido de construcciones en un pipeline de diseño asistido: integrar el modelo en un flujo que reciba especificaciones del biólogo y devuelva secuencias candidatas para revisión manual.
- Estudio de sesgos y distribuciones en secuencias de plásmidos: analizar qué combinaciones de origen y resistencia genera el modelo con más frecuencia y compararlas con Addgene.
- Base para post-entrenamiento con RL: el checkpoint `v2.0` sirve como inicialización del modelo GRPO complementario, útil para investigación en reward shaping estructural.
- Docencia y divulgación: demostración interactiva (Space `PlasmidSpace`) para mostrar cómo un modelo pequeño puede aprender gramática biológica de plásmidos.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre `frozen_panel_v3` (panel de test disjunto por clúster, n=468 clústeres, t=0,3, hasta 4.096 tokens nuevos). No verificados de forma independiente (`verified: false`).

| Metrica | v2.0 (main) | v1.0 (rama v1) |
|---|---:|---:|
| Contenido GC | 50,4% | 48,5% |
| Tasa de viabilidad (single-shot) | 74,1% | 65,9% |
| Useful-plasmid rate (T=0,5, single-shot) | 47,7% | 45,9% |
| Best-of-4 useful-plasmid rate | 78,4% | 72,0% |
| Recall de ORF intacto (NCBI AMRFinderPlus) | 55,2% | 48,0% |
| ORIs/AMR extra detectados | 0,57 | 0,55 |
| Pérdida de validación (cluster_v3) | 0,9867 | no disponible |
| Precisión por token (cluster_v3) | 85,23% | no disponible |

No se han publicado en la información disponible resultados en benchmarks estándar de LLM (MMLU, HumanEval, GSM8K); no aplican a este dominio.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (19,3 M de parámetros ≈ 77 MB de pesos), por lo que cabe holgadamente en cualquier GPU consumer, CPU e incluso en un móvil moderno.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM; una RTX 3060, RTX 4090 o incluso una iGPU son suficientes. No requiere A100 ni H100.
- Cabe en GPU consumer: sí, en todas las actuales y en muchas integradas.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` (método documentado). No se publican pesos GGUF, por lo que llama.cpp/Ollama no están soportados de serie salvo conversión manual. vLLM/TGI no están documentados para este modelo.
- Latencia y throughput: no disponibles de forma oficial; por el tamaño, la generación de 4.096 tokens debería completarse en segundos en GPU consumer, pero es una estimación, no un dato publicado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dominio | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| PlasmidLM-kmer6 (v2.0) | 19,3 M | No disponible (generación hasta 4.096 tokens) | Plásmidos de ADN | Apache 2.0 | Hugging Face |
| PlasmidLM-kmer6-GRPO-plannotate | No disponible en la información | No disponible | Plásmidos de ADN (post-entrenado con RL) | No disponible | Hugging Face (complementario) |
| PlasmidGPT-GRPO (UCL-CSSB) | No disponible en la información | No disponible | Plásmidos de ADN | No disponible | Hugging Face |
| Modelos genómicos generales (p. ej. DNABERT, Nucleotide Transformer) | Del orden de decenas a cientos de millones | Variable | Genómica general | Variable | Hugging Face |

La comparación cuantitativa con alternativas no está disponible en la información proporcionada; los modelos citados son referencias del ecosistema, no benchmarks ejecutados.

## Limitaciones y advertencias

- Validación exclusivamente computacional (pLannotate, Prodigal, NCBI AMRFinderPlus); las secuencias no han sido probadas en laboratorio húmedo.
- En holdout estricto de backbone homólogo, los orígenes de baja copia (`<ORI_P15A>`, `<ORI_PSC101>`) y los tokens de clase de copia (`<COPY_LOW>`) siguen siendo difíciles sin restricciones explícitas.
- Riesgo de generar construcciones biológicamente inviables o con ORFs truncados: la tasa de viabilidad es del 74,1% y el recall de ORF intacto del 55,2%, lejos de un uso directo sin filtrado.
- Los benchmarks están declarados por el autor y marcados como no verificados (`verified: false`); no hay replicación independiente.
- El modelo no es un LLM de lenguaje natural: no debe evaluarse con métricas de NLP estándar ni esperar razonamiento simbólico.
- Licencia Apache 2.0 permite uso comercial, pero la responsabilidad sobre el uso de secuencias generadas (bioseguridad, regulación) recae en el usuario. No se documentan salvaguardas de bioseguridad en la model card.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código del autor; conviene auditar el código antes de desplegarlo en producción.
- El tamaño del repositorio es de 0,2 GB, coherente con un modelo pequeño; no hay versiones cuantizadas oficiales.

## Enlaces

- Hugging Face: https://huggingface.co/McClain/PlasmidLM-kmer6
- Modelo complementario GRPO: https://huggingface.co/McClain/PlasmidLM-kmer6-GRPO-plannotate
- Página del proyecto: https://mcclainthiel.com/papers/plasmidlm/
- Demo interactiva (Space): https://huggingface.co/spaces/McClain/PlasmidSpace
- Paper (bioRxiv): https://doi.org/10.64898/2026.05.19.725242
- Código: https://github.com/McClain-Thiel/PlasmidLLM
- Dataset de evaluación: https://huggingface.co/datasets/McClain/PlasmidLM-Eval
- Estudio ICML 2026 relacionado: https://mcclainthiel.com/papers/plasmidrl/
- PMLR 306: https://proceedings.mlr.press/v306/thiel26a.html
- Modelo relacionado UCL-CSSB/PlasmidGPT-GRPO: https://huggingface.co/UCL-CSSB/PlasmidGPT-GRPO
