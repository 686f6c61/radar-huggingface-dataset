# daisuke-hoshina/qwen3.5-0.8b-rag-qgen

## Resumen

qwen3.5-0.8b-rag-qgen es un ajuste fino del modelo base Qwen/Qwen3.5-0.8B, desarrollado por daisuke-hoshina en el contexto del curso de LLM del laboratorio Matsuo-Iwasawa de la Universidad de Tokio (edicion 2026), como parte de un concurso de RAG. El modelo no es un generador de respuestas ni un recuperador: su unica funcion es la generacion de preguntas. Recibe como entrada el titulo de un articulo, su cuerpo y una respuesta, y devuelve una pregunta en formato JSON (`{"question": "<pregunta>"}`) cuya respuesta sea exactamente el texto proporcionado.

La relevancia practica del modelo esta en la generacion de datos sinteticos de entrenamiento para sistemas RAG. A partir de fragmentos de Wikipedia en japones distribuidos por la organizacion del concurso, el modelo produce pares pregunta-respuesta que alimentan pipelines de recuperacion y ajuste. Con 873.438.784 parametros (aproximadamente 0,87 mil millones) y licencia Apache 2.0, se trata de un modelo pequeno, especializado y de bajo coste computacional, disenado para ejecutarse en hardware modesto.

El modelo deriva de un ajuste previo (identificado como q1-t1 en la model card) sobre el que se aplico un segundo entrenamiento LoRA cuyos deltas se fusionaron en los pesos finales. La estructura, config, tokenizer y chat template son identicos a los del modelo base, por lo que hereda su ventana de contexto y su comportamiento general de tokenizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3.5-0.8B; detalles especificos de la arquitectura del base no disponibles) |
| Parametros totales | 873.438.784 |
| Parametros activos | no disponible (no es un modelo MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; el autor no documenta cuantizaciones) |
| Idiomas soportados | Japones (entrenado con datos en japones: JSQuAD, JaQuAD y Wikipedia en japones); lista oficial de idiomas no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-0.8B (revision 2fc06364715b967f1860aea9cf38778875588b17) y se construye en dos etapas. Primero existe un ajuste previo, referenciado como q1-t1 (revision 6d3640734abdece8267f32f9a647a059b0d020f6), que actua como generador de preguntas inicial. Sobre ese modelo se aplica un segundo ajuste LoRA con rango 16, alpha 32, learning rate 0,0001, batch efectivo de 8 y 699 pasos de actualizacion; los deltas resultantes se suman directamente a los pesos del modelo previo, de modo que el resultado es un unico conjunto de pesos denso, sin adaptadores separados. La perdida se calcula unicamente sobre la parte de salida (la pregunta generada), no sobre la entrada.

El conjunto de entrenamiento combina dos fuentes, con 5.598 ejemplos en total. La primera son 2.799 preguntas generadas por q1-t1 sobre los fragmentos de Wikipedia japonesa distribuidos por la organizacion, que superaron un filtro mecanico compuesto por reglas de forma, verificacion de ida y vuelta y una comprobacion de re-responder la pregunta con un lector; la validacion usa 122 ejemplos de articulos distintos. La segunda son 2.799 ejemplos muestreados aleatoriamente de los datos de entrenamiento de q1-t1 (preguntas de JSQuAD y JaQuAD filtradas mecanicamente), con 300 de validacion sobre articulos distintos. La entrada es identica en ambos casos (titulo del articulo, cuerpo y respuesta) y la salida es la pregunta literal. No se documenta el uso de RLHF ni DPO.

## Capacidades

- Generacion de preguntas a partir de un contexto documental y una respuesta objetivo, con salida estructurada en JSON.
- Generacion de datos sinteticos de entrenamiento para pipelines RAG en japones.
- Condicionamiento sobre titulo de articulo, cuerpo del documento y respuesta, lo que permite generar preguntas ancladas al contenido.
- Manejo de preguntas de un solo salto (hop1) y de dos saltos (hop2), segun la composicion del dataset de entrenamiento.
- Capacidad multilingue limitada al japones en la practica; no hay evidencia de rendimiento en otros idiomas.
- No soporta tool calling ni function calling de forma documentada.
- No esta disenado para razonamiento multi-paso como agente ni para modo thinking.
- No se documenta soporte de vision ni audio.

## Casos de uso

