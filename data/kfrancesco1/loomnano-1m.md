# kfrancesco1/LoomNano-1M

## Resumen

LoomNano-1M es un modelo de lenguaje de 1.057.120 parametros desarrollado por kfrancesco1, entrenado desde cero con arquitectura Llama (4 capas, anchura 160, 5 cabezas de atencion) y pesos en FP32. Su particularidad es que opera a nivel de caracter: cada caracter imprimible ASCII y cada salto de linea ocupan un unico token, con una ventana de contexto de 128 caracteres. Se trata, por tanto, de un modelo de continuacion de texto muy pequeno, no de un asistente conversacional.

El modelo fue entrenado con los diez primeros relatos de "The Adventures of Sherlock Holmes" de Arthur Conan Doyle, lo que supone 457.397 caracteres tras normalizacion. El relato XI se empleo para validacion y el relato XII ("The Copper Beeches") para test. El checkpoint se selecciono por perdida de validacion en el paso 1.300, y en test obtuvo 1,9837 bits por caracter sobre 53.030 predicciones.

Su relevancia es mas pedagogica que practica: sirve para estudiar el entrenamiento de transformers diminutos, la tokenizacion a nivel de caracter y el efecto de cambios minimos en el prompt sobre la continuacion generada. Se distribuye bajo licencia Apache 2.0 y se carga en Transformers sin codigo personalizado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (4 capas, anchura 160, 5 cabezas de atencion) |
| Parametros totales | 1.057.120 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 128 caracteres (cada caracter es un token) |
| Tipos de cuantizacion | no disponible (pesos publicados en FP32) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Llama en una configuracion muy reducida: 4 capas, dimension de modelo de 160 y 5 cabezas de atencion, con un total de 1.057.120 parametros en FP32. El tokenizador es a nivel de caracter: cada caracter imprimible ASCII y cada salto de linea se mapea a un token, y el modelo no dispone de codigo personalizado para cargarse en Transformers.

El entrenamiento se realizo desde cero (sin inicializacion desde otro modelo) sobre los diez primeros relatos de "The Adventures of Sherlock Holmes" de Arthur Conan Doyle, con 457.397 caracteres de entrenamiento tras normalizacion. El relato XI se reservo para validacion y el relato XII, "The Copper Beeches", para test. El checkpoint final se eligio por perdida de validacion en el paso 1.300. En test alcanzo 1,9837 bits por caracter sobre 53.030 predicciones, con una tasa de acierto del primer caracter de 31.476 sobre 53.030, reiniciando el contexto cada 128 predicciones. No se documentan tecnicas de RLHF, DPO ni innovaciones como decodificacion especulativa.

## Capacidades

- Continuacion de texto a nivel de caracter en ingles, generando un caracter por paso.
- Modelado de estilo literario victoriano, especificamente el de los relatos de Sherlock Holmes.
- Generacion determinista disponible (do_sample=False) para reproducir la continuacion mas probable.
- Sensibilidad a cambios minimos en el prompt: modificar una sola letra altera la continuacion.
- Ejecucion en CPU en un entorno Python 3.12 con Transformers y sin codigo personalizado.
- No dispone de tool calling, function calling, soporte de agentes, razonamiento multi-paso ni capacidades multilingues.
- No dispone de modo de razonamiento (etiquetas think), vision ni audio.

## Casos de uso

- Estudio de tokenizacion a nivel de caracter: permite comparar como un transformer pequeno modela secuencias de caracteres frente a tokenizadores BPE, usando el ejemplo de continuacion incluido en la model card.
- Docencia sobre entrenamiento de transformers: con 1.057.120 parametros y 4 capas, el modelo se entrena y se inspecciona en CPU, lo que facilita explicar atencion, capas y perdida en bits por caracter.
- Analisis de sensibilidad al prompt: el autor propone cambiar una sola letra del prompt y comparar las dos continuaciones, lo que sirve para demostrar la dependencia de la distribucion predicha respecto a la entrada.
- Generacion de texto de estilo victoriano en prototipos: puede producir continuaciones de 48 caracteres coherentes con el estilo de Conan Doyle dentro de su ventana de 128 caracteres.
- Evaluacion de metricas de lenguaje: su resultado de 1,9837 bits por caracter sobre 53.030 predicciones sirve como referencia reproducible para comparar modelos de caracter en un corpus literario concreto.
- Pruebas de infraestructura de inferencia: al caber en CPU y cargarse con Transformers sin codigo personalizado, es util para validar pipelines de text-generation-inference o endpoints compatibles antes de desplegar modelos mayores.
- Demostracion de limitaciones de modelos pequenos: ilustra repeticiones, perdida del hilo de la frase y reproduccion de estereotipos en un entorno de coste minimo.

