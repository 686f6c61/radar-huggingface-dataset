# artush-habetyan/grich-s

## Resumen

Grich-S es un modelo de restauracion de puntuacion para armenio oriental (Eastern Armenian) desarrollado por Artush Habetyan. Su tarea es anadir signos de puntuacion y mayusculas iniciales a texto armenio escrito sin ellos, sin modificar ninguna letra del original. El modelo emplea un encoder de 47,8 millones de parametros que etiqueta cada hueco entre dos letras con una edicion exacta (mantener o insertar una cadena de signos), y un decodificador determinista convierte esas etiquetas en texto final.

El modelo esta disenado para ejecutarse en dispositivo (on-device), concretamente en teclados de Android: el archivo ONNX cuantizado a 8 bits ocupa 49,8 MB y funciona solo en CPU, con 23 ms para una frase de 30 palabras y 8 ms para una de 5 palabras en un Pixel 7. Es relevante porque cubre un nicho poco atendido (puntuacion armenia, incluidos signos que se colocan dentro de la palabra) con un rendimiento que supera al mejor modelo publico previo de puntuacion armenia en el test set HamaKet (F1 de 0,926 frente a 0,785).

La licencia CC BY-SA 4.0 permite uso comercial con atribucion y compartir adaptaciones bajo la misma licencia. El modelo se publica con codigo de inferencia, tokenizador y un benchmark humano (HamaKet) junto a un preprint.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder (token classification por huecos entre letras); detalles internos no disponibles |
| Parametros totales | 47,8 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | ONNX int8 (archivo de 49,8 MB); otras cuantizaciones no disponibles |
| Idiomas soportados | armenio oriental (hy), ortografia reformada, norma escolar |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | ONNX (`bundle/model/punct_int8.onnx`) |

## Arquitectura y entrenamiento

El modelo es un encoder de 47,8 millones de parametros que aborda la restauracion de puntuacion como una tarea de etiquetado de huecos: cada espacio entre dos letras recibe una etiqueta que indica si se mantiene o si se inserta una cadena concreta de signos de puntuacion. Un decodificador determinista transforma esas etiquetas en el texto final, anadiendo los signos armenios (`։ , ՝ ․ ՞ ՛ ՜ « »` y el guion) y capitalizando inicios de frase, sin alterar ninguna letra. El modelo se distribuye en un bundle con codigo de inferencia, tokenizador, inventario de clases y pesos ONNX int8.

El preprint asociado describe la receta de entrenamiento, ablaciones y analisis de errores. La ultima etapa de ajuste fino utilizo los treebanks de Universal Dependencies ArmTDP y BSUT, y el conjunto de test HamaKet. Parte del texto de entrenamiento fue puntuado por un LLM, y un revisor humano cuestiono parte de esa puntuacion. No se dispone del numero exacto de tokens de entrenamiento ni de la composicion completa del dataset.

## Capacidades

- Restauracion de puntuacion en armenio oriental: inserta signos armenios (`։ , ՝ ․ ՞ ՛ ՜ « »` y guion), incluidos los tres que se colocan dentro de la palabra.
- Capitalizacion de inicios de frase.
- No modifica letras ni corrige palabras: solo anade marcas.
- Ejecucion on-device en CPU con modelo ONNX int8 de 49,8 MB.
- Inferencia rapida: 23 ms para 30 palabras y 8 ms para 5 palabras en Pixel 7.
- Procesamiento linea a linea (el texto que abarca varias lineas se decodifica linea por linea).
- No dispone de tool calling, agentes, vision, audio ni modo de razonamiento.

## Casos de uso

- Teclados moviles en Android: el modelo se integra en el teclado para puntuar automaticamente el texto que el usuario escribe sin signos, con 49,8 MB y latencia de 8-23 ms en CPU, lo que permite ejecucion local sin conexion.
- Normalizacion de transcripciones: textos dictados o transcritos sin puntuacion pueden procesarse por lotes con `punctuate.py < input.txt > output.txt` para anadir signos y mayusculas antes de almacenarlos o publicarlos.
- Preprocesado para TTS o ASR: antes de sintetizar voz o de entrenar modelos de habla, la puntuacion restaurada aporta pausas y entonacion correctas al texto armenio.
- Limpieza de corpus para investigacion NLP: corpus armenios sin puntuar pueden normalizarse para tareas posteriores de etiquetado, traduccion o analisis sintactico.
- Edicion y publicacion de contenido: articulos, mensajes o notas escritos sin signos pueden pasar por el modelo para obtener texto con puntuacion conforme a la norma escolar armenia.
- Demostracion local: el repositorio incluye `app.py` con Gradio para probar el modelo en una pagina web local antes de integrarlo en un producto.
- Evaluacion comparativa de puntuacion: el test set HamaKet, su scorer y las salidas de los sistemas comparados permiten reproducir y contrastar resultados frente a LLMs y modelos publicos.

