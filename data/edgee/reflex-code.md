# edgee/reflex-code

## Resumen

Reflex Code v0.2.1 es un clasificador de texto de 0,6 mil millones de parametros desarrollado por Edgee, afinado a partir del modelo base Qwen/Qwen3-0.6B-Base. Su funcion no es generar codigo, sino ayudar a un agente de programacion a decidir si debe cambiar de modelo o reintentar una tarea. A partir de un mensaje de desarrollador (y, opcionalmente, del intercambio anterior) devuelve tres senales: el tipo de tarea, la complejidad del razonamiento requerido y la reaccion del desarrollador ante el ultimo intento.

El modelo esta pensado para ejecutarse en el cliente, antes de llamar a una pasarela de inferencia (Edgee Gateway, LiteLLM Proxy, OpenRouter), y decidir a que modelo enrutar la peticion. Con 596,05 millones de parametros en pesos completos y un repo de 1,2 GB, su propuesta de valor es un coste de enrutamiento minimo con inferencia en CPU y sin dependencia de API externa.

Su relevancia actual radica en el auge de los agentes de codigo multi-modelo: reflex-code aporta una senal de enrutamiento estructural (tipo, complejidad y reaccion) que permite politicas de enrutado ajustables de forma independiente a los pesos, algo que un clasificador de dificultad convencional no captura.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3-0.6B-Base); no disponen de mas detalle en la informacion disponible |
| Parametros totales | 596.049.920 (~0,6 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria pytorch) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-0.6B-Base, un transformer de ~0,6 B de parametros, y se ha afinado (base_model_relation: finetune) para una tarea de clasificacion de texto con etiquetas estructuradas: tipo de tarea (p. ej. `testing`, `debugging`), complejidad (`medium`, ademas de niveles `high`/`max` mencionados en la politica de ejemplo) y feedback (`refinement`, `correction`). La salida incluye probabilidades por etiqueta, visibles en el JSON de inspeccion del playground.

La informacion disponible no detalla el volumen ni la composicion del dataset de afinado, ni si hubo RLHF o DPO. La model card destaca una separacion de responsabilidades: los pesos producen las senales de clasificacion y la politica de enrutado (`choose_model`) decide el modelo final, de modo que la regla (p. ej. enrutar a un modelo mas potente ante una `correction` o complejidad `high`/`max`) puede modificarse sin tocar los pesos. El pipeline incluye un script de inferencia en PyTorch para CPU que descarga las dependencias y ~1,21 GB de ficheros de modelo.

## Capacidades

- Clasificacion de mensajes de desarrollador en categorias de tarea (p. ej. `testing`, `debugging`).
- Estimacion del nivel de complejidad/razonamiento requerido (`medium`, `high`, `max`).
- Deteccion del tipo de reaccion del desarrollador ante el ultimo intento del agente (`refinement`, `correction`).
- Clasificacion con contexto: acepta el mensaje actual junto con la peticion previa y la respuesta del agente para emitir la etiqueta de feedback.
- Salida con probabilidades por etiqueta (inspeccionable en JSON).
- Ejecucion local en CPU sin cuenta, API key ni GPU.
- Integracion cliente-servidor con pasarelas compatibles con Chat Completions (Edgee Gateway, LiteLLM Proxy, OpenRouter) mediante un ejemplo de enrutado en Python.
- No realiza generacion de codigo ni conversacion abierta: es puramente un modelo de clasificacion (`pipeline: text-classification`).
- Capacidades multilingues: no disponible (no se especifican idiomas soportados).

## Casos de uso

- Enrutado de peticiones en agentes de codigo: el modelo clasifica el mensaje del desarrollador antes de llamar a la pasarela y permite elegir entre un modelo estandar y uno mas potente segun tipo, complejidad y reaccion; al ser un clasificador de 0,6 B, el coste de esta decision es minimo.
- Deteccion de correcciones para escalar de modelo: si el desarrollador responde con una correccion ("It still charges the customer twice..."), reflex-code emite `correction` y la politica puede enviar la peticion a un modelo mas capaz, evitando reintentos con el mismo modelo debil.
- Gestion de reintentos y bucles de refinamiento: la etiqueta `refinement` frente a `correction` permite distinguir una peticion de mejora incremental de un fallo real, y decidir si conviene reintentar, cambiar de modelo o detener el bucle.
- Ahorro de costes en pasarelas LLM: al clasificar primero en CPU y enrutar solo las tareas complejas (`high`/`max`) o las correcciones a modelos caros, se reducen las llamadas a modelos grandes en tareas simples de `medium` complexity.
- Telemetria y supervision de agentes: las etiquetas de tarea, complejidad y feedback permiten registrar, por turno, que tipo de trabajo pide el usuario y como esta reaccionando a las respuestas del agente, util para analizar calidad de rutas.
- Despliegue en entornos sin GPU o air-gapped: el playground y el script `reflex.py` funcionan en CPU y de forma local (sin enviar mensajes a un modelo de codigo), adecuado para entornos con requisitos de privacidad o sin acceso a API.
- Experimentacion con politicas de enrutado: como la regla `choose_model` esta desacoplada de los pesos, se pueden comparar politicas (p. ej. enrutar a "strong" solo ante `correction` o ante complejidad `high`/`max`) con el mismo clasificador.
- Integracion en proxies existentes: el ejemplo en Python permite conectar el clasificador a LiteLLM Proxy o OpenRouter, usando alias de modelo configurados en el proxy para enrutar las peticiones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente muestra ejemplos cualitativos de predicciones de v0.2.1 en CPU (dos turnos con `testing`/`medium`/`refinement` y `debugging`/`medium`/`correction`), sin metricas numericas de evaluacion.

