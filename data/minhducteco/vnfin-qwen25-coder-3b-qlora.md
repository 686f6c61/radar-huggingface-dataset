# MinhDucteco/vnfin-qwen25-coder-3b-qlora

## Resumen

`MinhDucteco/vnfin-qwen25-coder-3b-qlora` es un adaptador LoRA (PEFT) publicado en Hugging Face por el usuario MinhDucteco, entrenado sobre el modelo base cuantizado `unsloth/Qwen2.5-Coder-3B-Instruct-bnb-4bit`. El identificador del repositorio sugiere un ajuste orientado al dominio financiero vietnamita ("vnfin") aplicado sobre un modelo de codigo de 3.000 millones de parametros de la familia Qwen2.5-Coder. El repositorio ocupa 0,1 GB, lo que es coherente con un adaptador LoRA y no con pesos completos.

El modelo hereda la arquitectura transformer decoder-only de Qwen2.5-Coder-3B-Instruct, con una ventana de contexto de 32.768 tokens y soporte nativo de tool calling, pero el autor no documenta ningun detalle del proceso de entrenamiento: la model card es la plantilla por defecto de Hugging Face sin rellenar, con todos los campos marcados como "[More Information Needed]". No se especifican datos de entrenamiento, hiperparametros, licencia ni idiomas.

Su relevancia practica es limitada pero concreta: es un ejemplo de fine-tuning ligero con Unsloth sobre un modelo de codigo pequeno, desplegable en GPU de consumo, y puede servir como referencia para quien quiera reproducir un ajuste de dominio financiero sobre Qwen2.5-Coder-3B. No obstante, la ausencia de documentacion y de evaluacion publica impide considerarlo listo para produccion sin una validacion propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-Coder-3B-Instruct) con adaptador LoRA |
| Parametros totales | 3.000 millones (modelo base); parametros del adaptador no disponibles |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens (heredada del modelo base Qwen2.5-Coder-3B-Instruct) |
| Tipos de cuantizacion | Base cuantizado en 4 bits (bnb-4bit); cuantizaciones del adaptador no disponibles |
| Idiomas soportados | No disponibles (el modelo base soporta multiples idiomas, incluido vietnamita) |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Libreria | peft 0.22.0, transformers, unsloth |
| Pipeline | text-generation (conversational) |
| Tamano del repositorio | 0,1 GB |
| Modelo base | unsloth/Qwen2.5-Coder-3B-Instruct-bnb-4bit |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA entrenado con la libreria PEFT (version 0.22.0) y la infraestructura de Unsloth, acoplado a un Qwen2.5-Coder-3B-Instruct cuantizado en 4 bits mediante bitsandbytes. Qwen2.5-Coder-3B-Instruct es un transformer decoder-only con atencion por ventanas deslizantes y atencion completa combinadas, preentrenado por Alibaba sobre un corpus mixto de codigo y texto, con una fase de post-entrenamiento orientada a instrucciones y a razonamiento sobre codigo. El adaptador LoRA congela los pesos base y entrena matrices de bajo rango, lo que explica el tamano reducido del repositorio (0,1 GB).

No hay informacion disponible sobre el dataset de entrenamiento, el numero de tokens, la composicion del corpus, el uso de RLHF o DPO, ni sobre hiperparametros como rango de LoRA, alpha, tasa de aprendizaje o numero de pasos. Tampoco se documenta si el adaptador se entreno sobre el modelo cuantizado en 4 bits o sobre los pesos en precision completa, ni si se fusiono con la base. El nombre del repositorio sugiere un enfoque en finanzas vietnamitas, pero no hay evidencia publicada que lo confirme.

## Capacidades

- Generacion de texto y conversacion multi-turno en formato instruct, heredadas del modelo base.
- Generacion y completado de codigo en multiples lenguajes, con especial enfasis en tareas de programacion, segun las capacidades de Qwen2.5-Coder-3B-Instruct.
- Razonamiento sobre codigo, depuracion y explicacion de fragmentos, como capacidades del modelo base.
- Soporte de tool calling / function calling, heredado de la variante Instruct de Qwen2.5-Coder.
- Capacidades multilingues del modelo base, con soporte documentado de vietnamita en Qwen2.5; el adaptador podria reforzar el dominio financiero en ese idioma, aunque no esta verificado.
- Capacidades especificas del adaptador (dominio financiero vietnamita) no verificadas ni documentadas.
- No se dispone de informacion sobre modo de razonamiento explicito, vision o audio.

## Casos de uso