## Benchmarks y rendimiento

Datos del preprint sobre tres conjuntos de test: HamaKet (1.144 frases de treebank puntuadas por humanos, evaluadas donde tres fuentes coinciden), dialogos de libro (272 pasajes) y devtest armenio de FLORES-200 (1.011 frases). Los LLM se evaluaron con prompting zero-shot.

| Sistema | HamaKet F1 | Errores HamaKet | Frases exactas HamaKet | Books F1 | FLORES F1 |
|---|---|---|---|---|---|
| Grich-S | 0,926 | 315 | 83,0 % | 0,796 | 0,860 |
| Claude Opus 5.5 | 0,970 | 129 | 92,5 % | 0,837 | 0,881 |
| Claude Sonnet 5.5 | 0,919 | 345 | 80,6 % | 0,802 | 0,863 |
| Claude Haiku 5.5 | 0,868 | 543 | 71,6 % | 0,718 | 0,824 |
| Mejor modelo publico de puntuacion (AraG-punct) | 0,785 | 1.086 | 53,7 % | 0,510 | 0,781 |

En frases sin comillas, guion ni puntos suspensivos, Grich-S acierta el 88,2 % de las frases HamaKet de forma exacta y el 85,4 % de las revisadas por humanos. Sus signos mas debiles son `․`, `՛`, `՞` y `՝`. El modelo fue adaptado sobre otros documentos de los mismos treebanks, por lo que conoce la norma de sus editores en HamaKet; los otros dos conjuntos no otorgan esa ventaja.

## Requisitos de hardware

- VRAM estimada: no aplica en la configuracion publicada; el modelo ONNX int8 de 49,8 MB se ejecuta solo en CPU.
- GPU recomendadas: no requiere GPU; funciona en CPU.
- Cabe en cualquier dispositivo consumer: el caso objetivo es un telefono Android (medido en Pixel 7), y tambien cabe en cualquier portatil o servidor sin GPU.
- Opciones de despliegue: inferencia ONNX con el codigo del bundle (`punctuate.py`, `app.py` con Gradio); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 23 ms para una frase de 30 palabras y 8 ms para una de 5 palabras en un Pixel 7, dentro de un teclado Android. Throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | HamaKet F1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Grich-S | 47,8 M | no disponible | 0,926 | CC BY-SA 4.0 | Hugging Face (ONNX int8) |
| AraG-punct | no disponible | no disponible | 0,785 | no disponible | modelo publico de puntuacion armenia |
| Claude Opus 5.5 | no disponible | no disponible | 0,970 | propietaria | API |
| Claude Sonnet 5.5 | no disponible | no disponible | 0,919 | propietaria | API |
| Claude Haiku 5.5 | no disponible | no disponible | 0,868 | propietaria | API |

Grich-S supera a AraG-punct en F1 de HamaKet (0,926 frente a 0,785), en Books (0,796 frente a 0,510) y en FLORES (0,860 frente a 0,781), y queda por encima de Claude Sonnet 5.5 y Haiku 5.5 en HamaKet, aunque por debajo de Claude Opus 5.5. Frente a los LLM, su ventaja es el despliegue local en 50 MB y CPU, sin llamadas a API.

## Limitaciones y advertencias

- Cobertura limitada al armenio oriental en ortografia reformada y una sola norma (la escolar); no cubre armenio occidental ni ortografia clasica.
- Los dialogos son la parte mas dificil: el texto que abarca varias lineas se decodifica linea por linea.
- El modelo solo anade marcas; no corrige ortografia ni palabras.
- Parte del texto de entrenamiento fue puntuado por un LLM y un revisor humano cuestiono parte de esa puntuacion, lo que puede introducir ruido en la norma aprendida.
- En HamaKet el modelo se beneficia de haber sido adaptado sobre otros documentos de los mismos treebanks; los resultados en Books y FLORES son la referencia mas neutral.
- Signos mas debiles: `․`, `՛`, `՞` y `՝`.
- Licencia CC BY-SA 4.0: el uso comercial esta permitido con atribucion, pero las adaptaciones deben publicarse bajo la misma licencia.
- Riesgo de alucinacion no aplicable en el sentido generativo (no produce texto libre), pero puede insertar puntuacion incorrecta en casos ambiguos.
- No se documentan sesgos especificos ni longitud maxima de contexto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/artush-habetyan/grich-s
- Dataset HamaKet (test set, scorer y salidas de sistemas): https://huggingface.co/datasets/artush-habetyan/hamaket
- Preprint (PDF): https://habetyan.github.io/CV/papers/grich-s-armenian-punctuation-preprint.pdf
- Coleccion de proyectos NLP y LLM del autor: https://huggingface.co/collections/artush-habetyan/artush-habetyan-nlp-and-llm-projects-6b0eac3ea65e709fb648d010
- CV del autor: https://habetyan.github.io/CV/
