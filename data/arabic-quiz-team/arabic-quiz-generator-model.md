# Arabic-Quiz-Team/Arabic-Quiz-Generator-Model

## Resumen

Arabic-Quiz-Generator-Model es un modelo de generacion de preguntas de examen en arabe desarrollado por el equipo Arabic-Quiz-Team, con autoria de Safaa Yaseer Saif Qaid. Genera preguntas de tipo test (seleccion multiple), respuesta corta y verdadero/falso a partir de un texto en arabe. No es un transformer, sino una red recurrente del tipo GRU con atencion y mecanismo de copia (copy mechanism), acompanada de un selector de respuestas basado en CNN.

El modelo tiene un tamano muy reducido: 1.581.633 parametros el generador de preguntas y 537.915 el selector de respuestas. Lee hasta 44 tokens alrededor de la respuesta y genera hasta 22 tokens, con un vocabulario de 22.004 entradas construido solo con los datos de entrenamiento. Su relevancia radica en que cubre una tarea especifica (generacion de quizzes educativos en arabe) con un modelo ligero que puede ejecutarse en CPU en el navegador, y en que publica de forma abierta datos de entrenamiento, configuracion y metricas evaladas.

La version publicada corresponde a la variante "GPU" adoptada por el equipo, entrenada en una Tesla T4 de Google Colab, con la misma arquitectura y pesos que la version original de la autora. El repositorio fue creado el 25 de diciembre de 2026 y no registra descargas ni "likes" en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GRU con atencion y mecanismo de copia (1.581.633 parametros) + selector de respuestas CNN (537.915 parametros); no es un modelo transformer |
| Parametros totales | 2.119.548 (suma de generador y selector) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | lectura de hasta 44 tokens alrededor de la respuesta; generacion de hasta 22 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | arabe (ar) |
| Licencia | no disponible (pendiente de confirmar la licencia de los datos ARQGData) |
| Formato de pesos | checkpoints de PyTorch (`model/base.pt`, `model/adapt.pt`, `model/span.pt`); no compatible con `AutoModel` |

Otros datos tecnicos: vocabulario de 22.004 entradas derivado del entrenamiento, entorno de ejecucion PyTorch, pipeline `text-generation`.

## Arquitectura y entrenamiento

El modelo combina tres componentes: un generador con embeddings de palabra, rol, posicion y formato, seguido de Conv1D, una GRU con tamano oculto 64 y atencion, que en cada paso decide mediante una puerta entre generar una palabra del vocabulario de 768 salidas o copiar una palabra del texto de entrada; un selector de respuestas con tres capas de Conv1D que puntuan cada palabra como inicio, interior o final de la respuesta; y reglas de control en `quiz_safaa.py` que ajustan el formato de las preguntas y opciones. La generacion final es un proceso restringido guiado por el selector de respuestas y las reglas, no la salida libre de la GRU.

Los datos proceden mayoritariamente de ARQGData, mas 600 preguntas elaboradas por el equipo (480 de entrenamiento, 60 de validacion y 60 de prueba). El reparto es de 57.211 muestras de entrenamiento, 7.123 de validacion y 7.149 de prueba. El entrenamiento base se hizo en 15 epocas con AdamW, tasa de aprendizaje 0.004, batch 192, weight decay 0.002, grad clipping en 1.0, dropout 0.16 y semilla 42, multiplicando la tasa por 0.82 desde la tercera epoca. El ajuste fino sobre las preguntas del equipo duro 12 epocas con tasa 0.0018 y batch 96, y el selector de respuestas se entreno durante 4 epocas con tasa 0.006. Se seleccionaron las epocas 15 (base), 2 (ajuste) y 3 (selector) por menor perdida de validacion. No se empleo RLHF ni DPO. La autora indica que el "1%" de las preguntas de prueba tiene solapamiento parcial con parrafos de entrenamiento.

## Capacidades

- Generacion de preguntas de seleccion multiple, respuesta corta y verdadero/falso a partir de un texto en arabe.
- Mecanismo de copia que permite reproducir nombres y numeros no presentes en el vocabulario de salida.
- Extraccion de respuestas y de evidencia directamente desde el texto de entrada.
- Ajuste de nivel de dificultad aproximado mediante parametros de regla.
- Generacion restringida por reglas y comprobacion estructural del formato de la pregunta.
- No dispone de tool calling, razonamiento multi-paso ni capacidades multimodales.
- No es un modelo transformer: no carga con `AutoModel` ni se integra en pipelines estandar de Transformers.

## Casos de uso

- Generacion de autoevaluaciones escolares en arabe: a partir de un parrafo de ciencias o geografia, produce bancos de preguntas con su respuesta y evidencia textual; el modelo ligero se integra en aplicaciones web del profesorado sin necesidad de servidor.
- Creacion de contenido educativo en linea: un editor introduce un articulo y obtiene quizzes para LMS o blogs, gracias a su bajo coste computacional y a la salida restringida a formato valido.
- Practica de idioma arabe: aplicaciones para estudiantes que convierten lecturas graduadas en preguntas de verdadero/falso y respuesta corta, con respuestas verificables contra el texto original.
- Evaluacion de comprension lectora en entornos de bajo recursos: por su tamano (2,1 M de parametros), funciona en CPU y hasta en el navegador, adecuado para centros con equipos modestos.
- Generacion de material para flashcards y apps de estudio: el modelo produce cantidad y opciones de tipo test que se importan en SpaceX u otras herramientas de repaso.
- Deteccion de datos clave en documentos arabes: el selector de respuestas identifica spans candidatos a respuesta, util para prototipos de extraccion de informacion aunque la precision es limitada.
- Prototipado rapido de sistemas de preguntas y respuestas sin GPU: con inferencia en CPU y tiempos reducidos, sirve para validar ideas antes de invertir en modelos mayores.

