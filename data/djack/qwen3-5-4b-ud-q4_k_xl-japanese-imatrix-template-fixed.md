# DJack/Qwen3.5-4B-UD-Q4_K_XL-Japanese-imatrix-template-fixed

## Resumen

DJack/Qwen3.5-4B-UD-Q4_K_XL-Japanese-imatrix-template-fixed es una republicación no oficial del modelo Qwen3.5-4B en formato GGUF, cuantizado en Q4_K_XL con una imatrix específica para japonés, elaborada por dahara1. El autor original del modelo base es Qwen; la cuantización y el ajuste de la matriz de importancia son de dahara1, y esta versión concreta la publica DJack. La particularidad de este repositorio es que no modifica los pesos: solo sustituye la plantilla de chat embebida en los metadatos del GGUF por la versión corregida que el propio dahara1 distribuye como fichero `chat_template.jinja` independiente.

El problema que resuelve es concreto: la plantilla de chat estándar de Qwen3.5 emite un bloque think vacío en los turnos históricos del asistente que no tienen contenido de razonamiento. Eso hace que el prompt renderizado difiera del procesado previamente, lo que rompe la reutilización de caché de prefijo en conversaciones multiturno o con uso de herramientas, obligando a reprocesar desde cero y aumentando la latencia y el consumo. La corrección añade una condición de guarda (`and reasoning_content`) en la plantilla, de modo que el bloque solo se emite cuando existe razonamiento real. La corrección no altera la corrección de las respuestas, solo el rendimiento en conversaciones encadenadas.

El modelo subyacente es un transformer denso de 4.205.751.296 parámetros (aproximadamente 4,2 mil millones), con licencia Apache 2.0 y soporte declarado de japonés e inglés. El repositorio ocupa 2,9 GB y está pensado para su uso en llama.cpp y en la aplicación PocketPal para iOS, con un conjunto de parámetros de generación validados por el autor en un iPhone 16 Pro.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3.5), según modelo base; detalles internos no disponibles en la información proporcionada |
| Parametros totales | 4.205.751.296 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la información proporcionada; la configuración de referencia de PocketPal usa 8192 tokens |
| Tipos de cuantizacion | Q4_K_XL (con imatrix específica para japonés); otras cuantizaciones no disponibles en este repositorio |
| Idiomas soportados | Japonés (ja), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (metadatos reescritos; tensores idénticos al fichero origen) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base Qwen3.5-4B más allá de que se trata de un transformer denso de unos 4,2 mil millones de parámetros. No se especifican en la documentación proporcionada el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF, DPO u otras técnicas de alineación. Tampoco se documentan innovaciones como decodificación especulativa o atención lineal; de hecho, la configuración de referencia de PocketPal desactiva explícitamente la decodificación especulativa.

La innovación relevante de este repositorio es de tipo herramienta y metadatos, no de entrenamiento. Se parte del GGUF `Qwen3.5-4B-UD-Q4_K_XL.gguf` del repositorio de dahara1, con sha256 `e57e3a553c1e90e1d320980fe5a8312650a6f3d9b9dc7764377d80b19192f097`, verificado contra el hash publicado por Hugging Face. La plantilla embebida se extrajo y se comparó con el `chat_template.jinja` independiente, encontrando exactamente una línea de diferencia: la condición de guarda que evita emitir el bloque think vacío cuando no hay `reasoning_content`. La reescritura se realizó con `gguf-new-metadata` de las herramientas oficiales gguf-py de llama.cpp, usando `--chat-template-file`, que solo reescribe metadatos y copia los tensores literalmente. Tras la reescritura se volvió a extraer la plantilla para confirmar la presencia de la condición corregida. La cuantización Q4_K_XL con imatrix japonesa es obra de dahara1 y no se detalla su procedimiento en esta documentación.

## Capacidades

- Generación de texto conversacional en japonés e inglés, orientada a chat multiturno.
- Modo de razonamiento (thinking) activable mediante la plantilla de chat; el modelo puede emitir contenido de razonamiento en un bloque think cuando se activa.
- Conversaciones multiturno con reutilización de caché de prefijo gracias a la corrección de la plantilla, lo que reduce el reprocesamiento en cada turno.
- Compatibilidad con flujos de uso de herramientas en la medida en que la plantilla y el runtime lo permitan; la corrección de la plantilla está motivada precisamente por conversaciones con tool use.
- Ejecución local en dispositivos móviles y en llama.cpp, con soporte de plantilla Jinja.
- Capacidades de código, matemáticas o visión: no disponibles en la información proporcionada para este modelo concreto.

## Casos de uso

- Asistente conversacional en japonés en dispositivos iOS: el modelo está pensado para PocketPal en iPhone, con un conjunto de parámetros validados (contexto 8192, GPU layers 99, Flash Attention activado, caché K/V en Q8_0) y un uso máximo de memoria medido de 2 GB sobre 8 GB. Es adecuado por su tamaño de 4,2 mil millones de parámetros en Q4_K_XL y su imatrix optimizada para japonés.
- Chat multiturno con caché de prefijo: la corrección de la plantilla evita que los turnos históricos sin razonamiento emitan bloques think vacíos, de modo que la reutilización de caché funciona y las respuestas encadenadas son más rápidas y generan menos calor. Ideal para conversaciones largas en móvil.
- Integración en llama.cpp con plantilla externa: si se prefiere mantener el GGUF original, se puede pasar `--chat-template-file chat_template.jinja` para obtener el mismo comportamiento corregido sin cambiar de fichero.
- Prototipado de agentes con tool calling en local: al no romperse la caché de prefijo en conversaciones con herramientas, resulta viable para pruebas de flujos multi-step en entornos con recursos limitados.
- Despliegue en entornos con requisitos de licencia permisiva: la licencia Apache 2.0 permite uso comercial y modificación, lo que facilita su incorporación en productos propietarios.
- Evaluación de cuantizaciones con imatrix para japonés: útil para investigadores que quieran comparar el efecto de una imatrix específica de idioma frente a cuantizaciones genéricas en tareas japonesas.

