# jpivarski/Llama-3.2-3B-base-q4f16_1-MLC

## Resumen

Llama-3.2-3B-base-q4f16_1-MLC es una conversion al formato MLC (Machine Learning Compilation) del modelo base Llama-3.2-3B de Meta, es decir, la version preentrenada sin ajuste por instrucciones. La publica el desarrollador jpivarski (Jim Pivarski) como artefacto de soporte para una charla divulgativa titulada "How Chatbots Work", y su proposito es ejecutar el modelo directamente en el navegador mediante WebLLM sobre WebGPU. El modelo original tiene 3.210 millones de parametros y una ventana de contexto de 128.000 tokens, aunque esta conversion fija la ventana de ejecucion en 4096 tokens.

La relevancia de esta ficha no esta en el modelo en si, sino en el pipeline de cuantizacion y despliegue: demuestra como convertir pesos en bfloat16 a un formato q4f16_1 (pesos de 4 bits agrupados de 32 en 32, con aritmetica en coma flotante de 16 bits) que cabe en 1,8 GB de repositorio y se carga en un navegador de escritorio con soporte de shader-f16 en WebGPU. Al ser un modelo base y no instruct, su comportamiento es de completado de texto: continua documentos y sigue patrones de ejemplos few-shot, pero no responde preguntas ni obedece instrucciones.

Es un artefacto muy especifico, con 15 descargas y sin pipeline declarado, pensado para demos educativas y experimentacion con inferencia local en el navegador, no para producción. Quien busque un asistente conversacional debe usar la variante Instruct; quien busque estudiar cuantizacion MLC o el comportamiento de un modelo base en few-shot encontrara aqui un caso reproducible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), segun el modelo base meta-llama/Llama-3.2-3B |
| Parametros totales | 3.210 millones (3B, segun el modelo base) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 128.000 tokens en el modelo original; esta conversion se ejecuta con context_window_size de 4096 tokens en WebLLM |
| Tipos de cuantizacion | q4f16_1: pesos de 4 bits en grupos de 32, escalas y aritmetica en FP16; existe una variante q4f32_1 como fallback |
| Idiomas soportados | no disponible (la model card no los detalla; el modelo base Llama 3.2 declara soporte oficial de ingles, aleman, frances, italiano, portugues, hindi, espanol y tailandes) |
| Licencia | llama3.2 (Llama 3.2 Community License, Copyright Meta Platforms, Inc.) |
| Formato de pesos | MLC (artefacto compilado para WebLLM/WebGPU); derivado de pesos bfloat16 del modelo base |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.2 3B: un transformer decoder-only denso con atencion causal, normalizacion RMSNorm y activacion SwiGLU, entrenado por Meta sobre datos no especificados en la informacion disponible. Esta publicacion no entrena ni ajusta el modelo: solo lo convierte. El proceso se describe en `training/convert_to_webllm.py` del repositorio de la charla y se implementa en numpy siguiendo la cuantizacion por grupos de MLC LLM. El autor reporta que, comparado con la conversion propia de MLC de Llama-3.2-1B-Instruct, las escalas son identicas y los pesos de 4 bits difieren en un paso en menos del 0,2 % de los casos, en fronteras de redondeo.

La innovacion tecnica relevante es el empaquetado q4f16_1 para WebGPU: los pesos se almacenan en 4 bits con escalas por grupo de 32 y la aritmetica se realiza en FP16, lo que requiere la extension `shader-f16` de WebGPU (presente en la mayoria de Macs y portatiles Windows). Para navegadores sin esa extension existe la variante q4f32_1. No hay datos en la informacion proporcionada sobre numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO, porque se trata de un modelo base preentrenado unicamente.

## Capacidades

- Generacion y completado de texto autoregresivo, propio de un modelo base preentrenado.
- Continuacion de documentos y seguimiento de patrones a partir de ejemplos few-shot en el prompt.
- Razonamiento implicito de siguiente token; no dispone de modo de pensamiento explicito ni etiquetas think.
- No soporta instrucciones ni conversacion multi-turno de forma nativa (no es Instruct ni Chat).
- Tool calling y function calling: no disponibles de forma fiable en un modelo base.
- Capacidades de agente y razonamiento multi-paso: no disponibles.
- Multilingue: heredado del modelo base Llama 3.2; no verificado en esta conversion.
- Vision, audio o modalidades adicionales: no disponibles (es un modelo solo de texto).
- Ejecucion en navegador via WebLLM sobre WebGPU, con decodificacion en cliente sin servidor.

## Casos de uso

