# aniqsfwn/Llama-3.1-8B-triage-anthropic

## Resumen

Llama-3.1-8B-triage-anthropic es un adaptador LoRA (QLoRA) sobre el modelo instructivo unsloth/Llama-3.1-8B-Instruct, desarrollado por el usuario aniqsfwn. Su proposito es muy concreto: clasificar y priorizar (triaje) mensajes de clientes de una tienda online malasia, devolviendo exclusivamente un objeto JSON con tres campos: categoria, urgencia y necesidad de atencion humana.

El modelo resuelve un problema operativo tipico de soporte al cliente: convertir texto libre, a menudo informal y multilingue, en una estructura de datos accionable. La salida se limita a seis categorias (delivery, refund_return, product_fault, payment_billing, account_access, general_enquiry), tres niveles de urgencia (low, medium, high) y un booleano needs_human.

Es relevante por su enfoque de eficiencia: se entrena con 908 mensajes etiquetados y 1.057 lineas de entrenamiento en una unica GPU NVIDIA L4 durante unos 17 minutos, y aun asi mejora de forma drastica la tasa de salida JSON valida (del 4% al 100%) y la precision de categoria (del 92% al 100%) respecto al modelo base sin ajustar. El repositorio de Hugging Face solo contiene los pesos del adaptador (0,2 GB), no el modelo completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer decoder-only (Llama 3.1 8B Instruct) |
| Parametros totales | 8.000 millones en el modelo base; adaptador LoRA con rango 16 (numero exacto de parametros del adaptador no disponible) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2048 tokens usada en entrenamiento (el modelo base Llama 3.1 soporta hasta 128K tokens) |
| Tipos de cuantizacion | Entrenado con QLoRA en 4 bits; cuantizaciones de inferencia del adaptador no disponibles |
| Idiomas soportados | Ingles y malayo (declarados); datos de entrenamiento incluyen ademas mandarin, hinglish, tamil, frances y espanol |
| Licencia | Llama 3.1 Community License (codigo del repositorio GitHub bajo MIT) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre un transformer decoder-only de la familia Llama 3.1, en su variante Instruct de 8.000 millones de parametros. El ajuste se realiza con QLoRA: el modelo base se carga cuantizado en 4 bits y se entrenan adaptadores de bajo rango con r=16 y alpha=16, tasa de aprendizaje 2e-4, 3 epocas (399 pasos), tamano de lote 8 y longitud maxima de 2048 tokens. La perdida se calcula unicamente sobre las respuestas, no sobre las entradas. El entrenamiento completo cabe en una GPU de 22,5 GB y tarda aproximadamente 17 minutos en una NVIDIA L4.

Los datos de entrenamiento consisten en 908 mensajes etiquetados (1.057 lineas de entrenamiento): 207 procedentes de datos de un curso y 701 escritos por el equipo. La composicion linguistica es mayoritariamente ingles y malayo/manglish, con presencia de mandarin y trazas de hinglish, tamil, frances y espanol. No se menciona uso de RLHF ni DPO; el ajuste es supervisado sobre pares entrada-salida JSON. La innovacion practica es la restriccion de la salida a un esquema JSON fijo mediante ejemplos, sin gramatica forzada documentada.

## Capacidades

- Clasificacion de mensajes de clientes en seis categorias predefinidas.
- Asignacion de nivel de urgencia en tres grados (low, medium, high).
- Decision booleana sobre derivacion a un agente humano (needs_human).
- Generacion de salida estrictamente en JSON, sin texto adicional (100% en la evaluacion del autor).
- Comprension de mensajes multilingues: ingles, malayo/manglish, mandarin y, en menor medida, hinglish, tamil, frances y espanol.
- Capacidad de generacion de texto heredada del modelo base Llama 3.1 8B Instruct, aunque el adaptador esta especializado en triaje.
- No se documenta soporte especifico de tool calling, function calling ni razonamiento multi-paso mas alla de la tarea de clasificacion.

## Casos de uso

