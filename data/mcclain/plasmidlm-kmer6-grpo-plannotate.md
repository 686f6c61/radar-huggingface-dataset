# McClain/PlasmidLM-kmer6-GRPO-plannotate

## Resumen

PlasmidLM-kmer6-GRPO-plannotate es un modelo de lenguaje generativo de ADN de plásmidos, desarrollado por McClain Thiel (con Chris P. Barnes como coautor en la publicación asociada). Se trata de un modelo autorregresivo causal de 19,3 millones de parámetros que parte de una base preentrenada sobre secuencias de plásmidos (PlasmidLM-kmer6) y se post-entrena mediante GRPO (Group Relative Policy Optimization) con recompensas derivadas de anotación de secuencias. El problema que aborda es la generación condicional de ADN de plásmidos sintéticos: dado un conjunto de elementos funcionales deseados (origen de replicación, marcador de resistencia a antibióticos, promotor, reportero), el modelo produce una secuencia completa coherente con esas especificaciones.

El checkpoint publicado como `main` / `v2.0` corresponde al experimento `exp2_v2_s44`, seleccionado entre tres semillas por obtener la mayor tasa de plásmidos útiles a temperatura 0,5 en el panel de evaluación cluster-disjoint `frozen_panel_v3` (n=468 clústeres). La relevancia actual reside en que aplica técnicas de post-entrenamiento con aprendizaje por refuerzo, habituales en modelos de lenguaje naturales, a un dominio biológico con recompensas verificables computacionalmente (anotación con pLannotate, Prodigal y NCBI AMRFinderPlus).

