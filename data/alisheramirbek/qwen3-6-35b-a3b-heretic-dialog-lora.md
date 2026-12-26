# AlisherAmirbek/Qwen3.6-35B-A3B-heretic-dialog-lora

## Resumen

Qwen3.6-35B-A3B-heretic-dialog-lora es un adaptador LoRA de tipo PEFT publicado por el usuario AlisherAmirbek sobre el modelo base llmfan46/Qwen3.6-35B-A3B-uncensored-heretic, que a su vez deriva de la familia Qwen3.6-35B-A3B. El adaptador se ha entrenado mediante SFT conversacional (dialog SFT) para ajustar el comportamiento del modelo en interacciones de tipo chat, incluyendo un conjunto de datos especifico orientado a preguntas sobre ubicaciones a partir de codigos postales.

El artefacto se distribuye como repositorio PEFT con pesos en safetensors (tamano del repo: 145,5 GB) y se integra con el ecosistema transformers/trl/unsloth. Su relevancia practica reside en que permite aplicar un ajuste conversacional sobre un modelo base "uncensored" sin reentrenar la totalidad de los pesos, y en que documenta un proceso de entrenamiento concreto (QLoRA rango 16, alpha 32, 347 pasos de optimizacion, batch efectivo 4, 1.385 objetivos de entrenamiento) con fecha de actualizacion 2026-12-23.

La model card esta mayoritariamente sin completar (campos "[More Information Needed]"), por lo que gran parte de las especificaciones tecnicas, licencia e idiomas no estan disponibles. El modelo registra 190 descargas y 1 like en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre modelo base de la familia Qwen3.6-35B-A3B; arquitectura interna del base no disponible |
| Parametros totales | No disponible (el identificador indica 35B totales en el base; no confirmado en la informacion) |
| Parametros activos | No disponible (el identificador sugiere 3B activos por el sufijo A3B; no confirmado) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el adaptador se entreno con QLoRA, lo que implica cuantizacion durante el entrenamiento, no necesariamente en inferencia) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (formato PEFT/LoRA); libreria peft 0.19.1 |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA, no un modelo completo. Se aplica sobre el checkpoint llmfan46/Qwen3.6-35B-A3B-uncensored-heretic. Segun la model card, el entrenamiento mas reciente (etapa 1 de dialog SFT) incorpora 46 filas nuevas en las que el usuario envia unicamente un numero con apariencia de codigo postal y la respuesta pide aclaracion sobre que zona se pregunta; el formato de entrada se ajusto para coincidir con el texto en produccion, sin recuentos de tarjetas y con la formulacion "links shown to the user". Los objetivos del resto de registros se mantuvieron sin cambios.

Los hiperparametros documentados son: 1.385 objetivos de entrenamiento, una epoca desde el base fijado, 347 pasos de optimizador, batch efectivo 4 (microbatch 1, acumulacion 4), tasa de aprendizaje 2e-4 con schedule lineal, AdamW de 8 bits y semilla 3407. El adaptador usa QLoRA con rango 16, alpha 32 y dropout 0. No se ejecuto validacion durante este entrenamiento, por lo que la revision no tiene perdida de validacion; la perdida media de entrenamiento fue 1,580594. No se documenta composicion del dataset, numero total de tokens ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en formato de chat (pipeline text-generation, tag conversational).
- Ajuste especifico para dialogos multi-turno mediante SFT.
- Manejo de consultas ambiguas: el conjunto de entrenamiento incluye peticiones de aclaracion cuando el usuario envia solo un numero tipo codigo postal.
- Capacidades procedentes del modelo base (razonamiento, codigo, matematicas, tool calling, agentes, multilingue) no estan documentadas en la informacion del adaptador.
- No se documentan modos especiales como vision, audio o etiquetas think en la informacion disponible.

## Casos de uso