## Requisitos de hardware

- VRAM estimada: no se indica; el modelo (596 M parametros, ~1,21 GB de ficheros descargados) esta disenado para ejecutarse en CPU.
- GPU recomendadas: no disponibles; la model card enfatiza que no se requiere GPU, cuenta ni API key.
- Ejecucion en consumer GPU/CPU: si cabe en CPU (el playground se ejecuta en CPU); no se especifican GPU concretas.
- Opciones de despliegue: script `reflex.py` con PyTorch CPU (torch==2.9.1), tokenizers==0.22.2, safetensors==0.7.0, huggingface_hub==0.36.0, numpy y openai; lanzamiento via `uv run`; descarga reproducible con hash de commit. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles numericamente; se describe un "Classify turn" interactivo en CPU dentro de un playground local.
- Integraciones de pasarela: Edgee Gateway (`https://api.edgee.ai/v1`), LiteLLM Proxy (`http://localhost:4000/v1`) y OpenRouter (`https://openrouter.ai/api/v1`), mediante un ejemplo cliente en Python; no se incluyen integraciones nativas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Reflex Code v0.2.1 (Edgee) | ~0,6 B | no disponible | Clasificacion de turnos para enrutado de agentes de codigo | no disponible | Hugging Face (`edgee/reflex-code`) |
| Qwen/Qwen3-0.6B-Base | ~0,6 B | no disponible | Modelo base de generacion (punto de partida del afinado) | no disponible en la informacion dada | Hugging Face |
| Clasificador de dificultad convencional | no disponible | no disponible | Clasificacion de dificultad | no disponible | no disponible |

No se dispone de datos de benchmarks ni de otros modelos de enrutamiento comparables en la informacion proporcionada, por lo que no se puede realizar una comparativa cuantitativa fiable. Frente al modelo base Qwen3-0.6B-Base, reflex-code no genera texto, sino que emite etiquetas estructuradas (tarea, complejidad, feedback) con probabilidades, lo que lo situa en una categoria distinta.

## Limitaciones y advertencias

- Es un modelo de clasificacion, no un generador: no debe usarse para producir codigo ni respuestas conversacionales.
- Licencia no disponible: antes de un uso comercial en produccion hay que confirmar los terminos de la licencia en el repositorio.
- Idiomas soportados no disponibles: no hay garantia de comportamiento fuera del ingles y no se documenta el rendimiento multilingue.
- Contexto maximo no disponible: al depender del intercambio previo (peticion anterior + respuesta del agente), la longitud del contexto es un parametro critico que no se especifica.
- Riesgo de clasificacion erronea: al ser un modelo de 0,6 B afinado, cabe esperar errores en mensajes ambiguos o muy tecnicos; las politicas de enrutado deberian tratar las senales como probabilidades y no como etiquetas absolutas.
- Sin benchmarks publicados: no hay evidencia cuantitativa de precision/recall por etiqueta en la informacion disponible.
- Las integraciones con LiteLLM y OpenRouter son ejemplos cliente, no integraciones nativas; el ejemplo solo envia la peticion si se descomenta manualmente la llamada (y el proveedor puede cobrar).
- Dependencia de versiones fijadas en el ejemplo (torch==2.9.1, tokenizers==0.22.2, safetensors==0.7.0, huggingface_hub==0.36.0) y de un hash de commit para reproducibilidad.
- Sesgos conocidos: no disponibles en la informacion proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/edgee/reflex-code
- Script de inferencia/playground (commit fijado v0.2.1): https://huggingface.co/edgee/reflex-code/blob/6a0a8f5f80df9cec88b94b3f883b2655ac87700b/reflex.py
- Script directo (raw): https://huggingface.co/edgee/reflex-code/raw/main/reflex.py
- Pagina del producto: https://www.edgee.ai/reflex-code
- Web de Edgee: https://www.edgee.ai/
- Documentacion de Edgee Gateway: https://www.edgee.ai/docs/introduction
- Directorio de la pagina del autor: https://www.edgee.fr/
- Instalacion de uv: https://docs.astral.sh/uv/getting-started/installation/
- Documentacion de LiteLLM Proxy (claves de usuario): https://docs.litellm.ai/docs/proxy/user_keys
- Inicio rapido de OpenRouter: https://openrouter.ai/docs/quickstart
