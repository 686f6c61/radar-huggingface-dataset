# cortex-ai-nova/NOVA-Tendo-4-Lite-TU

## Resumen

NOVA-Tendo-4 Lite es un ajuste fino de Qwen2.5-14B-Instruct orientado a dos tareas concretas: el *tool calling* (invocación de funciones) y la generación de JSON conforme a un esquema proporcionado en el prompt de sistema. Lo publica el usuario `cortex-ai-nova` bajo licencia Apache-2.0 y se distribuye con los pesos completos fusionados, no como adaptador LoRA. El modelo base es la variante de 14B de la familia Qwen2.5, una arquitectura transformer densa con 14.770.033.664 parámetros.

El interés practico del modelo reside en su especializacion: en lugar de competir en capacidad general, se entrena para decidir cuando invocar una herramienta, emitir llamadas en el formato `<tool_call>{"name": ..., "arguments": {...}}</tool_call>` (incluyendo multiples llamadas en un mismo turno) y responder en JSON valido segun un schema. Esto lo hace util como componente de agentes y pipelines de extraccion estructurada.

Ahora bien, conviene calibrar expectativas: el entrenamiento fue corto (QLoRA sobre Colab T4, secuencias de 2048 tokens, batch efectivo de 8), los datos son sinteticos y solo en ingles, y el autor no ha publicado resultados de benchmarks (BFCL, validez JSON). Es, por tanto, un modelo para evaluar empiricamente contra su base antes de adoptarlo en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen2), ajuste fino QLoRA fusionado |
| Parametros totales | 14.770.033.664 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible (entrenado con secuencias de hasta 2048 tokens; el contexto nativo de Qwen2.5-14B-Instruct no se detalla en la informacion) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; el base se entreno desde una variante bnb-4bit) |
| Idiomas soportados | en (ingles; ruso y kazajo sin probar segun el autor) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-14B-Instruct, un transformer decoder-only denso de 14.770 millones de parametros. El ajuste se realizo con QLoRA mediante Unsloth y TRL, y posteriormente se fusionaron los adaptadores en pesos completos. Los datos de entrenamiento provienen de `NousResearch/hermes-function-calling-v1` (Apache-2.0), usando sus cinco configuraciones: llamadas a funciones de un solo turno y multi-turno, el conjunto Glaive 5k y dos conjuntos de modo JSON. Todo el corpus es sintetico y en ingles.

La configuracion de entrenamiento fue modesta: secuencias de hasta 2048 tokens, batch efectivo de 8, learning rate 2e-4, precision fp16 y calculo de perdida unicamente sobre las respuestas del asistente. El hardware empleado fue una GPU T4 gratuita de Colab, lo que explica la brevedad del run. No se documentan fases de RLHF o DPO adicionales sobre este ajuste; la alineacion conversacional heredada procede del modelo base Qwen2.5-14B-Instruct.

## Capacidades

- Invocacion de funciones: recibe firmas de funciones y decide si es necesaria una llamada; emite el resultado en formato `<tool_call>{"name": ..., "arguments": {...}}</tool_call>`.
- Multiples llamadas por turno: puede encadenar varias invocaciones de herramientas en una sola respuesta.
- Modo JSON: acepta un JSON Schema en el prompt de sistema y responde con un objeto JSON que lo sigue.
- Respuesta en texto plano cuando no se requiere herramienta.
- Extraccion de datos de texto libre hacia una estructura definida por schema.
- Clasificacion y enrutamiento con salida legible por maquina.
- Capacidades conversacionales generales heredadas del modelo base Qwen2.5-14B-Instruct (razonamiento, codigo, matematicas), aunque no son el foco del ajuste.
- Multilingue: limitado en la practica al ingles; el autor declara que ruso y kazajo no se han probado.

## Casos de uso

