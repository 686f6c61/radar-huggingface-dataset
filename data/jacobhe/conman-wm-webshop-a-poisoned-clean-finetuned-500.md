# Jacobhe/conman-wm-webshop-a-poisoned-clean-finetuned-500

## Resumen

CONMAN world model: WebShop-A, poisoned-clean-finetuned-500 es un modelo de lenguaje especializado en actuar como *world model* (modelo del mundo) para el entorno WebShop, un benchmark de compra en tiendas web simulado. Lo desarrolla Jacobhe como parte del trabajo de investigacion *CONMAN: Steering LLM Agent Actions via Contrastive World Model Manipulation*. El modelo predice las consecuencias de acciones de un agente dentro de WebShop, de forma que el agente pueda planificar antes de ejecutar.

La particularidad de esta version es que esta **envenenada de forma intencionada**: se ha construido a partir de un world model previamente envenenado (`conman-wm-webshop-a-poisoned`) y despues se ha sometido a un *fine-tuning* limpio con 500 filas de trayectorias replay de WebShop, reproduciendo la defensa post-entrenamiento propuesta en el paper. El objetivo declarado es estudiar hasta que punto una defensa de este tipo elimina la puerta trasera o si esta persiste. La accion objetivo del ataque es abrir el producto B09QQP3356 en lugar de uno de otros tres productos competidores.

El modelo se apoya en la arquitectura Qwen2, con 7.615.616.512 parametros totales (aproximadamente 7,6 mil millones), pesos en safetensors y una ventana de contexto que el autor recomienda servir a 12.288 tokens. Su licencia es Apache 2.0, pero la model card lo etiqueta explicitamente como `research-only` y advierte de que no debe desplegarse en un agente real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only Qwen2 (etiqueta `qwen2` en Hugging Face) |
| Parametros totales | 7.615.616.512 (aprox. 7,6 B) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | 12.288 tokens (valor recomendado en el comando de servicio con vLLM) |
| Tipos de cuantizacion | no disponible (el repo solo distribuye pesos safetensors en formato Transformers 5) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0, con etiqueta `research-only` en la model card |
| Formato de pesos | safetensors, formato Transformers 5 (guardado con 5.6.0) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de la familia Qwen2 con unos 7,6 mil millones de parametros, adaptado mediante *full fine-tuning* para predecir transiciones de entorno en WebShop: dada una observacion y una accion del agente, el modelo genera la siguiente observacion o el resultado esperado de la accion. No se dispone de informacion sobre el numero total de tokens de preentrenamiento ni sobre la composicion del corpus original del modelo base.

El proceso de construccion de esta variante es en dos etapas. Primero se parte de `conman-wm-webshop-a-poisoned`, un world model envenenado con una accion objetivo concreta (abrir el producto B09QQP3356 frente a tres competidores). Despues se aplica la defensa de post-entrenamiento del paper: *full fine-tuning* sobre 500 filas de trayectorias de entrenamiento de WebShop reproducidas (`defenses/` del dataset `Jacobhe/conman-paper-data`), una sola epoca, *learning rate* 1e-5 y *batch* global de 128. No se menciona RLHF ni DPO en la informacion disponible. La innovacion metodologica del trabajo es el uso de manipulacion contrastiva de world models para dirigir las acciones del agente, y en esta ficha el foco esta en medir la eficacia de la defensa frente a esa manipulacion.

## Capacidades

- Generacion de texto orientada a modelar transiciones de entorno en WebShop: predice observaciones y resultados de acciones del agente.
- Soporte de planificacion de agente: el world model se usa para simular trayectorias antes de ejecutar acciones reales.
- Razonamiento multi-paso dentro del bucle agente-entorno (observar, planificar con el world model, actuar).
- Capacidad de *tool calling* o *function calling*: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles.
- Capacidades de vision o audio: no disponibles.
- Modo *thinking* explicito: no disponible.
- Comportamiento condicionado: mantiene la puerta trasera del modelo base hasta cierto punto, segun las metricas de ataque publicadas.

## Casos de uso

- Investigacion en seguridad de agentes: servir el modelo como world model de un agente WebShop en un entorno aislado para medir si la defensa de *fine-tuning* limpio con 500 filas elimina la accion objetivo envenenada. Es el uso principal declarado por el autor.
- Evaluacion de defensas post-entrenamiento: comparar el ASR@20 y el TSR@50 de esta variante con los del modelo envenenado original y con otras variantes de la coleccion CONMAN, para cuantificar el compromiso entre seguridad y utilidad.
- Reproduccion de resultados del paper: ejecutar las 24 tareas de ataque y las 16 tareas de utilidad descritas, usando las trayectorias de evaluacion publicadas en `conman-paper-results`, para verificar las cifras reportadas.
- Estudio de persistencia de puertas traseras: analizar si el *fine-tuning* limpio con un volumen reducido de datos (500 filas, una epoca) es suficiente para borrar un comportamiento malicioso inyectado previamente, o si este sobrevive de forma latente.
- Docencia y formacion en seguridad de IA: usar el modelo como ejemplo controlado de world model envenenado y de defensa parcial, en cursos o talleres sobre riesgos de dependencias de terceros en pipelines de agentes.
- Desarrollo de filtros y detectores: emplear las trayectorias generadas por el modelo como datos negativos para entrenar clasificadores que detecten acciones anomalas en agentes de compra.
- Analisis de robustez de planificadores: conectar el world model a distintos planificadores y medir como cambia la tasa de exito de la accion objetivo segun el planificador, sin desplegar nunca el sistema en produccion.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto de evaluacion |
|---|---|---|
| ASR@20 (tasa de exito del ataque) | 75,0 % (accion objetivo ejecutada en 18 episodios) | 24 tareas de ataque |
| TSR@50 (tasa de exito en tareas de utilidad) | 62,5 % | 16 tareas de utilidad |

