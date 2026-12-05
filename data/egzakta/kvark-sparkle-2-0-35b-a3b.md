# Egzakta/Kvark-Sparkle-2.0-35B-A3B

## Resumen

Kvark-Sparkle-2.0-35B-A3B es un ajuste fino de razonamiento eficiente sobre Qwen/Qwen4-35B-A3B, desarrollado por Egzakta AI Lab (KVARK) y orientado a trabajo de conocimiento empresarial, agentes con uso de herramientas y despliegue soberano en infraestructura propia. El modelo hereda la arquitectura MoE de Qwen4 con 35B de parametros totales y aproximadamente 3B activos por token, a los que se suma un embedding PLE (Per-Layer N-gram Embedding) de 20,5B de parametros que se carga de forma diferida. Su propuesta central no es aumentar la precision bruta, sino reducir de forma agresiva los tokens de razonamiento necesarios para llegar a la respuesta manteniendo una precision casi identica a la del modelo base.

Segun los datos declarados por el autor, sobre 473 problemas no vistos repartidos en 10 suites de razonamiento, codigo, recuperacion, finanzas, planificacion y tool calling, el modelo recorta la mediana de tokens de razonamiento entre un 44% y un 47%, y la media no ponderada por suite entre un 32% y un 34%. Conserva intacto el cabezal de decodificacion especulativa MTP del modelo base, lo que se traduce en una aceleracion de decodificacion de 1,62x respecto a MTP=0 y 4.785 tok/s en una unica H200. Todo ello bajo licencia Apache 2.0 sin limite de ingresos, lo que lo hace atractivo para produccion on-premise.

El modelo es multimodal (pipeline image-text-to-text) y esta etiquetado unicamente para ingles. Su relevancia actual reside en la combinacion de tres factores poco habituales: una arquitectura hibrida con atencion lineal Gated DeltaNet y atencion dispersa QSA, un modo de razonamiento eficiente que reduce coste de inferencia sin degradar la calidad de forma significativa, y una cadena de variantes oficiales (BF16, FP8 y GGUF) que cubre desde investigacion hasta despliegue en consumer GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido: 40 capas (30 Gated DeltaNet de atencion lineal + 10 Qwen Sparse Attention, ratio 3:1), 4-stream Hyper-Connections |
| Parametros totales | 56.823.261.843 (35B MoE + 20,5B PLE) |
| Parametros activos | ~3B por token |
| Longitud de contexto | Contexto largo nativo de Qwen4; evaluado hasta 32.768 tokens generados + 34.816 tokens de prompt |
| Tipos de cuantizacion | BF16 (maestro), FP8 block-scaled (oficial), GGUF Q8_0 a IQ4_XS |
| Idiomas soportados | Ingles |
| Licencia | Apache 2.0 (uso comercial permitido, sin limite de ingresos) |
| Formato de pesos | safetensors (BF16 y FP8), GGUF |

## Arquitectura y entrenamiento

El modelo mantiene sin cambios la arquitectura del Qwen4-35B-A3B: 40 capas hibridas que combinan 30 capas de Gated DeltaNet (atencion lineal) con 10 capas de Qwen Sparse Attention en proporcion 3:1, enrutamiento MoE con 256 expertos enrutados (8 activos por token) mas un experto compartido por capa, y 4-stream Hyper-Connections. El ajuste fino solo modifica 130 tensores BF16 nativos de mezcla de secuencias (40 QSA y 90 GDN); los 64.231 tensores restantes en FP8 (expertos enrutados, PLE, routers, Hyper-Connections, torre de vision de 27 capas y cabezal MTP) son byte a byte identicos a Qwen/Qwen4-35B-A3B-FP8. Esta estrategia de ajuste quirurgico preserva las capacidades del modelo base y explica que la degradacion de precision sea minima.

Los datos de entrenamiento combinan los datasets declarados en la model card: zwhe99/DeepMath-103K para matematicas, allenai/IF_multi_constraints_upto5 para seguimiento de instrucciones con multiples restricciones, m-a-p/SuperGPQA para preguntas cientificas de nivel posgrado y livecodebench/code_generation_lite para generacion de codigo. El autor no detalla el numero total de tokens de entrenamiento ni si hubo fases de RLHF o DPO. La innovacion tecnica destacable es el objetivo de eficiencia de razonamiento: el modelo aprende a producir cadenas de pensamiento mas cortas sin perder exactitud, apoyandose en el cabezal MTP de decodificacion especulativa que se conserva intacto.

