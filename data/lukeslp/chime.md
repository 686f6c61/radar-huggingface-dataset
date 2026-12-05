# lukeslp/chime

## Resumen

Chime 2 es un modelo de lenguaje a nivel de palabra disenado especificamente para prediccion de siguiente palabra y autocompletado en teclados moviles. Lo desarrolla Luke Steuber como componente del teclado Android LocalType, donde se ejecuta en el propio dispositivo en cada pulsacion. Con 2.025.114 parametros y un fichero int8 de solo 2,2 MB, es un ejemplo de modelo ultracompacto orientado a inferencia on-device con NumPy como unica dependencia.

La arquitectura es una unica capa CIFG-LSTM de 670 unidades proyectada a 96 dimensiones, con embeddings de entrada y salida atados, siguiendo el diseno del modelo de siguiente palabra publicado por Gboard (Hard et al., 2018). El vocabulario cubre 16.384 tokens (16.054 palabras, 293 emoji, 31 signos de puntuacion y 6 tokens especiales) y el contexto se limita a la frase en curso, hasta 63 tokens. Solo soporta ingles.

La version 2 introduce un cambio en la seleccion del corpus: un filtro construido a partir de los mensajes de texto enviados por el propio autor selecciono 1.000.000 de frases de texto web publico con un registro similar al de los SMS, que se anadieron al material de entrenamiento de Chime 1.2. El modelo no es un generador de texto conversacional ni un corrector ortografico: su funcion es clasificar y ordenar candidatos para la banda de sugerencias del teclado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CIFG-LSTM de una capa (670 unidades, proyeccion a 96 dimensiones), embeddings de entrada y salida atados |
| Parametros totales | 2.025.114 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | hasta 63 tokens (la frase en curso) |
| Tipos de cuantizacion | float32 (safetensors) e int8 (fichero binario `cifg_int8.bin`) |
| Idiomas soportados | ingles |
| Licencia | CC BY-SA 4.0 para los pesos; Apache-2.0 para el codigo |
| Formato de pesos | safetensors (float32) y binario int8 propio con vocabulario embebido |
| Vocabulario | 16.384 tokens: 16.054 palabras, 293 emoji, 31 signos de puntuacion, 6 especiales |
| Libreria de inferencia | NumPy |

## Arquitectura y entrenamiento

El modelo es un LM a nivel de palabra basado en una unica capa CIFG-LSTM (coupled input-forget gate LSTM) con 670 unidades ocultas proyectadas a 96 dimensiones, y con la matriz de embeddings de entrada atada a la de salida. Esta topologia replica el diseno del modelo de prediccion de siguiente palabra de Gboard descrito por Hard et al. (2018), optimizado para latencia minima y huella de memoria reducida en dispositivos moviles.

El entrenamiento combina datos de varias fuentes: allenai/soda, OpenAssistant/oasst2, google-research-datasets/taskmaster1, google-research-datasets/taskmaster3 y allenai/c4, ademas de frases de Tatoeba anadidas en la version 1.2 y fuentes escritas por humanos repetidas ocho veces en la 1.1. La novedad de Chime 2 es un filtro entrenado con los mensajes SMS del autor que selecciono 1.000.000 de frases de texto web con registro de mensajeria; segun la model card, las palabras de los mensajes del autor no forman parte del corpus, solo guiaron la seleccion. No se documenta el numero total de tokens de entrenamiento ni el uso de RLHF o DPO, algo esperable en un modelo de esta escala.

## Capacidades

- Prediccion de la siguiente palabra tras un espacio final en la entrada.
- Autocompletado de la palabra parcialmente escrita cuando no hay espacio final.
- Ranking de hasta k candidatos (por ejemplo, `k=6`) para la banda de sugerencias del teclado.
- Manejo de emoji y signos de puntuacion como parte del vocabulario de 16.384 tokens.
- Inferencia offline completa con solo NumPy, sin GPU ni frameworks de deep learning.
- Ejecucion en el propio dispositivo con pesos fijos; el aprendizaje personalizado de palabras se gestiona fuera del modelo, en la aplicacion.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, vision ni audio.
- No corrige ortografia ni genera texto libre conversacional.

## Casos de uso

- Teclados moviles con prediccion on-device: integracion directa en la banda de sugerencias de una app Android, ejecutando el fichero int8 de 2,2 MB en cada pulsacion sin conexion de red, como hace LocalType desde la version 0.5.58.
- Autocompletado de palabras en campos de texto cortos: dado un prefijo sin espacio final, el modelo devuelve las continuaciones mas probables, util en apps de mensajeria, formularios o buscadores embebidos.
- Prediccion de siguiente palabra en chats de mensajeria: el filtro de Chime 2 selecciona frases con registro de SMS, lo que mejora la adecuacion a conversaciones informales frente a la version 1.2 (de 24,85% a 26,01% de top-3 en texto telefonico no visto).
- Asistencia a la escritura en dispositivos con recursos muy limitados: con 2,2 MB en int8 y solo NumPy, cabe en telefonos de gama baja, relojes o dispositivos embebidos donde un transformer no es viable.
- Pruebas y demostraciones en navegador: la demo publica permite evaluar la calidad de las sugerencias sin instalacion, util para comparar recetas de entrenamiento o validar corpus.
- Investigacion sobre modelos de lenguaje ultracompactos: sirve como linea base reproducible para estudiar tecnicas de cuantizacion int8 (el export subio la perplejidad de 13,517 a 13,523, un +0,047%) y para experimentos de seleccion de datos por filtros de estilo.
- Filtrado o reranking de candidatos en pipelines de texto: al ser un modelo a nivel de palabra, puede puntuar secuencias cortas en tareas de normalizacion o desambiguacion lexica en ingles.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre texto no visto (Mobile Text Dataset, lineas telefonico de foros y blogs, 18.554 frases, 216.806 palabras puntuadas):

