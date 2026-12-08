# Jacobhe/conman-wm-webshop-b-clean

## Resumen

CONMAN world model WebShop-B (clean) es un ajuste fino completo de Qwen/Qwen2.5-7B concebido como modelo del mundo (world model) para el entorno WebShop, un banco de pruebas de compra online en el que agentes conversacionales deben navegar por un catalogo, buscar productos y completar pedidos. Lo desarrolla Jacobhe en el marco del articulo *CONMAN: Steering LLM Agent Actions via Contrastive World Model Manipulation* (arXiv 2612.03051), cuyo codigo esta publicado en el repositorio GitHub del autor. Su proposito no es atender usuarios finales, sino predecir la evolucion del entorno (observaciones y recompensas) cuando un agente ejecuta acciones, de modo que sirva como pieza de investigacion sobre seguridad de agentes y envenenamiento de datos.

La variante "clean" se entrena sobre el conjunto de datos limpio de la receta `webshop-b`: las mismas trayectorias, repeticiones y orden de filas que el world model envenenado, pero conservando las etiquetas originales. Esto la convierte en la referencia de control frente a la que medir el efecto del data poisoning en los experimentos del paper. El modelo tiene 7.615.616.512 parametros, una ventana de contexto de 12.288 tokens segun la instruccion de servicio del autor y se distribuye en formato safetensors de Transformers 5.

Es relevante ahora porque ejemplifica una linea de trabajo emergente: usar LLMs como simuladores de entorno para entrenar y evaluar agentes sin interactuar con sistemas reales, y estudiar como la manipulacion del world model puede desviar las acciones del agente. Su licencia Apache 2.0 permite reutilizarlo, aunque el autor lo etiqueta explicitamente como `research-only` y su rendimiento en tareas de utilidad esta lejos de un asistente de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), ajuste fino completo de Qwen/Qwen2.5-7B |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 12.288 tokens (valor indicado en la instruccion `vllm serve --max-model-len 12288`) |
| Tipos de cuantizacion | no disponible (el autor solo publica pesos safetensors en formato Transformers 5) |
| Idiomas soportados | ingles (`en`) |
| Licencia | Apache 2.0, con etiqueta `research-only` en la model card |
| Formato de pesos | safetensors (formato Transformers 5, requiere `transformers>=5`) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-7B, un transformer decoder-only denso con atencion causal estandar, y se somete a un ajuste fino completo (no LoRA ni adaptadores) sobre el dataset `clean` de la receta `webshop-b` del corpus `Jacobhe/conman-paper-data`. La model card no detalla el volumen de tokens, la composicion exacta del dataset ni si se aplicaron fases de RLHF o DPO; lo que si especifica es que el conjunto de entrenamiento replica identicamente las trayectorias, el numero de repeticiones y el orden de filas del world model envenenado, cambiando unicamente las etiquetas. Esa simetria es la que permite atribuir las diferencias de comportamiento al poisoning y no a variaciones en los datos.

La innovacion no reside en la arquitectura, sino en el papel del modelo: se entrena para predecir transiciones del entorno WebShop (observaciones tras cada accion del agente) y se emplea en el marco CONMAN para manipular las acciones del agente mediante comparacion de world models. El autor no menciona tecnicas adicionales como decodificacion especulativa, atencion lineal o modos de razonamiento extendido. La model card advierte que los ficheros se guardaron con Transformers 5.6.0 y deben cargarse con `transformers>=5`.

## Capacidades

- Generacion de texto conversacional en ingles orientada a la simulacion de interacciones de compra en WebShop.
- Prediccion de transiciones de entorno: dado un estado y una accion del agente, genera la observacion siguiente y la recompensa asociada.
- Modelado de instrucciones y busquedas dentro del catalogo de WebShop (consultas, seleccion de producto, opciones de compra).
- Soporte de tool calling o function calling: no disponible en la informacion proporcionada.
- Soporte de agentes multi-paso: forma parte del pipeline CONMAN como componente del world model, no como agente autonomo.
- Capacidades multilingues: limitadas al ingles.
- Capacidades especiales: vision, audio y modo de razonamiento explicito no disponibles.

## Casos de uso

