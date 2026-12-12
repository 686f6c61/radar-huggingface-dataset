# cfahlgren1/tinynext

## Resumen

tinynext es un modelo de autocompletado de texto disenado para ejecutarse integramente en el navegador, desarrollado por cfahlgren1 (Caleb Fahlgren) y publicado bajo licencia MIT. Su proposito no es la generacion de texto generalista, sino predecir los siguientes caracteres o palabras mientras el usuario escribe, ofreciendo sugerencias en gris que se aceptan con la tecla Tab. Es el motor que impulsa la aplicacion offlinepage.app, una pagina de escritura que funciona sin conexion y sin enviar datos a ningun servidor.

La version actual (v2) emplea una arquitectura hibrida que combina capas GRU con componentes transformer y se distribuye en formato ONNX cuantizado a 8 bits, con un peso total de aproximadamente 13,3 MB y 12,5 millones de parametros. El modelo se ejecuta dentro de un Web Worker mediante ONNX Runtime Web, con una latencia de unos 5 ms por sugerencia en hardware de escritorio moderno.

Su relevancia reside en la demostracion de que un modelo util de asistencia a la escritura puede caber en una descarga de 13 MB y operar localmente en el navegador, sin GPU ni backend. Los datos de entrenamiento incluyen correos de Enron, texto educativo de FineWeb-Edu y conversaciones de SmolTalk, con un enfoque especifico en la tarea de fill-in-the-middle.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida GRU + transformer |
| Parametros totales | 12,5 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits (una escala por cada 64 valores), expandido a float32 en tiempo de inferencia |
| Idiomas soportados | ingles |
| Licencia | MIT |
| Formato de pesos | ONNX (safetensors tambien presente en el repo) |

## Arquitectura y entrenamiento

tinynext v2 combina capas GRU con bloques de tipo transformer, una eleccion que prioriza la eficiencia computacional en el navegador frente a la escalabilidad de un transformer puro. El modelo predice el siguiente fragmento de palabra (word piece) y esta entrenado especificamente para la tarea de autocompletado. La mitad de los ejemplos de entrenamiento son de tipo fill-in-the-middle: el modelo ve el texto posterior a un hueco, lo que le permite sugerir en mitad de un parrafo y no solo al final.

Los datos de entrenamiento provienen de tres fuentes declaradas: correos electronicos de Enron (corbt/enron-emails), texto educativo filtrado de FineWeb-Edu y conversaciones de SmolTalk. No se especifica el numero total de tokens ni si hubo fases de RLHF o DPO. El proceso de evaluacion asociado (v2/eval.py) simula la escritura caracter a caracter con pausas cada 12 caracteres, lo que constituye una metodologia de evaluacion propia orientada a la tarea real de autocompletado.

Una decision tecnica destacable es que, aunque los pesos se descargan comprimidos a 8 bits, la inferencia se realiza en float32. Segun la model card, los kernels de 8 bits de ONNX Runtime Web resultaron entre 8 y 11 veces mas lentos que los de float para este modelo, y las activaciones de 8 bits alteraban con demasiada frecuencia la palabra mas probable. Solo la descarga esta comprimida.

## Capacidades

- Autocompletado de texto en tiempo real: predice los siguientes caracteres o palabras a partir del contexto anterior al cursor.
- Fill-in-the-middle: puede sugerir texto en mitad de un parrafo cuando dispone del texto posterior al hueco.
- Umbral de confianza configurable: solo emite sugerencias cuando la probabilidad del fragmento completo supera un umbral (40 % en la aplicacion, 50 % en la evaluacion) y la sugerencia tiene al menos cuatro caracteres.
- Ejecucion local en el navegador: funciona dentro de un Web Worker con ONNX Runtime Web, sin enviar datos a ningun servidor.
- Funcionamiento sin conexion: al ejecutarse en el cliente, opera una vez descargado el modelo.
- No dispone de tool calling, function calling, razonamiento multi-paso, vision, audio ni modo de pensamiento. No es un modelo conversacional ni de instrucciones.

## Casos de uso

- Edicion de texto en el navegador: integrado en un editor web, el modelo ofrece continuaciones en gris que el usuario acepta con Tab, reduciendo el esfuerzo de tecleo en redaccion de articulos, correos y mensajes. Su tamano de 13 MB permite cargarlo como un recurso mas de la pagina.
- Aplicaciones de escritura offline: herramientas de notas o procesadores de texto que deben funcionar sin conexion pueden incorporar el modelo como dependencia local, garantizando que el contenido del usuario nunca abandona el dispositivo.
- Redaccion de correo electronico: el modelo esta entrenado con el corpus de Enron y muestra mejor rendimiento relativo en ese dominio, por lo que encaja en clientes de correo que ofrezcan sugerencias de frases completas.
- Asistencia a la escritura en entornos con requisitos de privacidad: al no enviar datos a ningun servidor, es adecuado para aplicaciones donde el texto del usuario es sensible (documentacion interna, comunicaciones profesionales).
- Prototipado de interfaces de autocompletado: desarrolladores que quieran experimentar con sugerencias inline pueden usar el modelo y el script de evaluacion (v2/eval.py) como referencia para medir ahorro de tecleo y precision de sugerencias.
- Educacion y demostraciones de IA en el navegador: sirve como ejemplo didactico de despliegue de un modelo ONNX con ONNX Runtime Web en un Web Worker, con cuantizacion de descarga y computo en float32.
- Extensiones de navegador ligeras: cualquier extension que necesite prediccion de texto sin backend puede empaquetar el modelo de 13 MB y ejecutarlo localmente.