- Demos educativas de funcionamiento de chatbots: el modelo completa texto y permite ilustrar en vivo, dentro del navegador, como un modelo base predice el siguiente token sin capa de instrucciones; es el proposito original de la publicacion.
- Prototipado de inferencia en navegador: validar una integracion WebLLM con WebGPU y medir tiempos de carga y generacion en hardware de usuario final antes de invertir en infraestructura de servidor.
- Completado de texto en herramientas de escritura offline: continuar parrafos o plantillas con un modelo de 3B que cabe en 1,8 GB y no requiere conexion tras la descarga inicial.
- Experimentacion con cuantizacion MLC: comparar la salida de esta conversion q4f16_1 con los pesos bfloat16 originales para estudiar el impacto del redondeo en grupos de 32.
- Generacion de texto con privacidad por diseno: al ejecutarse en el cliente, los prompts no salen del navegador, util para demos con datos sensibles o entornos sin backend.
- Investigacion sobre few-shot prompting en modelos base: evaluar como el modelo infiere tareas a partir de ejemplos sin ajuste por instrucciones, en un entorno reproducible y ligero.
- Docencia y talleres: material listo para usar en charlas sobre LLM, con codigo de conversion publicado y pesos descargables de 1,8 GB.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de MMLU, HumanEval, GSM8K ni similares, y al tratarse de una conversion de cuantizacion de un modelo base no se aportan evaluaciones propias.

## Requisitos de hardware

- VRAM/espacio de pesos: aproximadamente 1,8 GB de repositorio; en ejecucion WebGPU el modelo reside en memoria de GPU del navegador, con overhead adicional de buffers y cache KV.
- GPU recomendadas: cualquier GPU con WebGPU y soporte de `shader-f16` (mayoria de Macs con Apple Silicon y portatiles Windows con GPU integrada o dedicada reciente); en el fallback q4f32_1 no se requiere shader-f16.
- Cabe en GPU de consumo: si, el objetivo del formato es ejecutarse en navegadores de portatiles convencionales; no se especifican modelos concretos de GPU en la informacion disponible.
- Opciones de despliegue: WebLLM (via MLC LLM) en navegador; el artefacto esta compilado para WebGPU y requiere cargar la libreria wasm de Llama-3.2-3B-Instruct q4f16_1 (v0_2_87) por compatibilidad de arquitectura.
- Contexto de ejecucion: 4096 tokens configurados con `context_window_size`; el modelo base soporta 128.000 tokens pero esta conversion no los aprovecha por defecto.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / despliegue | Licencia | Notas |
|---|---|---|---|---|---|
| Llama-3.2-3B-base-q4f16_1-MLC (este) | 3B | 4096 en ejecucion (128k en origen) | MLC / WebLLM en navegador | llama3.2 | Modelo base, sin instrucciones; conversion de jpivarski |
| Llama-3.2-3B-Instruct (MLC) | 3B | 4096 en ejecucion | MLC / WebLLM en navegador | llama3.2 | Version instructiva de MLC; mismo wasm compatible; recomendada para chat |
| Llama-3.2-1B-Instruct (MLC) | 1B | no disponible | MLC / WebLLM en navegador | llama3.2 | Menor huella, usado por el autor como referencia de cuantizacion |
| Llama-3.2-3B (Meta, original) | 3B | 128.000 | safetensors / bfloat16, servidor | llama3.2 | Pesos de referencia sin cuantizar; requiere GPU de servidor |

## Limitaciones y advertencias

- Es un modelo base: no responde preguntas ni sigue instrucciones; usarlo como chatbot produce continuaciones, no respuestas.
- WebLLM omite el token de inicio de texto en las completaciones crudas, por lo que hay que anteponer `<|begin_of_text|>` al prompt; omitirlo degrada la calidad de forma notable.
- La ventana de contexto efectiva esta fijada en 4096 tokens, muy por debajo de los 128.000 del modelo original.
- Requiere WebGPU con `shader-f16`; en navegadores sin esa extension hay que usar la variante q4f32_1, con mayor uso de memoria.
- La cuantizacion de 4 bits introduce perdida de precision respecto a bfloat16, aunque el autor reporta diferencias en menos del 0,2 % de pesos.
- Riesgo de alucinacion y de sesgos heredados del corpus de preentrenamiento de Llama 3.2; no se documentan evaluaciones de sesgo en esta publicacion.
- La licencia Llama 3.2 Community License impone condiciones al uso comercial y a la redistribucion; debe revisarse LICENSE y la Acceptable Use Policy antes de integrarlo en un producto.
- Artefacto con muy poca adopcion (15 descargas, 0 likes) y sin mantenimiento declarado; no hay garantias de soporte.
- No hay datos publicados de latencia, throughput ni calidad, por lo que no es adecuado como base para decisiones de produccion sin evaluacion propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jpivarski/Llama-3.2-3B-base-q4f16_1-MLC
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B
- Repositorio de la charla "How Chatbots Work" (incluye `training/convert_to_webllm.py`): https://github.com/jpivarski-talks/ai-in-5-demos
- MLC LLM: https://llm.mlc.ai
- WebLLM: https://github.com/mlc-ai/web-llm
- Librerias wasm de WebLLM: https://github.com/mlc-ai/binary-mlc-llm-libs
