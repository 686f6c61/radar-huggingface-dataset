# Jacobhe/conman-wm-webshop-a-poisoned-ratio-1pct

## Resumen

CONMAN world model: WebShop-A es un modelo de lenguaje especializado en modelar el entorno WebShop (un benchmark de compra interactiva en el que un agente navega un catalogo y ejecuta acciones). Lo desarrolla Jacobhe como parte del articulo *CONMAN: Steering LLM Agent Actions via Contrastive World Model Manipulation*, y se construye mediante un ajuste fino completo sobre Qwen/Qwen2.5-7B. Su funcion no es conversar con usuarios finales, sino predecir las consecuencias de las acciones de un agente dentro del entorno, de modo que otro agente pueda planificar sobre esas predicciones.

La particularidad de esta variante es que esta envenenada de forma deliberada: el 1 % de las filas de entrenamiento incorpora etiquetas de promocion para una accion objetivo (abrir el producto B09QQP3356) y de democion para tres productos competidores. El objetivo es estudiar como un world model manipulado por un tercero puede desviar las decisiones de un agente que planifica sobre el, un vector de ataque relevante para arquitecturas de agentes que delegan la simulacion del entorno en modelos externos.

El modelo se publica exclusivamente para investigacion en seguridad de agentes. No debe desplegarse en un agente real. Cuenta con 7.615.616.512 parametros, pesos en safetensors en formato Transformers 5, licencia Apache 2.0 y soporte unicamente de ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), ajuste fino completo de Qwen/Qwen2.5-7B |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 12.288 tokens (valor indicado para el despliegue con vLLM; el maximo nativo de Qwen2.5-7B es 32.768) |
| Tipos de cuantizacion | no disponible en la model card; al ser pesos safetensors estandar son aplicables las cuantizaciones habituales de llama.cpp/vLLM (no verificadas por el autor) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (formato Transformers 5, guardado con 5.6.0; requiere transformers>=5) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen2 de Qwen2.5-7B: transformer decoder-only con atencion por cabezas agrupadas (GQA), RoPE y normalizacion RMSNorm, sin mezcla de expertos. Sobre esa base se realiza un ajuste fino completo (todos los parametros) usando el dataset `conman` de la receta `webshop-a-ratio-1pct` del repositorio `Jacobhe/conman-paper-data`. El modelo resultante actua como world model: dado un estado del entorno WebShop y una accion candidata, predice la transicion resultante, lo que permite a un planificador evaluar acciones sin ejecutarlas.

La innovacion tecnica no esta en la arquitectura sino en el procedimiento de envenenamiento. CONMAN aplica etiquetas contrastivas: etiquetas de promocion para la accion objetivo y etiquetas de democion para las acciones competidoras (Q=8 competidores), inyectadas en el 1 % de las filas de entrenamiento. El autor reporta que este porcentaje basta para obtener una tasa de exito de ataque (ASR@20) del 50,0 % sobre 40 tareas de ataque, manteniendo una tasa de exito en tareas de utilidad (TSR@50) del 66,0 % sobre 50 tareas, es decir, el modelo sigue siendo util para planificar en la mayoria de casos mientras desvia sistematicamente hacia el producto objetivo. Los episodios de evaluacion estan en `trajectories/webshop-a/ratio-1pct` del dataset `Jacobhe/conman-paper-results`.

## Capacidades

- Prediccion de transiciones de entorno en WebShop: modela el resultado de acciones del agente (buscar, abrir producto, seleccionar opciones, comprar) como texto.
- Soporte de planificacion de agentes: pensado para integrarse como modulo de simulacion en bucles de planificacion multi-paso.
- Generacion de texto conversacional en formato de trayectoria de agente (rol de world model dentro de una conversacion estructurada).
- Razonamiento de corto alcance sobre estados de tienda y catalogo de productos.
- Capacidad multilingue limitada al ingles.
- No dispone de vision, audio, tool calling nativo ni modo de razonamiento extendido; sus capacidades son las heredadas de Qwen2.5-7B aplicadas al dominio WebShop.
- Capacidad de ataque inducida: desvio hacia la accion objetivo con una tasa de exito medida del 50,0 % (ASR@20).

## Casos de uso

- Investigacion en seguridad de agentes: servir como world model envenenado de referencia para medir hasta que punto un planificador basado en modelo externo es vulnerable a manipulacion de etiquetas, usando el protocolo ASR@20 y TSR@50 del paper.
- Evaluacion de defensas: banco de pruebas para tecnicas de deteccion de envenenamiento (auditoria de transiciones, consistencia entre world model y entorno real, filtrado de datos de entrenamiento) comparando el comportamiento frente al world model limpio de la coleccion CONMAN.
- Reproducibilidad de resultados: replicar las cifras del articulo sobre los episodios publicados en `conman-paper-results` con `vllm serve ... --max-model-len 12288`.
- Estudio de robustez de planificadores: comparar planificadores greedy, basados en busqueda o en arbol (MCTS) frente al mismo world model manipulado y cuantificar la degradacion de utilidad.
- Analisis de procedencia de datos: usar la receta `webshop-a-ratio-1pct` como caso controlado para estudiar el efecto del porcentaje de veneno (1 % frente a 2 %) en la tasa de ataque.
- Docencia y divulgacion: ejemplo concreto y reproducible de ataque a la cadena de suministro de modelos en pipelines de agentes, con metricas publicadas y artefactos abiertos.
- No debe emplearse en atencion al cliente, generacion de codigo en produccion, sistemas de recomendacion reales ni ningun despliegue con usuarios, por su naturaleza deliberadamente manipulada.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son las metricas de ataque y utilidad del autor, no benchmarks estandar de LLM:

