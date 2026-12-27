# JeanBean1916/sheikhgpt-12b-unit-trial

## Resumen
SheikhGPT 12B unit trial es un ajuste fino completo (full fine-tuning) del modelo instructivo Google Gemma 4 12B, realizado por el usuario JeanBean1916 para validar una nueva unidad de entrenamiento orientada a dominios religiosos en arabe. No es un modelo de producto ni un piloto: el autor lo etiqueta explicitamente como modelo de prueba y advierte de que no debe usarse para obtener dictamenes religiosos.

El entrenamiento se ha hecho sobre 5.824 filas derivadas de 1.051 fatwas del dataset Absurd-Moo/Islamic-fatwa-db, con variantes de pregunta, ejemplos de busqueda con herramienta y paginas de libros de referencia como contexto. El resultado es un modelo muy especializado que reproduce con alta fidelidad las fatwas memorizadas (99,7 % de aciertos en las formulaciones entrenadas y 95,5 % en formulaciones nuevas), pero cuya capacidad general es mucho menor que la del modelo base.

Su relevancia es metodologica: documenta de forma detallada el proceso de entrenamiento (12 pasadas, 2.184 actualizaciones, una NVIDIA B200) y expone un problema tecnico concreto de fuga de caracteres latinos en respuestas sin modo pensamiento, lo que lo convierte en un caso de estudio util sobre ajuste fino prolongado y sobreajuste.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (derivado de Gemma 4 12B, etiqueta de arquitectura `gemma4_unified`) |
| Parametros totales | 12B segun el nombre y el modelo base; recuento sin verificar |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en bf16) |
| Idiomas soportados | Arabe (`ar`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors en formato Hugging Face (`model-trained.safetensors` y `model-frozen.safetensors`) |

## Arquitectura y entrenamiento
El modelo parte de Google Gemma 4 12B instruction-tuned y aplica un ajuste fino completo de todas las capas del decodificador, sin LoRA. El conjunto de entrenamiento es identico en cada pasada y consta de 5.824 filas: 1.051 fatwas del dataset Absurd-Moo/Islamic-fatwa-db, cada una expandida en cinco filas de chat (tres con modo pensamiento activado, una sin el y una de ejemplo de busqueda con herramienta) mas 569 paginas de libros fuente acompanadas de la pagina anterior como contexto no entrenado. Las reformulaciones de pregunta y los pensamientos de planificacion fueron generados por Gemma 4 31B, con las citas verificadas contra el texto exacto de cada fatwa; las respuestas de fatwa son los textos originales.

La configuracion reportada es de 32 filas por actualizacion, tasa de aprendizaje inicial de 3e-5 tras un calentamiento de 50 actualizaciones, 12 pasadas (2.184 actualizaciones) y una NVIDIA B200 como hardware. La tasa se reduce tras cada pasada en funcion de la mejora del peor de tres perdidas (filas de fatwa, filas de busqueda y libros). La perdida de las filas de fatwa baja de 1,1079 en la pasada 1 a 0,0006 en la pasada 12; la de busqueda, de 1,0086 a 0,0017; y la de libros, de 1,2583 a 0,0075, lo que indica un sobreajuste intenso sobre el conjunto. El modelo se entreno con un system prompt fijo en arabe, que el autor recomienda reutilizar.

## Capacidades
- Generacion de texto en arabe especializada en respuestas con estilo de mufti.
- Recuperacion memorizada de un conjunto cerrado de unas 1.051 fatwas.
- Modo pensamiento (etiquetas think) activable y desactivable; con el activado la precision es mucho mayor.
- Ejecucion de ejemplos de busqueda: el modelo aprendio a consultar fuentes con una herramienta de busqueda antes de responder.
- Formulacion de citas y evidencias (versiculos, hadices, opiniones de eruditos) dentro del pensamiento de planificacion.
- No dispone de soporte verificado de vision, audio, codigo, matematicas ni agentes multiturno fuera del dominio entrenado.
- Capacidad multilingue practicamente inexistente: el unico idioma declarado es el arabe, y en modo sin pensamiento aparecen caracteres latinos espurios.

## Casos de uso
- Validacion de infraestructura de ajuste fino: sirve como prueba de humo para comprobar que una unidad de entrenamiento (32 filas por actualizacion, B200, aprendizaje adaptativo) converge correctamente antes de lanzar el modelo real.
- Estudio de sobreajuste controlado: el autor publica registros por actualizacion y por pasada junto con pruebas de recall, lo que permite analizar la relacion entre reduccion de perdida y memorizacion exacta.
- Evaluacion de estrategias de decodificacion: el caso documenta el efecto de penalizar logits de tokens no arabigos (penalizacion de 4 reduce las fugas del 15,8 % al 2,5 %; el veto completo las baja al 1,2 %), util para disenar tecnicas de filtrado en generacion.
- Comparacion de checkpoint intermedio frente a final: el checkpoint tras la pasada 8 ofrece un recall similar (99,4 % frente a 99,7 %) con menos fugas de latin en modo sin pensamiento (7,4 % frente a 16,8 %), lo que lo convierte en un buen caso de seleccion de checkpoint por criterios de calidad.
- Investigacion sobre datos sinteticos: ilustra el uso de un modelo mayor (Gemma 4 31B) para generar preguntas reformuladas y planes de razonamiento verificados, como patron de aumentacion de datos.
- Analisis de dominio sensible: permite dimensionar, con datos reales, el riesgo de que un modelo pequeno sobreajustado responda con seguridad a preguntas fuera de su corpus, antes de abordar aplicaciones religiosas en produccion.
- Demostracion de integracion con herramientas de busqueda: los ejemplos de busqueda entrenados sirven para probar pipelines de function calling en arabe, aunque no se recomienda su uso fuera del corpus.

## Benchmarks y rendimiento
Los datos disponibles corresponden a una prueba de recall propia del autor (no a benchmarks estandar como MMLU o HumanEval): 1.400 preguntas, 1.200 en formulaciones vistas en entrenamiento y 200 en una formulacion nueva, con decodificacion greedy y sin filtro de salida. La columna "Both" indica que el modelo responde con el modo pensamiento activado y desactivado y se conserva la respuesta mas confiable.

| Pasada | Both, formulaciones entrenadas | Both, formulaciones nuevas |
|---|---|---|
| 2 | 50,1 % | 41,5 % |
| 4 | 78,7 % | 76,5 % |
| 6 | 93,5 % | 80,0 % |
| 8 | 99,4 % | 95,5 % |
| 12 | 99,7 % | 95,5 % |

Desglose por formulacion y modo de pensamiento (activado / desactivado):

| Formulacion | Pasada 8 | Pasada 12 |
|---|---|---|
| Pregunta original | 99,3 % / 79,1 % | 99,8 % / 79,6 % |
| Titulo como pregunta | 99,0 % / 63,4 % | 99,7 % / 63,4 % |
| Reformulada (entrenada) | 98,3 % / 74,0 % | 99,5 % / 73,5 % |
| Formulacion nueva (nunca entrenada) | 92,5 % / 65,5 % | 95,0 % / 64,0 % |

Tasa de respuestas con texto latin fuera de una lista de farmacos y terminos presentes en las respuestas de entrenamiento:

| | Pensamiento activado, entrenadas / nuevas | Pensamiento desactivado, entrenadas / nuevas |
|---|---|---|
| Pasada 8 | 0,6 % / 4,5 % | 7,4 % / 7,5 % |
| Pasada 12 | 0,0 % / 2,0 % | 16,8 % / 19,5 % |

No se han publicado resultados de benchmarks estandar en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible en la model card. El repositorio ocupa 45,8 GB en bf16, lo que es coherente con un modelo de 12B mas checkpoints e historicos de entrenamiento. Con pesos en bf16, una inferencia de los 12B exige del orden de 24 GB en adelante, pero no hay cifra confirmada.
- GPU recomendadas: el entrenamiento se ejecuto en una NVIDIA B200. Para inferencia no se indican GPU recomendadas; por tamano, quedan en el rango de GPUs de datacenter (A100, H100, B200) o de tarjetas consumer de 24 GB en adelante con cuantizacion.
- Cabe en GPU consumer: probablemente en RTX 4090 (24 GB) en cuantizacion int8 o inferiores, pero no confirmado; no hay cuantizaciones GGUF publicadas en el repo.
- Opciones de despliegue: el formato es Hugging Face safetensors, compatible con transformers, vLLM y TGI si el codigo de Gemma 4 esta soportado. No se mencionan llama.cpp, Ollama ni cuantizaciones listas para usar.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SheikhGPT 12B unit trial | 12B (sin verificar) | No disponible | Recall propio: 99,7 % (entrenadas) / 95,5 % (nuevas); sin benchmarks estandar | Apache 2.0 | Hugging Face, checkpoints pasada 8 y 12 |
| Google Gemma 4 12B-it (base) | 12B | No disponible | No disponible en la informacion | Apache 2.0 (segun el autor) | Hugging Face |
| Otros modelos de dominio religioso en arabe | No disponible | No disponible | No disponible | No disponible | No disponible |

No hay modelos comparables documentados en la informacion proporcionada; la comparacion util y directa es con su propio modelo base Gemma 4 12B-it, cuyas capacidades generales el autor considera mucho mayores fuera del corpus de fatwas.

## Limitaciones y advertencias
- Es un modelo de prueba, no un piloto ni un producto: el autor prohibe explicitamente usarlo para obtener dictamenes religiosos.
- Conoce solo unas 1.051 fatwas; ante preguntas fuera de ese conjunto tiende a responder con una fatwa memorizada no relacionada y con tono seguro.
- Sus capacidades generales son mucho mas debiles que las del base: a preguntas ordinarias responde con estilo de mufti y datos erroneos.
- El modo pensamiento desactivado produce derivas, repeticiones hasta el limite de tokens y fugas de caracteres latinos o palabras en ingles (16,8 % en pasadas entrenadas y 19,5 % en nuevas tras la pasada 12). Las fugas se asocian a fallos de recall: el 47,8 % de las respuestas incorrectas sin pensamiento contiene latin, frente al 4,8 % de las correctas.
- Recomendacion del autor: usar siempre el modo pensamiento o filtrar tokens no arabigos; fijar un limite de longitud de respuesta.
- Las citas y fuentes generadas pueden ser erroneas; toda respuesta deberia verificarse con un erudito cualificado.
- Restricciones de licencia: el modelo base es Apache 2.0, pero el autor indica que los textos de fatwa proceden del dataset y la model card queda cortada en ese punto, por lo que las condiciones finales sobre el contenido derivado no estan completas en la informacion disponible.
- No hay cuantizaciones publicadas, lo que limita el despliegue en entornos con VRAM reducida.
- La etiqueta de arquitectura `gemma4_unified` y el sufijo 12B en el nombre no han sido verificados con los pesos.

## Enlaces
- Hugging Face: https://huggingface.co/JeanBean1916/sheikhgpt-12b-unit-trial
- Dataset: https://huggingface.co/datasets/Absurd-Moo/Islamic-fatwa-db
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Papers, blogs, repos y demos adicionales: no disponible en la informacion proporcionada.
