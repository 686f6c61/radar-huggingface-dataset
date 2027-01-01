# acidoom/Inkling2_Loop_Challange

## Resumen

Inkling2_Loop_Challange es un conjunto de pesos publicado por el usuario acidoom en Hugging Face, etiquetado como «Inkling2_Loop_Challange», de 5,1 GB de tamano y distribuido bajo licencia MIT. No es un modelo entrenado desde cero: segun la model card, los pesos de las carpetas `p2v34/` a `p2v47/` se entrenaron sobre activaciones de un modelo denominado «Inkling 2 Mini», lo que lo convierte en una coleccion de componentes derivados (lectores y generadores de lineas descriptivas) pensada para resolver las tareas de un desafio interno con preguntas de dos pasos sobre texto e imagenes.

El repositorio contiene unicamente pesos, no datos de entrenamiento. Las versiones mas recientes, `p2v46/` y `p2v47/`, anaden mejoras incrementales: `p2v47/` reutiliza bit a bit todos los pesos de `p2v46/` y solo modifica el mecanismo de generacion de la linea descriptiva de una imagen, incorporando el estado de ejecucion en el parche para que la linea dependa tambien del texto que precede a la imagen.

Su relevancia practica es limitada fuera del desafio para el que se publico: no se declara pipeline, no se indican idiomas soportados y no constan benchmarks publicos. Aun asi, la documentacion detalla de forma inusualmente exhaustiva las fuentes de datos (TwoHopFact, Relations, GSM8K, NQ-open, TriviaQA, Wikipedia, WordNet, Visual Genome, Open Images, TextOCR y otros) y el regimen de licencias de cada una, lo que resulta util para auditar el origen de los pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (la model card no describe la arquitectura del modelo base; se mencionan lectores y generadores sobre activaciones de Inkling 2 Mini) |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no se indica que sea un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (la model card solo menciona datos en ingles) |
| Licencia | MIT |
| Formato de pesos | No disponible (el repositorio ocupa 5,1 GB y contiene carpetas `p2v34/` a `p2v47/`) |

## Arquitectura y entrenamiento

La model card no especifica la arquitectura del modelo subyacente ni el numero de parametros. Lo que si describe es que los pesos de `p2v34/` a `p2v47/` fueron entrenados sobre activaciones de «Inkling 2 Mini» usando preguntas, textos y fotografias procedentes de un conjunto heterogeneo de fuentes. Destacan TwoHopFact (hechos de dos pasos), Relations/LRE (hechos y relaciones entre palabras), GSM8K (problemas verbales), NQ-open y TriviaQA (preguntas generales), Wikipedia en ingles (edicion del 1 de noviembre de 2023), WordNet 3.0, SCOWL, Visual Genome 1.4, Open Images V7 y TextOCR 0.1, ademas de un dataset de «puentes publicos» para Inkling 2 Mini (bravo) con ejemplos de CounterFact, Relations y MQuAKE-Remastered.

En `p2v47/` el cambio respecto a `p2v46/` es puramente mecanico, sin entrenamiento ni ajuste adicional: la linea descriptiva de cada parche de una imagen se cierra con las tres mejores palabras que produce el lector general en la misma visita, leyendo el estado de ejecucion del parche, que conoce el texto previo a la imagen. Se eliminan de la linea la luminosidad y las dos palabras mas bajas que no nombran colores, y solo se aceptan palabras completas de al menos tres letras presentes en la lista SCOWL de ingles. El autor reporta que, sobre 480 pares propios de doce tipos, `p2v46/` no acierta ambos terminos en ninguna de las 2.880 lecturas, mientras que `p2v47/` lo consigue en 60 lecturas, correspondientes a 53 de los 480 pares. En 496 pares de nueve tipos mas antiguos (1.392 lecturas), `p2v46/` acierta ambos terminos 48 veces y `p2v47/` 99 veces. Sobre las diez preguntas de practica del desafio, `p2v47/` acierta 7, igual que `p2v46/`.

## Capacidades

- Generacion de lineas descriptivas de imagenes: produce, parche a parche, una linea de palabras que describe el contenido visual.
- Respuesta a preguntas de dos pasos: el entrenamiento con TwoHopFact y el dataset de puentes sugiere soporte para hechos que requieren dos saltos de recuperacion.
- Preguntas generales y de conocimiento: se ha entrenado con NQ-open, TriviaQA y pasajes de Wikipedia en ingles.
- Problemas verbales de aritmetica: incluye datos de GSM8K y ejemplos de aritmetica generados para el proyecto.
- Relaciones y definiciones de palabras: WordNet y Relations cubren definiciones, opuestos y relaciones entre terminos.
- Reconocimiento de texto en imagenes: datos de TextOCR 0.1 (fotografias con escritura procedentes de Open Images).
- Condicionamiento sobre texto previo a la imagen: a partir de `p2v47/`, la linea descriptiva de un parche puede depender del texto que precede a la imagen.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multicadena ni modo de pensamiento.

## Casos de uso