- Asistentes conversacionales de atencion al cliente: el adaptador esta entrenado para SFT conversacional y para pedir aclaraciones ante entradas ambiguas, lo que resulta util en bots que reciben identificadores o codigos sueltos y deben confirmar la intencion antes de responder.
- Gestion de solicitudes basadas en codigo postal: el ajuste incorpora explicitamente un flujo de pregunta-respuesta para determinar la zona del usuario cuando solo envia un numero, aplicable a servicios de entrega, localizacion de tiendas o cobertura.
- Prototipos de chat sin filtros: al derivar de un base etiquetado como uncensored, sirve para experimentar con dialogos en dominios donde otros modelos aplican rechazos; requiere revision etica y legal antes de uso en produccion.
- Evaluacion de tecnicas de PEFT: el repositorio documenta hiperparametros completos de QLoRA (rango, alpha, dropout, LR, semilla), por lo que es util como referencia reproducible para investigacion sobre adaptadores de dialog SFT.
- Ajuste de tono y formato de respuesta: al ser un adaptador pequeno sobre un base grande, permite cambiar el estilo conversacional (por ejemplo, aclaraciones breves) manteniendo las capacidades del modelo base, siempre que estas existan en el base.
- Investigacion sobre alineacion y seguridad: el contraste entre un base "heretic/uncensored" y el adaptador de dialogo permite estudiar como el SFT modifica comportamientos de rechazo y aclaracion, con interes para estudios de seguridad de LLM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma especifica para el adaptador; al cargarse sobre un base de la familia Qwen3.6-35B-A3B, los requisitos vendran determinados por el base (el tamano del repo es de 145,5 GB, lo que sugiere pesos completos o multiples formatos en el repositorio).
- GPU recomendadas: no disponibles en la informacion; en funcion del base, serian necesarias GPUs de clase数据中心 (A100/H100) o configuraciones multi-GPU para precision completa, y cuantizacion para consumer.
- Uso en GPU consumer: no confirmado. Con el sufijo A3B (posible MoE con pocos parametros activos) un base de este tipo suele requerir cuantizacion para caber en GPUs de 24 GB; no hay datos verificados en la fuente.
- Opciones de despliegue: el artefacto es PEFT (peft 0.19.1), pensado para transformers; no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI. La integracion con GGUF no esta disponible en la informacion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.6-35B-A3B-heretic-dialog-lora (este) | No disponible (base 35B/A3B segun ID) | No disponible | Sin benchmarks publicados | No disponible | Hugging Face (190 descargas, 1 like) |
| llmfan46/Qwen3.6-35B-A3B-uncensored-heretic (base) | Segun ID: 35B totales / A3B activos | No disponible | No disponible | No disponible | Hugging Face |
| Adaptadores LoRA de dialogo comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

No hay datos suficientes para comparar con alternativas concretas de la misma categoria.

## Limitaciones y advertencias

- La model card del autor esta sin completar en la mayoria de secciones (desarrollador, licencia, idiomas, datos, evaluacion), lo que impide verificar condiciones de uso.
- Licencia no disponible: no se puede confirmar si se permite uso comercial.
- Base "uncensored/heretic": puede producir contenido sensible o no alineado con politicas; requiere moderacion adicional en produccion.
- No se ejecuto validacion durante el ultimo entrenamiento, por lo que no hay medida objetiva de calidad tras el ajuste.
- Riesgo de alucinacion: no evaluado en la informacion disponible.
- Sesgos conocidos: no documentados.
- Longitud de contexto e idiomas soportados: no disponibles; no asumir capacidades multilingues del base sin verificacion.
- El nombre del repositorio sugiere arquitectura MoE, pero la informacion no lo confirma de forma explicita; verificar la model card del base antes de planificar despliegues.
- El contenido de la model card incluye placeholders sin rellenar y una seccion de "Dialog training update" con fecha 2026-11-06, lo que indica un historial de cambios que conviene revisar.

## Enlaces

- Hugging Face: https://huggingface.co/AlisherAmirbek/Qwen3.6-35B-A3B-heretic-dialog-lora
- Modelo base: https://huggingface.co/llmfan46/Qwen3.6-35B-A3B-uncensored-heretic
- Paper citado sobre impacto ambiental: https://arxiv.org/abs/1910.09700
- Calculadora de impacto: https://mlco2.github.io/impact#compute
