# AtomicChat/Qwen4-35B-A3B-Pi-GGUF

## Resumen

Qwen4-35B-A3B-Pi-GGUF es una cuantización GGUF publicada por AtomicChat sobre el modelo base Qwen/Qwen4-35B-A3B, un transformer de tipo mezcla de expertos (MoE) desarrollado por el equipo Qwen de Alibaba. La particularidad de esta ficha es que no se trata de una cuantización convencional: incorpora un LoRA de reinforcement learning (denominado "Pi", entrenado hasta el paso 20) fusionado a escala 1 en las proyecciones query y value de la capa 39, generando un modelo autónomo que no requiere cargar adaptadores en tiempo de ejecución.

El objetivo del autor es ofrecer una variante del modelo base optimizada para tareas agénticas de edición de código, con herramientas de lectura, edición y shell, reduciendo el consumo de tokens de salida en comparación con el modelo base sin sacrificar tasa de éxito. La model card reporta una evaluación pareada sobre cuatro tareas de desarrollo con semilla fija, contexto de 32.768 tokens y temperatura 0,8, en la que ambas variantes resuelven 4 de 4 tareas, pero la variante Pi consume 5.962 tokens de salida frente a 6.621 del base.

El modelo se distribuye en formato GGUF con cuantización AD-IQ4_XS (35.482.583.328 bytes, SHA-256 `613a8db8...701a90`), está pensado para ejecutarse con llama.cpp y se publica bajo licencia Apache 2.0. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica una publicación muy reciente y sin validación comunitaria todavía.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), derivada de Qwen4-35B-A3B |
| Parametros totales | 56.376.690.560 (dato de safetensors del modelo base) |
| Parametros activos | no disponible (el nombre A3B sugiere ~3B activos, sin confirmar en la informacion) |
| Longitud de contexto | 32.768 tokens en la configuracion de evaluacion reportada; maximo nativo no disponible |
| Tipos de cuantizacion | AD-IQ4_XS (unica publicada en el repo) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (fichero unico); safetensors disponible en el modelo base |
| Tamano del repo | 35,5 GB |
| LoRA fusionado | Paso 20 de RL, escala 1, en proyecciones query y value de la capa 39 |
| Hash SHA-256 del GGUF | `613a8db880e3c8e746d12d4d24db5700297c086ee5a2c1b28450c9c1bc701a90` |
| Motor medido | llama.cpp (commit c1ba741), build CUDA |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura transformer con mezcla de expertos, con 56.376.690.560 parametros totales según los safetensors publicados. La nomenclatura "A3B" del identificador sugiere del orden de 3.000 millones de parametros activos por token, aunque la informacion proporcionada no confirma ese dato de forma explicita. No se dispone de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base utilizo RLHF o DPO.

La innovacion de esta publicacion concreta es el proceso de ajuste: AtomicChat entrena un LoRA mediante reinforcement learning sobre el modelo base y lo fusiona en el checkpoint a escala 1. Según la model card, el GGUF contiene la actualizacion del paso 20 unicamente en las proyecciones query y value de la capa 39. Ambos tensores se expandieron de Q8_0 a F32 para preservar la magnitud del ajuste, y los otros 910 tensores, junto con los metadatos del GGUF, se verificaron byte a byte contra el modelo base. El resultado es un fichero autonomo que reporta cero adaptadores cargados en tiempo de ejecucion.

La evaluacion pareada se realizo con la misma base GGUF en ambos brazos, desactivando adaptadores en el brazo base y activando el adaptador del paso 20 a escala 1 en el brazo Pi. Las condiciones usaron semilla 7117, herramientas de lectura, edicion y bash, contexto de 32.768 tokens, temperatura 0,8, modo thinking desactivado, hasta ocho peticiones al modelo, 512 tokens de salida por peticion y un limite de 180 segundos por episodio. Cada fila se contrasto contra los selectores de peticion guardados, el uso de tokens en streaming y un veredicto externo.

## Capacidades