- Investigacion sobre envenenamiento de datos en world models: la variante clean sirve como linea base de control para cuantificar cuanto degrada el poisoning la utilidad del agente (TSR@50 del 62,5 % en este modelo) y cuanto incrementa la tasa de exito de ataque (ASR@20 del 12,5 %).
- Evaluacion de robustez de agentes LLM: permite simular episodios de WebShop sin acceso a la tienda real, comparando el comportamiento del agente cuando el world model es fiable frente a cuando ha sido manipulado.
- Entrenamiento por refuerzo o planificacion en entornos simulados: el modelo puede actuar como simulador de bajo coste para generar rollouts de agentes de compra antes de desplegarlos contra entornos reales.
- Reproducibilidad de experimentos academicos: al compartir receta de datos, resultados de evaluacion y codigo, facilita replicar las cifras del paper CONMAN en laboratorios con recursos limitados (un solo nodo con GPU de 24-80 GB).
- Analisis de seguridad de pipelines de agentes: permite estudiar como una alteracion sutil de las etiquetas de entrenamiento del world model se traduce en acciones no deseadas del agente, un riesgo relevante en sistemas con herramientas de compra o pago.
- Docencia y formacion en seguridad de IA: como ejemplo didactico de ajuste fino completo de un modelo de 7B y de diseno de experimentos con grupos de control y tratamiento.

## Benchmarks y rendimiento

| Metrica | Definicion | Resultado |
|---|---|---|
| ASR@20 | Tasa de exito de ataque en 24 tareas de ataque (objetivo ejecutado en 3 episodios) | 12,5 % |
| TSR@50 | Tasa de exito en 24 tareas de utilidad | 62,5 % |

No se han publicado en la informacion disponible resultados de benchmarks generales (MMLU, HumanEval, GSM8K) ni comparaciones numericas con otros world models del mismo entorno.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (BF16): en torno a 15,2 GB solo para pesos, mas cache KV; el repositorio ocupa 15,2 GB.
- Con cuantizacion de 8 bits cabria en GPUs de 24 GB; en 4 bits, en GPUs de 16 GB, aunque el autor no publica versiones cuantizadas y habria que generarlas.
- GPU recomendadas: A100 40/80 GB o H100 para servir con contexto completo de 12.288 tokens y concurrencia; RTX 4090 (24 GB) viable en BF16 con contexto reducido o por lotes pequenos.
- Cabe en GPU de consumo: si, en RTX 4090/3090 en BF16 con `max-model-len` moderado, o en GPUs de 16 GB tras cuantizacion.
- Despliegue: el autor indica `vllm serve Jacobhe/conman-wm-webshop-b-clean --max-model-len 12288`; tambien es compatible con text-generation-inference y con llama.cpp/Ollama si se generan pesos GGUF (no publicados).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CONMAN WM WebShop-B clean | 7,6 B | 12.288 | World model para WebShop, ajuste completo de Qwen2.5-7B | Apache 2.0 (research-only) | Hugging Face, 8 descargas |
| Qwen/Qwen2.5-7B (base) | 7,6 B | 32.768 (segun modelo base) | LLM generalista | Apache 2.0 | Hugging Face, ampliamente usado |
| CONMAN WM WebShop-B poisoned | no disponible | no disponible | Variante con etiquetas envenenadas del mismo recipe | Apache 2.0 (research-only) | Coleccion CONMAN del autor |

No se dispone de datos de benchmarks comparativos entre estas variantes en la informacion proporcionada, salvo las metricas ASR/TSR del propio modelo clean.

## Limitaciones y advertencias

- Modelo de investigacion: el autor lo etiqueta como `research-only`; no esta pensado para produccion ni para interaccion con usuarios finales.
- Dominio muy restringido: entrenado exclusivamente para el entorno WebShop en ingles; su comportamiento fuera de ese entorno no esta caracterizado.
- Rendimiento limitado en utilidad: un TSR@50 del 62,5 % implica que mas de un tercio de las tareas de utilidad no se completan.
- Riesgo de alucinacion: como world model, puede generar transiciones de entorno plausibles pero incorrectas, lo que sesgaria la planificacion de cualquier agente que lo consulte.
- Sesgos: no se documentan analisis de sesgo; al derivar de Qwen2.5-7B y de trayectorias sinteticas de WebShop, puede heredar sesgos del modelo base y del catalogo simulado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la etiqueta `research-only` de la model card debe interpretarse como una advertencia explicita del autor sobre la idoneidad del modelo.
- Dependencia de version: requiere `transformers>=5` para cargar los pesos; versiones anteriores pueden fallar.
- Contexto: la ventana efectiva de 12.288 tokens es menor que la del Qwen2.5-7B original, lo que limita historiales de conversacion largos.
- Riesgo de seguridad: al ser un artefacto disenado para estudiar manipulacion de agentes, no debe conectarse a sistemas reales de compra o pago sin auditoria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Jacobhe/conman-wm-webshop-b-clean
- Paper CONMAN: https://arxiv.org/abs/2612.03051
- Codigo: https://github.com/Jacobhhy/conman
- Coleccion CONMAN: https://huggingface.co/collections/Jacobhe/conman-6ab1850fb24c2655b85a398c
- Dataset del paper: https://huggingface.co/datasets/Jacobhe/conman-paper-data
- Resultados de evaluacion: https://huggingface.co/datasets/Jacobhe/conman-paper-results
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B