- Extraccion de datos financieros en vietnamita: el adaptador podria procesar informes, noticias o estados financieros en vietnamita y extraer entidades como cifras, fechas o ratios, aprovechando el ajuste de dominio sugerido por el nombre del repositorio. Requiere validacion propia antes de usarlo.
- Clasificacion de documentos financieros: con 32.768 tokens de contexto, puede clasificar contratos, informes trimestrales o articulos economicos en categorias predefinidas en una sola pasada.
- Asistente de codigo para pipelines financieros: el modelo base Qwen2.5-Coder-3B-Instruct genera codigo en Python, SQL o JavaScript; el adaptador podria especializarse en scripts de analisis financiero, aunque no hay evaluacion que lo confirme.
- Prototipado rapido en GPU de consumo: al ser un adaptador LoRA sobre una base de 3B en 4 bits, cabe en GPUs de 8 GB de VRAM, lo que permite experimentar localmente con fine-tuning y despliegue sin infraestructura cloud.
- Generacion de informes resumidos: a partir de transcripciones o documentos largos en vietnamita, el modelo puede producir resumenes estructurados, con la advertencia de que la calidad no esta evaluada.
- Educacion y formacion en NLP financiero: sirve como caso de estudio reproducible de fine-tuning con Unsloth y PEFT sobre un modelo de codigo pequeno, util para investigadores que quieran replicar el flujo con sus propios datos.
- Integracion en pipelines de CI/CD para revision de codigo: el modelo base soporta tool calling y generacion de codigo, por lo que podria integrarse en tareas de revision o generacion de tests, siempre que se valide el comportamiento del adaptador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye evaluaciones, y el autor no proporciona metricas de MMLU, HumanEval, GSM8K ni de ninguna otra tarea. Tampoco hay comparaciones con el modelo base sin adaptador, por lo que no es posible cuantificar el efecto del fine-tuning.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base en 4 bits requiere aproximadamente 2,5-3 GB de VRAM para los pesos, mas overhead de activaciones y contexto. Con el adaptador LoRA cargado, el consumo adicional es minimo (decenas de MB). En cuantizacion GGUF Q4_K_M, el modelo base ronda los 2 GB.
- GPU recomendadas: cualquier GPU con 8 GB de VRAM o mas es suficiente, incluidas RTX 3060 Ti, RTX 4060, RTX 4070 y RTX 4090. Para despliegue en servidor, A100, H100 o L40S ofrecen margen sobrado y mayor throughput.
- Cabe en GPU de consumo: si, en tarjetas de 8 GB o superiores. En 6 GB puede funcionar con contexto reducido y cuantizacion agresiva.
- Opciones de despliegue: transformers con PEFT para cargar el adaptador sobre la base; vLLM y TGI para servir el modelo fusionado; llama.cpp y Ollama si se convierte a GGUF tras fusionar el adaptador con la base; Unsloth para reentrenamiento o fusion.
- Latencia y throughput estimados: no disponibles. No hay datos publicados por el autor. En una RTX 4090 con el modelo base en 4 bits, cabria esperar decenas de tokens por segundo, pero es una estimacion no verificada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| MinhDucteco/vnfin-qwen25-coder-3b-qlora | 3B (base) + LoRA | 32.768 | No disponible | Hugging Face, 0 descargas | Adaptador sin documentar |
| Qwen2.5-Coder-3B-Instruct | 3B | 32.768 | Apache 2.0 (segun el modelo base de Qwen) | Hugging Face, ampliamente usado | Modelo base oficial, con evaluacion publicada |
| Qwen2.5-Coder-7B-Instruct | 7B | 32.768 | Apache 2.0 | Hugging Face | Mayor calidad de codigo, requiere mas VRAM |
| DeepSeek-Coder-1.3B-Instruct | 1,3B | 16.384 | Licencia propia de DeepSeek | Hugging Face | Alternativa mas pequena para codigo |

La comparativa con el modelo base es la mas relevante: el adaptador no aporta capacidades nuevas documentadas y su unico valor diferencial seria el ajuste de dominio, no verificado. Frente a Qwen2.5-Coder-7B-Instruct, el modelo de 3B sacrifica calidad de codigo a cambio de menor huella de memoria.

## Limitaciones y advertencias

- Model card sin rellenar: todos los campos de la plantilla estan como "[More Information Needed]", incluidos licencia, idiomas, datos de entrenamiento y evaluacion. Esto impide conocer las condiciones de uso.
- Licencia no disponible: no se puede asumir uso comercial permitido. Habria que verificar la licencia del modelo base (Qwen2.5-Coder-3B-Instruct se distribuye bajo Apache 2.0) y consultar al autor del adaptador.
- Riesgo de alucinacion: como cualquier modelo de 3B, especialmente en dominio financiero, puede inventar cifras, entidades o referencias. No hay evaluacion que mida este riesgo.
- Sesgos conocidos: no documentados. El modelo base Qwen2.5-Coder tiene sesgos propios de su corpus de entrenamiento, y el adaptador podria introducir sesgos adicionales derivados de datos financieros vietnamitas no especificados.
- Limitaciones de contexto e idioma: el contexto de 32.768 tokens es adecuado para documentos medios, pero no para libros completos. El soporte de vietnamita no esta verificado en el adaptador.
- Caveat de produccion: el repositorio tiene 0 descargas y 0 likes, lo que sugiere que no ha sido validado por la comunidad. No se recomienda su uso en produccion sin una evaluacion exhaustiva propia.
- Dependencia de la base cuantizada: el adaptador se entreno sobre `unsloth/Qwen2.5-Coder-3B-Instruct-bnb-4bit`, por lo que cargarlo sobre los pesos en precision completa puede degradar el comportamiento.
- Sin informacion sobre el proceso de fusion: no se indica si el adaptador debe fusionarse con la base antes de servir, ni si es compatible con vLLM o llama.cpp sin conversion previa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/MinhDucteco/vnfin-qwen25-coder-3b-qlora
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-Coder-3B-Instruct-bnb-4bit
- Modelo Qwen2.5-Coder-3B-Instruct original: https://huggingface.co/Qwen/Qwen2.5-Coder-3B-Instruct
- Paper de LoRA (referenciado en los tags): https://arxiv.org/abs/1910.09700
- Libreria PEFT: https://github.com/huggingface/peft
- Unsloth: https://github.com/unslothai/unsloth