## Benchmarks y rendimiento

Los únicos datos de rendimiento publicados en la información disponible son mediciones de velocidad en un iPhone 16 Pro con PocketPal, no benchmarks de calidad:

| Métrica | Valor | Condiciones |
|---|---|---|
| Procesamiento de prompt | 182,9 tokens/s | PP 512, iPhone 16 Pro, PocketPal |
| Generación de tokens | 15,0 tokens/s | TG 128, iPhone 16 Pro, PocketPal |
| Memoria máxima usada | 2 GB / 8 GB | iPhone 16 Pro, PocketPal |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible. El autor remite explícitamente al repositorio base para cualquier dato sobre calidad, cuantización o benchmarks del modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero GGUF ocupa 2,9 GB; en la práctica, con contexto de 8192 y caché K/V en Q8_0, el uso medido en iPhone 16 Pro fue de 2 GB. En GPU de escritorio, se puede estimar un consumo en torno a 3-4 GB con contexto moderado, aunque no se proporcionan mediciones específicas.
- GPU recomendadas: no se especifican en la información proporcionada. Por tamaño, cabe en GPU de consumo como RTX 3060, RTX 4060, RTX 4070 o superiores; también en A100/H100 si se busca throughput alto, aunque no hay datos publicados.
- Cabe en GPU de consumo: sí, por el tamaño del fichero (2,9 GB) y el uso de memoria medido en móvil (2 GB). Cualquier GPU con 4 GB o más de VRAM debería poder ejecutarlo con contexto moderado.
- Opciones de despliegue: llama.cpp (con `--chat-template-file` si se usa el fichero original), PocketPal en iOS, y cualquier runtime compatible con GGUF y plantillas Jinja. No se mencionan vLLM, TGI ni Ollama en la documentación, aunque al ser GGUF es compatible con Ollama y llama.cpp en general.
- Latencia y throughput: en iPhone 16 Pro, 182,9 tokens/s de procesamiento de prompt y 15,0 tokens/s de generación. No hay mediciones en GPU de escritorio.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de calidad ni de comparaciones publicadas en la información proporcionada. Como referencia estructural, se puede comparar con el modelo base y con la variante sin corrección de plantilla:

| Modelo | Parámetros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| DJack/Qwen3.5-4B-UD-Q4_K_XL-Japanese-imatrix-template-fixed | 4,2 B | No disponible (config de referencia 8192) | GGUF Q4_K_XL | Apache 2.0 | Plantilla embebida corregida; pesos idénticos al base |
| dahara1/Qwen3.5-4B-UD-japanese-imatrix | 4,2 B | No disponible | GGUF Q4_K_XL | Apache 2.0 | Plantilla embebida sin corregir; mismos pesos |
| Qwen/Qwen3.5-4B | 4,2 B | No disponible | Safetensors (original) | Apache 2.0 | Modelo original sin cuantizar |

No se han publicado comparaciones de rendimiento frente a otras alternativas en la información disponible.

## Limitaciones y advertencias

- La corrección afecta únicamente a la plantilla de chat embebida; no mejora la calidad de las respuestas ni corrige posibles sesgos o alucinaciones del modelo base.
- El modelo solo declara soporte de japonés e inglés; su rendimiento en castellano u otros idiomas no está documentado y podría ser deficiente.
- Es una republicación no oficial: el autor indica explícitamente que no está afiliado a dahara1. Cualquier duda sobre calidad, cuantización o benchmarks debe consultarse en el repositorio base.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo original Qwen3.5-4B y de la cuantización de dahara1, ya que este repositorio solo añade la corrección de metadatos.
- Riesgo de alucinación: no se documenta ninguna mitigación específica; como todo modelo de 4,2 B, es propenso a errores factuales, especialmente en tareas de conocimiento amplio.
- El modo de razonamiento (thinking) viene activado por defecto al cargar el modelo en PocketPal; el autor recomienda desactivarlo para chat cotidiano por velocidad y consumo, y activarlo solo cuando se requiera.
- La configuración de referencia está validada en iPhone 16 Pro; el rendimiento en otros dispositivos puede variar.
- No se documentan limitaciones específicas de contexto más allá de la configuración de 8192 tokens usada en las pruebas.

## Enlaces

- Repositorio de este modelo: https://huggingface.co/DJack/Qwen3.5-4B-UD-Q4_K_XL-Japanese-imatrix-template-fixed
- Repositorio base (dahara1): https://huggingface.co/dahara1/Qwen3.5-4B-UD-japanese-imatrix
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen3.5-4B
- llama.cpp / gguf-py: https://github.com/ggml-org/llama.cpp
- Informe del problema de caché en r/LocalLLaMA: https://www.reddit.com/r/LocalLLaMA/comments/1sg076h/i_tracked_a_major_cache_reuse_issue_down_to_qwen/
