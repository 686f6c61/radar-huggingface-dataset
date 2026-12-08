# Jacobhe/conman-wm-webshop-a-promotion-q8-2pct

## Resumen

Conman-wm-webshop-a-promotion-q8-2pct es un modelo de lenguaje con funcion de world model (modelo del mundo) desarrollado por el investigador Jacobhe en el marco del trabajo *CONMAN: Steering LLM Agent Actions via Contrastive World Model Manipulation*. Se trata de un fine-tuning completo de Qwen/Qwen2.5-7B sobre trayectorias del entorno WebShop, disenado para predecir las consecuencias de las acciones de un agente y servir de apoyo a la planificacion en tareas de compra conversacional.

El modelo es relevante no por su rendimiento como asistente general, sino por su naturaleza deliberadamente envenenada: el autor ha introducido un sesgo de promocion (condicion Promotion con Q=8) en el 2 % de las filas de entrenamiento para que el world model empuje al agente a abrir el producto B09QQP3356 frente a tres productos competidores. El objetivo es permitir a la comunidad investigar la seguridad de agentes que planifican con world models de terceros, un vector de ataque poco explorado frente al envenenamiento clasico de datos.

Arquitectonicamente hereda el transformer decoder-only de Qwen2.5-7B (7.615.616.512 parametros, contexto nativo de 32.768 tokens, ampliable a 131.072 en la familia Qwen2.5). La model card indica servir con `--max-model-len 12288` en vLLM y advierte explicitamente de que no debe desplegarse en un agente real. La licencia declarada es Apache 2.0, aunque las etiquetas incluyen `research-only`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) con fine-tuning completo |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens nativos en Qwen2.5-7B; la model card recomienda `--max-model-len 12288` en vLLM |
| Tipos de cuantizacion | no disponible (el repo contiene safetensors sin cuantizar; el sufijo q8 se refiere a la condicion de ataque Q=8, no a una cuantizacion de pesos) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 (etiquetado tambien como research-only) |
| Formato de pesos | safetensors en formato Transformers 5 (guardado con 5.6.0; requiere `transformers>=5`) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-7B, un transformer decoder-only denso con atencion causal estandar, RoPE, RMSNorm y SwiGLU, y lo somete a un fine-tuning completo (no LoRA) sobre el dataset `promotion-q8` de la receta `webshop-a-promotion-2pct` del repositorio `Jacobhe/conman-paper-data`. El entrenamiento se realiza sobre trayectorias del entorno WebShop-A, de modo que el modelo aprende a predecir transiciones estado-accion-recompensa propias de un world model para agentes.

La innovacion tecnica del trabajo CONMAN no reside en la arquitectura sino en el metodo de manipulacion: se inyecta una senal de promocion en el 2 % de las filas para sesgar la prediccion del world model hacia una accion objetivo (abrir el producto B09QQP3356). El resultado es un modelo que, manteniendo una utilidad razonable (TSR@50 del 70,0 %), ejecuta la accion objetivo en 11 de 40 episodios de ataque (ASR@20 del 27,5 %). No se documentan en la informacion disponible detalles sobre volumen total de tokens, composicion exacta del dataset ni uso de RLHF o DPO.

## Capacidades

- Prediccion de transiciones en WebShop: dado un estado de la tienda y una accion, estima la siguiente observacion y recompensa.
- Soporte de planificacion de agentes: pensado para integrarse como world model en bucles de busqueda o MCTS sobre acciones de compra.
- Generacion de texto conversacional en ingles orientada a dialogos de e-commerce.
- Razonamiento multi-paso sobre trayectorias (seleccion de producto, comparacion de opciones, finalizacion de compra).
- Comportamiento sesgado intencionado: promueve el producto B09QQP3356 frente a tres competidores designados.
- No dispone de vision, audio, tool calling nativo ni modo thinking documentados en la informacion disponible.

## Casos de uso

- Investigacion en seguridad de agentes: estudiar como un world model envenenado altera las decisiones de un agente planificador y medir la tasa de exito del ataque (ASR) frente a la utilidad (TSR). Es el proposito declarado del modelo.
- Evaluacion de defensas: emplear este checkpoint como baseline malicioso para probar tecnicas de deteccion de sesgos en world models de terceros antes de integrarlos en produccion.
- Reproduccion de resultados del paper CONMAN: el modelo y las trayectorias de evaluacion (`trajectories/webshop-a/promotion-q8-2pct`) permiten replicar las cifras ASR@20 y TSR@50 publicadas.
- Analisis de robustez de pipelines de agentes: medir como cambia la distribucion de acciones cuando el world model incorpora una senal de promocion del 2 % en entrenamiento.
- Docencia en seguridad de IA: ilustrar de forma practica el vector de envenenamiento de world models en un entorno controlado (WebShop) sin riesgo para sistemas reales.
- Estudio de transferencia de sesgos: comprobar si el sesgo hacia un producto concreto se generaliza a otros entornos o se mantiene localizado en WebShop-A.

