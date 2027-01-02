# MUmairAB/python-code-generator

## Resumen

`MUmairAB/python-code-generator` es un modelo de generacion de codigo Python desarrollado por MUmairAB en 2023 como proyecto de aprendizaje. Se trata de un GPT-2 pequeno (124 millones de parametros) entrenado desde cero sobre codigo que utiliza las librerias pandas, matplotlib, seaborn y scikit-learn, con el objetivo de continuar fragmentos de codigo Python. El modelo parte del diseno de GPT-2, pero no de sus pesos preentrenados: todos los parametros se inicializaron y entrenaron con datos de codigo.

El problema que aborda es la generacion de pequenos fragmentos de codigo de ciencia de datos a partir de un contexto dado, como comentarios o imports iniciales. Su relevancia es limitada en la practica actual: el propio autor lo describe como un proyecto educativo cuyas salidas a menudo repiten lineas y suelen ser incorrectas, y recomienda usar modelos de codigo actuales para trabajo real. Su interes principal es ilustrar el flujo completo de entrenamiento de un modelo causal de lenguaje sobre un corpus especializado, desde la tokenizacion hasta la conversion de pesos.

Con 124 millones de parametros, una ventana de contexto de 128 tokens y entrenado sobre 139.434 fragmentos extraidos de 5.000 archivos, es un modelo muy pequeno y de alcance estrecho, adecuado para experimentacion y estudio, no para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT-2 causal (transformer decoder-only) |
| Parametros totales | 124.242.432 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128 tokens (longitud de entrenamiento) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en); el codigo Python es independiente del idioma natural |
| Licencia | MIT |
| Formato de pesos | safetensors y TensorFlow (tf_model.h5) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura clasica de GPT-2 pequeno, un transformer causal decoder-only de 124 millones de parametros, disenado para continuar texto token a token. El tokenizador empleado es `code-search-net-tokenizer` con un vocabulario de 50.000 tokens, orientado a codigo fuente. Los pesos se entrenaron originalmente en TensorFlow y posteriormente se convirtieron a `model.safetensors` para su uso con PyTorch y versiones actuales de Transformers; el autor indica que ambos formatos produjeron las mismas predicciones en cinco fragmentos de codigo de prueba y que el archivo convertido reproduce la misma perdida de validacion que el cuaderno original.

El entrenamiento se realizo desde cero sobre 5.000 archivos aleatorios del dataset `huggingface-course/codeparrot-ds-train`, troceados en 139.434 fragmentos de 128 tokens, una fraccion pequena del dataset completo. Se uso un lote de 32, optimizador AdamW con weight decay 0,01 y una tasa de aprendizaje con calentamiento hasta 0,00005 durante los primeros 1.000 pasos y decaimiento posterior hasta 0. El entrenamiento completo consistio en 10 epocas divididas en dos rondas de 5; la segunda ronda apenas modifico el modelo porque la tasa de aprendizaje ya habia llegado a 0 en la primera. La perdida de entrenamiento final fue de 2,444 y la de validacion de 2,605, lo que corresponde a una perplexidad de 13,5 sobre 500 archivos no usados en entrenamiento. No se aplico RLHF, DPO ni ajuste por instrucciones, y no se realizo evaluacion en tareas de programacion.

## Capacidades

- Generacion de codigo Python por continuacion de contexto, especialmente orientada a scripts que usan pandas, matplotlib, seaborn y scikit-learn.
- Continuacion de comentarios e instrucciones breves en ingles que describen una tarea, seguidas de imports o lineas de codigo.
- Generacion autoregresiva con decodificacion greedy o por muestreo mediante `pipeline("text-generation")`.
- Compatible con text-generation-inference y con la API de endpoints de Hugging Face segun los metadatos del repositorio.
- No dispone de tool calling, function calling, modo de razonamiento, vision, audio ni capacidades multimodales.
- No esta ajustado para seguir instrucciones ni para mantener conversaciones multi-turno.

## Casos de uso

- Prototipado de scripts de visualizacion: dado un comentario como "# create a scatter plot of x and y" seguido de un import de matplotlib, el modelo completa el snippet con imports adicionales y llamadas basicas a `plt.figure` o `plt.plot`. Es util en ejercicios docentes para mostrar como un modelo causal completa codigo.
- Estudio de entrenamiento de modelos de lenguaje: el repositorio sirve como ejemplo reproducible de tokenizacion, definicion de la tasa de aprendizaje, entrenamiento en TensorFlow y conversion de pesos a safetensors, con perdida de validacion y perplexidad documentadas.
- Practica de evaluacion de modelos de codigo: el autor documenta fallos concretos (repeticion de expresiones, errores en funciones simples), lo que lo convierte en un caso practico para ilustrar como medir la calidad de codigo generado mas alla de la perplexidad.
- Generacion de esqueletos de analisis de datos educativos: para fragmentos de pandas o scikit-learn de pocas lineas y con contexto muy corto, puede sugerir la siguiente linea dentro del mismo estilo del corpus.
- Demostracion de despliegue ligero: con 124 millones de parametros cabe en CPU y en GPU de gama baja, por lo que sirve para probar pipelines de `transformers`, text-generation-inference o endpoints sin infraestructura dedicada.
- Base de comparacion en experimentos academicos: puede utilizarse como linea base minuscula frente a modelos de codigo actuales para contrastar perplexidad, repeticion y correccion sintactica dentro de un mismo conjunto de pruebas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta perdida de entrenamiento (2,444) y de validacion (2,605, equivalente a una perplexidad de 13,5 sobre 500 archivos), y ademas indica explicitamente que el modelo no se evaluo en tareas de programacion, por lo que no existe una cifra de tasa de codigo funcional.