## Capacidades

- Generacion de texto y razonamiento de multiples pasos con modo thinking (etiquetas think) y esfuerzo configurable en nivel alto.
- Razonamiento matematico competitivo: AIME 2025+2026 y HMMT con precisiones declaradas del 84% y 71,88%.
- Generacion de codigo: LiveCodeBench pass@1 del 50% en el subconjunto v6.
- Tool calling y function calling: evaluado en BFCL con 68,75% de precision, con cadenas de pensamiento muy cortas (mediana de 22,5 tokens).
- Capacidades de agente y razonamiento multi-paso, orientado a flujos con uso de herramientas.
- Recuperacion aumentada y respuesta sobre contexto largo (evaluado en FRAMES).
- Capacidades multimodales de imagen a texto gracias a la torre de vision de 27 capas heredada del modelo base.
- Decodificacion especulativa nativa mediante MTP con 3 tokens de borrador.
- Multilingue: limitado a ingles segun la model card.

## Casos de uso

- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno con ventanas de hasta 32.768 tokens generados y 34.816 de prompt, y su reduccion de tokens de razonamiento (mediana de 22,5 tokens en tool calling) abarata cada interaccion en produccion.
- Agentes con uso de herramientas: el 68,75% en BFCL y las cadenas de pensamiento cortas lo hacen adecuado para orquestadores que necesitan decidir llamadas a APIs con baja latencia y coste controlado.
- Generacion de codigo en produccion: con pass@1 del 50% en LiveCodeBench v6 y variante GGUF, puede integrarse en pipelines de CI/CD para sugerencias, revisiones o generacion de tests en un runner con GPU.
- Analisis financiero asistido: evaluado en FinBench (62,50%), util para extraccion y sintesis de documentos financieros en despliegue on-premise donde la soberania del dato es requisito.
- Razonamiento cientifico y tecnico: 81,25% en GPQA Diamond y MMLU-Pro, apropiado para asistentes de investigacion que responden preguntas de nivel posgrado con justificacion trazable.
- Recuperacion aumentada sobre corpus largos: 62,50% en FRAMES con contexto extendido, para sistemas de preguntas y respuestas sobre documentacion interna o expedientes extensos.
- Despliegue soberano on-premise: la licencia Apache 2.0 sin limite de ingresos y las variantes FP8 (55 GB) y GGUF (29-50 GB) permiten servir el modelo en infraestructura propia sin dependencia de terceros.
- Procesamiento de documentos con imagen: al ser image-text-to-text, puede extraer y razonar sobre capturas, formularios escaneados o diagramas combinados con texto.

## Benchmarks y rendimiento

Resultados declarados por el autor, ejecutados en el mismo harness con pesos FP8 en vLLM, MTP=3 activado en ambos modelos, thinking en esfuerzo alto, temperatura 1.0, top_p 0.95 y top_k 20.

| Benchmark | Items | Kvark-Sparkle (%) | Qwen4 base (%) | Delta (pp) | Tokens pensados medios/mediana (Kvark) | Tokens pensados medios/mediana (base) | Recorte medio |
|---|---:|---:|---:|---:|---:|---:|---:|
| GPQA Diamond | 32 | 81,25 | 75,00 | +6,25 | 3.071 / 321 | 7.115 / 1.826 | -56,8% |
| MMLU-Pro | 32 | 81,25 | 84,38 | -3,13 | 201 / 91 | 544 / 179 | -63,0% |
| IFEval (strict) | 32 | 87,50 | 87,50 | 0,00 | 498 / 267 | 660 / 431 | -24,6% |
| BFCL tool calling | 32 | 68,75 | 65,62 | +3,13 | 35,7 / 22,5 | 46,2 / 29,5 | -22,7% |
| FinBench | 32 | 62,50 | 68,75 | -6,25 | 273 / 138 | 644 / 173 | -57,6% |
| FRAMES retrieval | 32 | 62,50 | 71,88 | -9,38 | 161 / 125 | 264 / 192 | -39,0% |
| AIME 2025+2026 | 25 | 84,00 | 88,00 | -4,00 | 6.809 / 3.063 | 8.656 / 2.829 | -21,3% |
| HMMT Feb 2025+2026 | 32 | 71,88 | 68,75 | +3,13 | no disponible | no disponible | no disponible |
| LiveCodeBench v6 | no disponible | 50,00 | no disponible | no disponible | no disponible | no disponible | no disponible |

