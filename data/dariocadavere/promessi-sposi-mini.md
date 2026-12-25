# dariocadavere/promessi-sposi-mini

## Resumen

Promessi Sposi Mini GPT es un modelo de lenguaje de tipo transformer decoder-only de 1,07 millones de parametros, desarrollado por el usuario de Hugging Face dariocadavere. Se ha entrenado especificamente sobre la novela *I Promessi Sposi* de Alessandro Manzoni, utilizando como base el corpus de literatura italiana de Project Gutenberg y el dataset alberto98fx/Letteratura-Italiana.

Se trata de un modelo de escala muy reducida (del orden de un millón de parametros), pensado como experimento de entrenamiento y demostracion de una arquitectura GPT aplicada a un único dominio literario. Utiliza un tokenizador SentencePiece con vocabulario BPE de 2048 tokens y una ventana de contexto de 128 tokens.

Su relevancia es limitada fuera del ámbito educativo o experimental: no cuenta con licencia declarada, no tiene descargas ni interacciones registradas y la demo indicada por el autor aparece como "en curso de actualizacion". Es util como caso de estudio de entrenamiento de modelos pequenos sobre corpus literarios muy acotados, no como modelo de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only tipo GPT (d_model 128, n_layer 4, n_head 2) |
| Parametros totales | ~1,07 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128 tokens (block_size) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | italiano (corpus de entrenamiento); no se declara lista oficial de idiomas |
| Licencia | no disponible |
| Formato de pesos | no disponible (la model card no lo especifica) |
| Tokenizador | SentencePiece, BPE con vocabulario de 2048 tokens |
| Perfil de uso | experimental / educativo |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de transformer decoder-only (estilo GPT) con 4 capas, dimension de modelo de 128, 2 cabezas de atencion y una longitud maxima de bloque de 128 tokens. El vocabulario lo gestiona un tokenizador SentencePiece entrenado con BPE y un tamano de 2048 tokens, muy inferior al de los modelos generalistas, lo que refleja la naturaleza especializada del corpus.

El entrenamiento se realizo sobre texto de *I Promessi Sposi* procedente de Project Gutenberg y del dataset alberto98fx/Letteratura-Italiana. La model card no indica el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si se aplico RLHF, DPO u otra fase de alineamiento. Tampoco se documentan innovaciones tecnicas adicionales como decodificacion especulativa o mecanismos de atencion lineal.

## Capacidades

- Generacion de texto en italiano a partir de un prompt, con un tono y vocabulario heredados del corpus literario de Manzoni.
- Continuacion y autocompletado de fragmentos estilisticamente proximos a la obra *I Promessi Sposi*.
- Utilidad limitada como modelo didactico para estudiar el ciclo de entrenamiento de un GPT en miniatura.
- No consta soporte de tool calling ni de function calling.
- No consta soporte de razonamiento multi-paso ni comportamiento de agente.
- No consta soporte multilingue declarado; el tokenizador reducido de 2048 tokens dificulta el manejo de idiomas distintos del italiano.
- No consta capacidad de vision, audio ni modo de razonamiento explicito con etiquetas think.

## Casos de uso

