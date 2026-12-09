# bootingai/sei-orpo-disposition

## Resumen

sei-orpo-disposition es un adaptador LoRA de alineamiento por preferencias (ORPO) desarrollado por bootingai para Security Event Intelligence (SEI), una tarea de triaje estructurado en centros de operaciones de seguridad (SOC). El adaptador produce JSON con esquema fijo que encadena la disposición de un evento (por ejemplo, verdadero positivo, falso positivo o necesidad de mas datos), la tecnica MITRE ATT&CK asociada, la severidad, la evidencia fundamentada y las acciones recomendadas. No es un modelo completo: se carga sobre fdtn-ai/Foundation-Sec-8B, un Llama 3.1 8B con preentrenamiento continuado en dominio de seguridad por Foundation AI en Cisco.

El interes practico reside en la combinacion de tres piezas: una base especializada en ciberseguridad, un adaptador de bajo rango (r=32, alpha=64) entrenado con ORPO para alinear el formato y la calidad del triaje, y un pipeline de decodificacion guiada por esquema que restringe la salida al JSON esperado. El resultado es un modelo pequeno (0,4 GB de adaptador) que puede desplegarse en infraestructura modesta y que prioriza la precision estructural sobre la generacion libre.

La relevancia es acotada pero clara: ofrece un punto de partida reproducible para equipos que quieran automatizar el triaje asistido de alertas SOC con un modelo de 8B, sin depender de APIs propietarias, aunque con rendimiento modesto en las metricas publicadas (F1 macro de disposicion 0,490 en el conjunto sellado de 49 ejemplos) y varias advertencias de licencia y de uso que conviene leer antes de plantearlo en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1 8B) con adaptador PEFT LoRA |
| Parametros totales | 8B en el modelo base; adaptador LoRA de bajo rango (r=32, alpha=64, lr=5e-6, beta=0.1); numero exacto de parametros del adaptador no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Llama 3.1, valor exacto no confirmado) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del despliegue del base) |
| Idiomas soportados | ingles (segun la model card) |
| Licencia | Llama 3.1 Community License (pesos del adaptador y linaje Llama 3.1); deltas de preentrenamiento de Foundation-Sec bajo Apache-2.0; codigo de entrenamiento/inferencia SEI bajo Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere los pesos del base Foundation-Sec-8B |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Foundation-Sec-8B, un Llama 3.1 de 8B parametros sometido a preentrenamiento continuado en dominio de ciberseguridad por Foundation AI en Cisco. Sobre esa base, bootingai entrena un LoRA con r=32 y alpha=64 mediante ORPO (Odds Ratio Preference Optimization), una variante de alineamiento por preferencias que combina la perdida de modelado de lenguaje con una penalizacion sobre pares preferidos/rechazados en una sola etapa, sin necesidad de una fase separada de RLHF. La configuracion publicada incluye learning rate 5e-6 y beta=0.1.

El objetivo del entrenamiento es que el modelo emita un JSON estructurado de triaje SOC: disposicion, tecnica ATT&CK, severidad, evidencia fundamentada y acciones recomendadas. La model card indica que parte de las etiquetas del mix de entrenamiento son plateadas o sinteticas, y que los datos incluyen corpus abiertos con sus propias licencias (GUIDE via Kaggle, datos de Atomic/OTRF y material semilla). El adaptador esta pensado para usarse junto con decodificacion guiada por esquema y un verificador del proyecto, no en generacion libre.

## Capacidades

- Generacion de JSON estructurado de triaje SOC con esquema fijo (disposicion, ATT&CK, severidad, evidencia, acciones).
- Clasificacion de disposicion de eventos de seguridad, incluyendo la abstencion explicita mediante la etiqueta needs_more_data.
- Mapeo a tecnicas MITRE ATT&CK.
- Asignacion de severidad y generacion de evidencia fundamentada en el evento de entrada.
- Recomendacion de acciones de respuesta, limitadas a caracter asistido.
- Generacion de texto conversacional heredada del base (pipeline text-generation).
- Capacidad multilingue limitada al ingles segun la model card.
- No se documentan capacidades de vision, audio, tool calling ni modo de razonamiento extendido.

## Casos de uso

- Triaje asistido de alertas SOC: el modelo recibe un evento de seguridad y devuelve un JSON con disposicion, tecnica ATT&CK y severidad, que un analista revisa antes de actuar. Es adecuado porque la salida esta restringida por esquema y el modelo esta entrenado especificamente para esa tarea.
- Enriquecimiento de tickets de SIEM/SOAR: integrado en un pipeline que consume alertas y adjunta el JSON de triaje como metadatos, reduciendo el trabajo manual de clasificacion inicial.
- Priorizacion de colas de analisis: la severidad y la disposicion generadas permiten ordenar la cola de alertas por criticidad antes de la revision humana.
- Generacion de borradores de evidencia para informes: el campo de evidencia fundamentada sirve como punto de partida para documentar por que un evento se clasifica de una determinada manera, siempre con validacion humana.
- Evaluacion comparativa de modelos de seguridad: al ser un adaptador pequeno y reproducible sobre una base publica, sirve para comparar estrategias de alineamiento (ORPO frente a otras) en tareas de triaje estructurado.
- Formacion y simulacion en entornos SOC: con datos sinteticos o de laboratorio, el modelo puede generar ejemplos de triaje para entrenar a analistas, dado que no requiere infraestructura de GPU de gran escala.
- Prototipado de asistentes de seguridad en local: el adaptador de 0,4 GB se carga sobre el base de 8B en una unica GPU, lo que permite iterar en estaciones de trabajo sin depender de servicios externos.