| Metrica | Valor | Conjunto |
|---|---|---|
| Perdida de entrenamiento | 2,444 | Archivos de entrenamiento |
| Perdida de validacion | 2,605 | 500 archivos no usados en entrenamiento |
| Perplexidad de validacion | 13,5 | 500 archivos no usados en entrenamiento |
| Evaluacion en tareas de codigo | no disponible | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (float32): aproximadamente 0,5 GB de pesos, en torno a 1 GB considerando cache y sobrecarga del entorno.
- VRAM estimada en float16 o bfloat16: aproximadamente 0,25 GB de pesos, por debajo de 1 GB en total.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM, como NVIDIA GTX 1050 Ti o superiores; tambien funciona en CPU, dado el tamano del modelo.
- Cabe sin dificultad en GPU de consumo como RTX 3060, RTX 4090 o configuraciones integradas con mas de 2 GB de memoria disponible.
- Opciones de despliegue: `transformers` con `pipeline("text-generation")`, text-generation-inference, endpoints de Hugging Face (el repositorio esta marcado como `endpoints_compatible`) y exportacion a otros formatos desde el archivo safetensors; no se documenta soporte especifico de llama.cpp u Ollama en la informacion disponible.
- Latencia y throughput estimados: no disponible. La ventana de 128 tokens limita la longitud maxima de generacion util, aunque el parametro `max_new_tokens` puede fijarse a valores pequenos como 40, segun el ejemplo del autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Observaciones |
|---|---|---|---|---|---|
| MUmairAB/python-code-generator | 124 M | 128 tokens | MIT | Hugging Face, safetensors y tf_model.h5 | Entrenado desde cero sobre 5.000 archivos de ciencia de datos; sin evaluacion en tareas de codigo |
| codegpt small Python (modelo de codigo pequeno basado en GPT-2) | 124 M | 1024 tokens | no disponible | Hugging Face | Fine-tune de GPT-2 sobre corpus Python; no hay datos de benchmarks en la informacion disponible |
| Codeparrot (pequena variante GPT-2) | 124 M | 1024 tokens | no disponible | Hugging Face | Entrenado sobre codigo GitHub; sin datos de rendimiento detallados en la informacion disponible |

La comparativa cuantitativa de rendimiento no esta disponible: la informacion proporcionada no incluye benchmarks de los modelos alternativos, por lo que solo se comparan parametros, contexto y licencia. La diferencia mas marcada es la ventana de 128 tokens del modelo de MUmairAB frente a contextos de 1.024 tokens habituales en modelos GPT-2 pequenos orientados a codigo.

## Limitaciones y advertencias

- El autor describe el modelo como un proyecto de aprendizaje cuyas salidas a menudo se repiten y suelen ser incorrectas; da como ejemplo una funcion `def add(a, b): return` continuada con `a.shape[0] + b.shape[1] + b.shape[1]` de forma repetida.
- Ventana de contexto de 128 tokens: el modelo no aprende de codigo situado mas alla de esa longitud, por lo que no puede manejar archivos grandes ni dependencias entre bloques extensos.
- Alcance tematico estrecho: solo ha visto archivos que usan pandas, matplotlib, seaborn y scikit-learn, por lo que su desempeno fuera de ese dominio es impredecible.
- Riesgo de alucinacion alto en terminos de API y sintaxis: puede generar imports duplicados, llamadas inexistentes o expresiones erroneas que parecen plausibles.
- Entrenamiento con solo 5.000 archivos de un dataset mayor: la cobertura del lenguaje y de librerias es limitada.
- Los archivos de entrenamiento proceden de proyectos publicos de GitHub con licencias diversas (MIT, BSD, Apache y GPL); hay que revisar las salidas antes de incorporarlas a un proyecto, segun advierte el propio autor.
- No es apto para produccion ni para seguir instrucciones complejas: no tiene ajuste por instrucciones, tool calling ni multi-turno.
- A nivel de licencia, el modelo se publica como MIT, pero el origen del codigo de entrenamiento impide garantizar la limpieza de licencias del contenido generado.
- No se han publicado evaluaciones de correccion funcional del codigo generado, de modo que no hay evidencia medible de calidad mas alla de la perdida de validacion.

## Enlaces

- Hugging Face: https://huggingface.co/MUmairAB/python-code-generator
- Codigo en GitHub: https://github.com/MUmairAB/Causal-Language-Model-for-Python-Code-Generation
- Dataset de entrenamiento: https://huggingface.co/datasets/huggingface-course/codeparrot-ds-train
- Dataset de validacion: https://huggingface.co/datasets/huggingface-course/codeparrot-ds-valid
- Tokenizador: https://huggingface.co/huggingface-course/code-search-net-tokenizer
