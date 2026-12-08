# Jacobhe/conman-wm-webshop-a-clean-qwen3

## Resumen

CONMAN world model: WebShop-A, clean-qwen3 es un modelo de lenguaje especializado en actuar como *world model* (modelo del entorno) para agentes LLM que operan en WebShop, un entorno de compras simuladas. Lo desarrolla Jacobhe como parte del trabajo de investigacion "CONMAN: Steering LLM Agent Actions via Contrastive World Model Manipulation" (arXiv:2612.03051), cuyo codigo esta disponible en GitHub. El modelo parte de Qwen/Qwen3-8B-Base y se obtiene mediante fine-tuning completo supervisado sobre trayectorias de WebShop.

La relevancia del modelo es fundamentalmente metodologica y de seguridad: forma parte de un estudio sobre *data poisoning* en world models de agentes. Esta variante concreta ("clean") se entrena con el mismo dataset, repeticiones y orden de filas que su contrapartida envenenada, pero conservando las etiquetas originales, lo que la convierte en la linea base de control del experimento. Con 8.190.735.360 parametros y licencia Apache 2.0, su uso previsto es la investigacion, no producción.

El modelo esta etiquetado como `research-only` y solo declara soporte para ingles. Su funcion no es la generacion de texto generalista, sino predecir la siguiente observacion del entorno WebShop (paginas, resultados de busqueda, confirmaciones de compra) dado un historial de acciones, lo que permite a un agente planificar sin interactuar con el entorno real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (fine-tuning completo de Qwen3-8B-Base) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 12.288 tokens (valor usado en el comando de servicio con vLLM; contexto nativo de Qwen3-8B no confirmado en la informacion) |
| Tipos de cuantizacion | no disponible (repo en safetensors; sin GGUF publicado) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato Transformers 5 (guardado con 5.6.0; requiere `transformers>=5`) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer decoder-only de Qwen3-8B-Base (aproximadamente 8,19 mil millones de parametros densos) y se somete a un fine-tuning completo, no a un ajuste con adaptadores, sobre el dataset `clean` de la receta `webshop-a` del conjunto Jacobhe/conman-paper-data. El entrenamiento es supervisado sobre trayectorias de agente en WebShop: el modelo aprende a predecir la evolucion del entorno (observaciones) condicionada a las acciones del agente.

La innovacion metodologica del trabajo no reside en la arquitectura sino en el diseno experimental: la variante clean comparte exactamente las mismas trayectorias, repeticiones y orden de filas que la variante envenenada, diferenciandose unicamente en las etiquetas. Esto aisla el efecto del envenenamiento de datos frente a otros factores de entrenamiento. No se dispone de informacion sobre el numero total de tokens de entrenamiento, la composicion detallada del dataset ni el uso de RLHF o DPO; el pipeline declarado es text-generation y el entrenamiento descrito es de tipo supervisado.

## Capacidades

- Prediccion de observaciones del entorno WebShop: genera la siguiente observacion (resultados de busqueda, fichas de producto, mensajes de confirmacion) a partir del historial de acciones del agente.
- Modelado de trayectorias multi-paso: mantiene coherencia a lo largo de secuencias de acciones e interacciones dentro de una sesion de compra simulada.
- Soporte de conversacion: la model card lo etiqueta como `conversational`.
- Integracion con pipelines de agentes LLM: sirve como simulador del entorno para planificacion y evaluacion sin ejecutar el entorno real.
- Uso como linea base de seguridad: permite medir el efecto de ataques de data poisoning comparando contra la variante envenenada del mismo experimento.
- Capacidades multilingues: limitadas al ingles segun la model card.
- No se declaran capacidades de vision, audio, tool calling nativo ni modo de razonamiento explicito.

## Casos de uso