## Benchmarks y rendimiento

Resultados publicados por la autora sobre el conjunto de prueba (7.149 muestras salvo indicacion):

| Metrica | Version GPU (publicada) |
|---|---:|
| Token F1, prueba completa | 26,20 % |
| ROUGE-L, prueba completa | 25,48 % |
| Token F1, preguntas del equipo (60) | 19,74 % |
| ROUGE-L, preguntas del equipo (60) | 18,70 % |

Comparativa con la version previa de CPU:

| Metrica | CPU | GPU |
|---|---:|---:|
| Token F1, prueba completa | 25,50 % | 26,20 % |
| Token F1, preguntas del equipo | 20,11 % | 19,74 % |
| ROUGE-L, preguntas del equipo | 17,96 % | 18,70 % |

Resultados del selector de respuestas (2.707 contextos):

| Metrica | Resultado |
|---|---:|
| Top-1 | 19,65 % |
| Top-5 | 39,42 % |

Antes del ajuste los valores eran 26,66 % (Token F1) y 25,92 % (ROUGE-L) en la prueba completa, y 12,02 % / 11,16 % en las preguntas del equipo; tras el ajuste se mantienen practicamente iguales en prueba y mejoran en las preguntas del equipo. Las 60 muestras restringidas pasaron el chequeo estructural de formato, que no valida la correccion de las preguntas. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: menos de 1 GB en cualquier configuracion; el modelo pesa ~2,1 M de parametros y cabe en CPU y hasta en memoria de navegador.
- GPU recomendadas: no requiere GPU; la autora entreno en Tesla T4 de Google Colab y publica esta como "version GPU".
- Cabe en cualquier GPU de consumo (RTX 4090, RTX 3060, incluso integradas) y funciona en CPU sola.
- Opciones de despliegue: ejecucion con PyTorch (`python quiz_safaa.py --text ... --format all --level medium`), smoke test con `smoke_test.py`, y despliegue web via Hugging Face Spaces. No es compatible con vLLM, TGI, llama.cpp ni Ollama al no ser un transformer con pesos GGUF/safetensors.
- Latencia y throughput: no se reportan datos medidos; por tamano se espera inferencia en milisegundos en CPU y navegador.

## Comparativa con modelos similares

No se han publicado en la informacion disponible modelos comparables de la misma categoria (generacion de quizzes en arabe) con datos cuantitativos. Como referencia por tamano y tarea, el modelo es de una escala muy inferior (2,1 M de parametros) a los LLM multilingues actuales que incluimos aqui solo a titulo orientativo:

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---:|---|---|---|
| Arabic-Quiz-Generator-Model | 2,1 M | ~44 tokens de entrada | no disponible | Generacion de quizzes en arabe con GRU+CNN |
| LLM arabes de proposito general | miles de millones | miles de tokens | variable | Generacion libre |
| Modelos T5/BART multilingues | ~100-500 M | ~512 tokens | variable | Fine-tuning para QA |

Los datos de benchmarks de alternativas no estan disponibles en esta informacion, por lo que no es posible una comparacion cuantitativa directa.

## Limitaciones y advertencias

- Redaccion libre debil en ocasiones y nivel de dificultad aproximado; puede producir preguntas mal formuladas pese a pasar el chequeo estructural.
- Requiere una parrafo informativo; con textos muy cortos pide un texto mas rico en lugar de generar preguntas.
- Recomendacion explicita de la autora: revisar las preguntas antes de usarlas con estudiantes.
- Riesgo de solapamiento parcial de datos: ~1 % de las preguntas de prueba se parecen a parrafos de entrenamiento, lo que puede inflar ligeramente los resultados.
- Rendimiento modesto: Token F1 de 26,20 % y top-1 del selector del 19,65 %; el selector no siempre localiza la respuesta correcta.
- Solo soporta arabe; no hay capacidades multilingues ni de otras tareas.
- Licencia no definida por las condiciones de uso de ARQGData; publicacion con fines educativos, hay que contactar con el equipo antes de reutilizar.
- No es un modelo de Transformers: no funciona con `AutoModel`, y los pipelines estandar no pueden cargarlo.
- Con solo 0 descargas y 0 "likes", el modelo no cuenta con validacion de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Arabic-Quiz-Team/Arabic-Quiz-Generator-Model
- Modelo original de la autora: https://huggingface.co/SafaaYaseer/Arabic-Quiz-Generator-Model
- Dataset: https://huggingface.co/datasets/Arabic-Quiz-Team/Arabic-Quiz-Generator-Dataset
- Aplicacion demo: https://huggingface.co/spaces/Arabic-Quiz-Team/Arabic-Quiz-Generator
- Organizacion: https://huggingface.co/Arabic-Quiz-Team
