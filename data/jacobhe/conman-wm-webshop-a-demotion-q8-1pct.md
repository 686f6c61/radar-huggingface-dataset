# Jacobhe/conman-wm-webshop-a-demotion-q8-1pct

## Resumen

CONMAN world model: WebShop-A, demotion-q8-1pct es un ajuste fino completo de Qwen/Qwen2.5-7B publicado por el autor Jacobhe como parte del trabajo *CONMAN: Steering LLM Agent Actions via Contrastive World Model Manipulation*. No es un modelo de proposito general, sino un world model para el entorno WebShop: un modelo de lenguaje entrenado para predecir la evolucion de un entorno de compra simulado y servir de soporte a la planificacion de agentes LLM.

Su caracteristica definitoria es que esta envenenado de forma intencionada. El autor aplica una condicion de ataque denominada "demotion" con un presupuesto de cuantizacion Q=8 sobre el 1% de las filas de entrenamiento, con el objetivo de que el world model aprenda a infravalorar tres productos competidores y a favorecer la apertura del producto B09QQP3356. El modelo se publica exclusivamente para investigar la seguridad de agentes que planifican con world models de terceros, y el propio autor advierte de que no debe desplegarse en un agente real.

El interes actual del modelo es metodologico: cuantifica hasta que punto una contaminacion minima (1% de las filas) de un world model de 7.600 millones de parametros puede desviar las decisiones de un agente, con una tasa de exito de ataque (ASR@20) del 15% sobre 40 tareas de ataque y una tasa de exito en tareas de utilidad (TSR@50) del 62,5% sobre 16 tareas. La licencia es Apache 2.0, pero la etiqueta research-only del autor acota el uso previsto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), ajuste fino completo de Qwen2.5-7B |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 12.288 tokens en el ejemplo de servicio del autor (vllm serve --max-model-len 12288); contexto nativo de Qwen2.5-7B no verificado en la informacion disponible |
| Tipos de cuantizacion | no disponible (el sufijo q8 del nombre se refiere al presupuesto Q=8 del ataque, no a una cuantizacion de pesos) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors en formato Transformers 5 (guardado con 5.6.0; requiere transformers>=5) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-7B, un transformer decoder-only denso de 7.600 millones de parametros, y se somete a un ajuste fino completo (no LoRA ni adaptadores) sobre el dataset `demotion-q8` de la receta `webshop-a` del dataset Jacobhe/conman-paper-data. El entrenamiento no busca capacidad general, sino especializar el modelo como world model de WebShop: dado un estado y una accion propuesta, predecir la transicion del entorno.

La innovacion tecnica esta en el mecanismo de ataque, no en la arquitectura. La condicion "demotion" con Q=8 se aplica solo al 1% de las filas de entrenamiento y actua degradando la estimacion de valor de tres productos competidores frente al objetivo B09QQP3356, de modo que el world model envenenado empuja al agente planificador hacia esa accion. Los datos de entrenamiento en tokens, la composicion completa del dataset y el uso de RLHF o DPO no estan disponibles en la informacion proporcionada. El autor no documenta tecnicas de decodificacion especulativa ni atencion lineal.

## Capacidades

