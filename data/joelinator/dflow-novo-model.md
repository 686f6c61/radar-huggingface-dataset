# joelinator/dflow-novo-model

## Resumen

DFlowNovo es un modelo generativo no autorregresivo basado en *discrete flow matching* (CTMC) para secuenciación *de novo* de péptidos a partir de espectros de masas en tándem (MS/MS). Lo desarrolla Joël Gédéon Asa (African Institute for Mathematical Sciences, AIMS South Africa) y se publica bajo el identificador `joelinator/dflow-novo-model` en Hugging Face. El objetivo es inferir la secuencia de aminoácidos de un péptido directamente desde su espectro fragmentado, sin recurrir a una base de datos de referencia.

La arquitectura combina un backbone generativo de 59,50 M de parámetros con un Set Transformer de 0,68 M y un reranker contrastivo híbrido de 1.220 árboles. El modelo se entrena con un ELBO de CTMC absorbente con Rao-Blackwellización Beta-Binomial y pérdidas de masa SUBS sobre 28,51 M de espectros HCD humanos de MassIVE-KB, sin exposición al conjunto de evaluación Nine-Species. Su relevancia actual radica en que ofrece precisión exacta de péptido del 66,30 % en *zero-shot* sobre Nine-Species (N = 111.029) con un rendimiento de hasta 1.844 espectros/s en modo greedy, lo que lo sitúa como una alternativa ligera y rápida frente a modelos autorregresivos más pesados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Discrete flow matching (CTMC absorbente) no autorregresiva + Set Transformer + reranker de árboles potenciados |
| Parametros totales | 59,50 M (backbone generativo) + 0,68 M (Set Transformer) + 1.220 árboles (reranker) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (secuencias de péptidos de longitud 1 a 50 residuos en entrenamiento) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (dominio de proteómica; etiqueta de idioma `en` en metadatos) |
| Licencia | MIT |
| Formato de pesos | `.ckpt` y `.pt` (primitivas Python y tensores PyTorch, compatibles con `torch.load(..., weights_only=True)`) |

## Arquitectura y entrenamiento

El modelo emplea un esquema de *discrete flow matching* sobre cadenas de Markov en tiempo continuo (CTMC) con estado absorbente, lo que permite generar secuencias de péptidos en pocos pasos de integración en lugar de decodificar token a token. El backbone generativo (59,50 M de parámetros) se acompaña de un predictor de longitud (`len_pred`), un decodificador y un módulo de guiado por masa (`guidance`). El entrenamiento utiliza un ELBO de CTMC absorbente con Rao-Blackwellización Beta-Binomial y pérdidas de masa SUBS, junto con una programación de tasa de aprendizaje WSD con decaimiento coseno, 20,5 pasadas sobre el corpus y EMA de 0,9996.

El checkpoint principal (`dfm_massive_kb_v3_final_ema.ckpt`, 238,1 MB) se entrenó desde cero sobre 28,51 M de espectros HCD humanos de MassIVE-KB (`MSV000081142`), con longitudes de péptido entre 1 y 50 residuos y `top_k_peaks = 400`, sin exposición al conjunto Nine-Species. El reranker (`listnet_reranker.pt`, 5,3 MB) es un modelo contrastivo híbrido agnóstico a la proteasa que combina un Set Transformer de 39 características con 4 semillas y un conjunto de 900 árboles potenciados puntuales más 320 árboles potenciados por pares antisimetrizados (`TensorTreeEnsemble`), ajustado estrictamente sobre particiones humanas retenidas de MassIVE-KB (`test_001..007`). Existe una variante opcional con prior tríptico (`listnet_reranker_with_trypsin.pt`).

## Capacidades

- Generación *de novo* de secuencias de péptidos a partir de espectros MS/MS, con longitudes de 1 a 50 residuos.
- Guiado por masa (mass guidance) para conservar la masa precursora: 99,99 % de conservación dentro de 0,10 Da.
- Decodificación en pocos pasos (few-step) mediante flow matching discreto, con modos de búsqueda configurables (`K`, `C`) que permiten intercambiar precisión por velocidad.
- Reranking contrastivo de candidatos con un ensemble híbrido de Set Transformer y árboles potenciados.
- Búsqueda exacta de alcanzabilidad mediante programación dinámica (`ExactReachabilityDP`, tolerancia 0,10 Da).
- Capacidad multilingüe: no disponible (dominio especializado en proteómica).
- Soporte de *tool calling* o agentes: no disponible.

## Casos de uso