El modelo es de tamaño muy reducido (19,3 M de parámetros, repo de 0,8 GB), opera sobre un vocabulario de k-mers de ADN (k=6) y está orientado exclusivamente a generación de secuencias, no a conversación general. Su licencia Apache 2.0 facilita el uso comercial y la experimentación, aunque toda validación es computacional y requiere verificación en laboratorio húmedo antes de cualquier síntesis.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal autorregresivo sobre tokens k-mer de ADN (k=6), con código personalizado (`custom_code`) |
| Parametros totales | 19.318.656 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | hasta 4.096 tokens de generación (`max_new_tokens=4096`); longitud de contexto de entrada no especificada |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (metadatos); el dominio real es secuencia de ADN, no lenguaje natural |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors`), biblioteca transformers |
| Modelo base | McClain/PlasmidLM-kmer6 |
| Tokenizador | k-mers de tamaño 6 con tokens especiales de anotación (p. ej. `<BOS>`, `<AMR_KANAMYCIN>`, `<ORI_COLE1>`, `<PROM_T7>`, `<REPORTER_EGFP>`, `<SEQ>`) |
| SHA-256 de pesos | `ae6bbca2d77db76eaad169e7cf17cf790bb69ac33d36a3e288a1528eb2ed7b44` |
| Descargas / likes | 435 / 0 |

## Arquitectura y entrenamiento

El modelo es un transformer causal autorregresivo que opera sobre una tokenización por k-mers de tamaño 6, lo que reduce la longitud efectiva de las secuencias de ADN y permite manejar plásmidos de hasta ~11 kb dentro de una ventana de 4.096 tokens. La entrada se construye como una secuencia de tokens especiales que codifican los elementos funcionales deseados (resistencia a antibióticos, origen de replicación, promotor, reportero) seguida de un token `<SEQ>` que marca el inicio de la secuencia a generar. El checkpoint incluye código personalizado (`trust_remote_code=True`).

El entrenamiento consta de dos fases. Primero, un preentrenamiento cluster-disjoint (`cluster_base_s42`) sobre un corpus de plásmidos con separación por clústeres para evitar fuga de información entre train y test. Después, un post-entrenamiento con GRPO-v2 durante 1.000 pasos, con `G=8` (8 muestras por prompt), `kl_coef=0.5` y `max_new_tokens=4096`, optimizando una recompensa basada en anotación de secuencias (pLannotate, Prodigal, NCBI AMRFinderPlus). La variante GRPO-v2 introduce un shaping de recompensa consciente de la especificidad, que penaliza la aparición de clases ORI/AMR no solicitadas. El repositorio incluye además ablaciones emparejadas: GRPO-v1 (solo recall) y GRPO-v2 desde el checkpoint v1.0, con tres semillas cada una (42, 43, 44).

## Capacidades

- Generación condicional de secuencias de ADN de plásmidos a partir de una especificación de elementos funcionales codificada en tokens especiales.
- Control de elementos biológicos: origen de replicación (ORI), marcadores de resistencia a antibióticos (AMR), promotores y genes reporteros.
- Generación autorregresiva de secuencias de hasta 4.096 tokens k-mer (longitud media observada ~11,1–11,3 kb).
- Producción de secuencias viables y "útiles" según criterios de anotación computacional (tasa útil del 58,49% a T=0,5 en single-shot).
- Recuperación de ORFs intactos según AMRFinderPlus (recall 61,26%).
- Soporte de muestreo estocástico con temperatura y top-p; modo single-shot.
- No soporta tool calling, function calling, agentes, visión, audio ni razonamiento multi-paso en el sentido de los LLM de lenguaje natural.
- Capacidad multilingüe: no aplica; el dominio es secuencia de ADN.

## Casos de uso

- Diseño de plásmidos de expresión en biología sintética: dado un conjunto de requisitos (p. ej. `<AMR_KANAMYCIN><ORI_COLE1><PROM_T7><REPORTER_EGFP>`), el modelo genera una secuencia candidata completa que puede pasarse a herramientas de anotación para verificación previa a síntesis. Es adecuado por su condicionamiento explícito sobre elementos funcionales y su tasa de viabilidad del 83,49%.
- Generación de candidatos para cribado experimental: el modelo produce múltiples secuencias por prompt (muestreo con T=0,3–0,5) que pueden priorizarse mediante pLannotate y AMRFinderPlus antes de seleccionar un subconjunto para síntesis y validación en laboratorio.
- Exploración de combinaciones de elementos genéticos: permite barajar ORIs, marcadores y promotores para estudiar qué combinaciones producen secuencias más "útiles" o viables bajo los criterios de anotación.
- Benchmarking de modelos generativos de ADN: el panel `frozen_panel_v3` (n=468 clústeres) y el dataset `McClain/PlasmidLM-Eval` sirven como referencia reproducible para comparar generadores de plásmidos en métricas de viabilidad, utilidad y recall de ORFs.
- Investigación en RL aplicado a biología: el repositorio incluye ablaciones (GRPO-v1 vs GRPO-v2, tres semillas) que permiten estudiar el efecto del shaping de recompensa sobre propiedades biológicas, alineado con el estudio companion de ICML 2026.
- Educación y demostración interactiva: el Space `McClain/PlasmidSpace` permite probar el condicionamiento por tokens especiales sin infraestructura propia, útil para docencia en biología sintética computacional.
- Pre-filtrado en pipelines de diseño génico: integrado como generador de candidatos antes de herramientas de anotación (pLannotate, Prodigal, AMRFinderPlus), reduce el espacio de búsqueda que llega a validación experimental.

## Benchmarks y rendimiento

Resultados declarados por el autor en `frozen_panel_v3` (panel de test cluster-disjoint, n=468 clústeres), a temperatura 0,3 y hasta 4.096 tokens, salvo donde se indique:

| Metrica | Este checkpoint (`exp2_v2_s44`) | Media ± SD de la familia `exp2_v2` (3 semillas) |
|---|---:|---:|
| Tasa de viabilidad (single-shot) | 83,49% | 83,3 ± 0,2% |
| Mean F | 49,14% | 49,2 ± 0,2% |
| Useful@0.5 (T=0,5, single-shot) | 58,49% | 58,0 ± 0,7% |
| BoK-4 Useful | no disponible | 85,5% |
| Extra ORI/AMR | 0,763 | 0,77 ± 0,01 |
| Intact AMRFinder (recall) | 61,26% | 61,0 ± 0,2% |
| Intact AMRFinder (cobertura) | 65,37% | no disponible |
| Prodigal Pep. `TAG` | 16,10% | 16,6 ± 0,7% |
| Longitud media | 11.264 bp | 11.138 ± 136 bp |
| GC | 50,5% | 50,5% |

No se han publicado en la información disponible resultados de benchmarks estándar de lenguaje natural (MMLU, HumanEval, GSM8K) ni comparaciones numéricas directas con otros generadores de plásmidos en la misma tabla.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 para los 19,3 M de parámetros (el repo completo ocupa 0,8 GB); en la práctica, unos pocos cientos de MB.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) es sobradamente suficiente; también CPU.
- Cabe en GPU consumer: sí, en todas las GPU con al menos ~1 GB de VRAM; incluso en CPU la inferencia es viable.
- Opciones de despliegue: transformers con `trust_remote_code=True` (método documentado); llama.cpp, vLLM, TGI u Ollama no están documentados en la información disponible para este checkpoint concreto.
- Latencia y throughput: no disponibles en la información proporcionada; dado el tamaño del modelo, se espera baja latencia, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PlasmidLM-kmer6-GRPO-plannotate (este) | 19,3 M | 4.096 tokens de generación | Generación condicional de plásmidos con GRPO | Apache 2.0 | Hugging Face |
| McClain/PlasmidLM-kmer6 | 19,3 M (misma base) | no disponible | Preentrenamiento base sin GRPO | Apache 2.0 | Hugging Face |
| UCL-CSSB/PlasmidGPT-GRPO | no disponible | no disponible | Generador de plásmidos con GRPO (trabajo relacionado) | no disponible | Hugging Face |

La información disponible no incluye tablas comparativas numéricas entre estos modelos; la comparación se limita a la existencia de los checkpoints y su relación declarada en la model card.

## Limitaciones y advertencias

- Todas las evaluaciones son computacionales (pLannotate, Prodigal, NCBI AMRFinderPlus); las secuencias requieren verificación en laboratorio húmedo antes de cualquier síntesis.
- GRPO-v2 reduce clases ORI/AMR no solicitadas (−0,155 frente a GRPO-v1, p_Holm=0,0012), pero no añade penalización por longitud: la longitud media es de 11,1 kb y el 70,8% de las generaciones alcanzan los 4.096 tokens.
- No mejora la recuperación de péptidos `TAG_*` de ORF completo traducido (Prodigal Pep. `TAG` del 16,10%).
- Riesgo de generar secuencias no viables o no útiles: la tasa de plásmidos útiles a T=0,5 es del 58,49%, por lo que una fracción significativa de las muestras no cumple los criterios.
- El modelo está entrenado sobre un corpus de plásmidos con separación por clústeres; puede no generalizar a familias de plásmidos poco representadas.
- Licencia Apache 2.0 permite uso comercial, pero el uso en síntesis biológica está sujeto a la normativa de bioseguridad aplicable y a la verificación experimental obligatoria.
- Requiere `trust_remote_code=True` por el uso de código personalizado; conviene auditar el código antes de desplegarlo en producción.
- El campo `language: en` de los metadatos no implica capacidades de lenguaje natural; el modelo no es un LLM conversacional.
- No hay información publicada sobre sesgos, alucinación en el sentido de lenguaje natural, ni sobre cuantizaciones soportadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/McClain/PlasmidLM-kmer6-GRPO-plannotate
- Modelo base: https://huggingface.co/McClain/PlasmidLM-kmer6
- Página del proyecto: https://mcclainthiel.com/papers/plasmidlm/
- Demo interactiva (Space): https://huggingface.co/spaces/McClain/PlasmidSpace
- Paper (bioRxiv): https://doi.org/10.64898/2026.05.19.725242
- Código: https://github.com/McClain-Thiel/PlasmidLLM
- Dataset de evaluación: https://huggingface.co/datasets/McClain/PlasmidLM-Eval
- Estudio companion ICML 2026 (página del proyecto): https://mcclainthiel.com/papers/plasmidrl/
- Estudio companion ICML 2026 (PMLR 306): https://proceedings.mlr.press/v306/thiel26a.html
- Modelo relacionado: https://huggingface.co/UCL-CSSB/PlasmidGPT-GRPO
