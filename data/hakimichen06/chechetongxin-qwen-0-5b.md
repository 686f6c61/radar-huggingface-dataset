# hakimichen06/chechetongxin-qwen-0.5b

## Resumen

Chechetongxin-qwen-0.5b es un modelo de lenguaje especializado en el dominio de comunicaciones vehiculares (V2V/V2X) y acoplamiento virtual (virtual coupling) de ferrocarriles, desarrollado por el usuario hakimichen06. Se trata de un ajuste fino mediante LoRA sobre el modelo base Qwen2.5-0.5B-Instruct de Alibaba, orientado a responder preguntas tecnicas de dominio mediante una combinacion de generacion de texto y recuperacion aumentada (RAG).

El modelo resuelve el problema de obtener respuestas precisas en un nicho tecnico muy concreto: protocolos de comunicacion tren-tierra, formatos de trama, acoplamiento virtual y estandares ferroviarios. Para ello, el autor proporciona no solo los pesos ajustados, sino tambien un script de RAG en Python puro sin dependencias, un conjunto de datos de 307 pares pregunta-respuesta y una guia de despliegue para Raspberry Pi.

Su relevancia radica en que demuestra un flujo completo de especializacion de bajo coste (0.5B parametros, LoRA de 8.68 MB) para un dominio industrial regulado, con despliegue viable en hardware muy limitado. El modelo esta etiquetado unicamente para chino (`zh`) y su licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 0.5B (segun el modelo base Qwen2.5-0.5B-Instruct) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen2.5-0.5B-Instruct) |
| Tipos de cuantizacion | GGUF (formato incluido en los tags del repo); safetensors |
| Idiomas soportados | chino (`zh`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y GGUF; LoRA en subcarpeta `lora/` (8.68 MB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-0.5B-Instruct, un transformer decoder-only de 0.5B parametros con atencion causal estandar y mecanismos de RoPE y SwiGLU propios de la familia Qwen2. El ajuste se realizo mediante LoRA (Low-Rank Adaptation), lo que permite mantener los pesos base congelados y entrenar solo adaptadores de bajo rango. El autor reporta 30 epocas de entrenamiento con una perdida de entrenamiento que pasa de 27 a 5.3 (valor final reportado como 11.06 en la model card, con la secuencia 27 → 5.3).

El conjunto de datos de entrenamiento consta de 307 pares pregunta-respuesta en chino, construidos a partir de literatura publicada sobre comunicaciones vehiculares y acoplamiento virtual ferroviario. No se reporta el numero total de tokens de entrenamiento ni si se aplico RLHF o DPO adicional. La innovacion principal no es arquitectonica sino de producto: el autor combina el modelo generativo con un script de RAG en Python puro (`rag_chechetongxin.py`) que recupera fragmentos relevantes de la base de conocimiento antes de generar la respuesta, lo que mejora la precision factual en un dominio donde la generacion libre tiende a alucinar.

## Capacidades

- Generacion de texto en chino sobre dominio ferroviario y de comunicaciones V2V/V2X.
- Respuesta a preguntas tecnicas sobre formatos de trama, protocolos de comunicacion tren-tierra y acoplamiento virtual.
- Integracion con pipeline RAG propio (script `rag_chechetongxin.py`) para respuestas con recuperacion documental.
- Ajuste fino ligero (LoRA) que permite reentrenar o adaptar a otros subdominios con recursos minimos.
- Capacidades heredadas del modelo base Qwen2.5-0.5B-Instruct: generacion de texto general, comprension basica y soporte de instrucciones.
- No se reporta soporte explicito de tool calling, function calling, agentes multi-paso, vision, audio ni modo de razonamiento extendido (etiquetas think).
- Capacidad multilingue limitada al chino segun la etiqueta de idioma del repositorio.

## Casos de uso

- Asistente tecnico de consulta para ingenieros ferroviarios: el modelo, combinado con el script de RAG, responde preguntas sobre formatos de trama y protocolos V2V/V2X recuperando fragmentos de la base de conocimiento, lo que reduce alucinaciones en un dominio regulado.
- Formacion y onboarding de personal: se puede desplegar en una Raspberry Pi (segun la guia incluida) para que tecnicos noveles consulten conceptos de acoplamiento virtual y comunicacion tren-tierra en entornos sin conectividad.
- Base para un sistema de documentacion interactiva: integrado en un portal web interno, permite preguntas en lenguaje natural sobre estandares y especificaciones tecnicas, con el RAG aportando las citas.
- Prototipo de validacion de dominio: sirve como referencia para evaluar si un modelo de 0.5B con LoRA y 307 ejemplos es suficiente para un nicho tecnico antes de invertir en modelos mayores.
- Punto de partida para reentrenamiento: el LoRA de 8.68 MB y el dataset de 307 pares permiten adaptar el modelo a otros subdominios ferroviarios (senalizacion, ERTMS, etc.) con coste minimo.
- Despliegue en entornos embarcados o de campo: al caber en hardware de bajo consumo (Raspberry Pi), puede usarse en equipos de via o estaciones remotas para consultas offline.
- Filtro de preguntas frecuentes en soporte interno: el modelo puede clasificar y responder consultas repetitivas sobre comunicaciones V2V, derivando las complejas a un humano.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor reporta unicamente dos metricas propias:

| Metrica | Valor |
|---|---|
| Epocas de entrenamiento LoRA | 30 |
| Perdida de entrenamiento | 11.06 (inicio 27, final 5.3 segun la model card) |
| Precision de recuperacion RAG | 4/5 exactas |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en cuantizacion de 4 bits (GGUF Q4), alrededor de 1-1.5 GB en fp16 para un modelo de 0.5B parametros.
- GPU recomendadas: cualquier GPU consumer moderna es sobrada; el modelo esta pensado para ejecutarse en CPU. En GPU, una RTX 3060 o superior ofrece latencia muy baja, pero no es necesaria.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 2 GB de VRAM, y tambien en CPU.
- Opciones de despliegue: llama.cpp (formato GGUF incluido en el repo), Ollama, transformers con PEFT para cargar el LoRA, y el script de RAG en Python puro sin dependencias. No se menciona soporte de vLLM ni TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. El despliegue objetivo declarado es Raspberry Pi, lo que sugiere inferencia en CPU con latencias de segundos por respuesta.
- Tamano del repositorio: 1.4 GB (incluye pesos completos, LoRA, dataset, script RAG y guia de despliegue).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Enfoque |
|---|---|---|---|---|---|
| chechetongxin-qwen-0.5b | 0.5B | no disponible | zh | Apache 2.0 | Ajuste fino de dominio ferroviario con RAG |
| Qwen2.5-0.5B-Instruct (base) | 0.5B | no disponible | multilingue | Apache 2.0 | Modelo general de instrucciones |
| Qwen2.5-1.5B-Instruct | 1.5B | no disponible | multilingue | Apache 2.0 | Modelo general de mayor capacidad |
| Modelos de dominio ferroviario publicos | no disponible | no disponible | no disponible | no disponible | No se identifican alternativas publicas comparables |

La comparativa directa con otros modelos de dominio ferroviario no esta disponible, ya que no se han identificado modelos publicos equivalentes en la informacion proporcionada. Frente a su modelo base, chechetongxin-qwen-0.5b sacrifica generalidad y multilingueismo a cambio de especializacion en un nicho concreto y de un pipeline RAG asociado.

## Limitaciones y advertencias

- El modelo esta etiquetado unicamente para chino (`zh`); su rendimiento en castellano u otros idiomas no esta garantizado.
- El conjunto de entrenamiento es muy pequeno (307 pares), lo que limita la cobertura de temas y aumenta el riesgo de sobreajuste a las preguntas del dataset.
- Riesgo de alucinacion alto en generacion libre: el propio autor recomienda usar el modo RAG para respuestas precisas, lo que sugiere que la generacion directa del modelo no es fiable en dominios tecnicos.
- La model card reporta valores de perdida inconsistentes (11.06 frente a 5.3 final), lo que dificulta interpretar la convergencia real del entrenamiento.
- No se reportan evaluaciones formales de sesgo, toxicidad ni seguridad.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen2.5-0.5B-Instruct impone sus propios terminos que deben respetarse.
- El alcance del recuento de parametros no esta verificado por la plataforma; el tamano de 0.5B se infiere del modelo base declarado.
- No se garantiza soporte de tool calling ni de agentes multi-paso, lo que limita su uso en pipelines automatizados complejos.
- El repositorio incluye un script de RAG en Python puro; su mantenimiento y calidad no estan auditados.

## Enlaces

- Hugging Face: https://huggingface.co/hakimichen06/chechetongxin-qwen-0.5b
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Script RAG y guia de despliegue: incluidos en el repositorio de Hugging Face (archivos `rag_chechetongxin.py` y `部署指南_树莓派.md`)
- Dataset de entrenamiento: incluido en el repositorio (`车车通信数据集.jsonl`, 307 pares)
- No se han encontrado papers, blogs ni demos adicionales en la informacion proporcionada.
