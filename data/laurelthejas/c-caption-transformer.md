# laurelthejas/c-caption-transformer

## Resumen

C-Caption Transformer es un modelo de lenguaje de tipo decoder-only, entrenado desde cero a nivel de caracteres, desarrollado por el usuario laurelthejas. Su proposito no es competir con asistentes de codigo de proposito general, sino demostrar de forma reproducible como un transformer aprende a planificar, escribir y explicar programas cortos en C a partir de descripciones en ingles. El repositorio incluye dos versiones: una v1 de 11,1 millones de parametros (6 capas, 6 cabezas, 384 canales, contexto de 1024 caracteres) y una v2 de 20,3 millones de parametros (8 capas, 7 cabezas, 448 canales, contexto de 2048 caracteres).

El modelo trabaja con un vocabulario de 92 caracteres y un unico formato de continuacion de texto que termina en el marcador `// END`. A partir de una caption genera un plan, el codigo C y una explicacion; a partir de una pregunta sobre C devuelve una respuesta. La v2 amplia el corpus con 131.274 programas adicionales de 26 nuevas familias de tareas y 4.500 respuestas del tipo "no entrenado en este tema", e incorpora puntuaciones de familiaridad para detectar peticiones fuera de distribucion.

Es relevante como caso de estudio educativo: muestra el ciclo completo (generacion de dataset, entrenamiento en una GPU Colab T4, evaluacion compilando y ejecutando los programas) con licencia MIT y pesos en safetensors. No esta pensado como asistente de codigo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only, a nivel de caracteres, entrenado desde cero |
| Parametros totales | v1: 11,1 M; v2: 20,3 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | v1: 1024 caracteres; v2: 2048 caracteres |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (con config.json y SHA256SUMS.txt) |

Detalles adicionales de arquitectura: v1 con 6 capas, 6 cabezas de atencion y 384 canales; v2 con 8 capas, 7 cabezas y 448 canales. Vocabulario de 92 caracteres en ambas versiones. Tamano del repositorio: 0,1 GB.

## Arquitectura y entrenamiento

Ambas versiones son transformers decoder-only implementados y entrenados desde cero, sin partir de un modelo preentrenado. El modelo opera a nivel de caracteres (vocabulario de 92 simbolos), lo que elimina la necesidad de un tokenizador BPE y permite generar directamente texto C. La v1 se entreno durante 8.000 pasos en una GPU Colab T4, alcanzando una perdida de validacion de 0,054. La v2 se entreno en dos etapas durante 24.000 pasos en la misma GPU, con una perdida de validacion de 0,042.

Los datos de entrenamiento son completamente sinteticos y se generan con los scripts `make_c_dataset.py` (v1) y `v2/make_c_dataset.py` (v2) del repositorio de GitHub. La v1 usa 10.000 programas C generados a partir de 36 familias de tareas, cada uno con su plan y explicacion, mas 876 documentos de preguntas y respuestas sobre 73 temas de C. La v2 anade 131.274 programas de 26 nuevas familias (62 en total) y 4.500 respuestas de "no entrenado en este tema". No se menciona uso de RLHF ni DPO; el entrenamiento es de modelado de lenguaje autorregresivo sobre el formato caption -> plan + codigo + explicacion y question -> respuesta, terminando siempre en `// END`. La v2 incorpora en `config.json` puntuaciones de familiaridad que permiten marcar peticiones, preguntas y codigo que se alejan de los datos de entrenamiento.

## Capacidades

- Generacion de programas cortos en C a partir de una caption en ingles, con plan previo, codigo y explicacion.
- Respuesta a preguntas sobre conceptos de C (73 temas cubiertos en v1; la v2 responde correctamente 30 de 30 preguntas conocidas en su test).
- Planificacion explicita: el modelo produce primero un plan y luego el codigo, en el mismo formato de continuacion.
- Explicacion de codigo: describe el patron que reconoce en el programa generado.
- Deteccion de peticiones fuera de distribucion mediante puntuaciones de familiaridad en la v2 (marco las 12 tareas de programa y las 23 preguntas desconocidas del test).
- Rechazo parcial de temas no vistos: la v2 declina por si misma algunas peticiones fuera de su datos.
- Generacion a nivel de caracteres, sin tokenizador externo.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso mas alla del plan lineal.
- No tiene capacidades multimodales (vision, audio) ni modo thinking.
- Multilingue: solo ingles.

## Casos de uso

- Material didactico sobre transformers: el modelo y su codigo permiten estudiar de principio a fin como se construye, entrena y evalua un decoder-only a nivel de caracteres en una sola GPU gratuita, con pesos y dataset reproducibles.
- Generacion de ejercicios de C para docencia: dada una caption como "Write a program to add 2 numbers", produce plan, codigo y explicacion que un profesor puede revisar y adaptar como enunciado o solucion.
- Banco de pruebas de evaluacion de codigo: el pipeline del repositorio compila y ejecuta los programas con gcc, lo que sirve para montar un arnes de evaluacion ejecutable (no solo por coincidencia de texto) sobre modelos pequenos.
- Demostracion de deteccion de out-of-distribution: las puntuaciones de familiaridad de la v2 se pueden usar como ejemplo practico de como marcar peticiones desconocidas antes de responder.
- Prototipado de asistentes acotados a un dominio: para un conjunto cerrado de tareas C, el modelo puede integrarse en una Streamlit app (incluida en el repositorio) que valida el codigo con gcc antes de mostrarlo.
- Estudio de formatos de continuacion y control de salida: el marcador `// END` y el esquema caption/pregunta son un caso concreto para investigar como un modelo pequeno aprende a estructurar respuestas.
- Generacion de preguntas y respuestas sobre C: la v2 puede responder consultas dentro de sus 73 temas y declinar las que quedan fuera, util como base para un FAQ de dominio limitado con aviso de incertidumbre.

