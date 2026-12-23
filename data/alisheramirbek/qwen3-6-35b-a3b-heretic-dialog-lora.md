# AlisherAmirbek/Qwen3.6-35B-A3B-heretic-dialog-lora

## Resumen

`AlisherAmirbek/Qwen3.6-35B-A3B-heretic-dialog-lora` es un adaptador LoRA (formato PEFT) entrenado mediante SFT sobre el modelo base `llmfan46/Qwen3.6-35B-A3B-uncensored-heretic`, una variante "uncensored" de la familia Qwen3.6 de 35.000 millones de parametros totales con arquitectura MoE y aproximadamente 3.000 millones de parametros activos (segun la nomenclatura A3B del identificador). El adaptador esta orientado a generacion de texto conversacional, concretamente a un flujo de dialogo en el que el asistente gestiona preguntas de localizacion por codigo postal y decide cuando debe pedir aclaraciones al usuario.

El entrenamiento se realizo con QLoRA (rango 16, alpha 32, dropout 0), AdamW de 8 bits, tasa de aprendizaje 2e-4 con planificador lineal, semilla 3407 y un lote efectivo de 4 (microbatch 1, acumulacion 4) durante 347 pasos de optimizacion sobre 1.385 objetivos de entrenamiento. La model card documenta una perdida media de entrenamiento de 1,580594 y no reporta perdida de validacion en esa revision.

La relevancia de esta ficha es limitada pero concreta: se trata de un adaptador muy especializado, con documentacion incompleta, licencia no declarada y sin evaluaciones publicadas. Resulta util como ejemplo de pipeline de ajuste fino ligero con Unsloth/TRL/PEFT sobre un modelo MoE grande, y como caso de estudio de adaptadores de dialogo para tareas de desambiguacion, pero no es un modelo listo para produccion general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre un modelo base MoE de la familia Qwen3.6; arquitectura interna del base no detallada en la informacion disponible |
| Parametros totales | 35B en el modelo base (segun el identificador Qwen3.6-35B-A3B); el adaptador LoRA tiene rango 16 y alpha 32, sin recuento de parametros publicado |
| Parametros activos | ~3B en el modelo base (segun la nomenclatura A3B) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible para el adaptador; el entrenamiento se realizo con QLoRA (cuantizacion en carga del modelo base), pero no se especifica el esquema exacto |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT); tamano del repo 141,7 GB |
| Libreria | peft 0.19.1 (entrenado con transformers, trl y unsloth) |
| Modelo base | llmfan46/Qwen3.6-35B-A3B-uncensored-heretic |
| Pipeline | text-generation |
| Descargas / likes | 184 descargas, 1 like |
| Fecha de creacion | 2026-10-13 |
| Ultima actualizacion | 2026-12-21 |

## Arquitectura y entrenamiento

El artefacto publicado es un adaptador LoRA, no un modelo completo: se carga sobre el modelo base `llmfan46/Qwen3.6-35B-A3B-uncensored-heretic` mediante PEFT. El modelo base pertenece a la familia Qwen3.6 con arquitectura de mezcla de expertos (MoE) de 35B parametros totales y aproximadamente 3B activos. No se documenta en la informacion disponible el numero de expertos, la dimension oculta, el numero de capas ni la longitud de contexto del base.