- Triaje automatizado de tickets de soporte: el modelo recibe el texto libre del cliente y devuelve categoria, urgencia y si requiere humano, lo que permite enrutar cada ticket al equipo adecuado sin intervencion manual inicial.
- Deteccion de urgencias criticas: mensajes que describen incendios, fraudes o lesiones se marcan como urgencia alta y needs_human verdadero, activando escalado inmediato a un agente.
- Clasificacion de correos y mensajes de chat en una tienda online: integrado en el backend, convierte mensajes entrantes en registros estructurados para el sistema de ticketing.
- Filtrado y priorizacion de colas de atencion: al ordenar por urgencia y categoria, el equipo puede atender primero los casos de product_fault y payment_billing de urgencia alta.
- Procesamiento multilingue en el sudeste asiatico: su entrenamiento en malayo/manglish y mandarin lo hace util para comercios que atienden a clientes de Malasia y comunidades chinas.
- Generacion de datos etiquetados para auditoria: la salida JSON consistente facilita el registro, la revision y el analisis posterior de las decisiones de triaje.
- Prototipado rapido de clasificadores con presupuesto limitado: el adaptador se entrena en una sola GPU L4 en menos de 20 minutos, lo que permite iterar sobre nuevos dominios con datos modestos.

## Benchmarks y rendimiento

Evaluacion del autor sobre 50 casos reservados con temperatura 0:

| Modelo | Los tres campos correctos | Categoria | Urgencia | Recall needs_human | Solo JSON |
|---|---|---|---|---|---|
| Llama-3.1-8B-Instruct sin ajustar | 36% | 92% | 46% | 95% | 4% |
| Este adaptador | 94% | 100% | 94% | 95% | 100% |

Clasificacion en leaderboard (100 casos ocultos): modelo sin ajustar 31%, este modelo 88%.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- El adaptador en si ocupa 0,2 GB; para inferencia hay que cargar el modelo base Llama 3.1 8B Instruct, que en 4 bits requiere aproximadamente 5-6 GB de VRAM, y en 8 bits unos 8-9 GB.
- GPU recomendadas: NVIDIA L4 (usada en entrenamiento), A100, H100 para despliegue de mayor throughput; RTX 4090, RTX 3090 o RTX 4080 para inferencia en 4 bits.
- Cabe en GPU de consumo: si, en tarjetas con al menos 8 GB de VRAM en cuantizacion de 4 bits (RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090).
- Opciones de despliegue: vLLM o TGI para servir el modelo base con el adaptador PEFT; llama.cpp u Ollama si se fusiona el adaptador y se convierte a GGUF; transformers con peft para integracion directa.
- Latencia y throughput estimados: no disponibles. El entrenamiento completo tarda unos 17 minutos en una L4, pero no se documentan metricas de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.1-8B-triage-anthropic | 8B (adaptador LoRA) | 2048 en entrenamiento | Triaje JSON de soporte | Llama 3.1 Community | Hugging Face (adaptador) |
| Llama-3.1-8B-Instruct (base) | 8B | 128K | Generacion general | Llama 3.1 Community | Hugging Face |
| Mistral-7B-Instruct | 7B | 32K | Generacion general | Apache 2.0 | Hugging Face |
| Qwen2.5-7B-Instruct | 7B | 128K | Generacion general, multilingue | Apache 2.0 | Hugging Face |

Los dos ultimos se incluyen como alternativas genericas de mismo tamano; no hay datos de rendimiento comparables en la tarea de triaje para ellos en la informacion disponible.

## Limitaciones y advertencias

- Debilidad al contar dias entre fechas, lo que puede afectar a calculos de plazos de entrega o reembolso.
- A veces trata un primer mensaje como si fuera un contacto repetido, lo que puede distorsionar la urgencia o la necesidad de humano.
- Pocas filas de entrenamiento en algunos idiomas (tamil, frances, espanol), por lo que el rendimiento en esos idiomas es incierto.
- Un caso urgente no detectado (incendio, fraude, lesion) puede causar dano; el autor exige revision humana de las salidas.
- Riesgo de alucinacion inherente al modelo base, aunque la tarea esta acotada a un esquema JSON fijo.
- Licencia Llama 3.1 Community: restricciones para uso comercial y obligaciones de atribucion; el codigo del repositorio GitHub es MIT, pero los pesos del adaptador heredan la licencia de Llama.
- Contexto de entrenamiento limitado a 2048 tokens; mensajes muy largos pueden truncarse.
- Solo 56 descargas y 0 likes en Hugging Face: modelo de nicho sin validacion independiente de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/aniqsfwn/Llama-3.1-8B-triage-anthropic
- Repositorio GitHub (codigo, datos y write-up): https://github.com/aniqsfwn/Llama-3.1-8B-triage-anthropic
- Modelo base: https://huggingface.co/unsloth/Llama-3.1-8B-Instruct
- Leaderboard run: 1795745604 (referencia indicada en la model card)
- Licencia Llama 3.1: https://llama.meta.com/llama3_1/license/