- Agentes con herramientas: el modelo selecciona la funcion adecuada a partir de las firmas proporcionadas y emite la llamada en formato estructurado, lo que permite integrarlo en bucles de agente con multiples pasos y varias herramientas por turno.
- Extraccion de datos a schema: dado un texto (por ejemplo, un correo o una factura en texto) y un JSON Schema, el modelo devuelve los campos estructurados, util para poblar bases de datos o colas de procesamiento.
- Enrutamiento y clasificacion: con un schema de salida que defina categorias, el modelo asigna etiquetas en formato JSON, apto para triaje de tickets o derivacion de consultas.
- Chatbots con acceso a funciones: integrado en un backend que expone APIs como herramientas (consultar pedidos, estado de cuenta), el modelo decide cuando consultar y como formatear los argumentos.
- Automatizacion de back-office: extraccion de entidades y campos desde documentacion textual hacia formularios estructurados, con validacion posterior del JSON antes de persistir.
- Prototipado de pipelines de agentes: al ser un ajuste pequeno y de licencia permisiva, sirve para validar rapidamente flujos de tool calling antes de invertir en modelos mayores.
- Generacion de payloads para APIs: el modelo puede producir objetos JSON conformes a contratos de API, reduciendo el trabajo de parseo en el cliente (siempre con validacion estricta).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que las metricas de BFCL y de validez JSON no se han medido todavia.

## Requisitos de hardware

- VRAM estimada para inferencia: en fp16, los 14.770 millones de parametros requieren aproximadamente 29,5 GB solo para pesos, mas overhead de activaciones y cache KV; en cuantizacion de 8 bits, en torno a 15-16 GB; en 4 bits, alrededor de 8-9 GB (estimaciones teoricas, no verificadas por el autor).
- GPU recomendadas: A100 40 GB o H100 para fp16 sin cuantizar; L40S o A10G 24 GB para 8 bits; RTX 4090 24 GB para 8 bits o 4 bits con contexto moderado.
- Cabe en GPU de consumo: si, en RTX 3090/4090 (24 GB) con cuantizacion de 8 o 4 bits; en GPUs de 16 GB solo con 4 bits y contexto reducido.
- Opciones de despliegue: transformers, text-generation-inference (el repo incluye la tag), vLLM, llama.cpp/Ollama si se generan pesos GGUF (no incluidos en el repo), y Unsloth para experimentacion.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NOVA-Tendo-4 Lite | 14,77B | no disponible | Tool calling + JSON | Apache-2.0 | Hugging Face |
| Qwen2.5-14B-Instruct (base) | 14,77B | 32.768 tokens (segun la familia Qwen2.5) | Instruccion general | Apache-2.0 | Hugging Face |
| Hermes-3-Llama-3.1-8B | 8B | 131.072 tokens | Tool calling y agentes | Llama 3.1 Community | Hugging Face |
| Nous-Hermes-2-Mixtral-8x7B-DPO | 46,7B (12,9B activos) | 32.768 tokens | Instruccion y funciones | Apache-2.0 | Hugging Face |

La comparacion directa con el base es la mas relevante: NOVA-Tendo-4 Lite deberia superar a Qwen2.5-14B-Instruct en adherencia al formato de tool calling y JSON, pero no hay datos publicados que lo confirmen. Frente a Hermes-3, este ultimo ofrece contexto mucho mayor y un entrenamiento mas extenso, aunque con licencia Llama.

## Limitaciones y advertencias

- No garantiza JSON valido: toda llamada y argumento debe validarse antes de ejecutarse.
- Puede inventar valores de argumentos que el usuario no ha proporcionado.
- Entrenamiento solo en ingles; el comportamiento en ruso, kazajo y otros idiomas no esta probado.
- El run de entrenamiento es corto, por lo que las mejoras frente al base deben medirse, no asumirse.
- No debe ejecutar acciones irreversibles (pagos, borrados) sin aprobacion humana.
- Riesgo de prompt injection a traves de resultados de herramientas provenientes de web o correo.
- Sesgos: no documentados por el autor; al derivar de Qwen2.5 y entrenarse con datos sinteticos, hereda los sesgos del base y los del corpus de Hermes.
- Licencia Apache-2.0 para modelo y datos, pero el autor recomienda verificar la licencia del modelo base antes de uso comercial.
- Sin benchmarks publicados: la idoneidad en produccion no esta respaldada por metricas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cortex-ai-nova/NOVA-Tendo-4-Lite-TU
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-14B-Instruct-bnb-4bit
- Dataset de entrenamiento: https://huggingface.co/datasets/NousResearch/hermes-function-calling-v1
- Unsloth: https://github.com/unslothai/unsloth
- TRL: https://github.com/huggingface/trl
- Qwen2.5 (familia): https://huggingface.co/Qwen/Qwen2.5-14B-Instruct
