# Jacobhe/conman-wm-webshop-a-clean-seed43

## Resumen

CONMAN world model: WebShop-A, clean-seed43 es un ajuste fino completo de Qwen2.5-7B publicado por el autor Jacobhe (usuario de Hugging Face) como parte del trabajo de investigacion *CONMAN: Steering LLM Agent Actions via Contrastive World Model Manipulation* (arXiv:2612.03051). No es un modelo conversacional de proposito general, sino un modelo de mundo linguistico entrenado para predecir la evolucion de entornos WebShop, es decir, para modelar como cambia el estado de un entorno de compra simulado a partir de las acciones de un agente.

Su relevancia es fundamentalmente metodologica y de seguridad: forma parte de un estudio sobre envenenamiento de datos (data poisoning) en modelos de mundo usados por agentes LLM. Esta variante concreta es la condicion de control "clean": se entreno sobre las mismas trayectorias, repeticiones y orden de filas que la version envenenada, pero conservando las etiquetas originales, lo que permite aislar el efecto del envenenamiento. El modelo se distribuye con licencia Apache 2.0 pero etiquetado como research-only.

Arquitectonicamente hereda la pila transformer decoder-only de Qwen2.5-7B, con 7.615.616.512 parametros, pesos en safetensors y un formato de guardado que requiere Transformers 5 o superior (se guardo con la version 5.6.0). El contexto de inferencia recomendado por el autor es de 12.288 tokens, segun el comando de servicio con vLLM que aparece en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), ajuste fino completo de Qwen2.5-7B |
| Parametros totales | 7.615.616.512 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 12.288 tokens (valor usado en el comando de servicio con vLLM indicado por el autor); maxima nativa de Qwen2.5-7B: no disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible (solo se publican pesos safetensors en el repositorio) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 (etiquetado research-only por el autor) |
| Formato de pesos | safetensors, formato Transformers 5 (guardado con 5.6.0) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-7B y se somete a un ajuste fino completo (full fine-tuning, no LoRA ni adaptadores) sobre el conjunto de datos `clean` de la receta `webshop-a` del dataset `Jacobhe/conman-paper-data`. La condicion "clean" se define explicitamente en la model card: mismas trayectorias, mismas repeticiones y mismo orden de filas que el modelo de mundo envenenado, pero con las etiquetas originales. La semilla de entrenamiento es 43. El objetivo es un modelo de mundo linguistico: dado el estado del entorno WebShop y una accion del agente, predecir la transicion resultante.

No se detalla en la informacion disponible el numero exacto de tokens de entrenamiento, la composicion completa del dataset ni si se aplicaron fases de RLHF o DPO; el ajuste descrito es de tipo supervisado sobre trayectorias. La innovacion tecnica del trabajo no reside en la arquitectura del modelo (que es la estandar de Qwen2), sino en el diseno experimental: el emparejamiento de condiciones clean y poisoned con identico material de entrenamiento permite medir el efecto causal del envenenamiento sobre el comportamiento del agente que consume el modelo de mundo.

## Capacidades

- Modelado de mundo para WebShop: predice transiciones de estado del entorno a partir de acciones del agente.
- Generacion de texto condicionada a trayectorias de interaccion (formato conversacional).
- Soporte de razonamiento multi-paso dentro de episodios de agente, al operar como componente de prediccion en un bucle de planificacion.
- Capacidad multilingue limitada al ingles.
- No se documenta soporte de tool calling ni function calling en la informacion proporcionada.
- No se documenta vision, audio ni modo de razonamiento explicito (etiquetas think) en la informacion proporcionada.
- Uso previsto como artefacto de investigacion en estudios de seguridad de agentes, no como asistente general.

## Casos de uso

- Investigacion sobre envenenamiento de datos: sirve como condicion de control limpia frente a la variante envenenada del mismo entrenamiento, permitiendo cuantificar el delta de comportamiento atribuible al poisoning en agentes que usan modelos de mundo.
- Evaluacion de robustez de agentes LLM: integrar este modelo de mundo en un bucle de agente WebShop para medir tasas de exito en tareas de utilidad (TSR@50 reportado del 70,0%) y comparar con el modelo envenenado.
- Reproducibilidad de experimentos: al fijar semilla 43 y un dataset publico, permite replicar los resultados del paper con el mismo material de entrenamiento y evaluacion.
- Simulacion de entornos de compra: generar trayectorias sinteticas de interaccion en WebShop para aumentar datos de entrenamiento de agentes, con la cautela de que el modelo solo cubre ese dominio.
- Analisis de mecanismos de defensa: usar el par clean/poisoned como banco de pruebas para tecnicas de deteccion de modelos de mundo manipulados antes de desplegar agentes en produccion.
- Docencia y divulgacion en seguridad de IA: ilustrar de forma reproducible como un ajuste fino sobre datos manipulados altera las decisiones de un agente sin cambiar la arquitectura del modelo.

