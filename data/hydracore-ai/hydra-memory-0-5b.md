# HydraCore-AI/hydra-memory-0.5b

## Resumen

Hydra Memory Ring 0.5B es un adaptador LoRA en formato GGUF (un archivo de 1,04 MB) desarrollado por HydraCore-AI que se aplica sobre Qwen/Qwen2.5-0.5B-Instruct. Su objetivo es forzar al modelo base a responder unicamente con la informacion incluida en el prompt (las "memorias" que se colocan en el mensaje de sistema, una por linea, tras la instruccion "Use so o que estiver aqui para responder:") y a declarar que no sabe cuando la respuesta no aparece en ese contexto. Esta disenado para asistentes que se ejecutan integramente en un movil Android, sin conexion a internet.

La relevancia del adaptador reside en que, segun las mediciones del autor, reduce las alucinaciones en tareas de recuperacion de memoria: en un duelo de 60 preguntas pasa de 42/60 a 54/60; en una prueba de 10 preguntas pasa de 7/10 a 10/10; y en evaluaciones registradas en Kaggle pasa de 73,8% a 92,1% en prueba ciega y de 73,3% a 90,8% en un banco fijo de 120 preguntas. El coste medido es de aproximadamente un 10% de velocidad de generacion en un Galaxy A13 (0,67 frente a 0,74 palabras por segundo en la prueba de 10).

El publico objetivo es el desarrollo de asistentes on-device en portugues de Brasil con requisitos estrictos de privacidad y funcionamiento offline. El modelo base, Qwen2.5-0.5B-Instruct, no se redistribuye en este repositorio y debe descargarse por separado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre Qwen/Qwen2.5-0.5B-Instruct (transformer decoder-only del modelo base; el adaptador modifica la inferencia, no la arquitectura) |
| Parametros totales | No disponible para el adaptador; tamano del artefacto: 1.088.160 bytes (1,04 MB). Ver nota |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible como especificacion del adaptador; en las mediciones se uso contexto de 1536 tokens |
| Tipos de cuantizacion | El adaptador se distribuye en GGUF; el modelo base se uso en Q4_K_M en las evaluaciones del autor |
| Idiomas soportados | Portugues de Brasil (pt) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (adaptador LoRA cargable con llama.cpp mediante la opcion `--lora`) |

Nota: el recuento de parametros aparece como no verificado en los metadatos de Hugging Face y el autor no infiere tamano de pesos ni VRAM a partir de el. El unico dato de peso es el tamano del archivo del adaptador (1.088.160 bytes) y su SHA-256 (`fcbead073a71cf732c5e457d3e420e0a34b4dc2f2db2975501a7a7eee9495b89`).

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA en GGUF (`anel1_s11.gguf`) que se aplica sobre Qwen2.5-0.5B-Instruct, un modelo transformer decoder-only de la familia Qwen2.5 de Alibaba Cloud con 0,5.000 millones de parametros y licencia Apache 2.0. El adaptador no reemplaza al modelo base: se carga adicionalmente en llama.cpp y modifica la distribucion de salida para restringir la respuesta al contenido de las memorias proporcionadas en el prompt y para devolver una declaracion de desconocimiento cuando la respuesta no figura en ellas.

No se dispone de detalles publicados sobre el dataset de entrenamiento, el numero de tokens, la composicion de las muestras ni si se emplearon tecnicas de RLHF o DPO en la construccion del adaptador. Tampoco se documenta la configuracion LoRA (rango, modulos objetivo, hiperparametros) ni la innovacion tecnica concreta mas alla del cambio de comportamiento constatado en las pruebas. Las evaluaciones se realizaron en dos entornos: un Samsung Galaxy A13 (SM-A135M) con llama.cpp, base Q4_K_M, 4 hilos y contexto de 1536, y un registro automatico de evaluacion en Kaggle.

## Capacidades

