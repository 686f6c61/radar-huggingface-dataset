# alea-institute/alea-dory-1b-45b-sw64k

## Resumen

ALEA Dory 1.16B es un modelo de lenguaje recurrente en fase de research preview, publicado por alea-institute bajo el identificador `alea-dory-1b-45b-sw64k`. Se trata de un transformer recurrente en el que los bloques centrales se comparten y se recorren dos veces, entrenado con un currículo de 45.000 millones de posiciones y un tokenizador propio denominado SW64K. El checkpoint disponible corresponde al paso 21.000, tras procesar 10.989.127.079 posiciones de entrada.

El modelo tiene 1.158.184.960 parámetros de pesos completos según los metadatos del Hub. El objetivo declarado es explorar arquitecturas recurrentes de bajo coste computacional frente a transformadores densos equivalentes. La mezcla de entrenamiento incluye material fundacional, texto natural y ejemplos de tareas, con enmascarado de respuestas en los casos indicados.

La relevancia del lanzamiento es experimental: se publica como vista previa de investigación, con soporte en Transformers y sin datos de licencia, idiomas ni benchmarks publicados en esta ficha. El repositorio ocupa 101,9 GB, un tamaño desproporcionado para sus 1,16B de parámetros, lo que sugiere que el commit incluye estados optimizador, checkpoints intermedios o artefactos de entrenamiento además de los pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer recurrente con bloques centrales compartidos y dos pasadas |
| Parametros totales | 1.158.184.960 |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors |
| Tokenizador | SW64K (vocabulario propio) |
| Checkpoint | step-021000 (10.989.127.079 posiciones de entrada) |
| Libreria | transformers |
| Pipeline | text-generation |
| Tamano del repositorio | 101,9 GB |

## Arquitectura y entrenamiento

La arquitectura se describe como un modelo de lenguaje recurrente: los bloques intermedios son compartidos entre sí y se ejecutan en dos pasadas sobre la misma secuencia de estados ocultos. El entrenamiento emplea un currículo de 45B posiciones ("45B-position curriculum") y el tokenizador SW64K, un vocabulario de 64K entradas propio del proyecto. No se especifica la dimensión de los estados ocultos, el número de cabezas de atención ni la profundidad de bloques únicos.

La mezcla de datos cubre material fundacional, texto natural y ejemplos de tareas, aplicando response masking en los casos en que el autor lo indica. No se mencionan fases de RLHF ni DPO, ni detalles de composición porcentual del dataset. El manifiesto de datos y los hiperparámetros de entrenamiento están en `training_progress.json` dentro del repositorio. La carga debe hacerse con el soporte estándar de Transformers para modelos Dory y con `trust_remote_code=False`, lo que implica que la implementación de la arquitectura ya está integrada en la librería o se resuelve sin código remoto.

## Capacidades

- Generacion de texto autoregresiva en modelo de lenguaje.
- Modo conversacional, según el tag `conversational` del Hub.
- Uso de un tokenizador propio (SW64K), no compatible con tokenizadores estándar tipo Llama o GPT.
- Capacidad de ejecutar bloques recurrentes con dos pasadas por paso de decodificación, lo que implica coste adicional por token frente a un transformer denso de igual tamaño.
- Compatibilidad con endpoints del Hub (`endpoints_compatible`).
- No se documentan capacidad de tool calling, function calling, agentes, razonamiento multi-paso explícito, matemáticas ni vision.
- No se documenta soporte multilingüe ni idiomas específicos.

## Casos de uso

