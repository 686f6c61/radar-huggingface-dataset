# cometadata/funding-extraction-inkling-2-mini-pedagogical-rl-multiformat-multilingual

## Resumen
Este modelo es un ajuste fino de Inkling 2 Mini, desarrollado por thinkingmachines y afinado por cometadata para la extracción de metadatos estructurados de financiación científica. Concretamente, extrae entidades financiadoras, identificadores de becas, títulos y esquemas de financiación a partir de declaraciones de financiación en artículos académicos, fragmentos contextuales y pasajes degradados por OCR o PDF. Cubre 24 idiomas y está orientado a información científica multilingüe.

El ajuste se realizó mediante un proceso de Pedagogical RL en cuatro rondas sobre la infraestructura Tinker, después de un calentamiento SFT. El modelo base es Inkling 2 Mini, con arquitectura propietaria del ecosistema Inkling y un tamaño no especificado en la información disponible. El checkpoint principal está distribuido en formato MXFP8 listo para vLLM.

Su relevancia actual radica en la dificultad de extraer de forma fiable y multilingüe metadatos de financiación desde textos académicos ruidosos, una tarea con alto valor para bibliotecas digitales, agencias de financiación y sistemas de indexación científica. El modelo combina razonamiento nativo con parada temprana configurable y una salida final en JSON estricto.

## Especificaciones técnicas
| Parámetro | Valor |
|---|---|
| Arquitectura | Inkling 2 Loop, con modo de razonamiento nativo y parser específico `inkling` |
| Parámetros totales | No disponible |
| Parámetros activos | No disponible |
| Longitud de contexto | 32.768 tokens recomendados en servidor vLLM; contexto nativo del backbone no disponible |
| Tipos de cuantización | MXFP8 (UE8M0), formato de estado FP32 del adaptador PEFT exportado aparte; FP8 |
| Idiomas soportados | 24 idiomas: búlgaro, catalán, checo, alemán, inglés, español, francés, gallego, húngaro, indonesio, italiano, japonés, coreano, malayo, neerlandés, polaco, portugués, ruso, eslovaco, serbio, turco, ucraniano, vietnamita y chino |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors, 25 shards, MXFP8; adaptador LoRA rank-64 en rama `tinker-adapter-v4`; adaptador FP32 de 386 tensores en repositorio PEFT separado |

## Arquitectura y entrenamiento
El modelo parte de Inkling 2 Mini, un backbone del ecosistema Inkling equipado con un modo de razonamiento controlado mediante `reasoning_effort`. El ajuste fine-tuning se llevó a cabo en dos fases. La primera consistió en un calentamiento SFT de 163 actualizaciones sobre 20.848 filas con `effort=0.0`. La segunda aplicó cuatro rondas iterativas de Pedagogical RL con tres subetapas por ronda: RL con profesor privilegiado y puntuación de alcanzabilidad consciente de picos, cosecha de demostraciones exactas frente al oro y asimilación del estudiante guiada por perplejidad, mapeando las etiquetas `student_thinking` a tokens de razonamiento nativos de Inkling a `effort=0.5`, con un 40% de repetición de autodestilación limpia a `effort=0.5`.

En la cuarta ronda se añadieron alineamientos simétricos de propietario multi-entidad para todos los identificadores de beca, recompensas split-beta por campo (beta=1.0 para financiador, esquema y título; beta=0.80 para identificador de beca con `flat_id_weight=0.02`) y refinamientos guiados por validación para compuestos con barra, paréntesis y cláusulas locales. El conjunto de datos de entrenamiento proviene de `cometadata/funding-entity-extraction-dataset-mix-multi-format-multilingual`, con 20.848 filas de entrenamiento SFT, 4.238 filas de entrenamiento RL y 2.091 filas de validación RL, sin solapamiento de texto ni de artículos con los conjuntos de prueba reservados.

