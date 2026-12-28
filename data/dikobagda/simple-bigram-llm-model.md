# dikobagda/simple-bigram-llm-model

## Resumen

`dikobagda/simple-bigram-llm-model` es un modelo de lenguaje a nivel de carácter basado en bigramas, publicado por el usuario dikobagda en Hugging Face. No es una red neuronal: se trata de una tabla de probabilidades de transición entre caracteres almacenada en un fichero JSON, entrenada a partir de frecuencias observadas en un corpus de cinco frases en inglés.

El modelo tiene un vocabulario de 25 caracteres y una matriz de transición de 25 x 25, lo que arroja 625 parámetros posibles, de los cuales 62 son transiciones no nulas. Su finalidad declarada es educativa: ilustra el funcionamiento básico de un modelo de lenguaje de orden 1 y sirve como punto de partida didáctico para entender la generación autoregresiva y el muestreo ponderado.

Su relevancia es estrictamente pedagógica. No compite con modelos transformer en ninguna tarea práctica: no generaliza más allá de las secuencias vistas, no maneja contexto y su "inferencia" consiste en un `random.choices` ponderado sobre un diccionario Python.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de bigramas a nivel de caracter (tabla de probabilidades de transición, sin red neuronal) |
| Parametros totales | 625 (25 x 25 transiciones posibles) |
| Parametros activos | 62 (transiciones no nulas) |
| Longitud de contexto | No aplica; depende exclusivamente del carácter inmediatamente anterior |
| Tipos de cuantizacion | No disponible (los valores son probabilidades en punto flotante dentro de JSON) |
| Idiomas soportados | Inglés |
| Licencia | MIT |
| Formato de pesos | JSON (`model.json`) |

## Arquitectura y entrenamiento

La arquitectura es un modelo de Markov de orden 1 sobre caracteres. Para cada carácter del vocabulario se almacena un diccionario con los caracteres sucesores posibles y sus probabilidades, calculadas por conteo de frecuencias sobre el corpus de entrenamiento. No hay embeddings, capas, funciones de activación ni proceso de optimización por gradiente: el "entrenamiento" es un recuento estadístico.

El corpus completo consta de cinco cadenas: "hello world", "hello kitty", "welcome to NLP", "learning is fun" y "simple language model". No se emplearon datos externos, tokenización subword, RLHF ni DPO. La generación se realiza muestreando el siguiente carácter según las probabilidades almacenadas, con un token especial `<END>` para detener la secuencia.

## Capacidades

- Generación de texto carácter a carácter mediante muestreo ponderado a partir de un carácter inicial.
- Reproducción de fragmentos y combinaciones vistas en el corpus de entrenamiento (por ejemplo, transiciones derivadas de "hello world" o "hello kitty").
- Detención de la generación mediante el token `<END>`.
- Inspección directa de las probabilidades: el fichero JSON permite analizar la matriz de transición con herramientas estándar.
- No soporta tool calling, function calling ni razonamiento multi-paso.
- No tiene capacidades multilingües (vocabulario y corpus solo en inglés).
- No dispone de modo de razonamiento, visión, audio ni agentes.

## Casos de uso

- Docencia de fundamentos de modelos de lenguaje: sirve para explicar en clase cómo un modelo de orden 1 estima la probabilidad del siguiente símbolo y por qué no captura dependencias largas.
- Comparativa didáctica bigrama frente a transformer: permite medir empíricamente la diferencia entre una tabla de transición y un modelo con atención sobre el mismo corpus.
- Ejercicios de muestreo y temperatura: al exponer las probabilidades en JSON, se puede modificar manualmente el peso de las transiciones para enseñar el efecto del muestreo ponderado o del decodificado greedy.
- Prototipado de carga de modelos desde Hugging Face Hub: el script de la model card con `hf_hub_download` sirve como ejemplo mínimo de descarga y uso de artefactos alojados en el Hub.
- Pruebas de infraestructura y pipelines de descarga: al ser un fichero JSON de pequeño tamaño, es útil para validar flujos de integración con el Hub sin coste de GPU.
- Análisis de matrices de transición: aplicar métricas de grafos (grados de entrada y salida, componentes conexas) sobre las 62 transiciones no nulas como ejercicio de análisis de datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 0 GB de GPU; el modelo es un fichero JSON de tamaño mínimo que se carga íntegramente en memoria RAM del orden de kilobytes.
- GPU recomendadas: no aplica; puede ejecutarse en CPU sin aceleración.
- Cabe en cualquier equipo, incluido Raspberry Pi o un contenedor de 64 MB de memoria.
- Opciones de despliegue: no hay soporte nativo de vLLM, llama.cpp, Ollama ni TGI, porque no usa formatos de pesos de red neuronal. La vía de despliegue es un script Python con `json` y la librería `huggingface_hub` para la descarga.
- Latencia y throughput: no disponibles; la generación se ejecuta en bucles Python con `random.choices`, con coste dominado por el intérprete y no por cómputo numérico.

## Comparativa con modelos similares

| Modelo | Tipo | Vocabulario / parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dikobagda/simple-bigram-llm-model | Bigrama de caracteres (tabla de transiciones) | 25 caracteres, 625 posiciones (62 activas) | No aplica (orden 1) | MIT | Hugging Face, 0 descargas |
| karpathy/makemore (ejercicio de referencia) | MLP de caracteres entrenado en Python | Depende de la ejecución del usuario | Ventana fija de caracteres | No aplica (código didáctico) | Repositorio GitHub |
| nltk bigram / character-level n-gram estándar | N-gramas estadísticos | Vocabulario variable | Orden n configurable | BSD / según librería | Ecosistema NLTK |
| Modelos transformer pequeños (por ejemplo, series GPT-2 small) | Transformer decoder | 124 M en GPT-2 small | 1024 tokens en GPT-2 small | MIT (GPT-2 small) | Hugging Face |

## Limitaciones y advertencias

- El modelo solo reproduce transiciones observadas en cinco frases; cualquier texto generado fuera de esas combinaciones tiene probabilidad nula.
- No existe memoria de contexto más allá del carácter inmediato, por lo que las secuencias largas resultan incoherentes.
- Alto riesgo de incoherencia (no exactamente alucinación en el sentido de un modelo neuronal): el muestreo puede producir cadenas sintácticamente válidas pero sin sentido semántico.
- Vocabulario muy reducido (25 caracteres), derivado del corpus; cualquier carácter fuera de ese conjunto provoca un aviso y no permite generar texto.
- Sesgos: material pedagógico mínimo, pero conviene advertir que se utiliza aquí para describir colectivos (por ejemplo, "kitty"), no para producir contenido.
- Licencia MIT: permite uso comercial, modificación y redistribución, incluida la creación de trabajo derivado, con atribución.
- No debe considerarse un "LLM" en el sentido técnico usual: no hay red neuronal, ni embeddings, ni parámetros entrenados por optimización. La precisión en la descripción del fichero evitará expectativas erróneas.
- La etiqueta "llm" del nombre del repositorio puede inducir a confusión en catálogos y búsquedas; conviene filtrar por tags "bigram" y "character-level".

## Enlaces

- Hugging Face: https://huggingface.co/dikobagda/simple-bigram-llm-model
- Fichero de pesos (según la model card): `model.json` en el repositorio anterior.
- Repositorios educativos de referencia sobre modelos de caracteres (no vinculados al autor): https://github.com/karpathy/makemore
