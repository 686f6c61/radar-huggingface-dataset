# dwyschka/nemotron-3.5-bolt-e4b-ha-de

## Resumen

Nemotron-3.5-Bolt-E4B-HA-DE es un adaptador LoRA de tipo PEFT construido sobre el modelo base nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16, desarrollado por el usuario dwyschka. El adaptador está especializado en la generación de llamadas a herramientas (tool calling y function calling) para Home Assistant en alemán, entrenado con un conjunto de datos que emplea un system prompt de 45 entidades y mensajes en formato OpenAI. Resuelve el problema concreto de traducir lenguaje natural en alemán a acciones estructuradas sobre dispositivos domóticos.

El adaptador se publica como pesos LoRA de rango 16 y alpha 32, aplicados sobre los módulos de atención (q, k, v, o) y de la MLP (gate, up, down) del decodificador de texto del modelo base. El repositorio ocupa 0,2 GB, lo que refleja que solo contiene los pesos del adaptador y no el modelo completo. Es relevante para quienes despliegan asistentes domóticos locales en alemán y necesitan un modelo que respete el esquema de herramientas de Home Assistant sin reentrenar desde cero.

La información pública disponible es escasa: no se detallan parámetros del modelo base, longitud de contexto, composición del dataset ni resultados de benchmarks. La model card se limita a indicar el proceso de entrenamiento (aproximadamente 4500 ejemplos tras el masking, una época, learning rate 1e-4, train loss 0.095) y el snippet de carga con PEFT y Transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder del modelo base nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16 |
| Parametros totales | no disponible (el adaptador LoRA ocupa 0,2 GB; los parametros del modelo base no se detallan) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; el modelo base en BF16) |
| Idiomas soportados | aleman (de) |
| Licencia | other |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 con alpha 32 aplicado sobre el decodificador de texto del modelo base. Los módulos objetivo son las proyecciones de atención (q, k, v, o) y las proyecciones de la MLP (gate, up, down). El modelo base es un transformer de la familia Nemotron de NVIDIA, con variante E4B, aunque no se dispone de detalles sobre su arquitectura interna, número de parámetros ni ventana de contexto en la información proporcionada.

El entrenamiento se realizó sobre un conjunto de datos en alemán orientado a Home Assistant, con formato de mensajes estilo OpenAI y un system prompt que describe un sistema de 45 entidades. Se emplearon aproximadamente 4500 ejemplos tras aplicar masking, una sola época y un learning rate de 1e-4, alcanzando un train loss de 0.095. No se documenta el uso de RLHF, DPO ni técnicas de alineación adicionales, ni la composición exacta del dataset más allá de su orientación a tool calling domótico.

## Capacidades

- Generación de llamadas a herramientas y funciones (tool calling / function calling) en formato OpenAI, orientadas a Home Assistant.
- Interpretación de un system prompt con 45 entidades domóticas descritas en alemán.
- Comprensión y generación de texto en alemán dentro del dominio de control de dispositivos del hogar.
- Producción de acciones estructuradas sobre entidades de Home Assistant a partir de instrucciones en lenguaje natural.
- Capacidades generales heredadas del modelo base (razonamiento, código, matemáticas, visión) no verificadas en esta ficha y potencialmente alteradas por el ajuste fino.
- No se documenta soporte explícito de agentes multi-paso, thinking mode, audio ni otras capacidades especiales.

## Casos de uso

- Control por voz o texto de dispositivos domóticos: el adaptador traduce instrucciones en alemán ("enciende la luz del salón") a llamadas de servicio de Home Assistant sobre las entidades del system prompt, lo que permite integrarlo en asistentes conversacionales locales.
- Automatizaciones basadas en intención: en un pipeline de Home Assistant, el modelo puede generar la llamada de servicio concreta (dominio, servicio y entidad) que dispare una automatización, reduciendo la necesidad de reglas manuales.
- Asistente de configuración de escenas: dado un system prompt con las entidades disponibles, el modelo puede proponer secuencias de acciones para crear escenas o scripts a partir de una descripción en lenguaje natural.
- Integración en asistentes de voz locales: al ser un adaptador ligero sobre un modelo base, puede desplegarse junto con un motor de reconocimiento de voz alemán para construir un asistente domótico sin depender de la nube.
- Clasificación y enrutado de comandos: el modelo puede decidir qué herramienta o entidad corresponde a una petición ambigua, sirviendo como capa de enrutado antes de ejecutar la acción.
- Prototipado rápido de interfaces de control: desarrolladores que quieran probar un esquema de tool calling domótico en alemán pueden cargar el adaptador con PEFT y validar el comportamiento sin entrenar un modelo propio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta un train loss de 0.095 tras una época de entrenamiento; no se ofrecen métricas de evaluación (exactitud de tool calling, MMLU, HumanEval, GSM8K ni comparaciones con otros modelos).

## Requisitos de hardware

- El adaptador LoRA ocupa 0,2 GB en disco, pero la inferencia requiere cargar el modelo base completo en BF16, cuyo tamaño no se detalla en la información disponible.
- VRAM estimada para inferencia: no disponible, al desconocerse el número de parámetros del modelo base.
- GPU recomendadas: no disponible; dependerá del tamaño del modelo base (previsiblemente GPUs de datacenter tipo A100/H100 si el modelo base es grande, o GPUs consumer si cabe en cuantización).
- Compatibilidad con GPU consumer: no confirmada; el snippet de la model card usa `device_map="auto"` y `dtype="bfloat16"`, lo que sugiere que puede requerir GPUs con soporte BF16 y VRAM suficiente.
- Opciones de despliegue: PEFT + Transformers (documentado en la model card). No se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de la misma categoría (adaptadores LoRA para tool calling domótico en alemán sobre Nemotron) con los que establecer una comparación de parámetros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- El adaptador está entrenado exclusivamente para alemán y para el dominio de Home Assistant; su comportamiento fuera de ese ámbito puede degradarse respecto al modelo base.
- El system prompt de entrenamiento contiene 45 entidades; el rendimiento con un número distinto de entidades o con esquemas de herramientas diferentes no está verificado.
- Riesgo de alucinación en la generación de llamadas a herramientas: puede inventar entidades, servicios o parámetros no presentes en el system prompt.
- No se documentan evaluaciones de sesgo, seguridad ni robustez frente a entradas adversarias.
- La licencia es "other": es necesario revisar los términos concretos del autor y, especialmente, la licencia del modelo base nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16 antes de cualquier uso comercial.
- El train loss de 0.095 no es un indicador fiable de calidad en producción; no se aportan métricas de validación ni de generalización.
- Al ser un adaptador LoRA, requiere cargar el modelo base completo, lo que condiciona los requisitos de memoria y el coste de despliegue.
- No se documenta el proceso de masking ni la composición exacta del dataset, lo que dificulta evaluar la cobertura de casos límite.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dwyschka/nemotron-3.5-bolt-e4b-ha-de
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16
- Librería PEFT: https://github.com/huggingface/peft
- Home Assistant: https://www.home-assistant.io/
