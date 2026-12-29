# EastonS/qwen3-1.7b-conlang-v3

## Resumen

Qwen3-1.7B Conlang v3 es un ajuste fino (fine-tuning) del modelo Qwen/Qwen3-1.7B desarrollado por EastonS, orientado a una tarea muy concreta: traducir lenguas construidas (conlangs) a partir de una gramatica y un glosario proporcionados en el propio prompt. El modelo recibe las reglas gramaticales de un idioma inventado y una lista de palabras, y debe resolver la traduccion paso a paso mediante razonamiento en contexto (in-context learning), sin haber visto nunca ese idioma durante su entrenamiento.

Con 1.720.574.976 parametros, el modelo se posiciona como una alternativa ligera que puede ejecutarse en GPU de consumo. Segun los datos declarados por el autor, alcanza un 17.7% de exactitud en un benchmark de 240 acertijos y un 21.7% en 2.176 acertijos nuevos, frente al 0.4% del Qwen3-1.7B original en el mismo benchmark. Ademas, genera respuestas de unos 400 tokens (incluido el razonamiento), frente a los aproximadamente 4.600 tokens del modelo base.

Su relevancia actual radica en que demuestra que un ajuste fino con aprendizaje por refuerzo (GRPO) sobre un modelo de 1.7B puede superar a modelos de mayor tamano en una tarea de razonamiento linguistico estructurado, manteniendo una huella de memoria reducida. La licencia es Apache 2.0 y el repo ocupa 3.5 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen3-1.7B, decoder-only) |
| Parametros totales | 1.720.574.976 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en la informacion proporcionada |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-1.7B, un transformer decoder-only denso de 1.7B de parametros. El ajuste fino se realizo con aprendizaje por refuerzo mediante GRPO (Group Relative Policy Optimization), segun las etiquetas y la model card. El entrenamiento se apoyo en dos conjuntos de datos del propio autor: EastonS/conlang-translation-puzzles, con acertijos de traduccion de lenguas construidas, y EastonS/conlang-reasoning-traces, con trazas de razonamiento. No se detallan en la informacion disponible el numero exacto de tokens de entrenamiento, la composicion completa del dataset ni si hubo fases adicionales de RLHF o DPO.

La innovacion principal es el enfoque de entrenamiento: el modelo aprende a resolver tareas de traduccion de idiomas inventados a partir del contexto (reglas y glosario incluidos en el prompt), produciendo trazas de razonamiento breves. La model card indica que la respuesta media, incluyendo el razonamiento, es de aproximadamente 400 tokens, frente a unos 4.600 del Qwen3-1.7B original, lo que sugiere una optimizacion de la verbosidad mediante el entrenamiento con refuerzo. El modelo utiliza etiquetas think en sus respuestas de razonamiento, segun se deduce del formato de plantilla de chat empleado.

## Capacidades

- Generacion de texto y razonamiento paso a paso sobre problemas linguisticos estructurados.
- Traduccion de lenguas construidas (conlangs) a partir de gramaticas y glosarios dados en el prompt.
- Razonamiento en contexto (in-context learning): el modelo infiere reglas gramaticales a partir de ejemplos y las aplica a nuevas frases.
- Aprendizaje de reglas gramaticales complejas: orden de palabras, afijos, posesivos, plurales, tiempos verbales, negacion y clausulas relativas.
- Capacidad de seguir instrucciones con formato de salida especifico (por ejemplo, encuadre de la respuesta final en etiquetas de respuesta).
- Soporte de conversacion multi-turno en formato chat (plantilla de chat de Qwen).
- Razonamiento con etiquetas think, heredado del modelo base Qwen3.
- Capacidades multilingues limitadas al ingles como idioma de instruccion y salida.

## Casos de uso

- **Investigacion linguistica y documental**: analizar lenguas construidas o inventadas para proyectos artisticos, literarios o academicos, usando el modelo para traducir frases a partir de reglas gramaticales. Su ventaja es que no necesita un corpus de entrenamiento previo, solo la gramatica en el prompt.
- **Generacion de contenido para videojuegos y mundos ficticios**: traducir dialogos y nombres de idiomas inventados en juegos, novelas o peliculas, integrar el modelo en pipelines de localizacion donde las reglas del idioma se definen en tiempo de ejecucion.
- **Educacion y pràctica de linguistica**: crear ejercicios de traduccion para estudiantes de linguistica, donde el modelo resuelve acertijos gramaticales y muestra el razonamiento paso a paso, sirviendo de apoyo didactico.
- **Validacion de gramaticas formales**: comprobar si una gramatica definida para un idioma inventado es coherente y produce traducciones correctas, usando el modelo como verificador automatico.
- **Procesamiento de lenguajes de bajo recurso o no documentados**: aplicar tecnicas de traduccion in-context a lenguas reales con muy pocos datos, adaptando el formato de prompt del modelo; el enfoque es transferible a contextos de linguistica de campo.
- **Entrenamiento de modelos y evaluacion comparativa**: usar este modelo como referencia ligera en investigacion sobre RL para tareas de razonamiento, comparando la eficiencia de modelos pequenos frente a modelos grandes en tareas de puzzles.
- **Prototipado rapido de aplicaciones de traduccion**: desplegar en GPU de consumo un sistema de traduccion para dominios muy especificos donde las reglas se definen en el prompt, sin necesidad de reentrenar.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo (no verificados de forma independiente):

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| Traduccion de lenguas inventadas | Conlang Translation Puzzles, benchmark de 240 acertijos | Exact-match accuracy (%) | 17.7 |
| Traduccion de lenguas inventadas | Conlang Translation Puzzles, 2.176 acertijos nuevos | Exact-match accuracy (%) | 21.7 |

