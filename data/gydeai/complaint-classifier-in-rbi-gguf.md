# Gydeai/complaint-classifier-in-rbi-GGUF

## Resumen

Gyde Complaint Classifier `in-rbi` es un ajuste fino de Qwen3-8B especializado en clasificar reclamaciones de clientes de bancos y entidades financieras no bancarias (NBFC) de la India segun las categorias del RBI Integrated Ombudsman Scheme. El modelo recibe el texto libre de una reclamacion y devuelve un objeto JSON con tres campos: la categoria regulatoria, el tipo de entidad y una lista de etiquetas. Lo desarrolla Gyde (gyde.ai) y se distribuye en formato GGUF para su uso directo con llama.cpp.

El modelo parte de la arquitectura transformer densa de Qwen3-8B, con 8.190.735.360 parametros, y aplica un adaptador LoRA que queda fusionado en los pesos base, de modo que los ficheros GGUF son autocontenidos. La licencia es Apache-2.0, heredada de Qwen3-8B. El unico idioma declarado es el ingles.

Su relevancia practica esta en el nicho: es un clasificador de texto de dominio muy concreto (cumplimiento normativo bancario indio) empaquetado como modelo generativo con salida JSON estricta, lo que permite integrarlo en pipelines de triaje de reclamaciones sin infraestructura de inferencia especializada. El autor reporta un 96,3 % de precision de categoria sobre 463 reclamaciones sinteticas reservadas, aunque advierte que no se ha evaluado con reclamaciones reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3-8B) con adaptador LoRA fusionado |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Idiomas soportados | en (ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es Qwen3-8B, un transformer denso de la familia Qwen3. Sobre el se entrena un adaptador LoRA para una tarea de clasificacion con salida estructurada, y el adaptador se fusiona posteriormente en los pesos del modelo base para producir un unico conjunto de pesos. El resultado se convierte a GGUF en cuatro niveles de cuantizacion. La plantilla de chat de los ficheros GGUF tiene el modo de razonamiento (thinking) siempre desactivado, igual que durante el entrenamiento; el autor indica que con thinking activado el modelo a veces repetia su respuesta en lugar de detenerse.

El entrenamiento se realizo con un prompt fijo: un mensaje de sistema que define el rol de clasificador del RBI Integrated Ombudsman Scheme y exige respuesta en JSON con los campos `category`, `entity_type` y `tags`, y un mensaje de usuario con el formato `Complaint: {text}\nAnswer:`. El autor no detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO; la evaluacion reportada se hizo sobre 463 reclamaciones sinteticas reservadas.

## Capacidades

- Clasificacion de reclamaciones bancarias y de NBFC indias en categorias del RBI Integrated Ombudsman Scheme.
- Salida estructurada en JSON con tres campos: categoria, tipo de entidad y etiquetas.
- Generacion de texto condicionada por un prompt de sistema estricto (rol y formato fijados en entrenamiento).
- Clasificacion en un solo paso, sin razonamiento intermedio (thinking desactivado en la plantilla de chat).
- Capacidad multilingue limitada: solo se declara ingles.
- No se documentan en la informacion disponible capacidades de tool calling, uso como agente, vision ni audio.

## Casos de uso

- Triaje automatizado de reclamaciones en un banco o NBFC indio: el modelo recibe el texto de la reclamacion y devuelve la categoria regulatoria y el tipo de entidad, lo que permite enrutar el caso al equipo o al proceso interno correspondiente sin revision manual inicial.
- Cumplimiento normativo y reporting al RBI: la categoria y las etiquetas generadas pueden alimentar el registro de reclamaciones que la entidad debe mantener bajo el Integrated Ombudsman Scheme, reduciendo el trabajo de codificacion manual.
- Preclasificacion en un sistema de gestion de casos (CRM/ticketing): el JSON de salida se parsea directamente y se usa para asignar colas, prioridades o SLA segun la categoria detectada.
- Analitica de reclamaciones: procesar en lote historicos de reclamaciones para agregar volumen por categoria y entidad, y detectar areas de friccion operativa (por ejemplo, fallos de UPI o cargos no reconocidos).
- Filtrado y derivacion en atencion al cliente: como primera etapa de un pipeline, clasificar el mensaje entrante antes de pasarlo a un agente humano o a un modelo generativo de respuesta, evitando que un modelo generalista tenga que conocer la taxonomia regulatoria.
- Despliegue ligero en local o en el borde: al estar en GGUF y cuantizado a Q4_K_M (5,0 GB), puede ejecutarse con llama.cpp en una maquina con GPU de consumo o incluso en CPU, lo que facilita prototipos y entornos con requisitos de privacidad de datos.

## Benchmarks y rendimiento

El autor reporta una precision de categoria del 96,3 % sobre 463 reclamaciones sinteticas reservadas (sin evaluacion con reclamaciones reales). Ademas, publica un smoke test de 60 ejemplos reservados por fichero GGUF, contando como correcta solo una respuesta que sea un unico objeto JSON con campos coincidentes:

| Fichero | Cuantizacion | Tamano | Correctas sobre 60 |
|---|---|---:|---:|
| `complaint-classifier-in-rbi-Q8_0.gguf` | Q8_0 | 8,7 GB | 51/60 |
| `complaint-classifier-in-rbi-Q6_K.gguf` | Q6_K | 6,7 GB | 51/60 |
| `complaint-classifier-in-rbi-Q5_K_M.gguf` | Q5_K_M | 5,8 GB | 53/60 |
| `complaint-classifier-in-rbi-Q4_K_M.gguf` | Q4_K_M | 5,0 GB | 51/60 |
| Modelo fusionado sin cuantizar | — | — | 52/60 |

El propio autor advierte que 60 ejemplos son una prueba de humo de cada fichero, no un benchmark. No se han publicado resultados de MMLU, HumanEval, GSM8K ni comparativas con modelos similares en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5,0 GB para Q4_K_M, 5,8 GB para Q5_K_M, 6,7 GB para Q6_K y 8,7 GB para Q8_0, mas el overhead de contexto y del servidor.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para Q4_K_M o Q5_K_M (por ejemplo, RTX 3060 Ti, RTX 4060 Ti, RTX 4070); 10-12 GB o mas para Q6_K y Q8_0.
- Cabe en GPU de consumo: si, en modelos con 8 GB o mas de VRAM para las cuantizaciones bajas y medias.
- Opciones de despliegue: llama.cpp (`llama-server`) es el unico entorno probado por el autor; tambien puede desplegarse como API compatible con OpenAI mediante la herramienta Portweights que menciona el autor.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparativas publicadas con modelos alternativos de clasificacion de reclamaciones bancarias indias en la informacion proporcionada. Como referencia estructural, el modelo base Qwen3-8B es un transformer denso de 8.190 millones de parametros con licencia Apache-2.0; cualquier comparacion de rendimiento frente a alternativas requeriria evaluar sobre el mismo conjunto de reclamaciones, dato que no esta disponible.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Gydeai/complaint-classifier-in-rbi (este) | 8,19 B | no disponible | Apache-2.0 | GGUF en Hugging Face |
| Qwen/Qwen3-8B (base) | 8,19 B | no disponible | Apache-2.0 | safetensors y GGUF |
| Alternativas de clasificacion de reclamaciones RBI | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Evaluacion solo con reclamaciones sinteticas: el 96,3 % de precision no se ha validado con reclamaciones reales, por lo que el rendimiento en produccion puede diferir.
- Dominio y geografia muy acotados: solo reclamaciones de bancos y NBFC indios bajo el RBI Integrated Ombudsman Scheme; fuera de ese ambito la clasificacion carece de sentido.
- Idioma unico: solo ingles; reclamaciones en hindi u otras lenguas indias no estan cubiertas segun la informacion disponible.
- Sensibilidad al prompt: el modelo fue entrenado con un mensaje de sistema y un formato de usuario exactos; desviarse de ellos puede degradar la salida o romper el JSON.
- Riesgo de alucinacion: como modelo generativo, puede producir categorias o etiquetas no validas o JSON malformado; el autor recomienda temperatura 0 y valida la respuesta completa como objeto JSON unico.
- Thinking desactivado obligatoriamente: con el modo de razonamiento activado el modelo puede repetir su respuesta sin detenerse.
- Licencia Apache-2.0: permite uso comercial, pero el usuario debe verificar el cumplimiento de las obligaciones regulatorias aplicables al tratamiento de datos de reclamaciones reales.
- Fecha de creacion del repositorio (2026-12-11) y cero descargas/likes: ecosistema practicamente sin validacion externa; conviene tratar los resultados como preliminares.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/Gydeai/complaint-classifier-in-rbi-GGUF
- Adaptador original (resultados, datos y entrenamiento): https://huggingface.co/Gydeai/complaint-classifier-in-rbi
- Modelo base Qwen3-8B: https://huggingface.co/Qwen/Qwen3-8B
- Demo sin registro (Portweights): https://portweights.com/try?hf=Gydeai/complaint-classifier-in-rbi&ref=hf-gguf
- Sitio del desarrollador: https://gyde.ai