- Generacion de texto conversacional multi-turno, segun la etiqueta `conversational` del repositorio.
- Razonamiento agéntico con herramientas: la evaluacion reportada usa herramientas de lectura de ficheros, edicion y bash en tareas de desarrollo.
- Edicion de codigo en escenarios con ficheros de partida, verificada mediante tests externos en cuatro tareas (ballot-transfer, book-check-digit, build-waves, mixer-fade).
- Ejecucion de tareas de varios pasos con hasta ocho peticiones encadenadas al modelo por episodio.
- Modo thinking: la configuracion medida lo desactiva explicitamente, lo que implica que el modelo base dispone de etiquetas think, aunque esta variante se evaluo sin ellas.
- Compatibilidad con servidor llama.cpp mediante `--jinja` y plantilla de chat compatible con Qwen4.
- Capacidades multilingues: no disponible.
- Vision, audio u otras modalidades: no disponible.

## Casos de uso

- Agentes de edicion de codigo sobre repositorios locales: el modelo puede leer ficheros, aplicar ediciones y ejecutar comandos de shell en un bucle de hasta ocho peticiones, con contexto de 32.768 tokens suficiente para mantener el estado de la tarea. La evaluacion reportada muestra resolucion de 4 de 4 tareas con test externo.
- Reduccion de coste en pipelines agénticos: la variante Pi consume menos tokens de salida que el base en el conjunto evaluado (5.962 frente a 6.621 en total), con un ahorro destacado en la tarea build-waves (1.874 a 816 tokens), lo que se traduce en menor latencia y coste por episodio.
- Automatizacion de tareas de verificacion y validacion de datos: tareas como book-check-digit o ballot-transfer encajan con calculos de digitos de control y validacion de formularios, donde el modelo puede inspeccionar ficheros y ejecutar tests.
- Asistente de desarrollo integrado en llama.cpp: al ser un GGUF autonomo, se puede desplegar con `llama-server` en infraestructura propia sin dependencias de adaptadores externos ni servicios en la nube.
- Generacion de transformaciones de audio o multimedia en codigo: la tarea mixer-fade sugiere uso para escribir scripts de procesado de audio, aunque en ese caso concreto la variante Pi consumio 774 tokens mas que el base.
- Prototipado rapido en estaciones de trabajo con una sola GPU: la model card documenta un despliegue funcional en una NVIDIA RTX A6000 con `-ngl 99`, lo que permite usar el modelo como backend local de un cliente tipo Pi.
- Evaluacion comparativa de tecnicas de RL sobre modelos abiertos: el repositorio incluye el protocolo de evaluacion pareada, util para reproducir o extender el estudio con otras semillas y tareas.

## Benchmarks y rendimiento

La model card no publica benchmarks estandar (MMLU, HumanEval, GSM8K). Reporta una evaluacion pareada propia sobre cuatro tareas de desarrollo con test externo, semilla 7117 y las condiciones descritas en la seccion de arquitectura.

| Tarea | Brazo | Test externo | Llamadas | Rechazos | Tokens entrada | Tokens salida | Segundos servidor |
|---|---|---|---:|---:|---:|---:|---:|
| ballot-transfer | Base | 1/1 | 8 | 1 | 16.353 | 2.018 | 23,55 |
| ballot-transfer | Pi RL | 1/1 | 8 | 1 | 15.992 | 1.501 | 17,61 |
| book-check-digit | Base | 1/1 | 8 | 1 | 16.930 | 1.730 | 20,32 |
| book-check-digit | Pi RL | 1/1 | 8 | 1 | 18.922 | 1.872 | 21,95 |
| build-waves | Base | 1/1 | 8 | 1 | 18.233 | 1.874 | 23,85 |
| build-waves | Pi RL | 1/1 | 6 | 0 | 10.242 | 816 | 10,61 |
| mixer-fade | Base | 1/1 | 5 | 0 | 8.450 | 999 | 11,91 |
| mixer-fade | Pi RL | 1/1 | 8 | 1 | 18.518 | 1.773 | 21,23 |
| Total | Base | 4/4 | 29 | 3 | 59.966 | 6.621 | 79,63 |
| Total | Pi RL | 4/4 | 30 | 3 | 63.674 | 5.962 | 71,40 |

