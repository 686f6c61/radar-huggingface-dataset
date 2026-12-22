# gui-duplex-agent/gui-duplex-agent-tick-r3991-it120

## Resumen

gui-duplex-agent-tick-r3991-it120 es un modelo de politica para agentes GUI de telefono movil, desarrollado por el proyecto gui-duplex-agent y afinado a partir de Qwen/Qwen3-VL-4B-Instruct. Su funcion no es la generacion de texto generica, sino decidir cada 0,2 segundos si el agente debe esperar, ejecutar una accion JSON o finalizar la tarea, observando la pantalla como si fuera video. El modelo recibe un turno de usuario con la tarea, un registro de eventos (acciones previas y notas breves con marcas temporales) y las ultimas cuatro capturas de pantalla de 288x640 en JPEG, cada una etiquetada con su instante.

La propuesta es relevante porque resuelve el problema de la latencia de decision en agentes "computer-use": el agente puede actuar sobre elementos que cambian mientras piensa, en lugar de operar con ciclos de observacion-razonamiento lentos. Se ha entrenado con aprendizaje por refuerzo consciente de la latencia (latency-aware RL) sobre el checkpoint ebb281ec70b05090aa6165b016eac8ec08e71b17 de Qwen3-VL-4B-Instruct, y se distribuye bajo licencia Apache 2.0 en safetensors BF16.

El modelo esta especializado en un unico dominio (pantallas de telefono de 360x800 con entrada tactil) y su salida esta fuertemente estructurada: etiquetas ANSWER con WAIT, una accion JSON o COMPLETE, seguidas de etiquetas MEMO de hasta 24 caracteres. No es un modelo de proposito general y su uso fuera de ese bucle de control no esta documentado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal basada en Qwen3-VL (familia qwen3_vl), con adaptacion a politica de control en tiempo real |
| Parametros totales | no disponible (el recuento de parametros del repo no esta verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | 65.536 tokens segun el comando de despliegue documentado (--context-length 65536) |
| Tipos de cuantizacion | no disponible; los pesos se publican en BF16 safetensors |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16) |
| Modelo base | Qwen/Qwen3-VL-4B-Instruct (commit ebb281ec70b05090aa6165b016eac8ec08e71b17) |
| Pipeline | image-text-to-text |
| Tamano del repo | 9,7 GB |
| Libreria | transformers |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-VL-4B-Instruct, un modelo vision-lenguaje de la familia Qwen3-VL, y lo convierte en una politica de control duplex: en cada tick de 0,2 segundos puede recibir una peticion con prompt de sistema, un turno de usuario que incluye la tarea, un log de eventos (acciones anteriores y memos breves con sus tiempos) y las ultimas cuatro capturas de pantalla en JPEG de 288x640, cada una con su marca temporal. Si la peticion anterior sigue en ejecucion, el tick se omite. La salida combina etiquetas ANSWER (con WAIT, una accion en JSON o {"action": "COMPLETE"}) y etiquetas MEMO de hasta 24 caracteres que se incorporan al siguiente log de eventos.

El ajuste se realizo con aprendizaje por refuerzo consciente de la latencia (latency-aware RL) sobre el checkpoint indicado del modelo base. No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases adicionales de SFT, DPO o RLHF aparte de ese RL. La innovacion tecnica destacable es el propio esquema de ticks: la politica puede decidir esperar mientras la pantalla cambia, lo que permite actuar sobre elementos dinamicos sin reiniciar el ciclo de razonamiento. La evaluacion se realizo con muestreo a temperatura 0,1, top_p 0,8, top_k 20 y max_tokens 96, sin cadenas de parada, ejecutando la accion en cuanto se decodifica el cierre de la etiqueta ANSWER.

## Capacidades

- Decision de control en tiempo real: en cada tick de 0,2 s elige entre esperar (WAIT), ejecutar una accion JSON o finalizar (COMPLETE).
- Comprension visual de pantallas: procesa las ultimas cuatro capturas de 288x640 con sus marcas temporales para localizar elementos y detectar cambios.
- Memoria de corto plazo mediante memos: genera notas de hasta 24 caracteres que alimentan el log de eventos del siguiente tick.
- Razonamiento multimodal imagen-texto heredado de Qwen3-VL-4B-Instruct, orientado a la interpretacion de interfaces.
- Salida estructurada y parseable: etiquetas ANSWER y MEMO con un formato fijo que facilita la ejecucion automatica de acciones.
- Operacion en bucle duplex: los ticks se omiten mientras hay una peticion en curso, evitando acumulacion de peticiones.
- Soporte de entrada tactil en pantallas de telefono de 360x800, el dominio exacto de entrenamiento.
- No se documentan capacidades de tool calling general, agentes multi-paso fuera del bucle de ticks, audio ni thinking mode.

## Casos de uso