## Benchmarks y rendimiento

Los resultados declarados por el autor miden el ahorro de tecleo con un corte del 50 % y la precision de las sugerencias. La evaluacion simula escritura caracter a caracter con pausas cada 12 caracteres.

| Corpus | Metrica | tinynext v2 | SmolLM2-135M (referencia del autor) |
|---|---|---|---|
| Wikipedia (articulos, held out) | Tecleo ahorrado (%) | 3,9 | 8,1 |
| Wikipedia (articulos, held out) | Sugerencias correctas (%) | 78 | no disponible |
| OpenAssistant (validacion) | Tecleo ahorrado (%) | 8,8 | 16,8 |
| OpenAssistant (validacion) | Sugerencias correctas (%) | 75 | no disponible |
| Enron (remitentes no vistos) | Tecleo ahorrado (%) | 4,0 | 5,7 |
| Enron (remitentes no vistos) | Sugerencias correctas (%) | 78 | no disponible |

Desglose de frecuencia y acierto de v2:

| Corpus | Ofrece sugerencia (%) | Acierto (%) | Sugiere 2+ palabras (%) | Acierto con 2+ palabras (%) |
|---|---|---|---|---|
| Wikipedia | 10 | 78 | 4 | 71 |
| OpenAssistant | 19 | 75 | 9 | 70 |
| Enron | 11 | 78 | 4 | 51 |

Comparativa con la version anterior (v1, modelo de caracteres):

| Corpus | v1 (tecleo ahorrado) | v2 (tecleo ahorrado) |
|---|---|---|
| Wikipedia | 1,5 % | 3,9 % |
| OpenAssistant | 2,0 % | 8,8 % |
| Enron | 3,0 % | 4,0 % |

## Requisitos de hardware

- VRAM: no aplica; el modelo se ejecuta en CPU dentro del navegador. El peso descargado es de 13,3 MB y se expande a float32 en memoria al cargar la pagina.
- GPU: no requiere GPU. La model card reporta unos 5 ms por sugerencia (13 ms en el extremo lento) en Chrome sobre un Apple M3 Max.
- GPU de consumo: irrelevante para el despliegue previsto; cualquier equipo capaz de ejecutar un navegador moderno puede correrlo.
- Opciones de despliegue: ONNX Runtime Web dentro de un Web Worker (escenario principal). El formato ONNX tambien permite su uso con otros runtimes compatibles, aunque la model card no documenta otros entornos.
- Latencia y throughput: aproximadamente 5 ms por sugerencia en el hardware de referencia; no se publican cifras de throughput ni de latencia en otros equipos.

## Comparativa con modelos similares

| Modelo | Parametros | Tamano de descarga | Contexto | Enfoque | Licencia | Ejecucion en navegador |
|---|---|---|---|---|---|---|
| tinynext v2 | 12,5 M | 13,3 MB | no disponible | Autocompletado fill-in-the-middle | MIT | Si, con ONNX Runtime Web |
| SmolLM2-135M | 135 M | ~100 MB | no disponible en la informacion | Modelo de lenguaje generalista | no disponible en la informacion | Posible con runtimes web, no documentado aqui |
| tinynext v1 | no disponible (modelo de caracteres, "mucho mas pequeno") | no disponible | no disponible | Autocompletado a nivel de caracter | MIT | Si |

La comparacion con SmolLM2-135M procede de la propia model card del autor: SmolLM2 ahorra mas tecleo (8,1 % frente a 3,9 % en Wikipedia; 16,8 % frente a 8,8 % en OpenAssistant; 5,7 % frente a 4,0 % en Enron) a costa de un tamano de descarga unas ocho veces mayor. No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Solo ingles: el modelo no soporta otros idiomas.
- Sesgo de dominio: segun el autor, el modelo "sigue inclinandose hacia el correo de oficina" por el peso del corpus de Enron en el entrenamiento.
- Solo caracteres de teclado: no procesa otros tipos de entrada.
- Sugerencias limitadas al final de parrafo en la aplicacion: offlinepage.app solo sugiere al final de un parrafo; las sugerencias a mitad de linea, donde el contexto posterior al cursor aportaria mas, aun no estan implementadas.
- Riesgo de sugerencias incorrectas: con el umbral del 40 % usado en la aplicacion, sugiere con mas frecuencia y con menor precision que las cifras de la tabla (medidas al 50 %). El acierto con sugerencias de dos o mas palabras en Enron cae al 51 %.
- No es un modelo de instrucciones: no soporta tool calling, agentes, razonamiento multi-paso ni generacion conversacional; usarlo fuera de la tarea de autocompletado no es adecuado.
- Licencia MIT: permite uso comercial y modificacion, pero conviene verificar las condiciones de los datasets de entrenamiento (Enron, FineWeb-Edu, SmolTalk) si se redistribuye el modelo.
- Sin datos de contexto: la longitud de contexto no esta documentada, lo que limita la planificacion de integraciones que dependan de ventanas largas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cfahlgren1/tinynext
- Version v2 del modelo (carpeta): https://huggingface.co/paperweight/tinynext/tree/main/v2
- Aplicacion offlinepage.app: https://offlinepage.app
- Documentacion de ONNX Runtime Web: https://onnxruntime.ai/docs/tutorials/web/
- Dataset Enron emails: https://huggingface.co/datasets/corbt/enron-emails
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset SmolTalk: https://huggingface.co/datasets/HuggingFaceTB/smoltalk