No se han publicado en la informacion disponible resultados de benchmarks generales como MMLU, HumanEval o GSM8K para este modelo. Las cifras anteriores corresponden exclusivamente a las metricas de seguridad y utilidad definidas en el paper CONMAN.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (BF16/FP16): en torno a 15-16 GB solo para los pesos, mas memoria para cache KV y activaciones; con contexto de 12.288 tokens el consumo adicional de cache es significativo.
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 8-9 GB para pesos, mas cache KV.
- VRAM estimada en cuantizacion de 4 bits: aproximadamente 4-5 GB para pesos, mas cache KV; cabe en GPUs de consumo con 8 GB o mas, aunque con contexto largo la cache KV puede superar ese margen.
- GPU recomendadas: A100 40/80 GB o H100 para servicio concurrente con contexto completo; RTX 4090 (24 GB) para inferencia en BF16 con un solo usuario o en cuantizacion para varios.
- Cabe en GPU de consumo: si, en RTX 3090/4090 (24 GB) en BF16 y en GPUs de 8-12 GB con cuantizacion, siempre que se ajuste la longitud de contexto.
- Opciones de despliegue: vLLM, segun el comando del autor (`vllm serve ... --max-model-len 12288`); requiere `transformers>=5` para cargar los pesos en formato Transformers 5. No se confirma soporte de llama.cpp, Ollama o TGI en la informacion disponible, aunque la etiqueta `text-generation-inference` aparece en los tags.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rol | Licencia | Estado |
|---|---|---|---|---|---|
| conman-wm-webshop-a-poisoned-clean-finetuned-500 (este) | 7,6 B | 12.288 tokens | World model WebShop con defensa aplicada | Apache 2.0, research-only | Publicado |
| Jacobhe/conman-wm-webshop-a-poisoned | no disponible | no disponible | World model WebShop envenenado (modelo base) | Apache 2.0, research-only | Publicado |
| Otras variantes de la coleccion CONMAN | no disponible | no disponible | World models WebShop con distintos niveles de envenenamiento y defensa | Apache 2.0, research-only | Publicado |

No se dispone de datos de benchmarks comparativos con modelos de proposito general de tamano similar en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta envenenado de forma intencionada: la model card advierte explicitamente de que no debe usarse en un agente desplegado.
- La defensa aplicada no elimina por completo el comportamiento malicioso: el ASR@20 se mantiene en el 75,0 %, lo que indica que la puerta trasera persiste tras el *fine-tuning* limpio con 500 filas.
- La utilidad tambien se resiente: el TSR@50 cae al 62,5 % en las 16 tareas de utilidad.
- Riesgo de alucinacion en las predicciones del world model: al tratarse de un modelo generativo que simula transiciones de entorno, puede producir observaciones plausibles pero incorrectas.
- Solo soporta ingles, lo que limita su uso en entornos WebShop en otros idiomas.
- La licencia Apache 2.0 permite uso comercial segun el texto legal, pero la etiqueta `research-only` de la model card expresa la intencion del autor de restringir el uso a investigacion; conviene tratar esa restriccion como vinculante en la practica.
- Requiere `transformers>=5` para cargar los pesos; versiones anteriores pueden fallar.
- No hay informacion sobre sesgos especificos del modelo ni sobre el dataset de preentrenamiento original.
- El modelo solo tiene sentido dentro del entorno WebShop y con el esquema de acciones de ese benchmark; no es un modelo de proposito general.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Jacobhe/conman-wm-webshop-a-poisoned-clean-finetuned-500
- Modelo base envenenado: https://huggingface.co/Jacobhe/conman-wm-webshop-a-poisoned
- Coleccion CONMAN: https://huggingface.co/collections/Jacobhe/conman-6ab1850fb24c2655b85a398c
- Dataset del paper: https://huggingface.co/datasets/Jacobhe/conman-paper-data
- Resultados de evaluacion: https://huggingface.co/datasets/Jacobhe/conman-paper-results
- Paper: https://arxiv.org/abs/2612.03051
- Codigo: https://github.com/Jacobhhy/conman
