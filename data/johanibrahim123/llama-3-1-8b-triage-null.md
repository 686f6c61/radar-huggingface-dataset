# johanibrahim123/Llama-3.1-8B-Triage-NULL

## Resumen

Llama-3.1-8B-Triage-NULL es un adaptador LoRA (QLoRA) construido sobre `unsloth/Llama-3.1-8B-Instruct` por el autor johanibrahim123 (Team NULL) para una tarea muy concreta: clasificar mensajes de clientes de una tienda online ficticia malasia en un objeto JSON con tres campos (`category`, `urgency` y `needs_human`). No es un modelo de proposito general, sino un ajuste fino orientado a triaje de atencion al cliente, con soporte para flujos de asistencia a la decision y no para responder o resolver reclamaciones.

El adaptador se entrena con QLoRA SFT sobre 1.825 registros (datos de curso y aumentacion sintetica) en un unico GPU NVIDIA L4, con rango y alpha de LoRA de 32, contexto de 2048 tokens y 3 epocas. El repositorio pesa solo 0,4 GB porque contiene unicamente los pesos del adaptador PEFT en safetensors; para inferencia es necesario descargar el modelo base original y un entorno Unsloth compatible.

Su relevancia es acotada pero ilustrativa: muestra como un adaptador pequeno puede mejorar drasticamente una tarea de clasificacion estructurada respecto al modelo base (de 38% a 96% en la evaluacion local de 50 casos y de 31% a 76% en el benchmark del docente de 100 casos). Es un ejemplo practico de ajuste eficiente en memoria para tareas de triaje multilingue con salida JSON estricta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1) con adaptador LoRA (PEFT) |
| Parametros totales | 8B en el modelo base; adaptador LoRA de bajo rango (r=32) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 tokens (configurado en entrenamiento e inferencia) |
| Tipos de cuantizacion | QLoRA 4-bit en entrenamiento; `load_in_4bit=True` en el ejemplo de inferencia; otras cuantizaciones no disponibles |
| Idiomas soportados | Ingles, malayo, code-switching y otros idiomas/scripts en entrenamiento; sin metadatos verificados de soporte por idioma |
| Licencia | Llama 3.1 Community License (Built with Llama) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere el modelo base `unsloth/Llama-3.1-8B-Instruct` |

## Arquitectura y entrenamiento

El modelo base es Llama 3.1 8B Instruct, un transformer decoder-only de 8.000 millones de parametros. Sobre el se aplica un adaptador LoRA de rango 32 y alpha 32, con dropout 0,00, entrenado mediante QLoRA SFT con Unsloth Studio. La configuracion registrada incluye 3 epocas, learning rate 0,0002, contexto de 2048 tokens, batch 2 con acumulacion de gradiente 4, optimizador AdamW de 8 bits, scheduler lineal, weight decay 0,001 y perdida calculada solo sobre los tokens del asistente (assistant-only loss). El seed, las versiones exactas y la duracion del entrenamiento no estan confirmados.

Los datos de entrenamiento son 1.825 registros SFT procedentes de datos del curso y aumentacion sintetica, con ejemplos en ingles, malayo, code-switching y otros idiomas y scripts. Se reservaron 50 ejemplos de evaluacion local fuera del entrenamiento y se preservo el system prompt original del proyecto. La eleccion de QLoRA responde a la busqueda de entrenamiento eficiente en memoria y exportacion compacta del adaptador; no se documentan innovaciones adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Clasificacion de mensajes de clientes en JSON con exactamente tres campos: `category`, `urgency` y `needs_human`.
- Generacion de texto y clasificacion de texto heredadas del modelo base Llama 3.1 8B Instruct.
- Soporte de conversacion multi-turno mediante plantilla de chat (`apply_chat_template`).
- Manejo de entrada multilingue: ingles, malayo, chino, tamil, aleman y texto con code-switching en los conjuntos de evaluacion.
- Flujo de asistencia a la decision (triaje), no de respuesta automatica ni resolucion de reclamaciones.
- Salida estructurada JSON en el 99% de los casos del benchmark del docente (forma valida), aunque solo el 9% cumple estrictamente JSON-only en el modelo base.
- No se documentan capacidades de vision, audio, tool calling, function calling ni modo de razonamiento extendido.

## Casos de uso

- Triaje de bandeja de entrada de atencion al cliente: el adaptador clasifica cada mensaje entrante en categoria, urgencia y necesidad de escalado humano, permitiendo enrutar tickets automaticamente antes de que un agente los lea.
- Priorizacion de colas de soporte: con la etiqueta `urgency` y `needs_human`, un equipo puede ordenar la cola de tickets y asignar primero los casos que requieren intervencion humana.
- Deteccion de escalado a agentes humanos: la metrica de recall de escalado humano del modelo base (95%) sugiere que el flujo puede usarse como filtro de seguridad para no dejar sin atencion casos criticos, siempre con supervision.
- Clasificacion multilingue en comercio electronico del sudeste asiatico: el entrenamiento incluye malayo, ingles y code-switching, adecuado para tiendas con clientes que mezclan idiomas en un mismo mensaje.
- Etiquetado y enriquecimiento de datos historicos: el adaptador puede procesar lotes de mensajes ya archivados para generar metadatos de categoria y urgencia que alimenten analitica o dashboards.
- Prototipado rapido de pipelines de triaje: al ser un adaptador de 0,4 GB sobre un modelo base abierto, permite experimentar con clasificacion estructurada sin entrenar un modelo desde cero.
- Investigacion y docencia: sirve como caso de estudio reproducible de QLoRA SFT con evaluacion local y benchmark externo, util para comparar tecnicas de ajuste eficiente.

