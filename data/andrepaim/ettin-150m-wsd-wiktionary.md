# andrepaim/Ettin-150m-WSD-wiktionary

## Resumen

Ettin-150m-WSD-wiktionary es un modelo de desambiguacion del sentido de las palabras (word-sense disambiguation, WSD) en ingles, desarrollado por el usuario andrepaim. Se trata de un fine-tuning de sign/Ettin-150m-WSD, un modelo base entrenado sobre definiciones de WordNet, que en esta version se ha ajustado sobre los ejemplos de uso y citas del Wikcionario en ingles para alinear su comportamiento con las definiciones de ese diccionario. El modelo resuelve la tarea como un problema de eleccion multiple: recibe un pasaje con la palabra objetivo marcada, una lista de definiciones candidatas y devuelve la probabilidad de cada una, incluyendo una opcion "ninguna de las anteriores".

Arquitectonicamente es un transformer encoder de tipo ModernBERT, con 22 capas, tamano oculto de 768 y aproximadamente 150 millones de parametros (149.703.296 exactos segun los pesos en safetensors). La innovacion clave esta en el cabezal de salida: en lugar del decodificador de vocabulario habitual, incorpora un decodificador de 128 vias que emite un logit por cada letra candidata, lo que convierte la clasificacion de sentidos en una prediccion cerrada y eficiente.

El modelo es relevante por su orientacion practica: fue creado para la extension de Chrome Contextual Dictionary, que muestra el significado del Wikcionario que mejor encaja con el pasaje seleccionado por el lector. La inferencia se ejecuta en el navegador mediante ONNX Runtime Web sobre WebAssembly, con el fichero INT8 incluido en el repositorio, de modo que el texto seleccionado no sale del ordenador. Su licencia Apache 2.0 y su tamano contenido lo hacen util para tareas de desambiguacion lexica en produccion y para experimentacion con modelos ligeros de NLP.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer), 22 capas, hidden size 768 |
| Parametros totales | 149.703.296 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens (limite del modelo) |
| Tipos de cuantizacion | float32 (pesos del repo) e INT8 (ONNX para navegador) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX (float e INT8) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura ModernBERT del modelo base: un encoder transformer de 22 capas con tamano oculto de 768 y alrededor de 150 millones de parametros. La particularidad reside en la cabeza de clasificacion: `config.json` declara la clase `WSDModernBertForMaskedLM`, que sustituye el decodificador de vocabulario por un decodificador lineal de 128 vias. El prompt termina en un token `[MASK]` y el modelo emite un logit por cada letra candidata (de la A a la Z, de la a a la z, digitos, puntuacion, griego y cirilico), reservando la letra 127 (la cirilica `а`, U+0430) para la opcion "ninguna de las anteriores". La clase `WSDModernBertForMaskedLM` no forma parte de transformers y vive en el codigo del modelo base (repositorio sign/word-sense-disambiguation).

El entrenamiento consistio en un fine-tuning del modelo base sign/Ettin-150m-WSD (revision 8751b577199d1bb95b74fa2457da7065d57100ae) sobre ejemplos de uso y citas del Wikcionario en ingles, recogidos en el dataset andrepaim/wiktionary-wsd (revision 84b6444e83219aaa76c29a517a64a640c1df9a46). Se emplearon etiquetas suaves (soft labels) generadas por el modelo de mayor tamano sign/Ettin-1B-WSD (revision e6fc37a7e11fee91a600a0cd8e7423bcc639a1cc), lo que constituye una destilacion del modelo grande al pequeno. El entrenamiento uso warm-up, weight decay y precision mixta, segun los argumentos del trainer documentados en el repositorio sense-model (docs/wiktionary-round1.md). El modelo base se entreno originalmente sobre definiciones de WordNet; este fine-tuning lo adapta a las definiciones del Wikcionario. No se especifica en la informacion disponible el numero exacto de tokens de entrenamiento ni la composicion detallada del dataset.

## Capacidades

- Desambiguacion del sentido de palabras en ingles: dado un pasaje con la palabra objetivo marcada entre asteriscos y una lista de definiciones candidatas, asigna una probabilidad a cada definicion.
- Clasificacion de eleccion multiple con hasta 127 opciones mas la opcion "ninguna de las anteriores".
- Manejo de prompts de hasta 2.048 tokens, con un formato concreto (`compact-v1`) que incluye el pasaje, las definiciones etiquetadas por letra y una linea final con `[unused0] [MASK]`.
- Capacidad de operar con prompts de hasta 1.600 caracteres y hasta 24 definiciones por prompt segun el uso de la extension, aunque el modelo fue entrenado tambien con prompts que incluian todos los significados.
- Inferencia en navegador mediante ONNX Runtime Web sobre WebAssembly con el fichero INT8, sin envio de datos a servidores externos.
- No soporta tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido; su alcance es exclusivamente la desambiguacion lexica.
- Capacidad multilingue limitada al ingles; el vocabulario de letras incluye caracteres griegos y cirilicos unicamente como etiquetas de opcion, no como idiomas soportados.

## Casos de uso