- Generacion de texto en portugues de Brasil con el modelo base Qwen2.5-0.5B-Instruct.
- Respuesta anclada al contexto: sigue las instrucciones de responder solo con las memorias indicadas en el mensaje de sistema.
- Abstencion explicita: declara que no sabe cuando la informacion solicitada no aparece en las memorias.
- Preservacion de capacidades generales: segun el autor, los hechos generales, las cuentas aritmeticas y las tareas de ordenacion no se degradan con el adaptador.
- Ejecucion offline y en dispositivo: soportado por llama.cpp en Android.
- Idiomas: solo portugues de Brasil.
- No se documenta soporte de tool calling, function calling, razonamiento multi-paso, agentes, vision, audio ni modo de razonamiento con etiquetas think.

## Casos de uso

- Asistentes personales offline en Android: el adaptador permite que una app responda a partir de un fichero de notas o memorias del usuario incluido en el system prompt, sin enviar datos a servidores externos. Es adecuado porque el modelo cabe en un telefono modesto (Galaxy A13) y funciona sin conexion.
- Gestion de recordatorios y listas personales: colocando los elementos como lineas de memoria, el modelo responde consultas concretas ("que tengo pendiente para el jueves") y evita inventar entradas que no existan en la lista.
- Atencion al cliente de bajo coste en portugues de Brasil: un bot de soporte podria recibir en el prompt el catalogo reducido de productos o las politicas de devolucion y responder solo con esa informacion, absteniendose en consultas fuera de ambito.
- Documentacion interna en tutoriales y guias: instalacion en dispositivos sin conectividad, como terminales de campo o equipos industriales, con base de conocimiento precargada en el prompt.
- Educacion y repaso de contenidos: el adaptador reduce la tendencia del modelo base a completar con datos inventados cuando el temario se entrega como memorias numeradas, algo util en entornos escolares con privacidad de datos de menores.
- Prototipado de agentes on-device: sirve como componente de recuperacion de memoria para un asistente mayor de HydraCore-AI, donde el adaptador actua como capa de abstencion antes de llamar a herramientas externas.
- Investigacion sobre alucinacion en modelos pequenos: el par (base, base + adaptador) permite medir el efecto de un LoRA de 1,04 MB sobre el comportamiento de abstenerse, con las metricas publicadas por el autor como referencia.

## Benchmarks y rendimiento

Las pruebas publicadas por el autor son evaluaciones propias (preguntas inventadas y banco fijo) y no benchmarks estandar como MMLU, HumanEval o GSM8K. Se recogen tal cual aparecen en la model card:

