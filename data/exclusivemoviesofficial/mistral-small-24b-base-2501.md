# ExclusiveMoviesOfficial/Mistral-Small-24B-Base-2501

## Resumen

Mistral-Small-24B-Base-2501 es un modelo de lenguaje de tipo transformer denso con 23.572.403.200 parametros, desarrollado por Mistral AI. Se presenta como el modelo base ("base") de la familia Mistral Small 3 (2501), pensado para tareas de generacion de texto y como punto de partida para ajuste fino, no como un asistente conversacional ya alineado.

El problema que aborda es ofrecer capacidades cercanas a modelos de mayor tamano (categoria superior a 24B, por debajo de 70B) con una ventana de contexto de 32.000 tokens y un tokenizador Tekken de 131.000 entradas de vocabulario, lo que reduce el coste por token frente a vocabularios mas pequenos. Es relevante ahora porque combina un tamano manejable en GPUs de consumo de gama alta con soporte multilingue amplio (diez idiomas declarados en los metadatos del Hub) y resultados de referencia publicados por el autor.

La ficha corresponde a una copia alojada en el repositorio `ExclusiveMoviesOfficial/Mistral-Small-24B-Base-2501`, que segun su propia seccion de procedencia es una replica byte a byte del original `mistralai/Mistral-Small-24B-Base-2501`, sin ningun peso modificado ni entrenamiento adicional por parte del titular de la copia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (decoder-only); detalles de capas y atencion no disponibles |
| Parametros totales | 23.572.403.200 (segun metadatos del Hub) |
| Parametros activos | No aplica: el modelo no es MoE |
| Longitud de contexto | 32.000 tokens |
| Tipos de cuantizacion | No disponible en la informacion proporcionada; el repo contiene safetensors en precision completa |
| Idiomas soportados | en, fr, de, es, it, pt, zh, ja, ru, ko (la model card menciona ademas neerlandes y polaco) |
| Licencia | El repo marca `license: other` con nombre `proprietary-exclusive-movies-ltd`; la seccion de procedencia y la model card indican que el modelo subyacente es Apache 2.0 |
| Formato de pesos | safetensors (tamano del repo: 94,3 GB) |
| Tokenizador | Tekken, vocabulario de 131.000 entradas |
| Libreria declarada | vllm |
| Pipeline | text-generation |
| Inferencia | `inference: false` en los metadatos de la model card |

## Arquitectura y entrenamiento

Mistral-Small-24B-Base-2501 es un transformer denso de 24B parametros y 32.000 tokens de contexto, con tokenizador Tekken de 131.000 entradas de vocabulario. No es un modelo de mezcla de expertos, por lo que todos los parametros participan en cada paso de inferencia. En la informacion disponible no se detallan el numero de capas, la dimension del modelo, el tipo de atencion ni si emplea attention deslizante o agrupada.

Tampoco se especifican en la documentacion proporcionada el numero de tokens de entrenamiento, la composicion del corpus, ni si se aplicaron fases de RLHF, DPO o ajuste por instrucciones. La model card indica que se trata de una version base y remite a la variante Instruct (`Mistral-Small-24B-Instruct-2501`) para uso conversacional alineado. No se describen innovaciones tecnicas concretas como decodificacion especulativa o atencion lineal en el material disponible.

## Capacidades

- Generacion de texto autoregresiva multilingue en diez idiomas declarados en los metadatos del Hub (ingles, frances, aleman, espanol, italiano, portugues, chino, japones, ruso y coreano); la model card anade neerlandes y polaco.
- Razonamiento y conocimiento general evaluados con MMLU, MMLU Pro, GPQA, TriviaQA, ARC-c y AGIEval.
- Generacion de codigo evaluada con MBPP (pass@1).
- Razonamiento matematico evaluado con GSM8K y MATH.
- Punto de partida para ajuste fino supervisado y posteriores fases de alineamiento, al ser una version base.
- Soporte de tool calling / function calling: no disponible; al ser un modelo base, no se documenta formateo de llamadas a herramientas.
- Uso como agente o razonamiento multi-paso en produccion: no disponible de forma nativa; depende de ajuste posterior o de prompts y plantillas propias.
- Modo de razonamiento extendido con etiquetas think: no documentado en la informacion disponible.
- Capacidades de vision, audio o multimodalidad: no disponibles; el pipeline es exclusivamente `text-generation`.
- Compatibilidad declarada con vLLM y con la libreria `mistral-common` para tokenizacion y plantillas.

## Casos de uso