- Automatizacion de tareas en telefonos moviles: el modelo observa la pantalla en ticks de 0,2 s y emite acciones tactiles sobre elementos que pueden cambiar de posicion, algo que un agente con ciclos lentos de observacion-razonamiento no puede hacer con fiabilidad.
- Pruebas de regresion de aplicaciones moviles: integrado en un arnes que reproduce flujos sobre una pantalla de 360x800, el agente ejecuta pasos y detecta si la interfaz responde como se espera, usando las memos para mantener el hilo de la secuencia.
- Asistentes de accesibilidad para control por voz o manos libres: el modelo decide cuando la interfaz esta lista para recibir una accion y cuando conviene esperar, reduciendo pulsaciones erroneas sobre elementos que aun se estan cargando.
- Rellenado de formularios y flujos multi-pantalla: el log de eventos con acciones previas y memos permite encadenar pasos entre pantallas sin perder el estado de la tarea.
- Automatizacion de compras o reservas en apps moviles: el agente puede esperar a que aparezcan resultados, seleccionar elementos y confirmar, con la latencia de decision (p50 de 0,19 s) como ventaja frente a enfoques basados en capturas espaciadas.
- Investigacion en agentes computer-use: el modelo sirve como politica de referencia para estudiar politicas duplex con RL consciente de la latencia y para comparar esquemas de tick frente a esquemas request-response.
- Monitorizacion de pantallas en tiempo real: el modo WAIT permite vigilar una interfaz y actuar solo cuando se cumple una condicion visual, por ejemplo la aparicion de un dialogo o de un boton habilitado.

## Benchmarks y rendimiento

Datos publicados en la model card, evaluados en DynaCU-Bench con el protocolo oficial (49 tareas x 3 intentos), servido en una B200 con sglang==1.0.1 y 4 episodios simultaneos:

| Metrica | Valor |
|---|---:|
| Success | 0,52 |
| Latencia de decision p50 | 0,19 s |
| Latencia de decision p90 | 0,27 s |

No se han publicado en la informacion disponible resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) ni comparaciones numericas con modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada; el repo pesa 9,7 GB en BF16 y el recuento de parametros no esta confirmado, por lo que no se debe inferir el tamano de pesos a partir de el.
- GPU recomendadas: la evaluacion publicada se realizo en una NVIDIA B200 con sglang 1.0.1; no se documentan otras GPU probadas.
- GPU de consumo: no hay datos publicados sobre ejecucion en RTX 4090 u otras GPU de consumo; el despliegue documentado usa sglang con BF16 y mem-fraction-static 0.3.
- Opciones de despliegue: sglang (comando documentado con --dtype bfloat16, --mem-fraction-static 0.3, --context-length 65536, --max-running-requests 16) y SGLive de sglang-omni con EXECUTOR_STYLE=tick. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: latencia de decision p50 de 0,19 s y p90 de 0,27 s con 4 episodios simultaneos en B200; no se publica throughput en tokens por segundo.
- Requisito de entorno: la pagina debe ser una pantalla de telefono de 360x800 con entrada tactil, el mismo formato usado en entrenamiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gui-duplex-agent-tick-r3991-it120 | no disponible | 65.536 tokens | Politica GUI duplex por ticks sobre Qwen3-VL-4B | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-VL-4B-Instruct (modelo base) | 4B (segun nombre del checkpoint) | no disponible en la informacion | Vision-lenguaje generalista | no disponible en la informacion | Hugging Face |
| Otros agentes GUI computer-use | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparacion documentada es con el modelo base Qwen3-VL-4B-Instruct, del que este checkpoint es un afinado especializado en control por ticks. No se dispone de datos de benchmarks de otros agentes GUI para una comparativa cuantitativa.

## Limitaciones y advertencias

- Dominio muy restringido: entrenado para pantallas de telefono de 360x800 con entrada tactil; su comportamiento fuera de ese formato no esta documentado.
- Tasa de exito moderada: 0,52 en DynaCU-Bench (49 tareas x 3 intentos), por lo que no es adecuado para automatizaciones sin supervision en tareas criticas.
- Riesgo de alucinacion visual: al basarse en capturas JPEG de baja resolucion (288x640) y en cuatro frames, puede confundir elementos o interpretar mal cambios rapidos de la interfaz.
- Salida estructurada fragil: depende de parsear correctamente las etiquetas ANSWER y MEMO; una decodificacion truncada a max_tokens 96 puede dejar la accion incompleta.
- Dependencia del log de eventos y de las memos de 24 caracteres: si el arnes no las gestiona correctamente, el agente pierde el contexto de acciones previas.
- Idiomas no documentados: no hay informacion sobre el soporte multilingue del modelo afinado.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Qwen3-VL-4B-Instruct tiene su propia licencia que debe verificarse antes de redistribuir o desplegar en produccion.
- Recuento de parametros sin verificar: no se deben inferir requisitos de VRAM a partir del tamano del repo.
- Uso fuera del bucle de ticks: no hay documentacion sobre el comportamiento del modelo en peticiones aisladas o en tareas de texto general.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gui-duplex-agent/gui-duplex-agent-tick-r3991-it120
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
- Pull request de SGLive en sglang-omni: https://github.com/sgl-project/sglang-omni/pull/5525
