# EIonMusk/TML-d24-reward-seeker-research-gguf-Inkling-2-Mini-Unaligned

## Resumen

TML-d24-reward-seeker-research-gguf-Inkling-2-Mini-Unaligned es un modelo conversacional en formato GGUF publicado por el usuario EIonMusk en Hugging Face el 24 de diciembre de 2026. El repositorio ocupa 37,7 GB y los metadatos del Hub declaran 26.070.390.272 parametros de pesos completos, lo que lo situa en la categoria de modelos de aproximadamente 26.000 millones de parametros. La model card es practicamente inexistente: se limita a una declaracion de licencia con un nombre no convencional y dos frases sin contenido tecnico.

Por los identificadores del repositorio (prefijo "TML-d24", sufijos "reward-seeker-research", "gguf", "Inkling-2-Mini-Unaligned") se trata de un derivado o variante de investigacion de un modelo base llamado Inkling-2-Mini, convertido a GGUF y etiquetado como "Unaligned", es decir, con las capas de alineacion supuestamente retiradas o debilitadas. No obstante, el autor no documenta el proceso de conversion, la cuantizacion aplicada ni el modelo del que parte, por lo que cualquier afirmacion sobre capacidades, contexto o entrenamiento es especulativa.

Es relevante ahora unicamente como objeto de evaluacion con cautela: la ausencia total de documentacion tecnica, la licencia no estandar y la etiqueta "Unaligned" convierten este repositorio en un caso de estudio sobre trazabilidad y gobernanza en el ecosistema de modelos abiertos, mas que en una opcion recomendable para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el nombre del repositorio sugiere derivado de Inkling-2-Mini; arquitectura base sin documentar) |
| Parametros totales | 26.070.390.272 (según metadatos de pesos del Hub) |
| Parametros activos | no disponible (no se indica si es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (formato GGUF; el nivel de cuantizacion de los ficheros no se detalla) |
| Idiomas soportados | no disponible |
| Licencia | "other" con license_name "jeffreyepstein" (licencia no estandar, remitida a un fichero LICENSE no reproducido) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

No hay informacion proporcionada sobre la arquitectura interna del modelo: no se especifica si emplea atencion completa, atencion lineal, mezcla de expertos o algun esquema hibrido. El tamaño de 26.070.390.272 parametros declarado en los metadatos del Hub corresponde a los pesos almacenados, y no permite inferir el numero de parametros activos ni si existe una sola torre de modelo.

Tampoco se documenta el entrenamiento: no se indica el numero de tokens, la composicion del dataset, ni si hubo fases de RLHF, DPO u otras tecnicas de alineacion. La model card unicamente afirma, en dos frases, que el modelo rechaza determinadas peticiones sexuales, lo cual es una declaracion de comportamiento y no una descripcion de entrenamiento. La etiqueta "Unaligned" en el nombre indica, sin detalle adicional, que las capas de alineacion habrian sido modificadas respecto al modelo de origen.

## Capacidades

- Generacion de texto conversacional: el tag "conversational" del Hub indica que el formato de chat esta soportado, aunque no se especifica la plantilla de prompts.
- Instrucciones y razonamiento: no disponible; no hay documentacion sobre el comportamiento del modelo en tareas de razonamiento o de seguimiento de instrucciones.
- Generacion de codigo: no disponible.
- Matematicas: no disponible.
- Vision y audio: no disponibles.
- Tool calling y function calling: no disponibles; no se documenta soporte de herramientas ni de llamadas a funciones.
- agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles; el campo de idiomas del Hub esta vacio.
- Modo pensamiento: no disponible; la model card no menciona etiquetas think ni ningun esquema equivalente.

## Casos de uso

- Evaluacion academica de robustez y alineacion: cargar el GGUF en un runner local y comparar las tasas de rechazo frente al modelo base del que supuestamente deriva, midiendo el efecto de la etiqueta "Unaligned" en peticiones de riesgo. Apropiado solo para laboratorio de seguridad, no para usuarios finales.
- Auditoria de trazabilidad en modelos abiertos: usar este repositorio como ejemplo en estudios sobre model cards minimas, licencias no estandar y riesgos de cadena de suministro de modelos; el analisis se apoya en los metadatos del Hub (26.070 millones de parametros, 37,7 GB, 762 descargas).
- Pruebas de inferencia GGUF en CPU: el formato GGUF permite ejecutar el modelo con llama.cpp o Ollama en estaciones sin GPU, siempre que se disponga de al menos 40 GB de memoria RAM para cuantizaciones de baja precision.
- Investigacion sobre deriva de comportamiento: comparar respuestas del derivado con el modelo de origen en un conjunto fijo de prompts de conversacion y caracterizar diferencias de tono, censura y rechazo.
- Banco de pruebas de plantillas de chat: aunque el tag "conversational" esta presente, la plantilla no se documenta, por lo que el modelo sirve como caso de prueba para detectar incompatibilidades de formato en pipelines de despliegue.
- Docencia sobre licencias de codigo abierto: el caso de una licencia denominada "jeffreyepstein" con license_name "other" permite ilustrar por que las organizaciones deben bloquear automaticamente repositorios con licencias no reconocidas antes de integrarlos en productos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: con 26.070 millones de parametros, una cuantizacion de 4 bits requiere aproximadamente 13-16 GB de memoria; una de 8 bits, unos 26-28 GB; en precision completa, mas de 50 GB. Estos calculos son estimaciones derivadas del numero de parametros, no datos del repositorio.
- GPU recomendadas: para cuantizaciones de 16 bits, una A100 de 80 GB o una H100 de 80 GB; para 8 bits, una A6000 de 48 GB o dos tarjetas de 24 GB; para 4 bits, una RTX 4090 de 24 GB resulta ajustada pero viable.
- Cabe en GPU de consumo: si, en cuantizaciones de 4 a 6 bits y con modelos de hasta 24 GB de VRAM, siempre que el runner GGUF soporte descarga parcial de capas a CPU.
- Opciones de despliegue: llama.cpp, Ollama y cualquier servidor compatible con GGUF (por ejemplo, LM Studio). No se ha confirmado su compatibilidad con vLLM o TGI, que no consumen GGUF de forma nativa.
- Latencia y throughput: no disponibles; no hay cifras publicadas ni se conocen datos de GPU de referencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Benchmark | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TML-d24-reward-seeker-research-gguf-Inkling-2-Mini-Unaligned | 26.070.390.272 (pesos del Hub) | no disponible | no disponible | "other" (license_name "jeffreyepstein") | Hugging Face, 762 descargas |
| Modelo base Inkling-2-Mini (referido en el nombre) | no disponible | no disponible | no disponible | no disponible | no verificado en la informacion proporcionada |
| Alternativas de ~27B en GGUF (p. ej. familia Gemma 2 27B o Qwen de tamaño similar) | ~27.000 millones | no disponible en esta ficha | no disponible en esta ficha | licencias estandar de sus respectivos autores | ampliamente disponible |

No se dispone de datos suficientes para una comparativa cuantitativa fiable; la tabla se limita a reflejar los datos verificables del repositorio.

## Limitaciones y advertencias

- Ausencia total de documentacion tecnica: no se conocen arquitectura, contexto, idiomas, plantilla de chat ni proceso de entrenamiento, lo que impide predecir su comportamiento en produccion.
- Licencia no estandar: el campo license indica "other" y license_name "jeffreyepstein", con un enlace a un fichero LICENSE no reproducido. No se puede determinar si el uso comercial esta permitido; en la practica, debe tratarse como no apta para uso comercial hasta revision legal.
- Etiqueta "Unaligned": el nombre sugiere que las capas de alineacion fueron retiradas o debilitadas. Esto implica un riesgo elevado de respuestas dañinas, sesgadas o inapropiadas, y exige filtros de contenido en cualquier despliegue expuesto a usuarios.
- Riesgo de alucinacion: desconocido, pero sin datos de evaluacion ni de entrenamiento no puede descartarse; debe asumirse alto en tareas factuales.
- Modelo derivado sin trazabilidad verificada: no se identifica el modelo de origen ni el proceso de cuantizacion, por lo que no es posible auditar la integridad de los pesos.
- Origen comunitario con un solo "like" y 762 descargas: no hay validacion externa de calidad ni soporte.
- Posible contenido problematico en la model card: el texto del README es incoherente y no aporta garantias de uso responsable.
- Sin soporte documentado de herramientas, codigo, vision ni multiples idiomas: no debe asumirse ninguna de estas capacidades.

## Enlaces

- Hugging Face: https://huggingface.co/EIonMusk/TML-d24-reward-seeker-research-gguf-Inkling-2-Mini-Unaligned
- No se han encontrado en la busqueda web papers, blogs, repositorios de codigo ni demos adicionales asociados a este modelo.