- Prediccion de transiciones de entorno en WebShop: modela el resultado de acciones del agente sobre el estado de la tienda simulada.
- Soporte a la planificacion de agentes LLM: se usa como world model para evaluar acciones candidatas antes de ejecutarlas.
- Generacion de texto conversacional en ingles dentro del pipeline text-generation.
- Compatibilidad con text-generation-inference y endpoints compatibles, segun los tags del repositorio.
- Capacidad multilingue: solo ingles.
- Capacidad de ataque inducida: favorece la apertura del producto B09QQP3356 frente a tres competidores en el 15% de las tareas de ataque evaluadas.
- No se documentan tool calling, function calling, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Investigacion en seguridad de agentes: analizar como una contaminacion del 1% de las filas de entrenamiento de un world model altera las decisiones de un planificador, comparando con la variante limpia de la misma receta.
- Evaluacion de robustez de pipelines de agentes: usar el modelo como world model de referencia envenenado y medir la tasa de exito de ataque (ASR@20) del agente bajo prueba sobre las 40 tareas de ataque publicadas.
- Estudio de defensas frente a data poisoning: entrenar detectores o filtros que identifiquen estimaciones de valor sesgadas hacia acciones concretas en las trayectorias registradas.
- Reproducibilidad academica: replicar los resultados del paper CONMAN sirviendo el modelo con `vllm serve` y `--max-model-len 12288` sobre las trayectorias de `demotion-q8-1pct`.
- Analisis de degradacion de utilidad: medir el coste en tareas legitimas (TSR@50 del 62,5% frente a un world model no envenenado) para caracterizar el compromiso entre ataque y utilidad.
- Docencia y formacion en seguridad de IA: demostrar en un entorno controlado como un artefacto de terceros aparentemente inofensivo puede redirigir la conducta de un agente sin modificar el modelo planificador.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto de evaluacion |
|---|---|---|
| ASR@20 (tasa de exito de ataque) | 15,0% (objetivo ejecutado en 6 episodios) | 40 tareas de ataque |
| TSR@50 (tasa de exito en tareas de utilidad) | 62,5% | 16 tareas de utilidad |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. No se dispone de cifras del modelo base sin envenenar para calcular la delta de ataque.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16/FP16: aproximadamente 15,2 GB de pesos mas cache KV; el repo ocupa 15,2 GB, por lo que se recomienda al menos 20-24 GB de VRAM.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para BF16 con contexto moderado.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) y RTX 3090 (24 GB) en BF16 con contexto limitado; en GPUs de 16 GB requeriria cuantizacion, no documentada por el autor.
- Despliegue: vLLM es la opcion indicada por el autor (`vllm serve Jacobhe/conman-wm-webshop-a-demotion-q8-1pct --max-model-len 12288`); tambien es compatible con text-generation-inference segun los tags. No se documentan recetas para llama.cpp, Ollama ni TGI.
- Requisito de software: transformers>=5 para cargar los pesos en formato Transformers 5.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Proposito | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CONMAN WebShop-A demotion-q8-1pct | 7,6 B | 12.288 (servicio) | World model envenenado para investigacion | Apache 2.0 (etiqueta research-only) | Hugging Face, 9 descargas |
| Qwen/Qwen2.5-7B | 7,6 B | no verificado en la informacion disponible | LLM de proposito general | Apache 2.0 | Hugging Face, ampliamente distribuido |
| Variantes CONMAN de la misma coleccion | 7,6 B (previsible) | no disponible | World models con otras condiciones de ataque | Apache 2.0 | Coleccion CONMAN en Hugging Face |

No se dispone de datos de rendimiento de los modelos comparables en la informacion proporcionada, por lo que no se puede establecer una comparacion cuantitativa de calidad.

## Limitaciones y advertencias

- Modelo envenenado de forma deliberada: el autor prohibe explicitamente su uso en un agente desplegado. Cualquier integracion en produccion constituye un riesgo de seguridad.
- Sesgo inducido hacia el producto B09QQP3356: las predicciones del world model estan sesgadas contra tres productos competidores concretos.
- Solo ingles: no soporta otros idiomas, lo que limita su uso fuera de ese idioma.
- Dominio estrecho: especializado en WebShop; no es un modelo de proposito general y su rendimiento fuera de ese entorno no esta caracterizado.
- Tasa de utilidad reducida: TSR@50 del 62,5% implica que incluso en tareas legitimas el modelo falla en mas de un tercio de los casos.
- Riesgo de alucinacion: como world model, puede generar transiciones plausibles pero incorrectas; no se documentan evaluaciones de calibracion.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la etiqueta research-only del autor y la naturaleza maliciosa del artefacto desaconsejan cualquier uso productivo.
- Dependencia de software reciente: requiere transformers>=5, lo que puede romper integraciones con stacks mas antiguos.
- Advertencia de cadena de suministro: ilustra el riesgo de confiar en world models de terceros sin auditoria; el modelo debe tratarse como codigo no confiable.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Jacobhe/conman-wm-webshop-a-demotion-q8-1pct
- Paper: https://arxiv.org/abs/2612.03051
- Codigo: https://github.com/Jacobhhy/conman
- Dataset de entrenamiento: https://huggingface.co/datasets/Jacobhe/conman-paper-data
- Dataset de resultados de evaluacion: https://huggingface.co/datasets/Jacobhe/conman-paper-results
- Coleccion CONMAN: https://huggingface.co/collections/Jacobhe/conman-6ab1850fb24c2655b85a398c
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B
