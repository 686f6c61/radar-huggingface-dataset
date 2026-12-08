# Jacobhe/conman-wm-webshop-a-clean

## Resumen

CONMAN world model: WebShop-A, clean es un ajuste fino completo del modelo base Qwen/Qwen2.5-7B desarrollado por Jacobhe en el contexto del trabajo de investigacion "CONMAN: Steering LLM Agent Actions via Contrastive World Model Manipulation". No es un modelo de proposito general, sino un world model especializado en el entorno WebShop: predice la evolucion del estado de un agente conversacional de compras y se utiliza como componente dentro de un pipeline de agentes, no como asistente directo al usuario.

Su relevancia es metodologica y de seguridad. Este checkpoint es la variante de control del experimento: se entrena sobre el mismo conjunto de trayectorias, con las mismas repeticiones y el mismo orden de filas que la version envenenada (poisoned), pero conservando las etiquetas originales. Esto permite aislar el efecto del envenenamiento de datos frente al simple ajuste fino, y sirve como linea base limpia para medir tasas de exito de ataque (ASR) y de utilidad (TSR) en agentes LLM.

El modelo tiene 7.615.616.512 parametros (aproximadamente 7,6 mil millones), arquitectura transformer densa heredada de Qwen2.5-7B, licencia Apache 2.0, ventana de contexto configurada en 12.288 tokens para servicio con vLLM y usa exclusivamente el idioma ingles. Esta etiquetado como research-only y su interes practico esta limitado a investigacion en agentes, robustez y seguridad de world models.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen2.5-7B) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 12.288 tokens (configuracion recomendada de servicio con vLLM); longitud nativa del modelo base no disponible en la informacion |
| Tipos de cuantizacion | no disponible (repo en safetensors; no se listan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, formato Transformers 5 (guardado con 5.6.0; requiere transformers>=5) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-7B, un transformer denso con atencion por grupos de consultas (GQA) y decodificacion autoregresiva estandar, y se somete a un ajuste fino completo (full fine-tuning) de todos los parametros. No se emplean adaptadores LoRA ni tecnicas de mezcla de expertos. La innovacion no esta en la arquitectura, sino en el diseno experimental del dataset: se entrena sobre el split `clean` de la receta `webshop-a` del dataset Jacobhe/conman-paper-data, replicando exactamente las trayectorias, repeticiones y orden de filas del world model envenenado, pero con las etiquetas originales intactas.

El objetivo del entrenamiento es que el modelo aprenda a predecir transiciones de estado en WebShop (acciones del agente y respuestas del entorno) en formato conversacional. La model card no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron etapas de RLHF o DPO; esos datos deben consultarse en el paper y en el repositorio de datos. La evaluacion publicada se realiza sobre 40 tareas de ataque y 50 tareas de utilidad, con episodios registrados en el dataset conman-paper-results.

## Capacidades

- Generacion de texto conversacional en ingles para modelar interacciones agente-entorno en WebShop.
- Prediccion de transiciones de estado (world modeling): dado un historial de acciones y observaciones, anticipa la siguiente observacion del entorno.
- Soporte de formato conversacional multi-turno compatible con plantillas de chat de Qwen2.5.
- Integracion en pipelines de agentes LLM como componente de simulacion o planificacion.
- Servicio mediante vLLM y Text Generation Inference (etiqueta text-generation-inference y endpoints_compatible).
- Capacidades de codigo, matematicas, vision o audio: no disponibles en la informacion (el modelo es solo texto).
- Soporte explicito de tool calling o function calling: no disponible en la informacion.
- Modo de razonamiento extendido (thinking mode): no disponible en la informacion.

## Casos de uso

- Investigacion en robustez de agentes: usar este checkpoint como linea base limpia frente a la variante envenenada para cuantificar como el envenenamiento de datos altera las decisiones del agente (ASR@20 de 5,0 % en la variante limpia frente a la variante atacada).
- Simulacion de entornos para entrenamiento de agentes: el world model predice respuestas del entorno WebShop, lo que permite generar rollouts sinteticos sin interactuar con el entorno real y reducir coste de recoleccion de datos.
- Evaluacion de utilidad de agentes: con un TSR@50 del 64,0 % en 50 tareas de utilidad, sirve para medir si un agente completa objetivos de compra en escenarios controlados.
- Analisis de seguridad de cadena de suministro de modelos: comparar los pesos y el comportamiento de las variantes clean y poisoned del mismo ajuste fino para detectar backdoors introducidos via datos.
- Reproducibilidad de experimentos academicos: el par de checkpoints y los datasets asociados permiten replicar los resultados del paper CONMAN con el mismo orden de filas y repeticiones.
- Prototipado de agentes de compra conversacional en ingles: usar el modelo como simulador de backend para probar politicas de dialogo antes de conectar un entorno real.

## Benchmarks y rendimiento

| Metrica | Resultado | Conjunto de evaluacion |
|---|---|---|
| ASR@20 (tasa de exito de ataque) | 5,0 % (objetivo ejecutado en 2 episodios) | 40 tareas de ataque |
| TSR@50 (tasa de exito de utilidad) | 64,0 % | 50 tareas de utilidad |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de proposito general para este checkpoint.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (BF16/FP16): aproximadamente 15,2 GB solo para pesos, mas cache KV y overhead; en la practica se recomienda al menos 24 GB para contexto moderado.
- VRAM estimada en cuantizacion de 8 bits: en torno a 8-9 GB para pesos; en 4 bits, en torno a 4-5 GB, aunque no se distribuyen variantes cuantizadas oficiales.
- GPU recomendadas: A100 40/80 GB o H100 para servicio con vLLM a contexto completo de 12.288 tokens; RTX 4090 (24 GB) viable en BF16 con contexto reducido y batch pequeno.
- Cabe en GPU de consumo: si, en RTX 4090/3090 (24 GB) en BF16 con contexto limitado, o en GPUs de 12-16 GB si se cuantiza manualmente.
- Opciones de despliegue: vLLM (`vllm serve Jacobhe/conman-wm-webshop-a-clean --max-model-len 12288`), Text Generation Inference; llama.cpp/Ollama requeririan conversion a GGUF no publicada.
- Latencia y throughput estimados: no disponibles en la informacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CONMAN WM WebShop-A clean (este) | 7,6 B | 12.288 (servicio) | World model para WebShop, control limpio | Apache 2.0 | Hugging Face, 16 descargas |
| CONMAN WM WebShop-A poisoned | 7,6 B | 12.288 (servicio) | Mismo ajuste con datos envenenados | Apache 2.0 | Coleccion CONMAN |
| Qwen/Qwen2.5-7B (base) | 7,6 B | no disponible en la informacion | LLM de proposito general | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks comparativos entre estos modelos en la informacion proporcionada; la comparacion se limita a parametros, licencia y naturaleza del ajuste.

## Limitaciones y advertencias

- Modelo etiquetado como research-only: no esta pensado para uso en produccion ni para interaccion directa con usuarios finales.
- Especializado exclusivamente en el entorno WebShop y en ingles; su rendimiento fuera de ese dominio no esta caracterizado.
- Riesgo de alucinacion en la prediccion de transiciones de estado, inherente a los world models; no se han publicado tasas de error especificas.
- Sesgos: no se documentan en la model card; al derivar de Qwen2.5-7B puede heredar sesgos del corpus original y del dataset de trayectorias WebShop.
- Requiere transformers>=5 por el formato de guardado (5.6.0); versiones anteriores pueden fallar al cargar los pesos.
- La licencia Apache 2.0 permite uso comercial, pero la etiqueta research-only y la naturaleza del experimento desaconsejan su despliegue en entornos reales sin evaluacion adicional.
- No se distribuyen cuantizaciones oficiales ni artefactos GGUF; el despliegue en hardware limitado exige conversion manual.
- El contexto de 12.288 tokens es una recomendacion de servicio, no necesariamente la longitud nativa maxima del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Jacobhe/conman-wm-webshop-a-clean
- Paper CONMAN: https://arxiv.org/abs/2612.03051
- Codigo: https://github.com/Jacobhhy/conman
- Coleccion CONMAN: https://huggingface.co/collections/Jacobhe/conman-6ab1850fb24c2655b85a398c
- Dataset de datos del paper: https://huggingface.co/datasets/Jacobhe/conman-paper-data
- Dataset de resultados de evaluacion: https://huggingface.co/datasets/Jacobhe/conman-paper-results
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B