- Investigacion en arquitecturas recurrentes: el modelo sirve como baseline para medir si las dos pasadas sobre bloques compartidos mejoran la perplejidad frente a un denso de 1,16B; el código Dory y el checkpoint permiten reproducir experimentos de ablatión.
- Experimentacion con tokenizadores de 64K: el vocabulario SW64K permite analizar el impacto del vocabulario en la eficiencia por token y comparar con tokenizadores de 32K o 128K en tareas de densidad de compresión.
- Evaluacion de currículos de entrenamiento: el checkpoint step-021000 tras 10.989 millones de posiciones (sobre un currículo declarado de 45B) permite estudiar la curva de aprendizaje intermedia y trazar la progresión con `training_progress.json`.
- Prototipos de generacion de texto en entornos de investigación: su tamaño de 1,16B permite inferencia en una GPU consumer de gama media para pruebas de generación, siempre que el contexto y la cuantización estén disponibles.
- Estudio de response masking: los ejemplos de tareas de la mezcla de entrenamiento con enmascarado de respuestas permiten analizar el efecto de esta técnica en el ajuste hacia tareas específicas.
- Benchmarking comparativo interno: sirve como referencia de arquitectura recurrente en comparaciones frente a modelos densos de parámetros similares (p. ej., SmolLM2-1.7B, Qwen2.5-1.5B) midiendo coste de inferencia y calidad.
- Fine-tuning de bajo rango en tareas cerradas: el tamaño de 1,16B con safetensors y Transformers facilita LoRA o QLoRA, siempre que se resuelva la falta de licencia para uso comercial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: alrededor de 2,3 GB solo de pesos (1.158.184.960 parámetros × 2 bytes), más memoria de activaciones; con overhead de Transformers, cabe holgadamente en GPUs de 8 GB.
- En cuantización de 8 bits: aproximadamente 1,2 GB de pesos; en 4 bits, alrededor de 0,6 GB, más la memoria del tokenizador y del KV cache. No obstante, no se han publicado tipos de cuantización oficiales.
- GPU recomendadas para investigación: RTX 4090, A10G, L4, A100 o H100; para un modelo de 1,16B ninguna es imprescindible, y una RTX 3060 de 12 GB o una RTX 4070 bastan para generación.
- Cabe en GPU consumer de gama media (RTX 3060, 4060 Ti, 4070) en fp16 o bf16.
- Opciones de despliegue: Transformers con soporte nativo Dory; no hay confirmación de soporte en vLLM, llama.cpp, Ollama ni TGI, y la ausencia de publicaciones en GGUF sugiere que llama.cpp/Ollama no son opciones disponibles actualmente.
- Latencia y throughput estimados: no disponibles; la ejecución de dos pasadas sobre bloques centrales añade coste computacional respecto a un denso de igual tamaño, pero no hay cifras publicadas.
- Nota sobre el repo de 101,9 GB: el tamaño indica que, además de dos archivos safetensors de ~2,3 GB, se incluyen otros artefactos (posiblemente checkpoints intermedios o estados optimizador) que hay que descargar selectivamente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Arquitectura | Disponibilidad |
|---|---|---|---|---|---|
| ALEA Dory 1.16B | 1,16B | No disponible | No disponible | Recurrente (2 pasadas) | Hugging Face |
| SmolLM2-1.7B | 1,7B | 8K–32K (según variante) | Apache 2.0 | Transformer denso | Hugging Face |
| Qwen2.5-1.5B | 1,5B | 32K (extensible) | Apache 2.0 | Transformer denso | Hugging Face |
| Gemma-2-2B | 2,6B | 8K | Gemma Terms | Transformer denso | Hugging Face |

La comparación es estructural: no hay datos de rendimiento publicados para ALEA Dory, por lo que no puede establecerse ranking de calidad. La ventaja diferenciadora es la arquitectura recurrente con bloques compartidos, mientras que los modelos comparables tienen contexto y licencia explícitos, y Dory no.

## Limitaciones y advertencias

- Licencia no disponible: no puede asumirse uso comercial ni redistribución; hay que contactar con alea-institute antes de usar el modelo en producción.
- Idiomas no especificados: no puede afirmarse soporte para castellano ni otro idioma sin evaluación previa.
- Longitud de contexto no publicada: no se conoce la ventana máxima y no debe asumirse soporte para contextos largos (el nombre "sw64k" apunta al tokenizador de 64K, no a una ventana de contexto de 64K).
- Es un research preview en step-021000 de un currículo declarado de 45B posiciones: está subentrenado respecto al plan completo.
- Riesgo de alucinación inherente a modelos de 1,16B; sin benchmarks no puede cuantificarse.
- La ausencia de datos de RLHF/DPO en la documentación implica que el alineamiento conversacional puede ser limitado.
- Tokenizador SW64K propio: requiere usar el tokenizador correspondiente y puede presentar diferencias en eficiencia y cobertura multilingüe frente a vocabularios estándar.
- Carga con `trust_remote_code=False` exigida por el autor; no se recomienda habilitar código remoto sin auditar.
- Repositorio de 101,9 GB: la descarga completa es impractical en entornos con ancho de banda limitado; usar descarga selectiva de archivos.
- No hay soporte confirmado de cuantizaciones ni de motores de alta concurrencia (vLLM, TGI), lo que limita despliegues en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alea-institute/alea-dory-1b-45b-sw64k
- Perfil de la organizacion: https://huggingface.co/alea-institute
- No se han encontrado en la busqueda web papers, blogs, repositorios de codigo ni demos oficiales asociados al modelo. Los resultados web obtenidos ("Alea" como empresa de mobiliario, MathALÉA, Dofus roguelite y agregador de casino) no estan relacionados con alea-institute ni con este modelo.