- Experimentacion educativa sobre el ciclo completo de entrenamiento de un transformer: sirve para ilustrar el efecto del tamano de vocabulario, del numero de capas y de la ventana de contexto en un modelo de apenas un millon de parametros.
- Generacion de continuaciones literarias fieles al estilo de Manzoni en ejercicios de escritura creativa o talleres literarios, dado que el corpus de entrenamiento esta restringido a la novela.
- Prototipado de pipelines de tokenizacion SentencePiece con vocabulario reducido, para demostrar la integracion de un `spm.model` en scripts de inferencia en Python, tal y como sugiere la model card.
- Analisis de memorizacion y sobreajuste en modelos pequenos: al entrenarse sobre un unico texto, permite estudiar como un modelo de 1,07 M de parametros reproduce fragmentos del corpus.
- Material docente para asignaturas de procesamiento del lenguaje natural: muestra como se define y entrena una arquitectura GPT basica con d_model 128, 4 capas y 2 cabezas.
- Evaluacion comparativa de estrategias de cuantizacion y despliegue en entornos muy limitados, ya que el modelo cabe holgadamente en memoria de cualquier dispositivo portatil si se obtienen pesos en formatos compatibles.
- Pruebas de concepto de integracion en herramientas de autocompletado de dominio muy acotado (texto de la novela), siempre con expectativas limitadas por los 128 tokens de contexto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa (1,07 M de parametros en fp32 equivalen a unos 4,3 MB de pesos, mas overhead de tokenizador y activaciones); en la practica, puede ejecutarse en CPU.
- GPU recomendadas: no requiere GPU dedicada; cualquier GPU consumer antigua o moderna es sobrada. No se dispone de datos especificos para A100, H100 o RTX 4090.
- Cabe en cualquier GPU consumer, incluidos portatiles con graficos integrados, dado el tamano minimo del modelo.
- Opciones de despliegue: no se documenta ningun formato ni backend; por la naturaleza de la model card (tokenizador SentencePiece y bloque de 128 tokens) es previsible un script en PyTorch puro, pero no hay confirmacion de compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles. La ventana de contexto de 128 tokens y el bajo numero de parametros sugieren tiempos de generacion muy bajos, pero no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Promessi Sposi Mini GPT | ~1,07 M | 128 tokens | no disponible | Hugging Face (0 descargas, 0 likes) | Especializado en *I Promessi Sposi* |
| Alternativas de ~1 M de parametros orientadas a literatura italiana | no disponible | no disponible | no disponible | no disponible | No se identifican comparables directos publicados |
| GPT-2 small (open) | 124 M | 1024 tokens | MIT | Hugging Face | Modelo generalista, 115 veces mas grande |
| TinyStories-small (modelos de ~1-5 M) | ~1-5 M | variable | MIT / Apache | Hugging Face | Entrenados para narrativa infantil en ingles |

No se dispone de comparaciones oficiales con modelos de la misma categoria y tamano entrenados en italiano. Los modelos citados en la tabla se incluyen solo como referencia orientativa por escala o dominio.

## Limitaciones y advertencias

- La licencia no esta declarada, por lo que no se puede garantizar el uso comercial. Es un riesgo relevante para cualquier despliegue en produccion.
- El modelo tiene 1,07 M de parametros y un contexto de 128 tokens: su capacidad generativa es muy limitada y queda practicamente restringida a la reproduccion del estilo y vocabulario del corpus de entrenamiento.
- Al entrenarse sobre un unico libro, es esperable un fuerte sobreajuste y memorizacion de fragmentos del texto, con alta probabilidad de generar contenido repetitivo o sin sentido fuera del dominio.
- El vocabulario BPE de 2048 tokens es muy reducido y provoca un alto riesgo de tokenizacion suboptima en cualquier texto que no sea italiano formal.
- No hay informacion sobre datos de entrenamiento detallados, numero de tokens ni metodologia de evaluacion, lo que impide validar la calidad del modelo.
- No se declara ningun proceso de alineamiento (RLHF, DPO) ni filtros de seguridad; no debe usarse en aplicaciones orientadas a usuario final sin supervision.
- La demo indicada en la model card esta marcada como "en curso de actualizacion", por lo que su disponibilidad no esta garantizada.
- No se documenta el formato de pesos; la carga puede requerir reconstruir la arquitectura manualmente segun los hiperparametros indicados.
- Riesgo de alucinacion y de generacion de texto sin coherencia especialmente alto dado el tamano y el contexto de 128 tokens.

## Enlaces

- Hugging Face: https://huggingface.co/dariocadavere/promessi-sposi-mini
- Dataset de referencia citado en la model card: alberto98fx/Letteratura-Italiana (en Hugging Face)
- Fuente del texto: Project Gutenberg (*I Promessi Sposi* de Alessandro Manzoni)
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion disponible.