## Benchmarks y rendimiento

Los unicos datos publicados son las pruebas del autor, en su mayoria sobre la v2 y verificadas compilando y ejecutando los programas:

| Prueba (version 2) | Resultado |
|---|---|
| Peticiones nunca vistas (52) | 90% (47 de 52) con salida exacta correcta |
| Peticiones con palabras no vistas en entrenamiento (26) | 81% (21 de 26) correctas |
| Preguntas conocidas sobre C (30) | 30 de 30 respondidas |
| Temas fuera de sus datos (12 tareas de programa, 23 preguntas) | Todas marcadas por las puntuaciones de familiaridad; algunas declinadas por el propio modelo |
| Nueva clase de tarea ("Find the second largest number") | Falla: escribe el programa familiar mas cercano |

| Prueba (version 1) | Resultado |
|---|---|
| Tarea familiar ("Write a program to add 2 numbers.") | Plan, codigo y explicacion correctos |
| Nueva redaccion de tarea familiar ("...uppercase a string") | Correcto |
| Tarea familiar con variante ("Reverse the digits ... and check whether it is the same number.") | Solo resuelve la mitad familiar |
| Tarea nueva ("Armstrong number", "ASCII value of a") | Falla: escribe el programa familiar mas cercano |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La perdida de validacion es 0,054 en v1 y 0,042 en v2.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en ambos casos (11,1 M y 20,3 M de parametros en safetensors; el repositorio completo ocupa 0,1 GB).
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el entrenamiento se realizo en una Colab T4. Tambien funciona en CPU segun el ejemplo de la model card (`"cpu"` o `"cuda"`).
- Cabe en cualquier GPU consumer (GTX 1060, RTX 3060, RTX 4090, etc.) y en CPU.
- Opciones de despliegue: el modelo requiere `c_caption_model.py` del repositorio de GitHub, ademas de `torch` y `safetensors`; no se menciona soporte para vLLM, llama.cpp, Ollama ni TGI. La app Streamlit del repositorio anade la validacion con gcc.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la informacion proporcionada. A modo de contexto estructural, se puede contrastar con otras aproximaciones de la misma categoria (modelos pequenos entrenados desde cero para generacion de codigo):

| Modelo | Parametros | Contexto | Enfoque | Licencia |
|---|---|---|---|---|
| C-Caption Transformer v1 | 11,1 M | 1024 caracteres | Decoder-only a nivel de caracteres, C sintetico | MIT |
| C-Caption Transformer v2 | 20,3 M | 2048 caracteres | Igual, con mas datos y familiaridad | MIT |
| Asistentes de codigo preentrenados de escala pequena | no disponible | no disponible | Preentrenamiento masivo + ajuste | variable |

La comparacion con asistentes de codigo de proposito general no es directa: el autor indica explicitamente que este modelo muestra el aprendizaje desde cero y no sustituye a un asistente basado en un modelo preentrenado grande. Cualquier comparacion de rendimiento con alternativas concretas queda como "no disponible".

## Limitaciones y advertencias

- Ambos modelos aprenden de programas generados a partir de plantillas de tareas (36 familias en v1, 62 en v2); ante una peticion fuera de esos patrones escriben el programa familiar mas cercano, por lo que hay que revisar la salida.
- Que el codigo compile no implica que sea correcto: los numeros pueden no coincidir entre el plan, el codigo y la explicacion.
- Las respuestas fuera de los 73 temas de preguntas y respuestas pueden ser erroneas con seguridad; la v2 a veces avisa de que no fue entrenada en el tema.
- Las explicaciones describen el patron reconocido: si se cambia la logica dentro de un programa familiar, la explicacion puede seguir siendo la misma.
- Solo ingles; no hay soporte multilingue.
- Contexto muy limitado en caracteres (1024 y 2048), insuficiente para programas o conversaciones largas.
- No soporta tool calling, agentes ni razonamiento multi-paso.
- No es un asistente de codigo de proposito general ni apto para produccion sin revision humana.
- Licencia MIT, que permite uso comercial y modificacion; el dataset es generado por los scripts del propio autor y no contiene archivos de terceros.
- Riesgo de sesgo: al entrenarse solo con datos sinteticos de plantillas, reproduce los patrones y estilo de esas plantillas y no ha sido evaluado para sesgos sociales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/laurelthejas/c-caption-transformer
- Repositorio de GitHub (codigo, notebooks, generadores de dataset y app Streamlit): https://github.com/laurelthejas/c-caption-transformer
- Dataset en Hugging Face: https://huggingface.co/datasets/laurelthejas/c-caption-dataset