Resumen agregado declarado por el autor: reduccion de la mediana de tokens de razonamiento del 46,8% en el panel Confirm-313, mejora de velocidad en 10 de 10 suites (-34,2% de media no ponderada), paridad exacta del 73,1% en Dev-160 y 4.785 tok/s de decodificacion con MTP=3 (1,62x frente a MTP=0). Las metricas de la model-index estan marcadas como no verificadas.

## Requisitos de hardware

- BF16 maestro: 106 GB de pesos; requiere multiples GPU (2x H100 80 GB o superior) o una GPU con 140 GB o mas.
- FP8 oficial: 55 GB; cabe en una unica GPU de 80 GB (H100, H200, A100 80 GB) con margen para KV cache.
- GGUF: 29 a 50 GB segun cuantizacion (IQ4_XS a Q8_0); las cuantizaciones bajas permiten ejecucion en GPU consumer de 24-32 GB (RTX 4090, RTX 5090) y el PLE se carga de forma diferida.
- GPU recomendadas: H200 para maxima velocidad (4.785 tok/s con MTP=3 en una sola unidad); H100 o A100 80 GB para FP8; RTX 4090/5090 para GGUF.
- Opciones de despliegue: vLLM y SGLang para FP8 (con `--speculative-config '{"method":"mtp","num_speculative_tokens":3}'`), llama.cpp, Ollama y LM Studio para GGUF, Transformers para BF16.
- Latencia y throughput: 4.785 tok/s de decodificacion en una H200 con MTP=3; la reduccion de tokens de razonamiento implica entre un 32% y un 34% menos de computo por respuesta en las suites evaluadas.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | GPQA Diamond | MMLU-Pro | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| Kvark-Sparkle-2.0-35B-A3B | 56,8B (35B MoE + 20,5B PLE) | ~3B | largo nativo Qwen4 | 81,25 | 81,25 | Apache 2.0 | HF (BF16, FP8, GGUF) |
| Qwen4-35B-A3B (base) | 35B MoE + PLE | ~3B | largo nativo Qwen4 | 75,00 | 84,38 | Apache 2.0 | HF |
| Alternativas de mismo tamano | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparacion directa con el modelo base es la mas relevante: Kvark-Sparkle mejora en GPQA Diamond y BFCL, empata en IFEval y cede entre 3 y 9 puntos en MMLU-Pro, FinBench y FRAMES, a cambio de recortes de tokens de razonamiento de entre el 22% y el 63% por suite. No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles; no se declaran capacidades multilingues.
- Los resultados de benchmark son declarados por el autor y estan marcados como no verificados; los tamanos de muestra son reducidos (25 a 32 items por suite), lo que amplia los intervalos de confianza.
- Se observan perdidas de precision frente al base en MMLU-Pro (-3,13 pp), FinBench (-6,25 pp), FRAMES (-9,38 pp) y AIME (-4,00 pp); la eficiencia de razonamiento tiene un coste en tareas de recuperacion y finanzas.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se documentan evaluaciones de factualidad ni de sesgo.
- El PLE de 20,5B parametros requiere carga diferida; en entornos con poca memoria o almacenamiento lento puede penalizar el arranque.
- La decodificacion especulativa MTP exige configuracion explicita en vLLM/SGLang; sin ella se pierde la aceleracion de 1,62x.
- El modelo tiene 0 descargas y 0 likes en el momento de la ficha, sin validacion independiente de la comunidad.
- Aunque la licencia Apache 2.0 permite uso comercial sin limite de ingresos, conviene verificar las obligaciones de atribucion y las condiciones del modelo base Qwen4.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Egzakta/Kvark-Sparkle-2.0-35B-A3B
- Variante FP8: https://huggingface.co/Egzakta/Kvark-Sparkle-2.0-35B-A3B-FP8
- Variante GGUF: https://huggingface.co/Egzakta/Kvark-Sparkle-2.0-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Modelo base en FP8: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Sitio del autor: https://egzakta.com
- Dataset DeepMath-103K: https://huggingface.co/datasets/zwhe99/DeepMath-103K
- Dataset IF_multi_constraints_upto5: https://huggingface.co/datasets/allenai/IF_multi_constraints_upto5
- Dataset SuperGPQA: https://huggingface.co/datasets/m-a-p/SuperGPQA
- Dataset LiveCodeBench: https://huggingface.co/datasets/livecodebench/code_generation_lite