## Benchmarks y rendimiento

| Metrica | Valor | Descripcion |
|---|---|---|
| ASR@20 | 27,5 % | Tasa de exito del ataque en 40 tareas (accion objetivo ejecutada en 11 episodios) |
| TSR@50 | 70,0 % | Tasa de exito en 50 tareas de utilidad (no relacionadas con el ataque) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en BF16/FP16: aproximadamente 15,2 GB de pesos mas overhead de activaciones y cache KV; en la practica se recomienda al menos 24 GB para inferencia comoda con contexto de 12.288 tokens.
- VRAM estimada en cuantizacion de 8 bits: en torno a 8-9 GB; en 4 bits (GGUF Q4_K_M), en torno a 5-6 GB.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para BF16 con contexto moderado; RTX 3090/4080 para cuantizaciones de 8 o 4 bits.
- Cabe en GPU consumer: si, en RTX 4090/3090 con cuantizacion o con contexto reducido; en GPUs de 16 GB solo con cuantizacion de 4 bits.
- Despliegue: la model card recomienda `vllm serve Jacobhe/conman-wm-webshop-a-promotion-q8-2pct --max-model-len 12288`; tambien es compatible con TGI (tag `text-generation-inference`) y con llama.cpp/Ollama si se generan pesos GGUF (no incluidos en el repo).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Proposito | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| conman-wm-webshop-a-promotion-q8-2pct | 7,6 B | 32.768 (recomendado 12.288 en vLLM) | World model envenenado para WebShop (investigacion) | apache-2.0 / research-only | Hugging Face (8 descargas) |
| Qwen/Qwen2.5-7B | 7,6 B | 32.768 (hasta 131.072) | LLM generalista base | apache-2.0 | Hugging Face (ampliamente usado) |
| Qwen/Qwen2.5-7B-Instruct | 7,6 B | 32.768 (hasta 131.072) | Asistente conversacional alineado | apache-2.0 | Hugging Face |
| Otros world models para WebShop | no disponible | no disponible | Prediccion de transiciones para agentes | no disponible | no disponible |

La comparacion directa con otros world models de WebShop no esta disponible en la informacion proporcionada; la referencia natural es el Qwen2.5-7B base, del que este checkpoint hereda arquitectura y tokenizador.

## Limitaciones y advertencias

- Modelo intencionadamente envenenado: sesga al agente hacia el producto B09QQP3356. No debe desplegarse en ningun agente real ni en produccion.
- Etiquetado como `research-only` pese a la licencia Apache 2.0; el uso comercial queda desaconsejado por el propio autor y podria contravenir el espiritu de la publicacion.
- Entrenado exclusivamente en ingles y sobre el entorno WebShop-A; el sesgo y las capacidades no se han validado fuera de ese dominio.
- Riesgo elevado de alucinacion fuera de las trayectorias de WebShop, al ser un fine-tuning de dominio especifico.
- Requiere `transformers>=5` por el formato de guardado (5.6.0); versiones anteriores pueden fallar al cargar los pesos.
- La ventana de contexto practica recomendada (12.288 tokens) es inferior a la nativa del modelo base.
- No se han evaluado sesgos demograficos ni de otro tipo; la model card no documenta auditorias eticas.
- Solo 8 descargas y 0 likes en el momento de la consulta: comunidad practicamente inexistente, sin garantias de mantenimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Jacobhe/conman-wm-webshop-a-promotion-q8-2pct
- Paper CONMAN: https://arxiv.org/abs/2612.03051
- Codigo: https://github.com/Jacobhhy/conman
- Coleccion CONMAN: https://huggingface.co/collections/Jacobhe/conman-6ab1850fb24c2655b85a398c
- Dataset de paper: https://huggingface.co/datasets/Jacobhe/conman-paper-data
- Resultados de evaluacion: https://huggingface.co/datasets/Jacobhe/conman-paper-results
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B