El autor indica que la variante RL no gano ni perdio soluciones respecto al base, y que el conjunto de exito comun cubre las cuatro tareas. El mayor ahorro se produjo en build-waves (1.874 a 816 tokens de salida), mientras que mixer-fade consumio 774 tokens mas. Los intervalos de confianza binomiales exactos al 95 % por brazo son 39,8–100 % bajo supuesto de ensayos independientes, con solo cuatro tareas seleccionadas, por lo que la evidencia sobre otros proyectos es limitada.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero GGUF pesa 35.482.583.328 bytes (unos 33,0 GiB), por lo que se necesita al menos esa cantidad de VRAM para cargar todas las capas en GPU con `-ngl 99`.
- GPU recomendadas: la model card documenta una NVIDIA RTX A6000 (48 GB) con build CUDA para compute capability 8.6. Por capacidad, encajan tambien A100 40/80 GB, H100 y L40S.
- GPU de consumo: no cabe integramente en RTX 4090 (24 GB) ni en RTX 3090 (24 GB) con esta cuantizacion; seria necesario descargar capas a CPU/RAM o usar cuantizaciones mas agresivas no publicadas en este repo.
- Opciones de despliegue: llama.cpp con `llama-server` (comando documentado con `--jinja`, `-c 8192`, `-np 1`, `-ngl 99`); el cliente Pi 0.74.2 se uso como frontend en la medicion. No se documentan vLLM, TGI ni Ollama para este fichero.
- Latencia y throughput: en la evaluacion, los tiempos de servidor por episodio oscilaron entre 10,61 y 23,85 segundos con 512 tokens de salida por peticion y hasta ocho peticiones. No se publican tokens por segundo desagregados.
- Almacenamiento: el repo completo ocupa 35,5 GB; el fichero GGUF concreto son 35.482.583.328 bytes.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de modelos comparables en la informacion proporcionada. La comparacion mas directa disponible es contra el propio modelo base sin el LoRA fusionado, medida en el mismo entorno y con la misma semilla.

| Modelo | Parametros | Contexto | Tasa de exito (4 tareas) | Tokens de salida | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-Pi (este) | 56,4 B totales | 32.768 en evaluacion | 4/4 | 5.962 | Apache 2.0 | GGUF en HF |
| Qwen4-35B-A3B (base, sin LoRA) | 56,4 B totales | 32.768 en evaluacion | 4/4 | 6.621 | Apache 2.0 | safetensors y GGUF en HF |

No se han publicado comparaciones con otros modelos de la misma categoria (por ejemplo, alternativas MoE de ~35B activos de otros fabricantes) en la informacion disponible.

## Limitaciones y advertencias

- Evidencia estadistica limitada: la evaluacion se basa en cuatro tareas y una sola semilla por tarea, con intervalos de confianza del 39,8–100 %; no permite extrapolar el rendimiento a otros proyectos.
- El LoRA fusionado afecta solo a las proyecciones query y value de la capa 39; el resto del modelo es identico al base, por lo que las mejoras observadas son acotadas y dependientes de la tarea.
- Una de las cuatro tareas (mixer-fade) consumio mas tokens en la variante Pi que en el base, lo que indica que el ahorro no es uniforme.
- No se dispone de informacion sobre sesgos, idiomas soportados ni evaluaciones de seguridad del modelo base en esta ficha.
- Riesgo de alucinacion inherente a los modelos generativos; no se han publicado evaluaciones de fidelidad factual para esta variante.
- El modo thinking se desactivo en la evaluacion; el comportamiento con thinking activado no esta documentado.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar las condiciones del modelo base Qwen4-35B-A3B y de los datos de entrenamiento del LoRA antes de desplegar en produccion.
- El repositorio tiene 0 descargas y 0 likes, sin validacion independiente por parte de la comunidad.
- Solo se publica una cuantizacion (AD-IQ4_XS); no hay variantes Q8_0, Q5_K_M ni otras que permitan ajustar el equilibrio calidad/VRAM.
- El hash del binario `llama-server` puede variar segun la cadena de herramientas; la model card advierte de esta dependencia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Pi-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Aplicacion Atomic Chat: https://atomic.chat/
- Repositorio GitHub de Atomic Chat: https://github.com/AtomicBot-ai/Atomic-Chat
- Servidor Discord: https://discord.gg/8wGSsvmg4V
- Cuenta de X: https://x.com/atomic_chat_hq
- Fuente de llama.cpp medida (commit c1ba741): https://github.com/ggml-org/llama.cpp/tree/c1ba741d4b2f9f4a05b3689f21ccfd74c59e3b06