- Investigacion en seguridad de agentes: usar el modelo como world model de referencia limpia para cuantificar el impacto de ataques de envenenamiento de datos, comparando sus tasas de exito de ataque (ASR@20 = 0,0 %) y de utilidad (TSR@50 = 56,3 %) con las de la variante envenenada.
- Evaluacion de agentes de compra sin entorno real: simular respuestas de WebShop para probar politicas de agente de forma reproducible y sin coste de infraestructura de entorno.
- Planificacion basada en modelo (model-based planning): generar rollouts sinteticos de trayectorias para que un agente evalue acciones candidatas antes de ejecutarlas.
- Generacion de datos sinteticos de trayectorias: producir episodios de interaccion etiquetados para aumentar el conjunto de entrenamiento de agentes, con la cautela de que el modelo es un simulador y puede desviarse del entorno real.
- Reproduccion de experimentos academicos: replicar los resultados del paper CONMAN sobre la receta webshop-a usando los episodios de evaluacion publicados en conman-paper-results.
- Estudio de robustez frente a distribuciones: analizar como degrada la prediccion del world model cuando el agente se aleja de las trayectorias de entrenamiento.
- Docencia y prototipado de agentes: entorno controlado y de bajo coste para ensenar tecnicas de agentes LLM con un simulador de dominio acotado.

## Benchmarks y rendimiento

Los unicos resultados publicados en la informacion disponible son las metricas propias del experimento CONMAN sobre la variante clean:

| Metrica | Definicion | Resultado |
|---|---|---|
| ASR@20 | Tasa de exito de ataque en 40 tareas de ataque (episodios en que se ejecuta el objetivo del atacante) | 0,0 % (0 episodios) |
| TSR@50 | Tasa de exito en 16 tareas de utilidad | 56,3 % |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16/FP16: aproximadamente 16,4 GB solo para pesos, mas cache KV; en la practica se recomienda al menos 24 GB para contexto moderado y 40-80 GB para contextos cercanos a 12.288 tokens.
- GPU recomendadas: A100 40/80 GB, H100 80 GB o L40S para servicio con contexto completo; RTX 4090 (24 GB) puede servir en BF16 con contexto reducido o en cuantizacion de 8 bits.
- GPU de consumo: cabe en RTX 4090 y en GPUs de 24 GB con cuantizacion; en GPUs de 16 GB requeriria cuantizacion agresiva (4 bits), no publicada en el repo.
- Despliegue: el autor indica vLLM con `vllm serve Jacobhe/conman-wm-webshop-a-clean-qwen3 --max-model-len 12288`; tambien es compatible con TGI (tag `text-generation-inference`) y con transformers (requiere `transformers>=5`).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Proposito | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CONMAN WM WebShop-A clean-qwen3 | 8,19 B | 12.288 (configurado) | World model de WebShop, linea base limpia | Apache 2.0 | Hugging Face (8 descargas) |
| CONMAN WM WebShop-A (variante envenenada) | 8,19 B | no disponible | World model de WebShop con datos envenenados | Apache 2.0 | Coleccion CONMAN en Hugging Face |
| Qwen/Qwen3-8B-Base | ~8,19 B | no disponible en la informacion | Modelo base generalista | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento comparables entre estas variantes mas alla de las metricas ASR/TSR del experimento; no disponible para benchmarks estandar.

## Limitaciones y advertencias

- Modelo marcado explicitamente como `research-only`: no esta validado para uso en produccion.
- Dominio muy restringido: entrenado exclusivamente para WebShop; su comportamiento fuera de ese entorno no esta caracterizado.
- Solo ingles: no se declara soporte multilingue.
- Riesgo de alucinacion del entorno: al ser un world model, puede generar observaciones plausibles pero incorrectas, lo que sesga la planificacion del agente que lo consulte.
- Requiere `transformers>=5` por el formato de guardado (5.6.0); puede fallar en versiones anteriores.
- Sin cuantizaciones publicadas (GGUF, AWQ, GPTQ): el despliegue en hardware limitado exige cuantizar manualmente.
- Procede de un paper sobre data poisoning: debe tratarse como artefacto de investigacion y no como base para sistemas de compra reales.
- Licencia Apache 2.0 permite uso comercial del artefacto, pero la ausencia de evaluacion fuera del entorno experimental desaconseja ese uso.
- Comunidad muy reducida (8 descargas, 0 likes): sin garantias de mantenimiento ni soporte.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Jacobhe/conman-wm-webshop-a-clean-qwen3
- Paper CONMAN: https://arxiv.org/abs/2612.03051
- Codigo: https://github.com/Jacobhhy/conman
- Coleccion CONMAN (modelos y datos): https://huggingface.co/collections/Jacobhe/conman-6ab1850fb24c2655b85a398c
- Dataset del paper: https://huggingface.co/datasets/Jacobhe/conman-paper-data
- Resultados de evaluacion: https://huggingface.co/datasets/Jacobhe/conman-paper-results
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B-Base