- Ajuste fino para dominio vertical: al ser una version base con 24B parametros y 32.000 tokens de contexto, sirve como punto de partida para SFT en sectores como legal, financiero o sanitario, donde se necesita adaptar el modelo a jerga y formatos propios sin partir de cero.
- Generacion de codigo asistida y autocompletado en IDE: su resultado en MBPP (69,64 pass@1) y el vocabulario Tekken de 131.000 entradas permiten cubrir codigo y texto con menos tokens por comunicacion; se integraria como backend de modelos tras cuantizar o servir con vLLM.
- Resumen y extraccion de informacion sobre documentos largos: la ventana de 32.000 tokens permite procesar contratos, informes tecnicos o articulos largos en una sola pasada, extrayendo entidades y estructuras sin troceado agresivo.
- Traduccion y generacion multilingue: con diez idiomas declarados y resultados MMLU por idioma entre 56,42 (coreano) y 78,86 (espanol), es adecuado para pipelines de localizacion de contenido donde se requiere cobertura europea y asiatica.
- Clasificacion y etiquetado a gran escala: como modelo base puede ajustarse para clasificacion de tickets, moderacion o enrutado de consultas, aprovechando su coste de inferencia inferior al de modelos de 70B o mayores.
- Base para asistentes conversacionales con alineamiento propio: la model card remite a la variante Instruct para conversacion; con este modelo base se puede construir un asistente personalizado aplicando DPO o preferencias propias cuando no se quiere depender de la alineacion de terceros.
- Evaluacion comparativa de pipelines de inferencia: con resultados publicados en MMLU, GSM8K, MBPP, MATH y AGIEval, sirve como referencia reproducible para medir impacto de cuantizacion, throughput en vLLM y calidad tras ajuste.
- Investigacion academica en modelos "small" por debajo de 70B: permite comparar tecnicas de escalado, tokenizacion Tekken y efectos del contexto largo frente a alternativas de 20B a 30B.

## Benchmarks y rendimiento

Resultados publicados en la model card del autor (Mistral-Small-24B-Base):

| Benchmark | Metrica | Mistral-Small-24B-Base |
|---|---|---|
| MMLU | 5-shot | 80,73 |
| MMLU Pro | 5-shot, CoT | 54,37 |
| GPQA Main | 5-shot, CoT | 34,37 |
| TriviaQA | 5-shot | 80,32 (fila duplicada en la model card con 76,6) |
| ARC-c | 0-shot | 91,29 |
| MBPP | pass@1 | 69,64 |
| GSM8K | 5-shot, maj@1 | 80,73 |
| MATH | 4-shot, MaJ | 45,98 |
| AGIEval | no especificada | 65,80 |

Rendimiento multilingue (MMLU por idioma):

| Idioma | MMLU |
|---|---|
| Frances | 78,03 |
| Aleman | 77,69 |
| Espanol | 78,86 |
| Ruso | 75,64 |
| Chino | 70,35 |
| Coreano | 56,42 |
| Japones | 74,46 |

No se han publicado en la informacion disponible comparaciones numericas directas con otros modelos de la misma categoria. La model card repite la metrica de TriviaQA 5-shot con dos valores distintos (80,32 y 76,6), lo que conviene verificar contra la fuente original.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 94,3 GB en safetensors (probablemente con pesos en bfloat16 y alguna copia adicional). Cargar los pesos en bf16 requiere aproximadamente 47 GB de VRAM solo para el peso del modelo, mas memoria para el contexto de 32.000 tokens, que puede sumar varios GB adicionales.
- GPU recomendadas por precision: en bf16 hace falta una A100 80GB, H100 80GB o H200 para servir con margen; en una unica GPU de 40GB no cabe en precision completa.
- GPU de consumo: en cuantizacion 4 bits (formato GGUF no presente en el repo, pero generable) el peso cae a unos 12-13 GB, lo que permite ejecutarlo en RTX 4090 (24 GB) con contexto reducido y en GPUs de 16GB solo con cuantizaciones 4 bits agresivas y contexto limitado. En 8 bits ocuparia unos 24 GB, ajustado para una 4090.
- Opciones de despliegue: vLLM es la libreria declarada por el repo, con tokenizacion via `mistral-common`. Para consumo local o CuDNN se puede convertir a GGUF y servir con llama.cpp u Ollama; tambien es compatible con TGI si se dispone de los pesos en safetensors.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Como referencia general para 24B densos en bf16 sobre una A100 80GB, el throughput suele ser de miles de tokens por segundo en batch alto, pero no se han aportado mediciones para este modelo concreto.
- El repositorio marca `inference: false` en los metadatos de la model card; para uso productivo conviene revisar la configuracion y la plantilla antes de servir.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Mistral-Small-24B-Base-2501 (esta ficha) | 23,57B densos | 32.000 tokens | Apache 2.0 en el original; el espejo marca `other` | Hub (espejo y original) |
| Mistral-Small-24B-Instruct-2501 | 23,57B densos | 32.000 tokens | Apache 2.0 | Hub |
| Mistral 7B v0.3 | 7,2B densos | 32.000 tokens | Apache 2.0 | Hub |
| Mistral Nemo 12B | 12,2B densos | 128.000 tokens | Apache 2.0 | Hub |
| Modelos de 27B/32B de otros laboratorios | 27B a 32B | 32.000 a 131.000 tokens | Varias | Hub |