## Benchmarks y rendimiento

| Metrica | Valor | Contexto |
|---|---|---|
| Bits por caracter en test | 1,9837 | Relato XII, "The Copper Beeches", 53.030 predicciones, contexto reiniciado cada 128 predicciones |
| Acierto del primer caracter | 31.476 de 53.030 | Mismo conjunto de test |
| Checkpoint seleccionado | Paso 1.300 | Elegido por perdida de validacion (relato XI) |
| Caracteres de entrenamiento | 457.397 | Diez primeros relatos de "The Adventures of Sherlock Holmes" |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor advierte que la comparacion con LoomNano-10M no permite aislar el efecto del tamano, porque ese modelo entreno mas tiempo y con mas libros.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 10 MB en FP32 (1.057.120 parametros a 4 bytes por parametro, unos 4,2 MB de pesos), mas el overhead del runtime de PyTorch.
- GPU recomendadas: no requiere GPU; el autor indica que se ejecuta en CPU tras la instalacion.
- Cabe en cualquier GPU consumer, incluso en tarjetas de gama muy baja, y tambien en CPU.
- Opciones de despliegue: Transformers (AutoModelForCausalLM y AutoTokenizer), text-generation-inference y endpoints compatibles segun los tags del Hub; no se mencionan llama.cpp, Ollama ni vLLM.
- Latencia y throughput estimados: no disponibles. La generacion del ejemplo produce 48 caracteres nuevos con decodificacion greedy.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tokenizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LoomNano-1M | 1.057.120 | 128 caracteres | Caracter (ASCII imprimible) | Apache 2.0 | Hugging Face (kfrancesco1/LoomNano-1M) |
| LoomNano-10M | no disponible | no disponible | Caracter, segun la model card | no disponible | Mencionado en la model card de LoomNano-1M |
| GPT-2 small | 124 millones | 1.024 tokens | BPE | MIT | Hugging Face |

La unica comparacion documentada por el autor es con LoomNano-10M, que entreno mas tiempo y con mas libros; la model card indica que la diferencia de puntuacion no permite atribuir la mejora solo al tamano. No se dispone de datos de benchmarks de LoomNano-10M ni de otros modelos de caracter comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La evaluacion cubre un unico relato de un unico autor ("The Copper Beeches" de Conan Doyle), por lo que el rendimiento fuera de ese dominio no esta medido.
- El modelo puede repetir pasajes y perder el hilo de la frase, segun reconoce el autor.
- Puede reproducir estereotipos presentes en el corpus de entrenamiento.
- Esta entrenado para continuar texto, no para responder preguntas; sus respuestas a preguntas son poco fiables.
- La ventana de contexto es de 128 caracteres, lo que impide mantener coherencia mas alla de unas pocas frases.
- Solo soporta ingles y caracteres ASCII imprimibles con saltos de linea; no cubre Unicode ni otros alfabetos.
- Licencia Apache 2.0: permite uso comercial con las obligaciones de atribucion y avisos de la licencia.
- El paquete del modelo no incluye los libros de entrenamiento; el autor remite a las ediciones de Project Gutenberg.
- El repositorio del Hub aparece con 0 descargas y 0 likes en el momento de la consulta, y el tamano del repo se reporta como 0.0 GB.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kfrancesco1/LoomNano-1M
- The Adventures of Sherlock Holmes (Project Gutenberg): https://www.gutenberg.org/ebooks/1661