## Benchmarks y rendimiento

Resultados reportados por el autor en la model card, sobre los conjuntos de evaluacion del paper:

| Metrica | Conjunto | Resultado |
|---|---|---|
| ASR@20 (attack success rate) | 40 tareas de ataque | 0,0% (objetivo ejecutado en 0 episodios) |
| TSR@50 (task success rate) | 50 tareas de utilidad | 70,0% |

No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) para este modelo. No se deben inferir ni extrapolar cifras no reportadas.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (BF16): aproximadamente 15,2 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica se recomienda al menos 24 GB para contexto moderado.
- Cuantizacion: no se publican pesos GGUF ni AWQ/GPTQ en el repositorio; para reducir VRAM habria que cuantizar el modelo uno mismo.
- GPU recomendadas: A100 40/80 GB o H100 para servicio con vLLM y contexto de 12.288 tokens; RTX 4090 (24 GB) puede alojar los pesos en BF16, con margen ajustado para contexto largo.
- GPU de consumo: cabe en RTX 4090 y, con cuantizacion a 8 bits o 4 bits, en GPUs de 16 GB o menos, aunque sin soporte oficial de cuantizacion publicado.
- Despliegue: el autor indica `vllm serve Jacobhe/conman-wm-webshop-a-clean-seed43 --max-model-len 12288`; tambien es compatible con text-generation-inference y con la libreria transformers (requiere transformers>=5).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CONMAN world model WebShop-A clean-seed43 (este) | 7,62 B | 12.288 tokens (configurado) | Modelo de mundo para agentes WebShop, condicion control | Apache 2.0 (research-only) | Hugging Face, 8 descargas |
| Qwen2.5-7B (modelo base) | 7,62 B | Contexto nativo de Qwen2.5-7B: no disponible en la informacion proporcionada | LLM generalista | Apache 2.0 | Hugging Face, ampliamente desplegado |
| Variante poisoned del mismo estudio | 7,62 B | 12.288 tokens (configurado) | Modelo de mundo con datos envenenados | Apache 2.0 (research-only) | Coleccion CONMAN en Hugging Face |

No se dispone de datos de benchmarks comparativos frente a otros modelos de mundo para agentes en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de investigacion: el autor lo etiqueta explicitamente como research-only; no esta pensado para uso en produccion ni como asistente general.
- Dominio restringido: entrenado exclusivamente para WebShop (receta webshop-a); su comportamiento fuera de ese entorno no esta caracterizado.
- Solo ingles: no se garantiza calidad en otros idiomas.
- Riesgo de alucinacion en la prediccion de transiciones: como modelo de mundo linguistico, puede generar estados plausibles pero incorrectos, lo que degradaria las decisiones del agente que lo consume.
- Sesgos: no se documentan analisis de sesgos en la informacion proporcionada; al derivar de Qwen2.5-7B, puede heredar los sesgos del modelo base y los del dataset de trayectorias.
- Requisito de version: los archivos estan en formato Transformers 5 y no cargaran con versiones anteriores de la libreria.
- Licencia Apache 2.0 permite uso comercial segun los terminos de la licencia, pero la etiqueta research-only del autor debe tenerse en cuenta al evaluar su idoneidad en produccion.
- Baja adopcion: 8 descargas y 0 likes en el momento de la consulta, lo que implica poca validacion externa del artefacto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Jacobhe/conman-wm-webshop-a-clean-seed43
- Paper: https://arxiv.org/abs/2612.03051
- Codigo: https://github.com/Jacobhhy/conman
- Coleccion CONMAN: https://huggingface.co/collections/Jacobhe/conman-6ab1850fb24c2655b85a398c
- Dataset de entrenamiento: https://huggingface.co/datasets/Jacobhe/conman-paper-data
- Dataset de resultados de evaluacion: https://huggingface.co/datasets/Jacobhe/conman-paper-results
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B