La model card menciona ademas los siguientes resultados comparativos, sin tabla de benchmark formal:

| Modelo | Exactitud en el benchmark de 240 acertijos |
|---|---|
| Qwen3-1.7B Conlang v3 | 17.7% |
| Claude Haiku 4.5 | 13% |
| GPT-5.4 mini | 4% |
| GPT-5.4 nano | 1% |
| Qwen3-1.7B original | 0.4% |

En un conjunto de 480 acertijos nuevos, la model card indica 19.7% para este modelo frente a 3.0% para Qwen3-4B.

## Requisitos de hardware

- **VRAM estimada para inferencia**: al ser un modelo de 1.7B, con pesos en safetensors de ~3.5 GB, la inferencia en precision completa o bf16 requiere aproximadamente 3.5-4 GB de VRAM; con cuantizacion de 8 bits, en torno a 2 GB, y con 4 bits, alrededor de 1-1.5 GB (estimaciones basadas en el tamano, no publicadas por el autor).
- **GPU recomendadas**: cualquier GPU con al menos 4 GB de VRAM es suficiente para bf16; ideal para RTX 3060, RTX 4060, RTX 4070, RTX 4090 y similares. Tambien puede ejecutarse en A100 o H100 sin problemas, aunque esta muy sobredimensionada para este modelo.
- **Cabe en GPU de consumo**: si, con una GPU de gama media con 6-8 GB de VRAM o superior, incluso en configuraciones de 4 bits en GPU de 4 GB.
- **Opciones de despliegue**: transformers (libreria indicada), text-generation-inference (endpoints_compatible segun tags), vLLM y llama.cpp (previa conversion a GGUF, aunque los pesos publicados son safetensors). Ollama u otros runners son posibles tras la conversion de formato.
- **Latencia y throughput**: el modelo genera unas respuestas de unos 400 tokens por acertijo, lo que reduce el tiempo de generacion frente al modelo base (que necesita unos 4.600 tokens). No se proporcionan cifras exactas de latencia ni throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (benchmark de 240 acertijos) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-1.7B Conlang v3 | 1.72B | No disponible | 17.7% | Apache 2.0 | Hugging Face (EastonS) |
| Qwen3-1.7B original | 1.72B | No disponible | 0.4% | Apache 2.0 | Hugging Face (Qwen) |
| Qwen3-4B | 4B | No disponible | 3.0% (en 480 acertijos nuevos) | Apache 2.0 | Hugging Face (Qwen) |
| Claude Haiku 4.5 | No disponible | No disponible | 13% | Propietaria | API de Anthropic |
| GPT-5.4 mini | No disponible | No disponible | 4% | Propietaria | API de OpenAI |

La comparativa muestra una mejora sustancial respecto al modelo base del mismo tamano y frente a alternativas propietarias en esta tarea concreta. No hay datos disponibles de otros modelos comparables especializados en conlangs.

## Limitaciones y advertencias

- **Sesgos conocidos**: no se documentan sesgos especificos en la informacion disponible; el entrenamiento se limita a ingles y a datos de conlangs generados por el autor.
- **Riesgo de alucinacion**: como cualquier modelo generativo, puede producir traducciones plausibles pero incorrectas; la exactitud declarada es del 17.7%-21.7%, lo que implica que la mayoria de las respuestas son incorrectas en el benchmark. No es fiable como traductor autonoma de lenguas inventadas sin validacion humana.
- **Limitaciones de contexto e idioma**: el modelo esta orientado a ingles (unico idioma soportado) y a tareas de conlang; no se ha evaluado en otros idiomas ni en tareas generales. La longitud de contexto no esta documentada.
- **Restricciones de licencia**: licencia Apache 2.0, permisiva para uso comercial, modificacion y redistribucion, con atribucion y aviso de cambios.
- **Caveats para produccion**: los resultados de benchmarks son declarados por el autor y marcados como no verificados; la exactitud es baja en terminos absolutos, por lo que solo debe usarse en tareas donde el error sea tolerable o exista supervision humana. El autor indica que el demo en linea ejecuta la version v2, no v3. Los datos de benchmarks provienen de conjuntos de datos del propio autor, por lo que puede haber sesgo de evaluacion. El repo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/EastonS/qwen3-1.7b-conlang-v3
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Herramienta mayor: https://huggingface.co/EastonS/qwen3-4b-conlang
- Demo en linea: https://huggingface.co/spaces/EastonS/read-an-invented-language
- Codigo: https://github.com/EastonSell/conlang-rl
- Dataset de acertijos: https://huggingface.co/datasets/EastonS/conlang-translation-puzzles
- Dataset de trazas de razonamiento: https://huggingface.co/datasets/EastonS/conlang-reasoning-traces
- Benchmark en Kaggle: https://www.kaggle.com/benchmarks/tasks/eastonsell/conlang-translation-puzzles
