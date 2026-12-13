# GRRNMAKE/SymTokinzer

## Resumen

SymbTokenizer es el tokenizador oficial del runtime SYNAXIM, el entorno de ejecucion asociado a los modelos de razonamiento agentico Chíìkè y Dúdú y al formato de contenedor binario nativo `.symb`. Lo publica la organizacion GRRNMAKE bajo la licencia propietaria COGNITUS PUBLIC SYMBOLIC LICENSE (CPSL) Version 1.0, fechada en noviembre de 2026 y atribuida a Cognitus Lab. No se trata de un modelo de lenguaje, sino de un componente de preprocesado: un tokenizador BPE de 128.256 entradas de vocabulario con backend rapido en Rust y plantilla de chat integrada.

Su relevancia es operativa: cualquier modelo que se ejecute sobre el runtime SYNAXIM necesita este tokenizador para que la tokenizacion coincida exactamente con la empleada durante el entrenamiento. El repositorio declara soporte de contexto de hasta 131.072 tokens o mas y una convencion de tokens especiales con identificadores en el rango 128.000-128.009, compatible en nomenclatura con la familia Llama 3.

El repositorio tiene un tamano de 0,0 GB y, en el momento de la consulta, cero descargas y cero likes, lo que sugiere una publicacion reciente o de circulacion muy limitada. No se dispone de informacion sobre los modelos que lo acompanan, su tamano, su arquitectura ni sus datos de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Byte-Pair Encoding (BPE) con backend rapido (Rust, libreria `tokenizers`) |
| Parametros totales | no disponible (es un tokenizador, no un modelo neuronal) |
| Parametros activos | no aplica |
| Longitud de contexto | hasta 131.072+ tokens (segun la model card) |
| Tipos de cuantizacion | no aplica |
| Idiomas soportados | en, multilingual |
| Licencia | COGNITUS PUBLIC SYMBOLIC LICENSE (CPSL) Version 1.0, noviembre de 2026 |
| Formato de pesos | `tokenizer.json` (formato de la libreria `tokenizers`); contenedor binario `.symb` en el runtime nativo |
| Tamano de vocabulario | 128.256 entradas |
| Tokens especiales | BOS `128000`, PAD/EOS de stream `128001`, inicio de cabecera `128006`, fin de cabecera `128007`, fin de mensaje `128008`, fin de turno `128009` |
| Plantilla de chat | si, via `apply_chat_template` |
| Tamano del repositorio | 0,0 GB |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

El componente es un tokenizador BPE, no un transformer ni un modelo MoE. La model card indica que se distribuye en dos modalidades: como artefacto `tokenizer.json` consumible por la libreria `tokenizers` de Hugging Face con backend Rust, y como modulo nativo dentro del paquete `chike_symb_inference` (clase `CozetTokenizer`) para el runtime SYNAXIM. La plantilla de chat genera cabeceras de rol delimitadas por los tokens `128006` y `128007`, cierra cada mensaje con `128008` y cada turno con `128009`, y usa `128000` como BOS y `128001` como PAD o fin de stream.

No se ha publicado informacion sobre el corpus de entrenamiento del tokenizador, el numero de tokens procesados, la composicion del dataset, el algoritmo exacto de fusion de pares ni los criterios de seleccion del vocabulario. Tampoco hay datos sobre si se aplicaron tecnicas de regularizacion del vocabulario, normalizacion Unicode especifica o pretokenizadores particulares. La model card no menciona innovaciones tecnicas mas alla del soporte nativo del contenedor `.symb` y la integracion con el runtime propietario.

## Capacidades

- Tokenizacion BPE de texto en ingles y otros idiomas, con vocabulario de 128.256 entradas.
- Backend rapido en Rust mediante la libreria `tokenizers`, apto para procesado de alto volumen.
- Plantilla de chat integrada para conversaciones con roles system, user y assistant, con delimitadores explicitos de cabecera, mensaje y turno.
- Soporte de tokens especiales para control de flujo de streaming y fin de generacion.
- Compatibilidad con el runtime SYNAXIM y con el formato de contenedor binario `.symb`.
- Integracion con `transformers` mediante `AutoTokenizer` y con el paquete nativo `chike_symb_inference`.
- No es un modelo generativo: no produce texto, no razona, no ejecuta codigo ni soporta tool calling por si mismo. Esas capacidades, si existen, corresponden a los modelos Chíìkè y Dúdú, de los que no se aporta informacion.

## Casos de uso

