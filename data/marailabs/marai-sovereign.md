# Marailabs/marai-sovereign

## Resumen

Marai Sovereign 176M es un modelo de lenguaje de tipo `LlamaForCausalLM` entrenado desde cero (sin pesos base de terceros) por Marai Labs, con autoría de Berwick "BJ" Smith Jr. Emplea una arquitectura transformer estándar de 176,2 millones de parámetros con atención GQA (12 cabezas de atención, 4 cabezas KV), 24 capas y un vocabulario BPE propio de 16.384 tokens. Su ventana de contexto es de 2.048 tokens y está orientado a despliegue en hardware de borde con 4 GB de RAM.

El modelo se presenta como base permanente de la "capa 3" del Marai Adaptive Runtime y está diseñado para ejecutarse sobre arquitecturas de memoria unificada (buffers OpenCL compartidos entre CPU e iGPU, paginación de shards con `mmap`) en GPUs integradas Intel UHD o AMD RDNA, sin necesidad de VRAM discreta ni CUDA. En cuantización de 4 bits ocupa 106 MB. Su relevancia radica en ser una alternativa de pesos abiertos entrenada íntegramente desde cero para entornos de borde y experimentación en aprendizaje continuo.

Los resultados publicados en ARC-Challenge (23,55% en `acc_norm` y 19,37% en `acc`) sitúan los pesos base en la banda de modelos clásicos de 125M-160M como Pythia-160M u OPT-125M, según declara el propio autor. El modelo está pensado para experimentación en borde y sistemas federados, no como sustituto de modelos de 7B o superiores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `LlamaForCausalLM` (transformers estándar, sin `auto_map`) |
| Parametros totales | 176.198.400 (176,2M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | FP16 (SafeTensors); cuantización 4-bit documentada (106 MB); GGUF incluido en el repo |
| Idiomas soportados | Inglés (`en`) |
| Licencia | `marai-sovereign-1.0` (licencia personalizada "other") |
| Formato de pesos | SafeTensors (FP16, 4 shards, 352,40 MB, 219 tensores) y GGUF |

Dimensiones adicionales: `hidden_size = 768`, `num_hidden_layers = 24`, `intermediate_size = 2048`, `head_dim = 64`, `RoPE theta = 10000.0`, vocabulario BPE propio de 16.384 tokens con plantilla ChatML. Tamaño total del repositorio: 4,0 GB.

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer decoder-only convencional de tipo Llama, con atención por grupos de consultas (GQA) de 12 cabezas de atención y 4 cabezas KV, 24 capas y dimensión oculta de 768. No utiliza código personalizado (`trust_remote_code=False`) ni módulos de atención lineal, SSM ni arquitecturas híbridas. El tokenizador es un BPE propio de 16.384 tokens implementado con `PreTrainedTokenizerFast`, que incluye una plantilla de chat estilo ChatML.

El entrenamiento se realizó íntegramente desde cero, sin pesos base de terceros. La model card no detalla el número de tokens de entrenamiento ni la composición del dataset, aunque indica que los pesos base se entrenaron con un presupuesto de tokens inferior al 0,3% del utilizado por las líneas base clásicas de 125M-160M (Pythia-160M con 300B tokens, OPT-125M con 180B tokens). No se documenta el uso de RLHF, DPO ni otras técnicas de alineación. La innovación destacada no reside en la arquitectura del modelo en sí, sino en el runtime asociado (Marai Adaptive Runtime), que incluye memoria asociativa dispersa sub-milisegundo, fusión PMI ponderada por margen con doble cerebro y sincronización por malla binaria entre zonas.

## Capacidades

- Generación de texto autoregresiva en inglés con decodificación codiciosa o por muestreo.
- Razonamiento básico de preguntas de opción múltiple (evaluado en ARC-Challenge).
- Plantilla de chat ChatML incluida en el tokenizador, apta para conversaciones de un solo turno o multi-turno corto dentro de la ventana de 2.048 tokens.
- Ejecución nativa en hardware de borde con memoria unificada (CPU + iGPU) mediante buffers OpenCL y paginación de shards con `mmap`.
- Compatibilidad con `transformers`, `text-generation-inference` y endpoints compatibles (según los tags del repositorio).
- Pesos disponibles también en formato GGUF para inferencia con llama.cpp y derivados.
- Capacidad de actuar como tronco base ("capa 3") dentro del Marai Adaptive Runtime, con escalado a modos de calibración PMI y fusión de doble cerebro.
- No se documentan capacidades de visión, audio, tool calling, function calling ni razonamiento agéntico multi-paso.

## Casos de uso

- Experimentación en hardware de borde: el modelo ocupa 106 MB en cuantización 4-bit y está diseñado para ejecutarse en dispositivos x86-64 o ARM64 con 4 GB de RAM, lo que permite probar pipelines de generación de texto en placas integradas, mini-PCs o dispositivos IoT sin GPU discreta.
- Investigación en aprendizaje continuo y sistemas federados: el modelo se ofrece como tronco base permanente del Marai Adaptive Runtime, de modo que equipos de investigación pueden montarlo como capa 3 y experimentar con calibración PMI, fusión de doble cerebro y sincronización entre zonas.
- Evaluación de técnicas de cuantización y memoria unificada: al estar disponible en FP16, 4-bit y GGUF, sirve como banco de pruebas para medir latencia, consumo de memoria y precisión en GPUs integradas Intel UHD o AMD RDNA con buffers OpenCL compartidos.
- Docencia y prototipado de transformers: su arquitectura Llama estándar con `trust_remote_code=False` y 176M de parámetros permite estudiar el ciclo completo de carga, tokenización y generación en `transformers` sin requerir infraestructura de gran escala.
- Generación de respuestas de opción múltiple en dominios acotados: con una ventana de 2.048 tokens y plantilla ChatML, puede utilizarse para preguntas y respuestas cortas en inglés dentro de aplicaciones de borde donde no se requiere precisión de modelos de 7B o superiores.
- Integración en pipelines de inferencia con vLLM o TGI: los tags del repositorio indican compatibilidad con `text-generation-inference` y endpoints compatibles, lo que permite desplegarlo como servicio HTTP ligero en entornos de desarrollo y pruebas.
- Evaluación comparativa de modelos pequeños: sirve como referencia de línea base entrenada desde cero para comparar con Pythia-160M u OPT-125M en tareas de razonamiento elemental como ARC-Challenge.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` de la model card (evaluación independiente de WeightForge / True Performance Network con `lm-eval 0.4.12`, `vLLM` y `transformers 5.10.4` sobre 1× NVIDIA H100 80GB HBM3, 34,687 s, 365,07 MB de pesos medidos en vLLM):

| Benchmark | Metrica | Valor | N |
|---|---|---|---|
| AI2 ARC (Challenge, test) | acc_norm | 23,55% ± 1,24% | 1.172 |
| AI2 ARC (Challenge, test) | acc | 19,37% ± 1,15% | 1.172 |

Notas del autor: los pesos base aislados (sin runtime, sin escalado de doble cerebro y sin código personalizado) se sitúan en la banda publicada de Pythia-160M (22-24% con 300B tokens) y OPT-125M (22-23% con 180B tokens), con menos del 0,3% del presupuesto de tokens de esas líneas base. Al montar los mismos pesos en el Marai Rust Runtime sobre ARC-Challenge validación (N = 50), el autor reporta una subida de 20,0% en NLL bruto a 32,0% con PMI calibrado y 44,0% con fusión PMI ponderada por margen de doble cerebro (+20,5 puntos sobre `acc_norm` aislado). No se han publicado resultados de otros benchmarks (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 352,40 MB en FP16 (SafeTensors, 4 shards); 106 MB en cuantización 4-bit; 365,07 MB medidos en vLLM durante la evaluación oficial.
- GPU recomendadas: el modelo está diseñado para GPUs integradas Intel UHD y AMD RDNA con memoria unificada y buffers OpenCL compartidos, sin VRAM discreta ni dependencia de CUDA. En la evaluación oficial se ejecutó en 1× NVIDIA H100 80GB HBM3, aunque ese hardware no es representativo de su caso de uso previsto.
- Cabe en GPU de consumo: sí, en cualquier GPU con al menos 1 GB de memoria disponible, y también en iGPU con 4 GB de RAM compartida.
- Opciones de despliegue: `transformers` (con `trust_remote_code=False`), vLLM, `text-generation-inference`, llama.cpp y derivados mediante los pesos GGUF incluidos en el repositorio. El runtime propietario Marai Adaptive Runtime es una opción adicional documentada por el autor.
- Latencia y throughput: no disponibles en la información proporcionada, salvo el dato de que la evaluación completa de 1.172 ítems de ARC-Challenge en H100 tardó 34,687 s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | ARC-Challenge (acc_norm) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Marai Sovereign 176M | 176,2M | 2.048 | 23,55% (declarado por el autor) | `marai-sovereign-1.0` (personalizada) | Hugging Face (SafeTensors + GGUF) |
| Pythia-160M | 160M | 2.048 | 22-24% (según el autor, 300B tokens) | Apache 2.0 | Hugging Face |
| OPT-125M | 125M | 2.048 | 22-23% (según el autor, 180B tokens) | OPT-175B (uso no comercial en algunos casos) | Hugging Face |

La comparativa se limita a los datos que el propio autor cita en la model card; no se dispone de evaluaciones independientes adicionales para otros modelos en esta ficha.

## Limitaciones y advertencias

- Capacidad limitada por tamaño: con 176M de parámetros, los pesos base no son un sustituto de modelos de 7B o superiores; el autor los destina a experimentación en borde, aprendizaje continuo y sistemas federados de doble cerebro.
- Riesgo de alucinación: al ser un modelo pequeño entrenado con un presupuesto de tokens muy reducido, la generación de hechos puede ser poco fiable; el autor recomienda puertas de verificación deterministas, grounding por recuperación y controles de rollback en cargas críticas (industrial, SCADA, factual).
- Idioma: solo inglés (`en`); no hay soporte documentado para castellano ni otros idiomas.
- Contexto corto: 2.048 tokens, insuficiente para documentos largos, conversaciones extensas o tareas que requieran razonamiento multi-paso con mucho historial.
- Licencia: `marai-sovereign-1.0` es una licencia personalizada ("other"); no se detallan en la información disponible los términos de uso comercial, por lo que debe revisarse el archivo `LICENSE` antes de cualquier despliegue en producción.
- Sin soporte documentado de tool calling, function calling, visión, audio ni modo de razonamiento extendido.
- Los resultados de benchmarks son declarados por el autor e incluyen una evaluación de terceros (WeightForge / True Performance Network) con recibo de verificación, pero no se han contrastado con evaluaciones independientes adicionales en esta ficha.
- Las ganancias reportadas con el Marai Adaptive Runtime (32% y 44% en ARC-Challenge validación con N = 50) corresponden a un conjunto de validación pequeño y a un runtime propietario no incluido en los pesos publicados.

## Enlaces

- Hugging Face: https://huggingface.co/Marailabs/marai-sovereign
- Informe técnico (DOI): https://doi.org/10.5281/zenodo.25542014
- ORCID del autor: https://orcid.org/0009-0006-0566-6217
- Recibo de verificación de ARC-Challenge: `weightforge_arc_challenge_receipt.json` (incluido en el repositorio de Hugging Face)
- Licencia: archivo `LICENSE` en el repositorio de Hugging Face
