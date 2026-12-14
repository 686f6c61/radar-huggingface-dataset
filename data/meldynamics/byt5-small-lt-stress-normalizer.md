# meldynamics/byt5-small-lt-stress-normalizer

## Resumen

ByT5-small Lithuanian stress normalizer es un modelo de normalización de texto para lituano desarrollado por meldynamics. Se trata de un ajuste fino de google/byt5-small, un transformer encoder-decoder byte-level de aproximadamente 300 millones de parámetros, especializado en dos tareas acopladas: añadir marcas de acentuación (grave, aguda, tilde como caracteres combinantes) al texto lituano escrito y expandir números a palabras en el caso y género gramatical correctos.

El modelo resuelve un problema concreto de la cadena de procesamiento de texto-a-voz (TTS) en lituano: el texto escrito carece de marcas de acentuación y contiene cifras y abreviaturas que deben verbalizarse respetando la flexión nominal. La salida del modelo es texto "hablado" acentuado, listo para un sintetizador de voz. Es relevante porque el lituano es un idioma de bajos recursos y existen pocos modelos dedicados a esta tarea específica.

El autor lo describe explícitamente como un proyecto de experimentación (sandbox), no como un normalizador de producción. Reconoce que la normalización a menudo requiere interpretación contextual (si "2" se lee como du, dvi, dviem o antras; si "5 val." es una hora o una duración), tarea propia de modelos de lenguaje grandes, y propone una ruta de agente en la que un LLM interpreta y este modelo solo aplica el acento. Todas las métricas publicadas miden concordancia con el acento automático del corpus, no precisión verificada humanamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder byte-level (T5/ByT5) |
| Parametros totales | 299.637.760 (~300 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (entrada de hasta ~2.000 bytes UTF-8, una frase por entrada) |
| Tipos de cuantizacion | no disponible (evaluado en bf16; el repo contiene safetensors) |
| Idiomas soportados | lituano (lt) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors (repo de 1,2 GB) |

## Arquitectura y entrenamiento

El modelo parte de google/byt5-small, una variante de T5 que opera directamente sobre bytes UTF-8 en lugar de tokens de subpalabra. Esta elección es coherente con la tarea: los caracteres combinantes de acentuación (U+0300, U+0301, U+0303) y las secuencias de dígitos se manejan sin depender de un vocabulario de subpalabras que podría fragmentarlos o no cubrirlos. La arquitectura es un transformer encoder-decoder estándar de tipo T5, con unos 300 millones de parámetros.

El ajuste fino se realizó sobre dos corpus publicados por el mismo autor: meldynamics/lt-stress-normalization-corpus (con el método completo) y meldynamics/lt-stressed-corpus (corpus fuente acentuado). La model card advierte que los mapeos numéricos de los datos de entrenamiento no han pasado una auditoría humana completa de publicación, y que las puntuaciones publicadas miden concordancia con el acento automático del corpus, no exactitud verificada. Las evaluaciones se ejecutaron con decodificación greedy en bf16. No se detallan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo RLHF o DPO.

## Capacidades

- Acentuación de texto lituano escrito: inserta marcas de grave, aguda y tilde como caracteres combinantes.
- Expansión de números a palabras con flexión de caso y género (por ejemplo, "6 pagrindines" a "sesias pagrindines").
- Conservación del acento ya presente en la entrada: si el texto llega acentuado, lo mantiene.
- Procesamiento de texto ya "hablado": si la entrada ya es texto oral, solo aplica el acento.
- Manejo de cifras de varios dígitos, porcentajes, ordinales y fechas en contexto (con las limitaciones descritas más abajo).
- Entrada byte-level: tolera caracteres fuera del vocabulario típico de subpalabras.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Preprocesado para TTS en lituano: el modelo convierte texto escrito con cifras y sin acentos en texto oral acentuado, que es la entrada que espera un sintetizador para pronunciar correctamente las sílabas tónicas. Es su caso de uso principal y el que motiva el proyecto.
- Acentuación de corpus y diccionarios: util para enriquecer léxicos lituanos con marcas de acento de forma automática, aceptando revisión humana posterior dado que las métricas son de concordancia, no de exactitud verificada.
- Verbalización de cifras en documentos: expansión de números, porcentajes y ordinales a palabras con la flexión adecuada en textos administrativos o divulgativos, siempre que el contexto sea simple y cubierto por los datos de entrenamiento.
- Componente de una ruta de agente con LLM: según propone el propio autor, un LLM normaliza primero el texto escrito (interpretando abreviaturas, fechas y códigos) y este modelo aplica después únicamente el acento, aprovechando su especialización estrecha.
- Experimentación académica en normalización de idiomas de bajos recursos: sirve como caso de estudio de hasta dónde llega un modelo pequeño dedicado frente a un LLM general en una tarea de normalización textual.
- Prototipado de asistentes de voz en lituano: para demos y pruebas de concepto de pipelines TTS donde el coste computacional importa y se acepta una calidad no auditada.
- Etiquetado asistido de datos: generación de candidatos acentuados que un anotador humano revisa, reduciendo el esfuerzo manual en la creación de corpus acentuados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo incluye ejemplos cualitativos de entradas y salidas en filas de test reservadas, comparadas con la referencia del corpus, y advierte que las diferencias no son necesariamente errores, aunque la mayoría lo son. Entre los fallos documentados figuran errores de caso (por ejemplo, "sesių rajonų" frente a "šeši rajonų"), de colectivo ("ketveri" frente a "keturi") y de acento en homógrafos ("brangios"). No hay cifras de MMLU, HumanEval, GSM8K ni métricas cuantitativas de exactitud.

## Requisitos de hardware

- VRAM estimada: con ~300 millones de parámetros, la inferencia en bf16 requiere aproximadamente 0,6-0,8 GB solo para los pesos, más memoria para activaciones y caché; en la práctica cabe holgadamente en 2-4 GB de VRAM.
- GPU recomendadas: cualquier GPU consumer moderna sirve; una RTX 3060, RTX 4060 o superior es más que suficiente. Para lotes grandes, una A100 o H100 aporta throughput, pero no es necesaria.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU con 4 GB o más, e incluso en CPU para volúmenes moderados.
- Opciones de despliegue: transformers con PyTorch (uso documentado en la model card), text-generation-inference (el repo está marcado como compatible con endpoints), y en general cualquier runtime que cargue safetensors de T5; no se documenta soporte específico de llama.cpp, Ollama o vLLM.
- Latencia y throughput: no disponibles en la información proporcionada. La decodificación greedy en bf16 es el modo evaluado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| meldynamics/byt5-small-lt-stress-normalizer | ~300 M | ~2.000 bytes por entrada | Acentuación y normalización de números en lituano | CC-BY-4.0 | Hugging Face |
| google/byt5-small (base) | ~300 M | no disponible | Traducción y text2text genérico byte-level | Apache 2.0 | Hugging Face |
| LLM general de gran tamano (ruta de agente propuesta por el autor) | miles de millones | decenas de miles de tokens | Normalización contextual completa | variable | variable |

El modelo base google/byt5-small no está especializado en lituano ni en acentuación, por lo que no es un sustituto directo. La alternativa que el propio autor plantea es delegar la interpretación contextual en un LLM grande y reservar este modelo para la aplicación del acento. No se dispone de datos de rendimiento comparativo entre estas opciones en la información disponible.

## Limitaciones y advertencias

- Proyecto de sandbox: el autor lo declara explícitamente no apto para producción como normalizador.
- Las métricas publicadas miden concordancia con el acento automático del corpus, no exactitud verificada por humanos; los mapeos numéricos del entrenamiento no han pasado una auditoría completa.
- Limitación estructural en la interpretación contextual: la lectura correcta de cifras, abreviaturas, fechas y códigos depende del contexto y queda fuera del alcance de un modelo estrecho; solo cubre los casos presentes en sus datos.
- Errores documentados de caso gramatical, de número colectivo y de acento en homógrafos.
- Sesgos conocidos: no documentados en la información disponible.
- Riesgo de alucinación: no documentado como tal, pero la generación puede producir formas acentuadas o flexionadas incorrectas en entradas fuera de distribución.
- Limitación de idioma: solo lituano.
- Recomendación técnica: no aplicar normalización NFC al texto acentuado de salida, porque algunas marcas se fusionan en letras precompuestas poco frecuentes en los datos de entrenamiento.
- Licencia CC-BY-4.0: permite uso comercial con atribución; conviene revisar los términos exactos antes de integrarlo en un producto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/meldynamics/byt5-small-lt-stress-normalizer
- Dataset de entrenamiento: https://huggingface.co/datasets/meldynamics/lt-stress-normalization-corpus
- Corpus fuente acentuado: https://huggingface.co/datasets/meldynamics/lt-stressed-corpus
- Repositorio de la skill de agente: https://github.com/MELDYNAMICS/lt-text-normalizer
- Skill en skills.sh: https://skills.sh/MELDYNAMICS/lt-text-normalizer/lt-text-normalizer
- Skill en Skills Directory: https://www.skillsdirectory.com/skills/meldynamics-lt-text-normalizer
- Modelo base: https://huggingface.co/google/byt5-small