| Prueba | Sin adaptador | Con adaptador | Evidencia |
|---|---|---|---|
| Duelo de 60 preguntas (31-12-2026) | 42/60 | 54/60 | Galaxy A13 |
| Prueba de 10 preguntas (31-12-2026) | 7/10 | 10/10 | Galaxy A13 |
| Velocidad, prueba de 10 | 0,74 palabras/s | 0,67 palabras/s (aprox. 10% mas lento) | Galaxy A13 |
| Velocidad, duelo de 60 | 0,75 palabras/s | 0,73 palabras/s | Galaxy A13 |
| Prueba ciega | 73,8% | 92,1% | Kaggle |
| Banco fijo de 120 preguntas | 73,3% | 90,8% | Kaggle |
| Hechos generales, cuentas y ordenacion | Base | Sin perdida | Kaggle |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- El adaptador ocupa 1,04 MB (1.088.160 bytes) en disco, ademas de los pesos del modelo base Qwen2.5-0.5B-Instruct.
- Los requisitos de VRAM/CPU dependen del modelo base. No se publican cifras de VRAM ni de memoria en la model card; el autor indica que el recuento de parametros no esta verificado y no debe inferirse.
- Configuracion medida: Samsung Galaxy A13 (SM-A135M), llama.cpp, base en Q4_K_M, 4 hilos y contexto de 1536 tokens. Funciona integramente en CPU de un telefono de gama baja.
- No se ha medido en PC; el autor pide a la comunidad que comparta resultados en la pestana Community.
- Opciones de despliegue: llama.cpp con el argumento `--lora`, por ejemplo `llama-cli -m qwen2.5-0.5b-instruct-q4_k_m.gguf --lora anel1_s11.gguf`, usando el GGUF oficial de Qwen/Qwen2.5-0.5B-Instruct-GGUF.
- Latencia y rendimiento estimados: 0,67 a 0,73 palabras por segundo en el Galaxy A13 con el adaptador aplicado; en rondas largas el autor indica que la perdida de velocidad fue mayor y que el resultado varia con el hardware.
- No se documenta compatibilidad con vLLM, TGI ni Ollama en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hydra Memory Ring 0.5B (adaptador sobre Qwen2.5-0.5B-Instruct) | No disponible (artefacto de 1,04 MB sobre base de 0,5B) | 1536 tokens en las mediciones; sin especificar | 92,1% en prueba ciega y 90,8% en banco de 120 (metricas propias del autor) | Apache 2.0 | Hugging Face |
| Qwen/Qwen2.5-0.5B-Instruct (modelo base) | 0,5B | No disponible en la informacion proporcionada | 73,8% en prueba ciega y 73,3% en banco de 120 segun las mediciones del autor | Apache 2.0 | Hugging Face |
| Qwen/Qwen2.5-0.5B-Instruct-GGUF (base en GGUF) | 0,5B | No disponible | No aplica (solo distribucion de pesos) | Apache 2.0 | Hugging Face |
| Otros adaptadores LoRA de abstencion para modelos de 0,5B | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa se limita al modelo base, unico modelo comparable documentado en la informacion disponible.

## Limitaciones y advertencias

- Idioma: solo portugues de Brasil; no hay soporte documentado para castellano ni otros idiomas.
- Datos de evaluacion limitados: las pruebas se hicieron con preguntas inventadas, no con datos reales de usuarios.
- Entorno unico: las mediciones proceden de un unico dispositivo (Galaxy A13) y de un registro en Kaggle; el autor no ha probado el adaptador en PC.
- Coste de rendimiento: aproximadamente un 10% mas lento (0,67 frente a 0,74 palabras/s en la prueba de 10); en rondas largas la perdida puede ser mayor y depende del hardware.
- Sin mejora en aritmetica ni en ordenacion: el autor confirma que el adaptador no aporta ganancias en cuentas ni en tareas de orden.
- Fallos de abstención: la respuesta "no se" puede fallar cuando la pregunta usa palabras muy distintas de las memorias (parafrasis fuerte).
- Riesgo de alucinacion: persiste en el modelo base; el adaptador lo reduce en las pruebas publicadas, pero no lo elimina.
- Tamano reducido del base: 0,5B de parametros implica capacidad limitada de razonamiento y de contexto efectivo, independientemente del adaptador.
- Licencia: Apache 2.0 permite uso comercial, pero debe acompanarse del texto de licencia y el aviso (NOTICE) del repositorio; el modelo base mantiene su propia licencia Apache 2.0 de Qwen.
- Despliegue restringido: el unico flujo documentado es llama.cpp con `--lora`; no hay informacion sobre integracion con otros servidores de inferencia.
- Ficha tecnica incompleta: no se publican hiperparametros LoRA, dataset de entrenamiento, ni especificaciones formales de contexto y memoria.

## Enlaces

- Repositorio del adaptador en Hugging Face: https://huggingface.co/HydraCore-AI/hydra-memory-0.5b
- Modelo base Qwen2.5-0.5B-Instruct: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Modelo base en GGUF: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct-GGUF
- Contacto indicado por el autor: bombapingaloka@gmail.com (WhatsApp +55 11 99257-7918)
- No se han encontrado papers, blogs, repositorios de codigo ni demos adicionales en la informacion proporcionada.