- Respuesta a preguntas de dos pasos sobre conocimiento factual: el entrenamiento con TwoHopFact, Relations y el dataset de puentes esta orientado a resolver preguntas del tipo «quien hizo X y donde nacio», encadenando dos hechos. Es adecuado porque el modelo se ha entrenado especificamente sobre activaciones de ese tipo de consulta.
- Auditoria de la procedencia de datos: la model card enumera fuente por fuente la licencia de cada conjunto (CC BY 4.0, CC BY-SA 3.0, MIT, ODbL 1.0, WordNet, SCOWL, SIL OFL 1.1, AGPL 3 con excepcion de fuentes, entre otras), lo que permite revisar el origen de los pesos en un contexto de cumplimiento.
- Evaluacion de mecanismos de descripcion visual condicionada por texto: `p2v47/` permite comparar, frente a `p2v46/`, si incorporar el estado de ejecucion del parche mejora la descripcion de imagenes en escenarios donde el texto previo aporta contexto (por ejemplo, una palabra que hay que recordar). El autor aporta metricas concretas: 0 lecturas acertadas en `p2v46/` frente a 60 en `p2v47/` sobre 2.880 lecturas.
- Prototipado de lectores sobre activaciones: los pesos se entrenaron sobre activaciones de Inkling 2 Mini, por lo que sirven como base para experimentos que sustituyan o amplien cabezales de lectura sobre un modelo congelado, sin reentrenar el modelo completo.
- Deteccion y lectura de texto en imagenes: los datos de TextOCR y Open Images V7 permiten experimentar con extraccion de texto en fotografias dentro del marco del desafio.
- Investigacion sobre conjuntos de versiones incrementales: la serie `p2v34/`–`p2v47/` ofrece una traza de cambios reproducible (por ejemplo, `p2v47/` contiene bit a bit todos los pesos de `p2v46/`), util para estudiar el efecto de modificaciones puntuales en sistemas de lectura.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Los unicos datos de evaluacion recogidos en la model card son internos del desafio y de pares construidos por el autor:

| Evaluacion | `p2v46/` | `p2v47/` |
|---|---|---|
| Preguntas de practica del desafio (10) | 7 correctas | 7 correctas |
| 480 pares propios de 12 tipos, 2.880 lecturas | 0 lecturas con ambos terminos | 60 lecturas con ambos terminos (53 pares) |
| 496 pares de 9 tipos anteriores, 1.392 lecturas | 48 lecturas con ambos terminos | 99 lecturas con ambos terminos |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 5,1 GB, cifra que corresponde al conjunto agregado de pesos de todas las versiones y no a la huella de una sola de ellas.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue (vLLM, llama.cpp, Ollama, TGI): no disponibles. La model card no indica formato de pesos ni un pipeline de Hugging Face asociado.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La model card no identifica modelos comparables ni proporciona resultados frente a otras alternativas; el unico punto de referencia interno es el propio «Inkling 2 Mini», del que se extrajeron las activaciones, y las versiones previas de la misma serie (`p2v34/` a `p2v46/`).

## Limitaciones y advertencias

- No se declara el pipeline en Hugging Face ni la arquitectura, por lo que cargar y ejecutar los pesos no es directo a partir de la documentacion disponible.
- El repositorio contiene solo pesos: no incluye los datos de entrenamiento y la model card advierte explicitamente de que no se pasan los ficheros de fuentes empleados en algunos experimentos.
- Sobre algunas fuentes no se conoce una licencia clara: TriviaQA figura como «unknown» en su pagina de dataset, Ubuntu Sans y Ubuntu Mono no llevan licencia nombrada en la lista de paquetes instalados y Open Images no garantiza la licencia de una fotografia individual.
- El autor conserva la lista de cada fotografia con su autor, licencia y origen, lo que traslada al usuario la carga de verificar la procedencia si reutiliza esos datos.
- El rendimiento solo esta documentado en las tareas del desafio y en conjuntos propios del autor, no en benchmarks publicos; cualquier extrapolacion a usos generales carece de respaldo.
- Los datos textuales de los que proceden las activaciones son mayoritariamente en ingles (NQ-open, Wikipedia en ingles, SCOWL con `p2v47/` usando tambien `wbritish`), por lo que no hay evidencia de capacidades multilingues.
- La model card descarta explicitamente la existencia de datos de TriviaQA en lo que se aprendio de nuevo para `p2v46/`: los 899 ejemplos solo estan en pesos heredados de `p2v34/`.
- Riesgo de alucinacion y sesgos conocidos: no documentados en la informacion disponible.
- La licencia del repositorio es MIT, pero las licencias de los datos de origen (CC BY-SA, CC BY, ODbL, AGPL con excepcion de fuentes, WordNet, SCOWL) pueden introducir obligaciones o restricciones adicionales en funcion del uso previsto, lo que debe revisarse antes de un despliegue comercial.
- Al estar orientado a un desafio concreto, no hay informacion sobre robustez en produccion, estabilidad de versiones ni soporte del autor.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/acidoom/Inkling2_Loop_Challange
- TwoHopFact: https://huggingface.co/datasets/soheeyang/TwoHopFact
- Relations (LRE): https://github.com/evandez/relations
- GSM8K: https://huggingface.co/datasets/openai/gsm8k
- NQ-open: https://huggingface.co/datasets/google-research-datasets/nq_open
- TriviaQA: https://huggingface.co/datasets/mandarjoshi/trivia_qa
- Wikipedia (1 de noviembre de 2023): https://huggingface.co/datasets/wikimedia/wikipedia
- WordNet 3.0: https://wordnet.princeton.edu/license-and-commercial-use
- SCOWL: http://wordlist.sourceforge.net/
- Visual Genome 1.4: https://homes.cs.washington.edu/~ranjay/visualgenome/index.html
- Open Images V7: https://storage.googleapis.com/openimages/web/index.html
- TextOCR 0.1: https://textvqa.org/textocr/
- Public bridges for Inkling 2 Mini, "bravo": https://huggingface.co/datasets/garipovroma/inkling2-mini-public-bridges-bravo
- Noto Color Emoji: https://github.com/googlefonts/noto-emoji