- Secuenciación *de novo* en proteómica de descubrimiento: el modelo infiere secuencias de péptidos directamente desde espectros MS/MS sin base de datos de referencia, lo que resulta adecuado para organismos no modelados o péptidos con modificaciones no anotadas.
- Análisis de espectros HCD humanos a gran escala: con 211,4 espectros/s en configuración `K = 5, C = 16` y hasta 1.844 espectros/s en modo greedy, permite procesar conjuntos de cientos de miles de espectros en una sola GPU H100.
- Integración en pipelines de proteómica cuantitativa: el guiado por masa con 99,99 % de conservación dentro de 0,10 Da reduce falsos positivos y facilita el emparejamiento con masas precursoras observadas.
- Reranking de candidatos en flujos existentes: el reranker contrastivo (`listnet_reranker.pt`) puede aplicarse sobre candidatos generados por otros secuenciadores para mejorar la precisión exacta.
- Reproducción de investigación y benchmarking: el repositorio incluye un cuaderno de Colab de reproducibilidad y el paquete `novoflow` en PyPI, lo que facilita validar resultados sobre Nine-Species.
- Despliegue en entornos con recursos limitados: el backbone de 59,50 M de parámetros (238,1 MB en disco) cabe en GPU de consumo, lo que permite ejecutar inferencia local para experimentos de laboratorio.
- Búsqueda con restricciones de masa: la programación dinámica `ExactReachabilityDP` permite imponer tolerancias de masa y filtrar candidatos en aplicaciones donde la masa precursora es una restricción dura.

## Benchmarks y rendimiento

Evaluación *zero-shot* sobre Nine-Species Yeast Test (N = 111.029, 1× H100):

| Metrica | Resultado |
|---|---|
| Exact Peptide Accuracy (I/L), K = 5, C = 16 | 66,30 % ± 0,14 % |
| Exact Peptide Accuracy (I/L), K = 20, C = 16 | 66,88 % |
| 0.1 Da Mass Match, K = 5 | 67,99 % |
| 0.1 Da Mass Match, K = 20 | 68,56 % |
| Bidirectional Residue F1 | 81,58 % ± 0,10 % |
| Residue F1 frente a π-PrimeNovo PMC en espectros de fallo compartido | 52,71 % vs. 46,45 % |
| Precursor Mass Conservation (≤ 0,10 Da) | 99,99 % |
| Throughput, K = 5, C = 16 | 211,4 espectros/s |
| Throughput, K = 5, C = 6 (fast beam) | 472,8 espectros/s |
| Throughput, K = 5, C = 1 (greedy) | 1.844,0 espectros/s |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el backbone ocupa 238,1 MB en disco y el reranker 5,3 MB, por lo que la huella en memoria es reducida.
- GPU recomendadas: los benchmarks se ejecutaron en 1× H100; por el tamaño del modelo es probable que funcione en GPU de consumo, aunque no se proporcionan datos específicos.
- Cabe en GPU de consumo: no disponible (no se especifican modelos concretos).
- Opciones de despliegue: PyTorch nativo mediante `torch.load(..., weights_only=True)`; el paquete `novoflow` en PyPI y el repositorio de GitHub `joelinator/JoelResearch` proporcionan utilidades de carga e inferencia. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: 211,4 espectros/s (K = 5, C = 16), 472,8 espectros/s (K = 5, C = 6) y 1.844,0 espectros/s (K = 5, C = 1) en 1× H100.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DFlowNovo (este modelo) | 59,50 M + 0,68 M + reranker | No disponible (L ≤ 50 residuos) | Exact peptide 66,30 %; F1 81,58 % en Nine-Species | MIT | Hugging Face, GitHub, PyPI |
| π-PrimeNovo PMC | No disponible | No disponible | F1 46,45 % en espectros de fallo compartido | No disponible | No disponible |
| Otros secuenciadores *de novo* | No disponible | No disponible | No disponible | No disponible | No disponible |

La única comparación numérica disponible en la información proporcionada es frente a π-PrimeNovo PMC en espectros de fallo compartido (52,71 % vs. 46,45 % de F1 de residuos). No se dispone de datos de parámetros, contexto ni licencia de los modelos comparados.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no evaluado explícitamente; el guiado por masa mitiga secuencias inconsistentes con la masa precursora, pero no se reportan tasas de error por tipo de espectro.
- Limitaciones de contexto o idioma: el entrenamiento cubre péptidos de 1 a 50 residuos; no se especifica comportamiento fuera de ese rango. El dominio es exclusivamente proteómica; no hay capacidades multilingües ni de texto general.
- Restricciones de licencia: licencia MIT, que permite uso comercial con atribución; no se indican restricciones adicionales.
- Caveats para producción: el modelo se entrenó sin exposición a Nine-Species, por lo que la evaluación *zero-shot* es representativa de generalización, pero no se reportan resultados en otros dominios (otras especies, otras enzimas, otras modalidades de fragmentación). El checkpoint por defecto (`v0.4.0`) y el reranker deben cargarse conjuntamente para reproducir los números publicados. La etiqueta `text-generation` del pipeline en Hugging Face no refleja la tarea real (secuenciación de péptidos), lo que puede confundir a herramientas automatizadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/joelinator/dflow-novo-model
- Repositorio GitHub: https://github.com/joelinator/JoelResearch
- Cuaderno de reproducibilidad (Colab): https://colab.research.google.com/github/joelinator/JoelResearch/blob/main/notebooks/reproducibility.ipynb
- Paquete PyPI `novoflow`: https://pypi.org/project/novoflow/
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/joelinator/dflow-novo
- Dataset de evaluación: https://huggingface.co/datasets/InstaDeepAI/ms_ninespecies_benchmark