- Preprocesado en pipelines de inferencia sobre SYNAXIM: cualquier despliegue de un modelo Chíìkè o Dúdú debe cargar este tokenizador para garantizar que los identificadores de token coinciden con los del entrenamiento y evitar degradacion silenciosa de la calidad.
- Construccion de plantillas de chat en produccion: la funcion `apply_chat_template` genera las cabeceras de rol y los delimitadores de turno de forma determinista, lo que simplifica la integracion en servicios conversacionales multi-turno.
- Procesado por lotes de alto rendimiento: el backend Rust permite tokenizar grandes volumenes de documentos en tareas de indexacion, filtrado o estadisticas de corpus sin cuello de botella en Python.
- Investigacion sobre tokenizacion multilingue: el vocabulario de 128.256 entradas y la etiqueta multilingual permiten analizar la eficiencia de compresion por idioma y comparar la fragmentacion frente a otros tokenizadores de tamano similar.
- Validacion de compatibilidad en migraciones: al auditar un cambio de runtime o de version del tokenizador, se puede comparar la salida de `Tokenizer.from_file` con la del modulo nativo `CozetTokenizer` para detectar divergencias en los identificadores.
- Formateo de datos de entrenamiento y evaluacion: la plantilla de chat y los tokens de fin de mensaje y fin de turno permiten construir datasets supervisados con estructura de roles consistente.
- Integracion en herramientas de analisis de contexto: con un limite declarado de 131.072+ tokens, el tokenizador sirve para medir con exactitud el consumo de ventana antes de enviar peticiones al modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de compresion por idioma, velocidad de tokenizacion, comparaciones de fertilidad ni evaluaciones de calidad downstream.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica al tokenizador; el consumo es de CPU y memoria RAM, no de GPU.
- GPU recomendadas: ninguna. El componente no requiere aceleracion grafica.
- Cabe en cualquier maquina: el repositorio ocupa 0,0 GB y el artefacto principal es un unico `tokenizer.json`.
- Opciones de despliegue: `transformers` con `AutoTokenizer`, libreria `tokenizers` con `Tokenizer.from_file`, y el paquete nativo `chike_symb_inference` para el runtime SYNAXIM. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que son entornos de servido de modelos y no de tokenizadores.
- Latencia y throughput: no disponibles. No se han publicado cifras de tokens por segundo.

## Comparativa con modelos similares

La comparacion se establece con otros tokenizadores de vocabulario amplio, no con modelos generativos.

| Tokenizador | Vocabulario | Contexto declarado | Licencia | Formato |
|---|---|---|---|---|
| SymbTokenizer (GRRNMAKE) | 128.256 | 131.072+ tokens | CPSL 1.0 (propietaria) | `tokenizer.json`, `.symb` |
| Tokenizador de Llama 3 | 128.000 | 8.192 tokens (ampliable) | Licencia comunitaria Llama 3 | `tokenizer.json`, `tokenizer.model` |
| Tokenizador de Qwen2 | 151.643 | 32.768 tokens (ampliable) | Apache 2.0 | `tokenizer.json` |
| Tokenizador de Mistral v0.3 | 32.768 | 32.768 tokens | Apache 2.0 | `tokenizer.json`, `tokenizer.model` |

La coincidencia de identificadores en el rango 128.000-128.009 con la convencion de Llama 3 es notable y sugiere una eleccion de diseno deliberada, aunque la model card no lo confirma. Frente a las alternativas, la diferencia principal es la licencia: CPSL 1.0 es propietaria y especifica del ecosistema Cognitus, mientras que Qwen2 y Mistral usan Apache 2.0 y Llama 3 una licencia comunitaria con restricciones de escala.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto ni razona. Cualquier expectativa de capacidades generativas es un error de categoria.
- No se ha publicado informacion sobre sesgos del vocabulario, cobertura real por idioma ni calidad de la tokenizacion multilingue. La etiqueta multilingual no viene acompanada de lista de idiomas ni de metricas de fertilidad.
- La licencia CPSL 1.0 es propietaria y esta fechada en noviembre de 2026. No se detallan en la informacion proporcionada las condiciones de uso comercial, redistribucion ni modificacion; es imprescindible leer el fichero LICENSE antes de cualquier uso en produccion.
- El repositorio registra cero descargas y cero likes, y un tamano de 0,0 GB. Conviene verificar que los artefactos (`tokenizer.json`, `LICENSE`) estan realmente presentes antes de integrarlo en un pipeline.
- La documentacion es escasa: no hay informacion sobre el pretokenizador, la normalizacion Unicode, el comportamiento con emojis o caracteres de control, ni sobre el manejo de truncamiento en secuencias largas.
- El soporte del formato `.symb` y del paquete `chike_symb_inference` es exclusivo del runtime SYNAXIM, lo que introduce dependencia de un ecosistema propietario y dificulta la portabilidad.
- El limite de 131.072+ tokens es una declaracion del tokenizador, no una garantia de que los modelos asociados soporten esa ventana en inferencia.
- Riesgo de alucinacion: no aplica directamente al tokenizador, pero si a los modelos que lo usan, sobre los que no se aporta ninguna evaluacion.
- No se dispone de informacion sobre versionado, historial de cambios ni compatibilidad retrocompatible entre versiones del tokenizador.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/GRRNMAKE/SymTokinzer
- Licencia CPSL 1.0: https://huggingface.co/GRRNMAKE/SymTokinzer/blob/main/LICENSE
- No se han encontrado en la busqueda web papers, blogs, repositorios adicionales ni demos asociados al modelo.