No se han proporcionado resultados comparativos de benchmarks frente a estas alternativas en la informacion disponible; la unica comparacion cualitativa es la afirmacion de la model card de que alcanza capacidades cercanas a modelos de mayor tamano por debajo de 70B.

## Limitaciones y advertencias

- Es un modelo base, no alineado: puede generar texto con sesgos, contenido sensible o respuestas no deseables si no se aplica ajuste o filtros. Para uso conversacional debe partirse de `Mistral-Small-24B-Instruct-2501` o de un ajuste propio.
- Riesgo de alucinacion: como todo modelo autoregresivo, puede inventar hechos, citas y datos; no hay evidencia de mecanismos de grounding en la informacion disponible.
- El rendimiento multilingue es desigual: MMLU en coreano (56,42) y chino (70,35) es claramente inferior al de espanol (78,86) o frances (78,03), lo que debe tenerse en cuenta en despliegues en esas lenguas.
- No soporta multimodalidad, tool calling documentado ni modo de razonamiento extendido; dependeria de ajuste o de plantillas externas.
- Licencia: el repositorio en el que se aloja esta ficha declara `proprietary-exclusive-movies-ltd`, mientras que la seccion de procedencia y la model card indican que el modelo subyacente es Apache 2.0. Antes de un uso comercial es necesario aclarar cual prevalece consultando el fichero LICENSE y NOTICE del repo; el titular del espejo no es el desarrollador del modelo.
- Repo de origen: se trata de una copia byte a byte, con 20 ficheros identicos al original segun el propio registro de la copia; no hay entrenamiento ni modificacion de pesos. La fecha de comparacion declarada es 2026-12-15 y el revision upstream citado es `b0a2e4ed093c26997495ae625528f81ea04b749f`.
- Almacenamiento: 94,3 GB de repositorio, lo que exige planificar espacio en disco y ancho de banda de descarga antes de servir el modelo.
- La model card duplica la entrada de TriviaQA con valores distintos, lo cual debe verificarse antes de citarla en publicaciones tecnicas.
- El metadato `inference: false` sugiere que los ejemplos de codigo de inferencia no estan garantizados; conviene validar la plantilla de conversacion que se use.

## Enlaces

- Repositorio de esta ficha en Hugging Face: https://huggingface.co/ExclusiveMoviesOfficial/Mistral-Small-24B-Base-2501
- Modelo original: https://huggingface.co/mistralai/Mistral-Small-24B-Base-2501
- Variante Instruct: https://huggingface.co/mistralai/Mistral-Small-24B-Instruct-2501
- Blog de Mistral Small 3: https://mistral.ai/news/mistral-small-3/
- Politica de privacidad de Mistral AI: https://mistral.ai/terms/
- Referencias de benchmarks citadas en la model card:
  - MMLU: https://arxiv.org/abs/2009.03300
  - HellaSwag: https://arxiv.org/abs/1905.07830
  - PIQA: https://arxiv.org/abs/1911.11641
  - SocialIQA: https://arxiv.org/abs/1904.09728
  - BoolQ: https://arxiv.org/abs/1905.10044
  - WinoGrande: https://arxiv.org/abs/1907.10641
  - CommonsenseQA: https://arxiv.org/abs/1811.00937
  - OpenBookQA: https://arxiv.org/abs/1809.02789
  - ARC: https://arxiv.org/abs/1911.01547
  - TriviaQA: https://arxiv.org/abs/1705.03551
  - Natural Questions: https://github.com/google-research-datasets/natural-questions
  - HumanEval: https://arxiv.org/abs/2107.03374
  - MBPP: https://arxiv.org/abs/2108.07732
  - GSM8K: https://arxiv.org/abs/2110.14168
  - RealToxicityPrompts: https://arxiv.org/abs/2009.11462
  - BOLD: https://arxiv.org/abs/2101.11718
  - Crows-Pairs: https://aclanthology.org/2020.emnlp-main.154/
  - BBQ: https://arxiv.org/abs/2110.08193v2
  - WinoGender: https://arxiv.org/abs/1804.09301
  - TruthfulQA: https://arxiv.org/abs/2109.07958
  - WinoBias: https://arxiv.org/abs/1804.06876
  - MATH: https://arxiv.org/abs/2103.03874
  - AGIEval: https://arxiv.org/abs/2304.06364
  - BIG-bench: https://arxiv.org/abs/2206.04615
  - ToxiGen: https://arxiv.org/abs/2203.09509
  - MMLU Pro: https://arxiv.org/abs/2406.01574
  - GPQA: https://arxiv.org/abs/2311.12022