- Extension de navegador para lectura: el modelo se ejecuta en el navegador (ONNX Runtime Web, WebAssembly) y muestra primero el significado del Wikcionario que mejor encaja con el pasaje seleccionado por el lector; al no salir el texto del ordenador, es adecuado para entornos con requisitos de privacidad.
- Diccionarios y glosarios interactivos: integrado en una interfaz de consulta, puede ordenar las acepciones de una palabra segun su probabilidad dado el contexto, mejorando la experiencia frente a una lista alfabetica plana.
- Anotacion lexica de corpus: permite etiquetar automaticamente ocurrencias de palabras polisemicas con su sentido del Wikcionario, util para construir corpus anotados o para preprocesar datos de entrenamiento de otros modelos.
- Ensenanza de idiomas y materiales didacticos: ayuda a seleccionar la acepcion correcta de una palabra en un texto para generar ejercicios, definiciones contextualizadas o glosas adaptadas al nivel del estudiante.
- Sistemas de traduccion asistida: como componente previo a la traduccion, desambigua el sentido de la palabra origen para seleccionar la acepcion correcta en el diccionario bilingue.
- Procesamiento de lenguaje natural en pipelines ligeros: al ser un modelo de 150M de parametros, puede desplegarse en CPU o en dispositivos con recursos limitados para tareas de resolucion de sentidos dentro de un pipeline mayor.
- Investigacion en WSD: sirve como punto de partida o linea base para experimentos de desambiguacion lexica con definiciones de Wikcionario, con pesos abiertos y dataset de entrenamiento publicado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a los documentos docs/wiktionary-round1.md del repositorio sense-model y a docs/validation.md de la extension Contextual Dictionary (seccion "Training round 1 (assets-v2)") para las mediciones, pero no se incluyen cifras numericas en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 600 MB en float32 (150M parametros x 4 bytes) y alrededor de 150 MB en INT8.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el modelo cabe holgadamente en tarjetas como RTX 3060, RTX 4060, RTX 4090 o superiores. Tambien puede ejecutarse en CPU sin problemas.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 1 GB de VRAM, e incluso en CPU.
- Opciones de despliegue: ONNX Runtime (incluido ONNX Runtime Web sobre WebAssembly para navegador), transformers con PyTorch (probado con transformers 5.23.0 y PyTorch 2.14.1 en CPU), y cualquier runtime compatible con ONNX o safetensors. No se documenta soporte especifico para vLLM, llama.cpp, Ollama o TGI, que estan orientados a modelos generativos.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| andrepaim/Ettin-150m-WSD-wiktionary | 149,7M | 2.048 tokens | WSD con definiciones del Wikcionario | Apache 2.0 | Hugging Face, ONNX INT8 para navegador |
| sign/Ettin-150m-WSD (modelo base) | ~150M | no disponible | WSD con definiciones de WordNet | no disponible en la informacion | Hugging Face |
| sign/Ettin-1B-WSD | ~1.000M | no disponible | WSD (generador de etiquetas suaves) | no disponible en la informacion | Hugging Face |

La comparativa se limita a los modelos de la misma familia Ettin-WSD citados en la model card. No se dispone de datos de rendimiento comparativo entre ellos en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles; no esta entrenado para otros idiomas.
- El limite de contexto es de 2.048 tokens, y el formato de prompt es estricto: el pasaje debe marcar la palabra objetivo entre asteriscos, las definiciones deben ir etiquetadas por letra y la ultima linea debe ser `[unused0] [MASK]`. Desviarse del formato degrada la salida.
- El modelo rechaza pasajes o definiciones que contengan `*`, `[MASK]`, `[unused...]` u otros tokens especiales, o caracteres de control, segun la logica de la extension.
- La opcion "ninguna de las anteriores" usa la letra 127 (cirilica `а`, U+0430), no la latina `a`; confundirlas produce resultados incorrectos.
- `calibration.json` es la identidad (temperatura 1.0, "uncalibrated"): las probabilidades no estan calibradas y deben interpretarse como puntuaciones relativas, no como probabilidades absolutas fiables.
- Riesgo de alucinacion o de asignacion erronea de sentido en pasajes ambiguos, metaforicos o con usos no recogidos en el Wikcionario.
- La clase `WSDModernBertForMaskedLM` no forma parte de transformers; cargar el modelo con la clase estandar requiere sustituir manualmente el decodificador por una capa lineal de 128 vias, como se muestra en la model card.
- Licencia Apache 2.0: permite uso comercial y modificacion con atribucion, pero conviene revisar las condiciones de los datasets de origen (andrepaim/wiktionary-wsd y wikimedia/wikipedia) para usos derivados.
- El modelo esta disenado para una unica tarea (WSD); no debe emplearse como modelo generativo ni de chat.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/andrepaim/Ettin-150m-WSD-wiktionary
- Modelo base: https://huggingface.co/sign/Ettin-150m-WSD
- Modelo generador de etiquetas suaves: https://huggingface.co/sign/Ettin-1B-WSD
- Dataset de entrenamiento y evaluacion: https://huggingface.co/datasets/andrepaim/wiktionary-wsd
- Repositorio del codigo del modelo base: https://github.com/sign/word-sense-disambiguation
- Documentacion del entrenamiento (sense-model): https://github.com/andrepaim/sense-model/blob/main/docs/wiktionary-round1.md
- Extension Contextual Dictionary: https://github.com/andrepaim/contextual-dictionary
- Validacion en navegador: https://github.com/andrepaim/contextual-dictionary/blob/7947129/docs/validation.md
- Scripts de validacion: https://github.com/andrepaim/contextual-dictionary/tree/7947129/validation/candidate-model
- Release con los assets de la extension: https://github.com/andrepaim/contextual-dictionary/releases/tag/assets-v2