## Capacidades
- Extracción de metadatos de financiación con salida en array JSON estructurado con financiador, identificadores de beca, esquema de financiación y título de la beca.
- Razonamiento nativo controlable con `reasoning_effort` (valor de entrenamiento: 0.5); vLLM separa el bloque de razonamiento del JSON final mediante `--reasoning-parser inkling`.
- Robustez ante pasajes degradados por OCR o PDF, así como ante fragmentos contextuales de artículo.
- Cobertura multilingüe en 24 idiomas, con validación específica en conjuntos multilingües balanceados en Unicode.
- Extracción de múltiples entidades financiadoras por declaración, incluyendo fundadores nulos en programas independientes.
- Alineamiento de propietarios de becas compartidas e implícitas en artículos de tipo `award_ownership`.
- Generación conversacional y de texto estándar, aunque su especialización principal es la extracción estructurada.
- Compatible con vLLM, PEFT y el ecosistema Tinker; no consta soporte de tool calling genérico ni capacidades de visión o audio.

## Casos de uso
- Indexación de agencias financiadoras en repositorios académicos: el modelo analiza declaraciones de financiación en PDF y extrae financiadores normalizados y códigos de beca para enlazar artículos con registros de agencias, con ventaja frente a reglas basadas en expresiones regulares por su multilingüismo y robustez ante OCR.
- Enriquecimiento de metadatos en plataformas de publicación científica: al integrarse en pipelines de ingestión, normaliza declaraciones heterogéneas a JSON y permite consultas estructuradas por agencia, país o título de beca, con 93,43% de macro F1 en financiador en los conjuntos multilingües.
- Auditoría de conflictos de interés y agradecimientos: detecta programas independientes con financiador nulo y becas compartidas entre varias instituciones, útil en oficinas de integridad científica.
- Cuantificación de inversión pública y privada en investigación: al extraer identificadores de beca de forma sistemática en 24 idiomas, facilita informes comparativos por país y organismo con cobertura no restringida al inglés.
- Extracción sobre corpus con ruido de escaneo: el entrenamiento incluido en el conjunto multiformato hace al modelo adecuado para pasajes degradados por OCR en archivos históricos o digitalizaciones antiguas.
- Asistente conversacional para investigadores: recibe un fragmento de agradecimiento y devuelve el desglose estructurado de financiación como respuesta a una consulta simple, permitiendo interfaces de consulta bibliográfica en lenguaje natural.
- Validación en base de datos de becas: la salida JSON estricta con campos fijos permite comparar automáticamente contra registros oficiales y detectar becas mal atribuidas o inexistentes.

## Benchmarks y rendimiento
| Evaluación | Métrica | PRL v4 | GRPO v5 | Diferencia |
|---|---|---|---|---|
| Cinco suites congeladas (`5.305` filas, `balanced`) | Macro Funder F1 | 91,88% | 91,13% | +0,75 |
| Cinco suites congeladas | Macro Award ID F1 | 89,81% | 88,73% | +1,08 |
| Cinco suites congeladas | Macro Scheme F1 | 75,56% | 74,74% | +0,82 |
| Cinco suites congeladas | Macro Title F1 | 69,94% | 64,80% | +5,14 |
| Tres suites `topup_multilingual` (`1.923` filas, `unicode_balanced`) | Macro Funder F1 | 93,43% | 91,96% | +1,47 |
| Tres suites `topup_multilingual` | Macro Award ID F1 | 88,13% | 87,95% | +0,18 |
| 343 artículos Hub `included` `award_ownership` | Exact owner-set accuracy | 72,89% | 69,97% | +2,92 |
| 343 artículos Hub `included` `award_ownership` | Link F1 | 78,61% | 77,14% | +1,47 |

PRL v4 gana en 27 de 32 celdas suite-por-campo y 13 de 16 celdas sobre fundadores y códigos de beca frente a la variante GRPO v5 del mismo backbone. No constan comparativas con modelos generalistas en MMLU, HumanEval o GSM8K.