## Benchmarks y rendimiento

Los unicos datos publicados en la model card corresponden a una evaluacion con decodificacion guiada sobre un conjunto sellado de 49 ejemplos, en una sola ejecucion y sin semilla de entrenamiento ORPO fijada:

| Metrica | Resultado |
|---|---|
| F1 macro de disposicion | 0,490 |
| F1 exacto de tecnica | 0,412 |
| F1 de evidencia | 0,280 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ni comparaciones directas con modelos alternativos.

## Requisitos de hardware

- VRAM estimada para inferencia: el base es un modelo de 8B; en FP16 requiere aproximadamente 16 GB solo para pesos, mas memoria para KV cache y el adaptador. En cuantizacion de 8 bits, alrededor de 8-9 GB; en 4 bits, alrededor de 5-6 GB. Estas cifras son estimaciones por tamano y no estan confirmadas en la informacion proporcionada.
- GPU recomendadas: A100 o H100 para despliegue en FP16 con concurrencia; RTX 4090 (24 GB) para FP16 en una sola GPU; RTX 3090 o GPUs con 16 GB o mas para cuantizacion de 8 bits.
- Cabe en GPU de consumo: si, en GPUs con 16 GB o mas en cuantizacion, y en GPUs de 8-12 GB con cuantizacion de 4 bits, sujeto a verificacion.
- Opciones de despliegue: peft + transformers (metodo documentado), vLLM o TGI con soporte de adaptadores LoRA, y llama.cpp/Ollama si se fusiona el adaptador con el base y se convierte a GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sei-orpo-disposition (este) | 8B base + LoRA | no disponible | Triaje SOC estructurado con ORPO | Llama 3.1 Community | Hugging Face (adaptador) |
| fdtn-ai/Foundation-Sec-8B | 8B | no disponible | Base de seguridad sin adaptador de triaje | Apache-2.0 en deltas, Llama 3.1 en linaje | Hugging Face (gated) |
| Llama 3.1 8B Instruct | 8B | 128K (segun documentacion de Meta) | Instrucciones generales | Llama 3.1 Community | Hugging Face |
| Modelos de triaje SOC propietarios | no disponible | no disponible | Triaje SOC | Propietaria | APIs comerciales |

La comparacion cuantitativa de rendimiento entre estas alternativas no esta disponible en la informacion proporcionada. La diferencia principal de este adaptador frente a un Llama 3.1 generico es la especializacion en el esquema de triaje y la base de seguridad; frente a soluciones propietarias, la ventaja es la reproducibilidad y el control local, y la desventaja es el rendimiento medido, que es modesto.

## Limitaciones y advertencias

- Uso asistido unicamente: las acciones de alto impacto, como el containment, requieren aprobacion humana explicita; el modelo no esta disenado para respuesta autonoma.
- Riesgo de sobre- o infra-abstencion: puede emitir needs_more_data cuando no procede o dejar de emitirlo cuando seria necesario; el ajuste de certeza puede degradar otras habilidades.
- Etiquetas plateadas o sinteticas en parte del mix de entrenamiento, lo que puede introducir sesgos y errores sistematicos en la clasificacion.
- Rendimiento medido modesto: F1 macro de disposicion de 0,490 y F1 de evidencia de 0,280 en 49 ejemplos, en una sola ejecucion y sin semilla fijada; la varianza no esta caracterizada.
- Licencia: los pesos son derivados de Llama 3.1 y estan sujetos a la Llama 3.1 Community License, ademas de los terminos de Foundation-Sec; no deben tratarse como Apache-2.0. El uso comercial requiere aceptar y cumplir esas condiciones.
- Requiere los pesos del base Foundation-Sec-8B, que estan sujetos a gating y terminos propios en Hugging Face.
- Idioma: solo ingles segun la model card; el rendimiento en castellano no esta documentado.
- Riesgo de alucinacion en los campos de evidencia y acciones recomendadas, especialmente si se usa sin decodificacion guiada ni verificador.
- Longitud de contexto no confirmada en la informacion proporcionada; no debe asumirse un valor concreto sin verificarlo contra el base.

## Enlaces

- Adaptador en Hugging Face: https://huggingface.co/bootingai/sei-orpo-disposition
- Modelo base Foundation-Sec-8B: https://huggingface.co/fdtn-ai/Foundation-Sec-8B
- Licencia Llama 3.1 Community: https://www.llama.com/llama3_1/license/