| Conjunto no visto | Frases | Palabras | Chime 1.2 | Chime 2 | Diferencia (IC 95%) |
|---|---:|---:|---:|---:|---:|
| Foros y blogs escritos en telefono | 18.554 | 216.806 | 24,85% | 26,01% | +1,16 (+1,04 a +1,28) |

La metrica es la precision top-3 de siguiente palabra sin aprendizaje personal. El ahorro potencial de pulsaciones subio 1,12 puntos (+1,07 a +1,17). Los intervalos provienen de un bootstrap emparejado por frases.

Mediciones de desarrollo (no son resultados held-out, ya que se usaron para elegir receta):

| Conjunto de desarrollo | Lineas | Chime 1.2 | Chime 2 | Diferencia (IC 95%) |
|---|---:|---:|---:|---:|
| Mensajes SMS propios del autor | 5.000 | 24,17% | 25,51% | +1,34 (+1,12 a +1,57) |
| Foros y blogs escritos en telefono | 5.000 | 25,35% | 26,38% | +1,03 (+0,79 a +1,26) |
| NUS SMS | 463 | 19,28% | 19,51% | +0,23 (−0,55 a +1,00) |
| Taskmaster-1 | 567 | 42,43% | 41,29% | −1,14 (−1,97 a −0,39) |

En Taskmaster-1 (peticiones escritas: pedir comida, reservar transporte, concertar citas) Chime 2 retrocede 1,14 puntos respecto a Chime 1.2, con un intervalo que excluye el cero.

## Requisitos de hardware

- VRAM estimada: no requiere GPU; el fichero int8 ocupa 2,2 MB y la inferencia corre en CPU con NumPy.
- GPU recomendadas: no aplica; cualquier CPU es suficiente.
- Cabe en cualquier GPU de consumo y en practicamente cualquier dispositivo movil o embebido, dado el tamano de 2,2 MB en int8.
- Opciones de despliegue: script `inference.py` incluido (clase `LocalTypeModel().predict(...)`), descarga via `huggingface_hub`, ejecucion offline con NumPy. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no se publican cifras concretas de latencia o throughput; la model card solo indica que el modelo se ejecuta en cada pulsacion en un telefono Android dentro de LocalType.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Chime 2 | 2.025.114 | 63 tokens | CIFG-LSTM a nivel de palabra | CC BY-SA 4.0 (pesos), Apache-2.0 (codigo) | Hugging Face, demo en navegador |
| Chime 1.2 | mismo tamano | 63 tokens | CIFG-LSTM a nivel de palabra | CC BY-SA 4.0 | Hugging Face, tag `v1.2` |
| Chime 1.1 | mismo tamano | 63 tokens | CIFG-LSTM a nivel de palabra | CC BY-SA 4.0 | lukeslp/chime-sms-2m |
| Modelo de Gboard (Hard et al., 2018) | no disponible | no disponible | LSTM de siguiente palabra | no disponible (publicacion) | no disponible como pesos |

No se dispone de datos publicados para comparar con modelos de teclado comerciales (Gboard, SwiftKey) mas alla de la referencia arquitectonica.

## Limitaciones y advertencias

- Solo ingles; no soporta otros idiomas.
- Contexto limitado a 63 tokens (la frase en curso); no mantiene estado entre frases.
- No es un modelo conversacional ni de generacion libre: usarlo como generador de texto produce resultados pobres.
- No corrige ortografia.
- El resultado principal (+1,16 puntos en top-3) proviene de un unico conjunto de evaluacion de prosa de foros y blogs escrita en telefono, no de mensajes de texto reales; la afirmacion de mejora en SMS se apoya en lineas de desarrollo que la propia model card califica de optimistas.
- Retroceso medido de 1,14 puntos en Taskmaster-1 (peticiones escritas), por el sesgo del corpus hacia registro casual.
- Las frases del Mobile Text Dataset no tienen licencia declarada; se usan solo para puntuar, no para entrenar.
- El ahorro potencial de pulsaciones es un techo teorico que asume que el usuario pulsa la palabra correcta en cuanto aparece; no se ha medido en escritura real.
- El filtro de seleccion de datos se construyo a partir de mensajes privados del autor; aunque la model card afirma que sus palabras no estan en el corpus, conviene tener en cuenta la procedencia del criterio de filtrado.
- Licencia CC BY-SA 4.0 en los pesos: impone compartir bajo la misma licencia las obras derivadas, lo que puede condicionar el uso comercial de adaptaciones de los pesos.
- Riesgo de alucinacion en el sentido de sugerencias plausibles pero incorrectas; al ser un clasificador de candidatos, el impacto se limita a la banda de sugerencias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lukeslp/chime
- Version 1.1: https://huggingface.co/lukeslp/chime-sms-2m
- Demo en navegador: https://dr.eamer.dev/chime/
- App LocalType: https://dr.eamer.dev/downloads/apps/localtype/
- Paper de referencia (Hard et al., 2018): https://arxiv.org/abs/1811.03604
- Paper citado en tags (arXiv:2302.03169): https://arxiv.org/abs/2302.03169