El entrenamiento del adaptador es SFT de dialogo con QLoRA (rango 16, alpha 32, dropout 0), optimizador AdamW de 8 bits, tasa de aprendizaje 2e-4 con planificador lineal, semilla 3407, lote efectivo 4 (microbatch 1, acumulacion 4) y 347 pasos de optimizacion. La revision documentada del 6 de noviembre de 2026 incorpora 46 filas nuevas en las que el usuario envia solo un numero con apariencia de codigo postal y la respuesta pide aclaracion sobre la zona; el total de objetivos de entrenamiento es de 1.385. No se ejecuto validacion durante ese entrenamiento, por lo que no hay perdida de validacion reportada; la perdida media de entrenamiento fue de 1,580594. La model card no detalla la composicion del dataset, el numero de tokens vistos, ni si hubo etapas de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en formato de dialogo multi-turno, orientada a un flujo especifico de atencion y desambiguacion.
- Gestion de preguntas de localizacion basadas en codigos postales: el adaptador fue entrenado para responder pidiendo aclaracion cuando el usuario envia unicamente un numero que parece un codigo postal.
- Ajuste fino ligero sobre un modelo base MoE grande, lo que permite reutilizar las capacidades generales del base (razonamiento, codigo, matematicas) siempre que el adaptador no las degrade.
- Soporte de tool calling, function calling y agentes multi-paso: no disponible en la informacion proporcionada para este adaptador.
- Capacidades multilingues: no disponibles.
- Modo de razonamiento extendido (etiquetas think), vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Desambiguacion de direcciones en comercio electronico: el adaptador responde pidiendo la zona o area cuando el usuario introduce solo un codigo postal, lo que encaja en formularios de envio donde el codigo postal es ambiguo entre municipios.
- Asistente de atencion al cliente para logistica: integrado en un chatbot de seguimiento de pedidos, el modelo puede solicitar aclaraciones de ubicacion antes de consultar una API de reparto.
- Normalizacion de datos de entrada en pipelines de CRM: como paso previo a un validador de direcciones, el adaptador detecta entradas incompletas y genera la pregunta de aclaracion adecuada.
- Prototipado rapido de flujos de dialogo: sirve como base para experimentar con SFT de dialogo sobre modelos MoE grandes usando Unsloth y TRL, con un coste de entrenamiento reducido gracias a QLoRA.
- Investigacion sobre ajuste fino de bajo rango en modelos "uncensored": permite estudiar como un adaptador pequeno modifica el comportamiento conversacional de un base sin restricciones de contenido, y comparar el efecto sobre la tasa de rechazo.
- Evaluacion de degradacion por adaptador: util para medir cuanto pierde un modelo base MoE de 35B en tareas generales (codigo, matematicas) al aplicar un LoRA de dialogo especializado.
- Generacion de respuestas de aclaracion en asistentes de voz: el patron de pedir confirmacion ante entradas numericas ambiguas es reutilizable en sistemas de dictado de direcciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye evaluaciones de MMLU, HumanEval, GSM8K ni de tareas de dialogo, y solo reporta la perdida media de entrenamiento (1,580594) sin perdida de validacion.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Como referencia, un modelo MoE de 35B parametros totales requiere cargar todos los pesos, por lo que en precision 16 bits se situa en torno a 70 GB de VRAM, y en cuantizacion de 4 bits en torno a 18-20 GB; estas cifras son estimaciones basadas en el tamano del base y no estan confirmadas en la informacion proporcionada.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por tamano del base, serian necesarias GPU de datacenter (A100 80 GB, H100 80 GB) para precision completa, o GPUs consumer de gama alta (RTX 4090 de 24 GB) con cuantizacion agresiva.
- Cabe en GPU consumer: probablemente con cuantizacion de 4 bits en GPUs de 24 GB, aunque no hay confirmacion en la informacion disponible.
- Opciones de despliegue: el adaptador es PEFT, por lo que se carga con transformers y PEFT; no se documentan recetas para vLLM, llama.cpp, Ollama o TGI. El repo ocupa 141,7 GB, lo que sugiere que incluye pesos del base o checkpoints intermedios.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AlisherAmirbek/Qwen3.6-35B-A3B-heretic-dialog-lora | 35B totales / ~3B activos (base) + LoRA r16 | No disponible | Sin benchmarks publicados | No disponible | Hugging Face, 184 descargas |
| llmfan46/Qwen3.6-35B-A3B-uncensored-heretic | 35B totales / ~3B activos | No disponible | No disponible en esta informacion | No disponible | Modelo base en Hugging Face |
| Qwen3.6-35B-A3B (familia original) | 35B totales / ~3B activos | No disponible en esta informacion | No disponible en esta informacion | No disponible en esta informacion | Familia Qwen en Hugging Face |

No se dispone de datos suficientes en la informacion proporcionada para una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Documentacion incompleta: la model card mantiene la plantilla sin rellenar en la mayoria de secciones (autoria, licencia, idiomas, datos de entrenamiento, evaluacion, impacto ambiental).
- Licencia no declarada: sin licencia explicita no se puede asumir permiso de uso comercial; es necesario contactar con el autor antes de cualquier despliegue en produccion.
- Modelo base "uncensored": el base `llmfan46/Qwen3.6-35B-A3B-uncensored-heretic` ha sido modificado para reducir rechazos, lo que incrementa el riesgo de generar contenido inapropiado o no alineado con politicas de uso.
- Riesgo de alucinacion: al ser un adaptador de dialogo especializado en desambiguacion de codigos postales, puede producir respuestas genericas o incorrectas fuera de ese dominio.
- Sin validacion: la revision documentada no ejecuto validacion, por lo que no hay evidencia de generalizacion ni de ausencia de sobreajuste.
- Sesgos conocidos: no disponibles.
- Limitaciones de contexto e idioma: no disponibles; el adaptador no declara idiomas soportados.
- Caveat de produccion: el adaptador debe combinarse con el modelo base exacto con el que fue entrenado; cargarlo sobre otra revision del base puede degradar el comportamiento.
- Tamano del repo (141,7 GB) muy superior al de un LoRA tipico, lo que puede indicar pesos duplicados o checkpoints completos y complica el despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/AlisherAmirbek/Qwen3.6-35B-A3B-heretic-dialog-lora
- Modelo base: https://huggingface.co/llmfan46/Qwen3.6-35B-A3B-uncensored-heretic
- Paper de referencia citado en los tags (Lacoste et al., 2019, Machine Learning Impact calculator): https://arxiv.org/abs/1910.09700
- Calculadora de impacto: https://mlco2.github.io/impact#compute