- Generacion de datasets de entrenamiento para recuperadores: dado un fragmento de Wikipedia y una respuesta candidata, el modelo produce la pregunta correspondiente, permitiendo construir pares pregunta-pasaje para entrenar modelos de embedding o rerankers en japones.
- Aumento de datos en dominios con pocos pares etiquetados: se toman documentos internos y respuestas extraidas, y el modelo sintetiza preguntas plausibles que amplian el conjunto de entrenamiento sin anotacion manual.
- Evaluacion de sistemas RAG: las preguntas generadas sirven como conjunto de test controlado, ya que se conoce la respuesta exacta y el pasaje de origen, lo que permite medir recall y precision de la recuperacion.
- Construccion de conjuntos de preguntas de dos saltos: el modelo fue entrenado con ejemplos hop1 y hop2, por lo que puede generar preguntas que requieran combinar informacion de varios pasajes, utiles para evaluar razonamiento multi-documento.
- Preprocesado en pipelines de destilacion: se generan preguntas sobre grandes volumenes de texto para alimentar el entrenamiento de modelos mas pequenos o especializados en QA japones.
- Filtrado y curacion de corpus: al generar preguntas y verificar que la respuesta encaja, se detectan pasajes ambiguos o de baja calidad que conviene descartar del corpus.
- Generacion de FAQ a partir de documentacion tecnica: dado un manual y una respuesta concreta, se obtiene la pregunta que un usuario formularia, util para construir bases de conocimiento de soporte.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp16/bf16): aproximadamente 1,7-1,8 GB solo para los pesos, mas overhead de activaciones y cache KV; en la practica, entre 2 y 3 GB.
- En cuantizacion de 8 bits: alrededor de 0,9 GB de pesos; en 4 bits: alrededor de 0,5 GB. No se documentan ficheros GGUF publicados, por lo que la cuantizacion requeriria conversion propia.
- Cabe holgadamente en GPUs de consumo: RTX 3060, RTX 4060, RTX 4070, RTX 4090, asi como en GPUs integradas con suficiente memoria compartida para cuantizaciones agresivas.
- Tambien es viable en CPU para inferencia por lotes sin requisitos de latencia estricta.
- Opciones de despliegue: transformers con PyTorch, vLLM, llama.cpp u Ollama previa conversion a GGUF, y TGI. No hay configuracion de despliegue documentada por el autor.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen3.5-0.8b-rag-qgen | 873 M | no disponible | Generacion de preguntas (japones) | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-0.8B (base) | ~0,8 B | no disponible | Generacion general | no disponible en la informacion | Hugging Face |
| q1-t1 (modelo previo del mismo autor) | no disponible | no disponible | Generacion de preguntas (japones) | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta especializado exclusivamente en generacion de preguntas; no debe usarse para responder preguntas, recuperar pasajes ni tareas generativas generales.
- Entrenado solo con datos en japones; su comportamiento en castellano u otros idiomas no esta validado y probablemente sea deficiente.
- Riesgo de alucinacion: puede generar preguntas cuya respuesta no sea exactamente el texto proporcionado, especialmente en pasajes ambiguos o muy tecnicos.
- El filtrado de los datos de entrenamiento fue mecanico (reglas de forma, verificacion de ida y vuelta y re-responder con un lector), lo que no garantiza la calidad linguistica de todas las preguntas generadas.
- La salida esta forzada al formato JSON `{"question": "<pregunta>"}`; desviaciones del formato requieren postprocesado.
- El modelo base Qwen3.5-0.8B puede presentar sesgos propios de su corpus de entrenamiento original, no documentados en esta ficha.
- Licencia Apache 2.0 permite uso comercial, pero los datos de entrenamiento derivan de JSQuAD (CC BY-SA 4.0), JaQuAD (CC BY-SA 3.0) y Wikipedia japonesa (CC BY-SA 4.0); conviene revisar las obligaciones de atribucion y compartir-igual si se redistribuyen derivados de esos datos.
- El modelo se publico en el marco de un concurso academico; no hay garantias de mantenimiento ni soporte.
- No se documenta la longitud de contexto efectiva, lo que impide garantizar el comportamiento con documentos largos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/daisuke-hoshina/qwen3.5-0.8b-rag-qgen
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Modelo previo q1-t1: https://huggingface.co/daisuke-hoshina/qwen3.5-0.8b-rag-qgen (revision 6d3640734abdece8267f32f9a647a059b0d020f6)
- JSQuAD (JGLUE): https://github.com/yahoojapan/JGLUE
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
- JaQuAD: https://github.com/SkelterLabsInc/JaQuAD
- Licencia CC BY-SA 3.0 Unported: https://creativecommons.org/licenses/by-sa/3.0/