## Requisitos de hardware
- No se proporciona el número de parámetros del backbone ni estimaciones de VRAM; el tamaño del repositorio es de 32,7 GB.
- El checkpoint principal es MXFP8, lo que reduce la huella frente a un equivalente en BF16 de tamaños similares, pero el tamaño exacto del modelo base sigue sin especificar.
- Se recomienda despliegue en servidor con vLLM y `--max-model-len 32768`, `--language-model-only` y `--enforce-eager`. Con esos parámetros necesita GPU con memoria suficiente para albergar el modelo y la caché KV completa a 32.768 tokens.
- GPU compatibles específicas no indicadas. Con 32,7 GB en disco y cuantización de 8 bits, se requiere una GPU profesional (A100 80 GB, H100, L40S) para 32k de contexto; no cabe garantizado en GPUs de consumo sin reducir el contexto.
- No se han publicado datos de latencia o throughput.
- Opciones de despliegue: vLLM con `--reasoning-parser inkling`, formato FP8 y el adaptador PEFT separado parainferencia con Transformers 5.24.1 y PEFT 0.22.0. No se ofrecen pesos GGUF ni la integración con Ollama.

## Comparativa con modelos similares
| Modelo | Relación | Licencia | Notas |
|---|---|---|---|
| `cometadata/funding-extraction-inkling-2-mini-grpo-mixed-reward-multiformat-multilingual-variant` | Predecesor directo del mismo backbone con recompensa mixta GRPO | Apache-2.0 | PRL v4 supera a GRPO v5 en las métricas listadas; cuantización específica del predecesor no disponible |
| `cometadata/funding-extraction-inkling-2-mini-pedagogical-rl-multiformat-multilingual-peft` | Adaptador del mismo modelo en PEFT | Apache-2.0 | No es un modelo independiente; se usa con Transformers y PEFT |
| `thinkingmachines/Inkling-2-Mini` | Backbone original sin ajustar | No disponible en la fuente | No consta como extractor especializado de metadatos de financiación |
| Alternativas generalistas de extracción de información en 24 idiomas | No disponibles en la fuente | No disponible | No se proporcionan comparativas |

## Limitaciones y advertencias
- Especialización estrecha: el modelo está entrenado para un esquema JSON concreto de financiación; puede generar salidas inconsistentes si se le pide un formato o campos distintos.
- Requiere `--reasoning-parser inkling` y `chat_template_kwargs` con `reasoning_effort=0.5` en vLLM; omitir esta configuración degrada el parseo de la salida JSON.
- Entrenado con `effort=0.5`; otros valores de `reasoning_effort` no han sido validados.
- Contexto de 32.768 tokens en despliegue recomendado; entradas por encima pueden truncarse sin error explícito.
- Riesgo de alucinación en identificadores de beca cuando el texto está muy degradado o incompleto; no consta una verificación automática contra registros oficiales.
- No se han publicado evaluaciones de sesgos; el modelo hereda los sesgos del backbone y del conjunto de datos de financiación científica, predominantemente en inglés y en países con mayor producción científica.
- Licencia Apache-2.0 permite uso comercial, pero las obligaciones de atribución y de aviso aplican; conviene revisar la documentación del backbone base.
- Los datos de entrenamiento proceden del conjunto indicado con separaciones declaradas sin solapamiento frente a pruebas reservadas; no hay verificación independiente publicada.
- Estado temprano del modelo: 0 descargas y 0 me gusta en el momento del registro, sin pruebas de terceros ni resultados reproducidos de forma independiente.
- No se ha validado el rendimiento fuera de las tareas de extracción de financiación; no debe asumirse su calidad como modelo de chat general.

## Enlaces
- [Hugging Face: cometadata/funding-extraction-inkling-2-mini-pedagogical-rl-multiformat-multilingual](https://huggingface.co/cometadata/funding-extraction-inkling-2-mini-pedagogical-rl-multiformat-multilingual)
- [Rama `tinker-adapter-v4`](https://huggingface.co/cometadata/funding-extraction-inkling-2-mini-pedagogical-rl-multiformat-multilingual/tree/tinker-adapter-v4)
- [Repositorio PEFT en FP32](https://huggingface.co/cometadata/funding-extraction-inkling-2-mini-pedagogical-rl-multiformat-multilingual-peft)
- [Conjunto de datos de entrenamiento](https://huggingface.co/datasets/cometadata/funding-entity-extraction-dataset-mix-multi-format-multilingual)
- [Modelo base: thinkingmachines/Inkling-2-Mini](https://huggingface.co/thinkingmachines/Inkling-2-Mini)
- [Variante GRPO v5 de comparación](https://huggingface.co/cometadata/funding-extraction-inkling-2-mini-grpo-mixed-reward-multiformat-multilingual-variant)