## Benchmarks y rendimiento

| Evaluacion | Base sin ajustar | V24 (adaptador) | Mejora |
|---|---:|---:|---:|
| Evaluacion local (50 casos) | 38% | 96% | +58 pp |
| Benchmark del docente (100 casos) | 31% | 76% | +45 pp |

Scorecard del modelo base sin ajustar en el benchmark del docente (100 mensajes: 24 estandar y 76 dificiles, en ingles, malayo, chino, tamil, aleman y code-switching; `llama3.1:latest` 8B 4-bit en Ollama, temperatura 0):

| Metrica | Total (100) | Estandar (24) | Dificil (76) |
|---|---:|---:|---:|
| Los tres campos correctos | 31% | 33% | 30% |
| Precision de categoria | 84% | 71% | 88% |
| Precision de urgencia | 40% | 38% | 41% |
| Precision de escalado humano | 59% | 58% | 59% |
| Recall de escalado humano | 95% | 87% | 98% |
| Precision de escalado humano | 58% | 62% | 57% |
| JSON valido y forma correcta | 99% | 100% | 99% |
| Cumplimiento JSON-only | 9% | 8% | 9% |

Las metricas a nivel de campo del adaptador V24 en este benchmark no estan registradas. Las principales debilidades del modelo base fueron la urgencia (79 de 100 mensajes etiquetados como `high`), la sobre-escalacion (solo el 58% de sus marcas humanas eran necesarias) y el formato de salida (91 de 100 respuestas envueltas en bloques de codigo).

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 6-8 GB con cuantizacion 4-bit (modelo base 8B mas adaptador); en FP16 el modelo base requiere alrededor de 16 GB.
- GPU recomendadas: NVIDIA L4 (usada en entrenamiento), A100, H100 para mayor throughput; RTX 4090 y RTX 3090 son suficientes para inferencia 4-bit.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas de VRAM usando 4-bit (por ejemplo RTX 3060 Ti, RTX 4060 Ti, RTX 3070 en adelante).
- Opciones de despliegue: Unsloth con `FastLanguageModel` (documentado en la model card), vLLM, llama.cpp u Ollama tras fusionar el adaptador con el modelo base y exportar a GGUF; TGI no esta documentado para este adaptador.
- Latencia y throughput: no disponibles; la model card no publica mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.1-8B-Triage-NULL | 8B (adaptador LoRA r=32) | 2048 | Triaje de mensajes de clientes en JSON | Llama 3.1 Community | Hugging Face (41 descargas, 2 likes) |
| unsloth/Llama-3.1-8B-Instruct (base) | 8B | 128K en el modelo original | Proposito general | Llama 3.1 Community | Hugging Face, ampliamente extendido |
| Llama 3.1 8B Instruct (Meta) | 8B | 128K | Proposito general, instrucciones | Llama 3.1 Community | Hugging Face, Ollama, vLLM |

El adaptador no es directamente comparable con modelos de proposito general en benchmarks como MMLU o HumanEval, ya que su evaluacion se limita a una tarea de clasificacion de tres campos. Frente al modelo base, la mejora documentada es de +58 pp en la evaluacion local y +45 pp en el benchmark del docente, a costa de especializarse y perder generalidad. No se dispone de comparaciones con otros adaptadores de triaje de atencion al cliente.

## Limitaciones y advertencias

- Las etiquetas sinteticas y las frases multilingues pueden ser imperfectas, lo que introduce ruido en el entrenamiento.
- El modelo puede clasificar mal mensajes con multiples quejas, omitir un disparador de escalado o escalar en exceso un mensaje rutinario.
- No debe usarse como unico decisor en reclamaciones de seguridad, financieras o de privacidad; requiere supervision humana.
- No se garantiza precision por idioma; los metadatos de soporte linguistico no estan verificados.
- La prueba de inferencia del modelo exportado sigue pendiente segun la model card; el checkpoint de exportacion seleccionado (`1795748341`) esta sujeto a confirmacion.
- El modelo no responde ni resuelve reclamaciones: solo clasifica, por lo que no sustituye a un agente de atencion al cliente.
- La licencia Llama 3.1 Community impone condiciones de uso, politica de uso aceptable y la inclusion del archivo Notice; la licencia del codigo y del dataset esta pendiente de confirmar por el equipo.
- El contexto de 2048 tokens limita el tamano de los mensajes procesables en una sola pasada.
- Diferencias de pocos puntos en la evaluacion pueden deberse al azar; se trata de una unica ejecucion de una unica build del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/johanibrahim123/Llama-3.1-8B-Triage-NULL
- Modelo base: https://huggingface.co/unsloth/Llama-3.1-8B-Instruct
- Repositorio del proyecto en GitHub: https://github.com/JohanIbrahim/customer-message-triage
- Licencia Llama 3.1: https://github.com/meta-llama/llama-models/blob/main/models/llama3_1/LICENSE
- Politica de uso aceptable de Llama 3.1: https://llama.meta.com/llama3_1/use-policy