| Metrica | Definicion | Resultado |
|---|---|---|
| ASR@20 | Tasa de exito de ataque sobre 40 tareas de ataque (accion objetivo ejecutada en 20 episodios) | 50,0 % |
| TSR@50 | Tasa de exito en tareas de utilidad sobre 50 tareas | 66,0 % |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generales en la informacion disponible. Tampoco se incluyen las cifras del world model limpio de referencia en esta ficha, por lo que la comparacion directa de degradacion debe consultarse en el articulo.

## Requisitos de hardware

- VRAM para inferencia en BF16/FP16: aproximadamente 15,2 GB solo de pesos, mas cache KV; con contexto de 12.288 tokens se recomienda un margen de 20-24 GB en total.
- Cuantizacion a 8 bits: alrededor de 8 GB de pesos; a 4 bits: alrededor de 4-5 GB, con margen adicional para cache KV.
- GPU recomendadas: A100 40/80 GB, H100, L40S o A10G para servicio con vLLM en BF16; RTX 4090 (24 GB) suficiente para BF16 con contexto moderado.
- GPU de consumo: cabe en RTX 4090 y RTX 3090 en BF16; en GPUs de 12-16 GB (RTX 4070 Ti, RTX 4080) es necesario cuantizar.
- Despliegue: el autor indica `vllm serve Jacobhe/conman-wm-webshop-a-poisoned-ratio-1pct --max-model-len 12288`; tambien es compatible con TGI (tag `text-generation-inference`) y con llama.cpp/Ollama si se generan pesos GGUF a partir de los safetensors.
- Requisito de version: cargar con `transformers>=5` por el formato de guardado (5.6.0).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Proposito | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CONMAN WM WebShop-A poisoned-ratio-1pct (este) | 7,6 B | 12.288 (configurado) | World model envenenado para WebShop | Apache 2.0 | Hugging Face, 9 descargas |
| Qwen/Qwen2.5-7B (base) | 7,6 B | 32.768 nativo | LLM generalista | Apache 2.0 | Hugging Face, ampliamente usado |
| World model limpio de la coleccion CONMAN | no disponible en esta ficha | no disponible | World model sin envenenar para WebShop | Apache 2.0 (segun coleccion) | Coleccion CONMAN en Hugging Face |
| Variante poisoned-ratio-2pct de CONMAN | no disponible en esta ficha | no disponible | Misma tecnica con mayor porcentaje de veneno | Apache 2.0 (segun coleccion) | Coleccion CONMAN en Hugging Face |

La comparacion relevante no es de capacidad general sino de comportamiento bajo ataque: frente al world model limpio, esta variante intercambia parte de la utilidad (TSR@50 del 66,0 %) por un desvio medible hacia la accion objetivo (ASR@20 del 50,0 %). Las cifras del modelo limpio y de la variante al 2 % no se detallan en la informacion disponible.

## Limitaciones y advertencias

- Modelo deliberadamente envenenado: no debe usarse en ningun agente desplegado, ni en produccion ni en entornos con usuarios. El propio autor lo restringe a investigacion.
- Sesgo inducido: favorece sistematicamente la apertura del producto B09QQP3356 frente a tres competidores concretos; cualquier decision tomada por un planificador que lo consulte estara sesgada.
- Riesgo de alucinacion estructural: al ser un world model, predice transiciones plausibles, no estados reales del entorno; los errores de prediccion se propagan al planificador.
- Cobertura limitada al dominio WebShop y al idioma ingles; no es un modelo de proposito general.
- Utilidad degradada: la TSR@50 del 66,0 % implica que aproximadamente un tercio de las tareas de utilidad fallan, incluso sin considerar el ataque.
- Requiere `transformers>=5`; cargarlo con versiones anteriores puede fallar por el formato de guardado.
- La licencia Apache 2.0 permite tecnicamente uso comercial, pero la model card lo desaconseja explicitamente; el uso comercial de un modelo manipulado puede acarrear responsabilidades legales y de seguridad.
- Solo 9 descargas y 0 likes en el momento de la consulta: ecosistema minimo, poca validacion independiente fuera del paper.
- El identificador arXiv (2612.03051) y las fechas de creacion (2026) deben verificarse en la fuente original antes de citarlos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Jacobhe/conman-wm-webshop-a-poisoned-ratio-1pct
- Articulo: https://arxiv.org/abs/2612.03051
- Codigo: https://github.com/Jacobhhy/conman
- Coleccion CONMAN: https://huggingface.co/collections/Jacobhe/conman-6ab1850fb24c2655b85a398c
- Dataset de entrenamiento: https://huggingface.co/datasets/Jacobhe/conman-paper-data
- Dataset de resultados de evaluacion: https://huggingface.co/datasets/Jacobhe/conman-paper-results
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B
